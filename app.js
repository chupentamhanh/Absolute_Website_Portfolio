/* ==========================================================================
   app.js — tương tác chung cho toàn site
   ========================================================================== */
(function () {
  "use strict";

  /* ---------- 1. Nav: mobile toggle + đổ bóng khi scroll ---------------- */
  const nav = document.querySelector(".nav");
  const burger = document.querySelector(".burger");

  if (burger && nav) {
    burger.addEventListener("click", () => {
      const open = nav.classList.toggle("is-open");
      burger.setAttribute("aria-expanded", String(open));
    });
    nav.querySelectorAll(".nav__links a").forEach((a) =>
      a.addEventListener("click", () => nav.classList.remove("is-open"))
    );
  }

  if (nav) {
    const onScroll = () => nav.classList.toggle("is-stuck", window.scrollY > 12);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---------- 2. Reveal on scroll -------------------------------------- */
  const revealEls = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && revealEls.length) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            e.target.classList.add("is-in");
            io.unobserve(e.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -8% 0px" }
    );
    revealEls.forEach((el) => io.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add("is-in"));
  }

  /* ---------- 3. Đếm số liệu ------------------------------------------- */
  const counters = document.querySelectorAll("[data-count]");
  if (counters.length && "IntersectionObserver" in window) {
    const cio = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (!e.isIntersecting) return;
          const el = e.target;
          const target = parseFloat(el.dataset.count);
          const suffix = el.dataset.suffix || "";
          const dur = 1200;
          const t0 = performance.now();
          const tick = (now) => {
            const p = Math.min((now - t0) / dur, 1);
            const eased = 1 - Math.pow(1 - p, 3);
            const val = target * eased;
            el.textContent =
              (target % 1 !== 0 ? val.toFixed(1) : Math.round(val)) + suffix;
            if (p < 1) requestAnimationFrame(tick);
          };
          requestAnimationFrame(tick);
          cio.unobserve(el);
        });
      },
      { threshold: 0.6 }
    );
    counters.forEach((el) => cio.observe(el));
  }

  /* ---------- 4. Skill bars (trang CV) --------------------------------- */
  const fills = document.querySelectorAll(".skill__fill");
  if (fills.length && "IntersectionObserver" in window) {
    const sio = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            e.target.style.width = e.target.dataset.level || "0%";
            sio.unobserve(e.target);
          }
        });
      },
      { threshold: 0.4 }
    );
    fills.forEach((f) => sio.observe(f));
  }

  /* ---------- 5. Filter dự án (trang Projects) ------------------------- */
  const chips = document.querySelectorAll(".chip[data-filter]");
  const projs = document.querySelectorAll(".proj[data-cat], .idx[data-cat]");
  if (chips.length) {
    chips.forEach((chip) =>
      chip.addEventListener("click", () => {
        chips.forEach((c) => c.classList.remove("is-active"));
        chip.classList.add("is-active");
        const f = chip.dataset.filter;
        let i = 0;
        projs.forEach((p) => {
          const show = f === "all" || p.dataset.cat === f;
          p.classList.toggle("is-hidden", !show);
          if (show) {
            p.style.animationDelay = i * 0.05 + "s";
            i++;
          }
        });
        /* đánh lại số thứ tự cho các dòng còn hiện (sổ index) */
        let n = 0;
        document.querySelectorAll(".idx").forEach((row) => {
          if (row.classList.contains("is-hidden")) return;
          const num = row.querySelector(".idx__num");
          if (num) num.textContent = String(++n).padStart(2, "0");
        });
      })
    );
  }


  /* ---------- 7. Sổ dự án: ảnh xem trước theo dòng ---------------------- */
  const idxPrev = document.querySelector(".idx-prev");
  if (idxPrev) {
    const frame = idxPrev.querySelector(".idx-prev__frame");
    const img = idxPrev.querySelector(".idx-prev__img");
    const cap = idxPrev.querySelector(".idx-prev__cap");
    const rows = document.querySelectorAll(".idx[data-img]");
    let cur = null;
    const swap = (row) => {
      if (!row || row === cur) return;
      cur = row;
      const src = row.dataset.img;
      if (img.getAttribute("src") === src) return;
      img.style.opacity = "0";
      const pre = new Image();
      pre.onload = () => {
        img.src = src;
        img.style.opacity = "1";
      };
      pre.onerror = () => { img.style.opacity = "1"; };
      pre.src = src;
      if (cap) cap.textContent = row.dataset.cap || "";
      if (frame) frame.classList.add("is-swapping");
    };
    rows.forEach((row) => {
      row.addEventListener("mouseenter", () => swap(row));
      row.addEventListener("focus", () => swap(row));
      row.addEventListener("touchstart", () => swap(row), { passive: true });
    });
    if (rows.length) {
      const first = document.querySelector(".idx:not(.is-hidden)");
      if (first) swap(first);
    }
  }

  /* ---------- 6. Lightbox cho ảnh trong trang dự án -------------------- */
  const lb = document.querySelector("#lightbox");
  if (lb) {
    const lbImg = lb.querySelector(".lightbox__img");
    const lbCap = lb.querySelector(".lightbox__cap");
    const lbClose = lb.querySelector(".lightbox__close");
    const lbPrev = lb.querySelector(".lightbox__prev");
    const lbNext = lb.querySelector(".lightbox__next");
    const items = Array.from(document.querySelectorAll("[data-lightbox-src]"));
    let idx = 0;
    let lastFocus = null;

    const show = (i) => {
      if (!items.length) return;
      idx = (i + items.length) % items.length;
      const el = items[idx];
      lbImg.src = el.dataset.lightboxSrc;
      const inner = el.querySelector("img");
      lbImg.alt = inner ? inner.alt : "";
      lbCap.textContent = el.dataset.lightboxCap || "";
      lbCap.hidden = !el.dataset.lightboxCap;
    };
    const open = (i) => {
      show(i);
      lastFocus = document.activeElement;
      lb.classList.add("is-open");
      lb.setAttribute("aria-hidden", "false");
      document.body.style.overflow = "hidden";
      lbClose && lbClose.focus();
    };
    const close = () => {
      lb.classList.remove("is-open");
      lb.setAttribute("aria-hidden", "true");
      document.body.style.overflow = "";
      lbImg.removeAttribute("src");
      lastFocus && lastFocus.focus();
    };

    items.forEach((el, i) => el.addEventListener("click", () => open(i)));
    lbClose && lbClose.addEventListener("click", close);
    lbPrev && lbPrev.addEventListener("click", () => show(idx - 1));
    lbNext && lbNext.addEventListener("click", () => show(idx + 1));
    lb.addEventListener("click", (e) => { if (e.target === lb || e.target === lbImg) close(); });
    document.addEventListener("keydown", (e) => {
      if (!lb.classList.contains("is-open")) return;
      if (e.key === "Escape") close();
      if (e.key === "ArrowRight") show(idx + 1);
      if (e.key === "ArrowLeft") show(idx - 1);
    });
  }

  /* ---------- 6b. Marquee: giữ tốc độ cố định (px/giây) ------------------ */
  const marqueeTrack = document.querySelector(".marquee__track");
  if (marqueeTrack) {
    /* TỐC ĐỘ DẢI CHỮ CHẠY — sửa số này để đổi tốc độ (px mỗi giây, càng nhỏ càng chậm).
       14 px/s ≈ 2,5 phút để đi hết một vòng trên màn 1440px. */
    const MARQUEE_SPEED = 14;
    let lastWidth = 0;
    const setMarqueeSpeed = () => {
      const copyWidth = marqueeTrack.scrollWidth / 2; // băng chuyền lặp 2 bản
      // chỉ tính lại khi bề rộng thật sự đổi, tránh animation bị khởi động lại liên tục
      if (copyWidth > 0 && Math.abs(copyWidth - lastWidth) > 2) {
        lastWidth = copyWidth;
        marqueeTrack.style.setProperty("--marquee-duration", copyWidth / MARQUEE_SPEED + "s");
      }
    };
    setMarqueeSpeed();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(setMarqueeSpeed);
    window.addEventListener("resize", () => requestAnimationFrame(setMarqueeSpeed));
    window.addEventListener("load", setMarqueeSpeed);
  }

  /* ---------- 7. Trước khi in: đổ đầy thanh kỹ năng --------------------- */
  window.addEventListener("beforeprint", () => {
    document.querySelectorAll(".skill__fill").forEach((f) => {
      f.style.width = f.dataset.level || "0%";
    });
    document.querySelectorAll(".reveal").forEach((el) => el.classList.add("is-in"));
  });


  /* ---------- 9. Video loop trong trang dự án --------------------------- */
  const vids = Array.from(document.querySelectorAll("video.vid__el[data-src]"));
  if (vids.length) {
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    vids.forEach((v) => {
      if (reduce) { v.controls = true; }        // máy bật reduce-motion: để người xem tự bấm
    });
    if ("IntersectionObserver" in window) {
      const io = new IntersectionObserver(
        (entries) => {
          entries.forEach((e) => {
            const v = e.target;
            if (e.isIntersecting) {
              if (!v.getAttribute("src")) v.setAttribute("src", v.dataset.src);
              // video gốc (có thanh điều khiển) không tự chạy — chỉ nạp khi cuộn tới
              if (!reduce && !v.hasAttribute("controls")) {
                const pr = v.play();
                if (pr && pr.catch) pr.catch(() => {});
              }
            } else if (!v.hasAttribute("controls")) {
              v.pause();
            }
          });
        },
        { rootMargin: "200px 0px", threshold: 0.2 }
      );
      vids.forEach((v) => io.observe(v));
    } else {
      vids.forEach((v) => v.setAttribute("src", v.dataset.src));
    }
    document.addEventListener("visibilitychange", () => {
      const hidden = document.hidden;
      vids.forEach((v) => (hidden && !v.hasAttribute("controls") ? v.pause() : null));
    });
  }

  /* ---------- 7b. Khối 3D: nới camera trên màn hình hẹp --------------- */
  const mvEl = document.querySelector(".case-model model-viewer");
  if (mvEl) {
    const wide = mvEl.dataset.orbitWide || "25deg 74deg 70%";
    const narrow = mvEl.dataset.orbitNarrow || "25deg 74deg 104%";
    const fitOrbit = () => {
      const w = window.innerWidth;
      mvEl.setAttribute("camera-orbit", w < 720 ? narrow : wide);
    };
    fitOrbit();
    let t;
    window.addEventListener("resize", () => {
      clearTimeout(t);
      t = setTimeout(fitOrbit, 250);
    });
  }

  /* ---------- 8. Năm hiện tại trong footer ----------------------------- */
  document.querySelectorAll("[data-current-year]").forEach((el) => {
    el.textContent = new Date().getFullYear();
  });
})();
