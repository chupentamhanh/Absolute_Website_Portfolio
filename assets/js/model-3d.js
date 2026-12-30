/* ==========================================================================
   model-3d.js — khối xem mô hình 3D bằng three.js cho trang dự án.
   Ba chế độ: Textured (mặc định) · Solid (clay) · Wireframe (lưới).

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


/** Khung bao thật của model: với mesh có rig phải tính cả biến dạng xương,
    vì Box3.setFromObject() chỉ lấy geometry gốc nên bị thiếu. */
function sceneBox(model) {
  const box = new THREE.Box3();
  model.updateWorldMatrix(true, true);
  model.traverse((o) => {
    if (!o.isMesh && !o.isSkinnedMesh) return;
    let bb = null;
    if (o.isSkinnedMesh && typeof o.computeBoundingBox === "function") {
      o.computeBoundingBox();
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

/** gán material cho mesh, xử lý cả trường hợp material là mảng */
function setMaterial(obj, mat) {
  obj.material = Array.isArray(obj.material) ? obj.material.map(() => mat) : mat;
}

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
  /** đặt camera theo quỹ đạo az/pol/bán kính quanh tâm khung bao */
  function placeCamera(center, radius, o) {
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
    camera.updateMatrixWorld();
    controls.update();
  }

  
/** Đo mức chiếm khung thật bằng cách lấy mẫu đỉnh của từng mesh (có xử lý rig),
    chính xác hơn nhiều so với chiếu 8 góc của hộp bao. */
function projectedExtent(model, camera) {
  const v = new THREE.Vector3();
  let max = 0, minY = 1e9, maxY = -1e9, minX = 1e9, maxX = -1e9;
  model.updateWorldMatrix(true, true);
  model.traverse((o) => {
    if (!o.isMesh && !o.isSkinnedMesh) return;
    const pos = o.geometry && o.geometry.attributes && o.geometry.attributes.position;
    if (!pos) return;
    const count = pos.count;
    const step = Math.max(1, Math.floor(count / 500));
    for (let i = 0; i < count; i += step) {
      v.fromBufferAttribute(pos, i);
      if (o.isSkinnedMesh && typeof o.applyBoneTransform === "function") {
        o.applyBoneTransform(i, v);          /* r155+ */
      } else if (o.isSkinnedMesh && typeof o.boneTransform === "function") {
        o.boneTransform(i, v);               /* r150-154 */
      }
      v.applyMatrix4(o.matrixWorld).project(camera);
      max = Math.max(max, Math.abs(v.x), Math.abs(v.y));
      minX = Math.min(minX, v.x); maxX = Math.max(maxX, v.x);
      minY = Math.min(minY, v.y); maxY = Math.max(maxY, v.y);
    }
  });
  return { max, minX, maxX, minY, maxY, spanX: maxX - minX, spanY: maxY - minY };
}

/** mức tràn khung lớn nhất của 8 góc khung bao (1.0 = chạm mép) */
  function overshoot(box) {
    const v = new THREE.Vector3();
    let over = 0;
    for (let i = 0; i < 8; i++) {
      v.set(i & 1 ? box.max.x : box.min.x, i & 2 ? box.max.y : box.min.y, i & 4 ? box.max.z : box.min.z);
      v.project(camera);
      over = Math.max(over, Math.abs(v.x), Math.abs(v.y));
    }
    return over;
  }

  function fitCamera() {
    if (!model) return;
    const box = sceneBox(model);
    const size = box.getSize(new THREE.Vector3());
    const center = box.getCenter(new THREE.Vector3());
    controls.target.copy(center);

    const fov = (camera.fov * Math.PI) / 180;
    const aspect = Math.max(camera.aspect, 0.2);
    const fitH = size.y / (2 * Math.tan(fov / 2));
    const fitW = size.x / (2 * Math.tan(fov / 2) * aspect);
    const o = isNarrow() ? orbitNarrow : orbitWide;

    let radius = Math.max(fitH, fitW) * 1.16 * (o.zoom / 100);
    placeCamera(center, radius, o);

    /* canh theo GÓC XẤU NHẤT: model tự xoay nên phải chừa chỗ cho mọi hướng
       (nhìn chính diện thì sải tay rộng nhất) */
    const TARGET = 0.88;
    /* khung khít cho góc nhìn ban đầu */
    for (let pass = 0; pass < 3; pass++) {
      placeCamera(center, radius, o);
      const ext = projectedExtent(model, camera);
      const cur = Math.max(isFinite(ext.spanX) ? ext.spanX : 0, isFinite(ext.spanY) ? ext.spanY : 0) / 2;
      if (!cur || cur <= 0.001 || Math.abs(cur - TARGET) < 0.04) break;
      radius *= cur / TARGET;
    }
    const radiusTight = radius;
    /* khung an toàn cho lúc tự xoay (sải tay rộng nhất) */
    let worst = 0;
    for (const dAz of [0, 45, 90, 135, 180, 225, 270, 315]) {
      placeCamera(center, radius, { az: o.az + dAz, pol: o.pol, zoom: o.zoom });
      const e = projectedExtent(model, camera);
      if (isFinite(e.spanX) && isFinite(e.spanY)) worst = Math.max(worst, e.spanX / 2, e.spanY / 2);
    }
    const radiusSafe = worst > 0.001 ? radius * (worst / 0.92) : radius;
    /* chấp nhận lố tối đa 30% so với khung khít, để model không bị bé quá */
    radius = Math.min(radiusSafe, radiusTight * 1.3);
    placeCamera(center, radius, o);

    controls.minDistance = radius * 0.35;
    controls.maxDistance = radius * 3.2;
    controls.update();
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
          const mats = Array.isArray(o.material) ? o.material.map((m) => m.clone()) : o.material.clone();
          (Array.isArray(mats) ? mats : [mats]).forEach((m) => {
            if ("envMapIntensity" in m) m.envMapIntensity = 0.95;
          });
          originals.set(o, mats);
        });
        scene.add(model);

        resize();
        fitCamera();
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
    controls.update();
    renderer.render(scene, camera);
  }

  /* ---------------- sự kiện ---------------- */
  buttons.forEach((b) => {
    b.addEventListener("click", () => applyMode(b.dataset.mode));
  });

  let rz;
  window.addEventListener("resize", () => {
    clearTimeout(rz);
    rz = setTimeout(() => {
      if (!model) return;
      resize();
      fitCamera();
    }, 220);
  });

  if ("ResizeObserver" in window) {
    new ResizeObserver(() => {
      if (model) {
        resize();
        fitCamera();
      }
    }).observe(stage);
  }

  /* chỉ tải khi khối sắp vào khung nhìn */
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(
      (entries) => {
        if (entries.some((e) => e.isIntersecting)) {
          start();
          io.disconnect();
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
