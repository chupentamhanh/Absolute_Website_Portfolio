/* ==========================================================================
   model-3d.js — khối xem mô hình 3D bằng three.js cho trang dự án.
   Ba chế độ: Textured (mặc định) · Solid (clay) · Wireframe (lưới).
   Có xử lý mô hình có rig + animation (tự phát lặp).

   (Không dùng <model-viewer> vì thư viện đó không hỗ trợ solid/wireframe.)

   HTML cần có:
     <div class="m3d" data-m3d data-src="…glb" data-poster="…jpg"
          data-orbit-wide="25deg 74deg 70%" data-orbit-narrow="25deg 74deg 104%"
          data-exposure="1.15">
       <div class="m3d__stage">
         <img class="m3d__poster" src="…" alt="">
         <canvas class="m3d__canvas"></canvas>
         <p class="m3d__status" aria-live="polite"></p>
       </div>
       <div class="m3d__modes" role="group" aria-label="Chế độ hiển thị 3D">
         <button type="button" data-mode="textured" class="is-on" aria-pressed="true">Textured</button>
         <button type="button" data-mode="solid" aria-pressed="false">Solid</button>
         <button type="button" data-mode="wire" aria-pressed="false">Wireframe</button>
       </div>
     </div>
   ========================================================================== */
import * as THREE from "three";
import { GLTFLoader } from "../../vendor/three/jsm/loaders/GLTFLoader.js";
import { DRACOLoader } from "../../vendor/three/jsm/loaders/DRACOLoader.js";
import { OrbitControls } from "../../vendor/three/jsm/controls/OrbitControls.js";
import { RoomEnvironment } from "../../vendor/three/jsm/environments/RoomEnvironment.js";

const MODE = { TEXTURED: "textured", SOLID: "solid", WIRE: "wire" };

/** "25deg 74deg 70%" -> { az, pol, zoom } */
function parseOrbit(str, fallback) {
  const m = String(str || "").match(/(-?[\d.]+)deg\s+(-?[\d.]+)deg\s+(-?[\d.]+)%/);
  if (!m) return fallback;
  return { az: +m[1], pol: +m[2], zoom: +m[3] };
}

/* --------------------------------------------------------------------------
   Đo đạc hình học
   -------------------------------------------------------------------------- */

/** Ma trận xương chỉ được cập nhật trong lúc render -> phải gọi tay,
    nếu không khung bao / mẫu đỉnh của mesh có rig sẽ sai. */
function updateSkeletons(model) {
  model.traverse((o) => {
    if (o.isSkinnedMesh && o.skeleton && typeof o.skeleton.update === "function") {
      o.skeleton.update();
    }
  });
}

/** Khung bao thật của model (đã tính biến dạng xương ở pose hiện tại).
    Box3.setFromObject() bỏ qua skinning nên không dùng được. */
function sceneBox(model) {
  const box = new THREE.Box3();
  model.updateWorldMatrix(true, true);
  updateSkeletons(model);
  model.traverse((o) => {
    if (!o.isMesh && !o.isSkinnedMesh) return;
    let bb = null;
    if (o.isSkinnedMesh && typeof o.computeBoundingBox === "function") {
      o.computeBoundingBox(); /* r150+: có tính xương qua getVertexPosition() */
      bb = o.boundingBox;
    }
    if (!bb || bb.isEmpty()) {
      if (!o.geometry.boundingBox) o.geometry.computeBoundingBox();
      bb = o.geometry.boundingBox;
    }
    if (bb) box.union(bb.clone().applyMatrix4(o.matrixWorld));
  });
  if (box.isEmpty()) box.setFromObject(model);
  return box;
}

/** Khung bao gộp trên nhiều thời điểm của clip — cần cho mô hình động. */
function animatedBox(model, mixer, clip, samples = 4) {
  if (!mixer || !clip) return sceneBox(model);
  const box = new THREE.Box3();
  for (let i = 0; i < samples; i++) {
    mixer.setTime((clip.duration * i) / samples);
    box.union(sceneBox(model));
  }
  mixer.setTime(0);
  model.updateWorldMatrix(true, true);
  return box;
}

/** Lấy mẫu đỉnh (world space, đã tính xương) — dùng để canh khít. */
function collectSamples(model, perMesh = 24) {
  const pts = [];
  const v = new THREE.Vector3();
  model.updateWorldMatrix(true, true);
  updateSkeletons(model);
  model.traverse((o) => {
    if (!o.isMesh && !o.isSkinnedMesh) return;
    const pos = o.geometry && o.geometry.attributes && o.geometry.attributes.position;
    if (!pos || !pos.count) return;
    const step = Math.max(1, Math.floor(pos.count / perMesh));
    for (let i = 0; i < pos.count; i += step) {
      v.fromBufferAttribute(pos, i);
      if (o.isSkinnedMesh && typeof o.applyBoneTransform === "function") {
        o.applyBoneTransform(i, v); /* r155+ */
      } else if (o.isSkinnedMesh && typeof o.boneTransform === "function") {
        o.boneTransform(i, v); /* r150–154 */
      }
      pts.push(v.applyMatrix4(o.matrixWorld).clone());
    }
  });
  return pts;
}

/** Chiếu tập điểm và đo mức chiếm khung (-1..1, 1.0 = chạm mép) */
function extentOfSamples(pts, camera) {
  const v = new THREE.Vector3();
  let minX = 1e9, maxX = -1e9, minY = 1e9, maxY = -1e9;
  for (let i = 0; i < pts.length; i++) {
    v.copy(pts[i]).project(camera);
    if (v.x < minX) minX = v.x;
    if (v.x > maxX) maxX = v.x;
    if (v.y < minY) minY = v.y;
    if (v.y > maxY) maxY = v.y;
  }
  return { spanX: maxX - minX, spanY: maxY - minY };
}

/** gán material cho mesh, xử lý cả trường hợp material là mảng */
function setMaterial(obj, mat) {
  obj.material = Array.isArray(obj.material) ? obj.material.map(() => mat) : mat;
}

/* --------------------------------------------------------------------------
   Khối xem
   -------------------------------------------------------------------------- */
function init(root) {
  const stage = root.querySelector(".m3d__stage");
  const canvas = root.querySelector(".m3d__canvas");
  const poster = root.querySelector(".m3d__poster");
  const statusEl = root.querySelector(".m3d__status");
  const buttons = Array.from(root.querySelectorAll("[data-mode]"));
  const src = root.dataset.src;
  if (!stage || !canvas || !src) return;

  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const exposure = parseFloat(root.dataset.exposure || "1.05");
  const orbitWide = parseOrbit(root.dataset.orbitWide, { az: 25, pol: 74, zoom: 70 });
  const orbitNarrow = parseOrbit(root.dataset.orbitNarrow, { az: 25, pol: 74, zoom: 104 });
  const isNarrow = () => window.innerWidth < 720;

  /* ---------------- renderer + scene ---------------- */
  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  } catch (err) {
    if (statusEl) statusEl.textContent = "Trình duyệt không bật WebGL — ảnh xem trước vẫn hiển thị.";
    return;
  }
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = exposure;
  if ("outputColorSpace" in renderer) renderer.outputColorSpace = THREE.SRGBColorSpace;

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(35, 1, 1, 10000);

  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;

  const key = new THREE.DirectionalLight(0xfff3e2, 2.0);
  key.position.set(1.2, 2.2, 1.6);
  const fill = new THREE.DirectionalLight(0x9ec0dc, 0.85);
  fill.position.set(-2.0, 0.6, 1.1);
  const rim = new THREE.DirectionalLight(0xd8a94b, 1.1);
  rim.position.set(-0.6, 1.2, -2.2);
  scene.add(key, fill, rim, new THREE.AmbientLight(0x2b3a7a, 0.3));

  const controls = new OrbitControls(camera, canvas);
  controls.enableDamping = true;
  controls.dampingFactor = 0.075;
  controls.rotateSpeed = 0.85;
  controls.zoomSpeed = 0.9;
  controls.autoRotate = !reduceMotion;
  controls.autoRotateSpeed = 0.85;
  controls.minPolarAngle = 0.12;
  controls.maxPolarAngle = Math.PI - 0.12;

  /* ---------------- vật liệu 3 chế độ ---------------- */
  const clay = new THREE.MeshStandardMaterial({
    color: 0xb6c0d2,
    roughness: 0.68,
    metalness: 0.02,
    envMapIntensity: 0.38,
  });
  const wire = new THREE.MeshBasicMaterial({
    color: 0xbcd6f2,
    wireframe: true,
    transparent: true,
    opacity: 0.62,
  });

  let model = null;
  let mixer = null;
  let clip = null;
  let rootFix = null; /* { bone, ref } — bù chuyển động gốc để model không trôi khỏi khung */
  const tmpA = new THREE.Vector3();
  const tmpB = new THREE.Vector3();
  let samplesCache = null; /* mẫu đỉnh đã đo — dùng lại cho mọi lần canh camera */
  let boxCache = null; /* khung bao gộp (đo 1 lần) */
  const clock = new THREE.Clock();
  const originals = new Map(); /* mesh -> material gốc (đã nhân bản) */
  let mode = MODE.TEXTURED;

  function applyMode(next) {
    mode = next;
    if (model) {
      model.traverse((o) => {
        if ((!o.isMesh && !o.isSkinnedMesh) || !originals.has(o)) return;
        if (mode === MODE.TEXTURED) o.material = originals.get(o);
        else if (mode === MODE.SOLID) setMaterial(o, clay);
        else setMaterial(o, wire);
      });
    }
    buttons.forEach((b) => {
      const on = b.dataset.mode === mode;
      b.classList.toggle("is-on", on);
      b.setAttribute("aria-pressed", on ? "true" : "false");
    });
  }

  /* ---------------- canh camera ---------------- */
  /** đặt camera theo quỹ đạo az/pol/bán kính quanh tâm khung bao.
      sync=false: chỉ dựng ma trận camera để ĐO — không đụng OrbitControls,
      vì controls.update() (damping + autoRotate) sẽ xê dịch camera và làm sai số đo. */
  function placeCamera(center, radius, o, sync = true) {
    const pol = (o.pol * Math.PI) / 180;
    const az = (o.az * Math.PI) / 180;
    camera.position.set(
      center.x + radius * Math.sin(pol) * Math.sin(az),
      center.y + radius * Math.cos(pol),
      center.z + radius * Math.sin(pol) * Math.cos(az)
    );
    camera.near = Math.max(radius / 600, 0.05);
    camera.far = radius * 16;
    camera.updateProjectionMatrix();
    camera.lookAt(center); /* bắt buộc: nếu chỉ đổi vị trí thì hướng nhìn vẫn là hướng cũ */
    camera.updateMatrixWorld(true);
    if (sync) {
      controls.target.copy(center);
      controls.update();
    }
  }

  /** Bù chuyển động gốc của clip: clip này làm cả nhân vật trôi/ xoay quanh một
      điểm rất xa, nếu để nguyên thì sau vài giây nhân vật đi ra khỏi khung.
      Cách xử lý: giữ xương gốc (Pelvis) đứng yên theo phương ngang, chỉ cho
      phần thân/chi chuyển động. */
  function applyRootFix() {
    if (!rootFix || !rootFix.bone || !rootFix.ref) return;
    model.updateMatrixWorld(true);
    rootFix.bone.getWorldPosition(tmpA);
    tmpB.copy(rootFix.ref).sub(tmpA);
    tmpB.y = 0; /* vẫn để nhân vật nhún lên xuống tự nhiên */
    model.position.add(tmpB);
    model.updateMatrixWorld(true);
  }

  /** Mẫu đỉnh ở vài thời điểm của clip (hoặc chỉ pose hiện tại).
      Đo 1 lần rồi dùng lại: canh camera không phải đo lại hình học. */
  function buildSamples() {
    const sets = [];
    if (mixer && clip && clip.duration > 0) {
      for (const t of [0, clip.duration * 0.25, clip.duration * 0.5, clip.duration * 0.75]) {
        mixer.setTime(t);
        model.updateWorldMatrix(true, true);
        applyRootFix();
        sets.push(collectSamples(model, 18));
      }
      mixer.setTime(0);
      model.updateWorldMatrix(true, true);
      applyRootFix();
    } else {
      sets.push(collectSamples(model, 26));
    }
    return sets;
  }

  /** Canh camera: khung khít ở hướng ban đầu, rồi nới cho hướng xấu nhất
      (model tự xoay / tay chân vung ra khi chạy animation). */
  /** Khung bao "bền" từ mẫu đỉnh: cắt 0.4% ngoài cùng mỗi trục để một mẩu hình
      lạc (mảnh giáp gắn sai bone, mảnh phụ) không kéo khung bao phình ra. */
  function boxFromSamples(sets) {
    const xs = [], ys = [], zs = [];
    for (const pts of sets) {
      for (const p of pts) { xs.push(p.x); ys.push(p.y); zs.push(p.z); }
    }
    if (!xs.length) return null;
    const q = (arr, f) => {
      const a = arr.slice().sort((m, n) => m - n);
      return a[Math.min(a.length - 1, Math.max(0, Math.round((a.length - 1) * f)))];
    };
    const box = new THREE.Box3(
      new THREE.Vector3(q(xs, 0.004), q(ys, 0.004), q(zs, 0.004)),
      new THREE.Vector3(q(xs, 0.996), q(ys, 0.996), q(zs, 0.996))
    );
    return box.isEmpty() ? null : box;
  }

  /** bỏ các mẫu nằm ngoài khung bao (đã nới 2%) trước khi đo độ chiếm khung */
  function clipToBox(pts, box, margin) {
    const lim = box.clone().expandByScalar(margin);
    return pts.filter((p) => lim.containsPoint(p));
  }

  function fitCamera(preBox) {
    if (!model) return;
    if (!samplesCache) samplesCache = buildSamples();

    const box =
      boxFromSamples(samplesCache) || preBox || boxCache || animatedBox(model, mixer, clip);
    boxCache = box;
    const margin = box.getSize(new THREE.Vector3()).length() * 0.02;
    const sets = samplesCache.map((pts) => clipToBox(pts, box, margin));
    const size = box.getSize(new THREE.Vector3());
    const center = box.getCenter(new THREE.Vector3());

    const o = isNarrow() ? orbitNarrow : orbitWide;
    const aspect = Math.max(camera.aspect, 0.2);
    const halfV = (camera.fov * Math.PI) / 360;
    const halfH = Math.atan(Math.tan(halfV) * aspect);

    /* Xuất phát từ bán kính chắc chắn chứa trọn model (mặt cầu bao), rồi co lại
       cho vừa khung ở hướng nhìn ban đầu. Đo trên đỉnh thật nên tính cả chiều sâu
       và cả biến dạng của animation — canh theo chiều cao khung bao là bị cắt. */
    const sphereR = Math.max(size.length() / 2, 1e-4);
    let radius = (sphereR / Math.sin(Math.min(halfV, halfH))) * (o.zoom / 100);

    const TARGET = 0.84;
    for (let pass = 0; pass < 4; pass++) {
      let worst = 0;
      /* camera tự xoay nên chừa chỗ cho 4 hướng chính */
      for (let k = 0; k < 4; k++) {
        placeCamera(center, radius, { az: o.az + k * 90, pol: o.pol, zoom: o.zoom }, false);
        for (const pts of sets) {
          const e = extentOfSamples(pts, camera);
          if (isFinite(e.spanX) && isFinite(e.spanY)) {
            worst = Math.max(worst, e.spanX / 2, e.spanY / 2);
          }
        }
      }
      if (!(worst > 1e-3) || !isFinite(worst)) break;
      /* kẹp hệ số mỗi vòng để một phép đo sai không đẩy camera đi quá xa */
      const k2 = Math.min(Math.max(worst / TARGET, 0.6), 1.2);
      if (Math.abs(k2 - 1) < 0.03) break;
      radius *= k2;
    }

    /* chốt an toàn: bán kính phải cùng cỡ với khung bao */
    const diag = size.length() || 1;
    radius = Math.min(Math.max(radius, diag * 0.6), diag * 4);
    controls.minDistance = radius * 0.35;
    controls.maxDistance = radius * 3.0;
    placeCamera(center, radius, o); /* sync: gán target + cập nhật controls */
  }

  function resize() {
    const w = Math.max(stage.clientWidth, 1);
    const h = Math.max(stage.clientHeight, 1);
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
  }

  /* ---------------- tải ---------------- */
  const draco = new DRACOLoader();
  draco.setDecoderPath(new URL("../../vendor/three/draco/", import.meta.url).href);
  const loader = new GLTFLoader().setDRACOLoader(draco);

  let started = false;
  function start() {
    if (started) return;
    started = true;
    if (statusEl) statusEl.textContent = "Đang tải mô hình…";

    loader.load(
      src,
      (gltf) => {
        model = gltf.scene;
        model.traverse((o) => {
          if (!o.isMesh && !o.isSkinnedMesh) return;
          /* giữ bản gốc để bật lại chế độ Textured */
          const mats = Array.isArray(o.material)
            ? o.material.map((m) => m.clone())
            : o.material.clone();
          (Array.isArray(mats) ? mats : [mats]).forEach((m) => {
            if ("envMapIntensity" in m) m.envMapIntensity = 0.95;
          });
          originals.set(o, mats);
        });
        scene.add(model);

        /* animation (nếu file có) — phát lặp, tôn trọng prefers-reduced-motion */
        if (gltf.animations && gltf.animations.length) {
          clip = gltf.animations[0];
          mixer = new THREE.AnimationMixer(model);
          mixer.clipAction(clip).setLoop(THREE.LoopRepeat, Infinity).play();
          mixer.update(0);
          /* chọn 1 xương gốc làm mốc giữ nguyên vị trí */
          let refBone = null;
          model.traverse((o) => {
            if (refBone || !o.isBone) return;
            if (/^(pelvis|hips|root)$/i.test(o.name)) refBone = o;
          });
          if (!refBone) {
            let bestV = 0;
            model.traverse((o) => {
              if (!o.isSkinnedMesh || !o.skeleton) return;
              for (const b of o.skeleton.bones) {
                const v = o.geometry.attributes.position.count;
                if (v > bestV) { bestV = v; refBone = b; }
              }
            });
          }
          if (refBone) {
            model.updateMatrixWorld(true);
            rootFix = { bone: refBone, ref: refBone.getWorldPosition(new THREE.Vector3()) };
          }
        }

        resize();
        /* render 1 khung trước khi đo: ma trận xương / matrixWorld của mesh gắn vào bone
           chỉ ổn định sau lần vẽ đầu tiên, đo trước đó sẽ ra khung bao sai */
        renderer.render(scene, camera);
        fitCamera(mixer ? animatedBox(model, mixer, clip) : null);
        applyMode(MODE.TEXTURED);
        renderer.setAnimationLoop(tick);
        if (poster) poster.classList.add("is-hidden");
        if (statusEl) statusEl.textContent = "";
      },
      (ev) => {
        if (statusEl && ev.total) {
          statusEl.textContent = `Đang tải mô hình… ${Math.round((ev.loaded / ev.total) * 100)}%`;
        }
      },
      () => {
        if (statusEl) statusEl.textContent = "Không tải được mô hình 3D — ảnh xem trước vẫn hiển thị.";
      }
    );
  }

  function tick() {
    const dt = clock.getDelta();
    if (mixer) {
      if (!reduceMotion) mixer.update(dt);
      applyRootFix();
    }
    controls.update();
    renderer.render(scene, camera);
  }

  /* ---------------- sự kiện ---------------- */
  buttons.forEach((b) => {
    b.addEventListener("click", () => applyMode(b.dataset.mode));
  });

  let rz = 0;
  function refit() {
    if (!model) return;
    resize();
    fitCamera(); /* khung bao + mẫu đỉnh đã có, chỉ đo lại góc nhìn */
  }
  window.addEventListener("resize", () => {
    clearTimeout(rz);
    rz = setTimeout(refit, 200);
  });

  if ("ResizeObserver" in window) {
    let first = true;
    new ResizeObserver(() => {
      if (first) { first = false; return; } /* lần đầu là lúc gắn observer */
      clearTimeout(rz);
      rz = setTimeout(refit, 200);
    }).observe(stage);
  }

  /* chỉ tải khi khối sắp vào khung nhìn */
  if ("IntersectionObserver" in window) {
    let loaded = false;
    const io = new IntersectionObserver(
      (entries) => {
        const visible = entries.some((e) => e.isIntersecting);
        if (visible && !loaded) {
          loaded = true;
          start();
        }
        /* ra khỏi khung nhìn thì dừng vẽ cho nhẹ máy */
        if (loaded) {
          if (visible) {
            clock.getDelta();
            renderer.setAnimationLoop(tick);
          } else {
            renderer.setAnimationLoop(null);
          }
        }
      },
      { rootMargin: "320px 0px" }
    );
    io.observe(stage);
  } else {
    start();
  }
}

document.querySelectorAll("[data-m3d]").forEach(init);
