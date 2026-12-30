/* ==========================================================
   Portfolio — interactions (no dependencies)
   ========================================================== */
(() => {
  "use strict";

  /* ---- Edit me ------------------------------------------------ */
  const CONFIG = {
    timeZone: "Australia/Melbourne",          // used by the clock pill
    greetings: window.SITE_GREETINGS || [                               // speech bubble lines (click the avatar)
      "welcome!",
      "hi, nice to meet you",
      "drag the icons around",
      "hover a project to peek",
      "I like tidy grids",
      "coffee? always.",
    ],
    colors: { skin: ["#ffe6d8", "#f4bfa6"], hair: "#232838", blush: "#ff8fa6" },
  };
  /* ------------------------------------------------------------- */

  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const scroller = $(".scroller");
  const pointer = { x: innerWidth / 2, y: innerHeight / 2, moved: false };
  addEventListener("pointermove", (e) => { pointer.x = e.clientX; pointer.y = e.clientY; pointer.moved = true; }, { passive: true });

  /* ---------- Rolling letters ---------- */
  $$("[data-roll]").forEach((el) => {
    const text = el.dataset.roll;
    const letters = [...text].map((c, i) => `<span style="--i:${i}">${c === " " ? "&nbsp;" : c}</span>`).join("");
    el.textContent = "";   // the plain word in the HTML is for search engines and no-script visitors
    el.insertAdjacentHTML("beforeend",
      `<span class="sr-only">${text}</span><span class="roll" aria-hidden="true"><span class="roll__a">${letters}</span><span class="roll__b">${letters}</span></span>`);
  });

  /* ---------- Mobile menu ---------- */
  const nav = $(".nav");
  const burger = $(".nav__burger");
  if (burger) {
    burger.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      burger.setAttribute("aria-expanded", open);
    });
    document.addEventListener("click", (e) => {
      if (!nav.contains(e.target)) { nav.classList.remove("open"); burger.setAttribute("aria-expanded", "false"); }
    });
  }

  /* ---------- Clock ---------- */
  const clock = $("[data-clock]");
  if (clock) {
    const fmt = new Intl.DateTimeFormat("en-GB", {
      timeZone: CONFIG.timeZone, weekday: "short", day: "numeric", month: "short", hour: "2-digit", minute: "2-digit", hour12: false,
    });
    const tick = () => { clock.textContent = fmt.format(new Date()).replace(",", "").replace(/ (\d\d:\d\d)$/, ", $1"); };
    tick(); setInterval(tick, 15000);
  }

  /* ---------- Fluid cloud background ---------- */
  const fluid = $(".bg-fluid");
  if (fluid) {
    const ctx = fluid.getContext("2d");
    const SCALE = 0.25;   // render small, let CSS upscale = free blur
    const blobs = [
      { c: "214,226,250", r: .55, sx: .00011, sy: .00017, ox: 0,   oy: 1 },
      { c: "255,255,255", r: .45, sx: .00016, sy: .00009, ox: 2,   oy: 4 },
      { c: "196,214,248", r: .40, sx: .00008, sy: .00013, ox: 5,   oy: 2 },
      { c: "236,228,252", r: .38, sx: .00013, sy: .00011, ox: 3.5, oy: 0 },
      { c: "255,255,255", r: .35, sx: .00010, sy: .00015, ox: 1.2, oy: 5.5 },
    ];
    let w, h;
    const size = () => {
      w = fluid.width = Math.max(1, Math.round(fluid.clientWidth * SCALE));
      h = fluid.height = Math.max(1, Math.round(fluid.clientHeight * SCALE));
    };
    size(); addEventListener("resize", size);
    const draw = (t) => {
      ctx.fillStyle = "#e6edf9"; ctx.fillRect(0, 0, w, h);
      const px = pointer.x / innerWidth - .5, py = pointer.y / innerHeight - .5;
      blobs.forEach((b, i) => {
        const x = (.5 + .35 * Math.sin(t * b.sx + b.ox) + px * .06 * (i % 2 ? 1 : -1)) * w;
        const y = (.5 + .35 * Math.cos(t * b.sy + b.oy) + py * .06) * h;
        const r = b.r * Math.max(w, h);
        const g = ctx.createRadialGradient(x, y, 0, x, y, r);
        g.addColorStop(0, `rgba(${b.c},.95)`); g.addColorStop(1, `rgba(${b.c},0)`);
        ctx.fillStyle = g; ctx.fillRect(0, 0, w, h);
      });
      if (!reduced) requestAnimationFrame(draw);
    };
    requestAnimationFrame(draw);
  }

  /* ---------- Pixel trail ---------- */
  const pix = $(".bg-pixels");
  if (pix && !reduced && matchMedia("(pointer:fine)").matches) {
    const ctx = pix.getContext("2d");
    const CELL = 18;
    const cells = new Map();
    const card = $(".card");
    let dpr = 1;
    const size = () => { dpr = Math.min(2, devicePixelRatio || 1); pix.width = pix.clientWidth * dpr; pix.height = pix.clientHeight * dpr; };
    size(); addEventListener("resize", size);
    let last = null;
    addEventListener("pointermove", (e) => {
      const r = card.getBoundingClientRect();
      const x = e.clientX - r.left, y = e.clientY - r.top;
      const steps = last ? Math.ceil(Math.hypot(x - last.x, y - last.y) / CELL) : 1;
      for (let s = 1; s <= steps; s++) {
        const ix = last ? last.x + (x - last.x) * s / steps : x;
        const iy = last ? last.y + (y - last.y) * s / steps : y;
        cells.set(`${Math.floor(ix / CELL)},${Math.floor(iy / CELL)}`, 1);
      }
      last = { x, y };
    }, { passive: true });
    const loop = () => {
      ctx.clearRect(0, 0, pix.width, pix.height);
      cells.forEach((a, k) => {
        const [cx, cy] = k.split(",").map(Number);
        ctx.fillStyle = `rgba(150,175,230,${a * .28})`;
        ctx.fillRect(cx * CELL * dpr, cy * CELL * dpr, (CELL - 1) * dpr, (CELL - 1) * dpr);
        a -= .025; a <= 0 ? cells.delete(k) : cells.set(k, a);
      });
      requestAnimationFrame(loop);
    };
    loop();
  }

  /* ---------- Avatar (original SVG character) ---------- */
  const NEUTRAL = "M88 163 Q100 170 112 163";
  const HAPPY = "M84 158 Q100 182 116 158 Q100 166 84 158 Z";
  const avatarSVG = () => `
<svg viewBox="0 0 200 220" role="img" aria-label="Illustrated avatar">
  <defs>
    <radialGradient id="skin" cx="40%" cy="35%" r="75%">
      <stop offset="0" stop-color="${CONFIG.colors.skin[0]}"/><stop offset="1" stop-color="${CONFIG.colors.skin[1]}"/>
    </radialGradient>
    <linearGradient id="hair" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#3a4158"/><stop offset="1" stop-color="${CONFIG.colors.hair}"/>
    </linearGradient>
    <filter id="soft"><feGaussianBlur stdDeviation="4"/></filter>
  </defs>
  <g class="avatar__tilt">
    <path d="M18 112 C14 46 60 14 100 14 C140 14 186 46 182 112 C181 150 176 188 160 200 L40 200 C24 188 19 150 18 112 Z" fill="url(#hair)"/>
    <ellipse cx="100" cy="122" rx="68" ry="72" fill="url(#skin)"/>
    <ellipse cx="78" cy="88" rx="28" ry="14" fill="#fff" opacity=".35" filter="url(#soft)"/>
    <path d="M28 108 C26 52 64 26 100 26 C136 26 174 52 172 108 C164 90 150 82 138 90 C128 72 114 70 100 84 C86 70 72 72 62 90 C50 82 36 90 28 108 Z" fill="url(#hair)"/>
    <path d="M60 46 C74 36 92 34 106 36" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none" opacity=".18"/>
    <ellipse class="blush" cx="56" cy="152" rx="13" ry="7" fill="${CONFIG.colors.blush}" filter="url(#soft)"/>
    <ellipse class="blush" cx="144" cy="152" rx="13" ry="7" fill="${CONFIG.colors.blush}" filter="url(#soft)"/>
    <g class="eye">
      <ellipse cx="72" cy="130" rx="14" ry="16" fill="#fff"/>
      <g class="pupil"><circle cx="72" cy="131" r="9.5" fill="#1b1f2c"/><circle cx="68.5" cy="127" r="3.2" fill="#fff"/></g>
      <ellipse class="lid" cx="72" cy="130" rx="15" ry="17" fill="${CONFIG.colors.skin[1]}"/>
    </g>
    <g class="eye">
      <ellipse cx="128" cy="130" rx="14" ry="16" fill="#fff"/>
      <g class="pupil"><circle cx="128" cy="131" r="9.5" fill="#1b1f2c"/><circle cx="124.5" cy="127" r="3.2" fill="#fff"/></g>
      <ellipse class="lid" cx="128" cy="130" rx="15" ry="17" fill="${CONFIG.colors.skin[1]}"/>
    </g>
    <path class="mouth" d="${NEUTRAL}" fill="#c8566b" stroke="#c8566b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
</svg>`;

  /* ---------- 3D sprite avatar: swaps pre-rendered frames to look at the cursor ---------- */
  $$(".avatar--sprite").forEach((av) => {
    const img = $(".sprite__img", av), tilt = $(".sprite__tilt", av), shine = $(".sprite__shine", av);
    const have = new Set((av.dataset.frames || "").split(",").filter(Boolean));
    const url = (n) => `assets/avatar/${n}.webp`;
    // preload every frame so swaps never flash
    have.forEach((n) => { const i = new Image(); i.src = url(n); });
    const gazeFrames = [...have].filter((n) => /^x\d+y\d+$/.test(n)).map((n) => ({ n, c: +n[1], r: +n[3] }));
    const nearest = (c, r) => {
      if (!gazeFrames.length) return have.has("base") ? "base" : null;
      let best = gazeFrames[0], bd = Infinity;
      gazeFrames.forEach((f) => { const d = (f.c - c) ** 2 + (f.r - r) ** 2 * 1.5; if (d < bd) { bd = d; best = f; } });
      return best.n;
    };
    let current = "", held = null, heldUntil = 0, gaze = { c: 2, r: 1 };
    const show = (n) => {
      if (!n || n === current) return;
      current = n; img.src = url(n);
      shine.style.webkitMaskImage = shine.style.maskImage = `url(${url(n)})`;
    };
    const play = (n, ms = 1300) => { if (have.has(n)) { held = n; heldUntil = performance.now() + ms; show(n); return true; } return false; };
    const rest = () => { held = null; heldUntil = 0; };
    av.play = play;
    // compatibility with the home script: true = happy face, false = back to looking around
    av.setExpression = (happy) => (happy ? play("smile") || play("laugh") || play("wink") : rest());

    let rx = 0, ry = 0;
    const tick = () => {
      const r = av.getBoundingClientRect();
      const cx = r.left + r.width / 2, cy = r.top + r.height * .45;
      const nx = Math.max(-1, Math.min(1, (pointer.x - cx) / (innerWidth * .38)));
      const ny = Math.max(-1, Math.min(1, (pointer.y - cy) / (innerHeight * .38)));
      // grid cell with a little hysteresis so she doesn't flicker on a boundary
      const v = 2 + nx * 2.2;
      const c = Math.abs(v - gaze.c) > .62 ? Math.max(0, Math.min(4, Math.round(v))) : gaze.c;
      const rr = ny < -.3 ? 0 : ny > .3 ? 2 : 1;
      gaze = { c, r: rr };
      if (held && performance.now() > heldUntil) rest();
      if (!held) show(nearest(gaze.c, gaze.r));
      // the head stays still: only the frame (eyes/expression) and the glossy highlight follow the cursor
      rx += (nx - rx) * .08; ry += (ny - ry) * .08;
      av.style.setProperty("--sx", `${50 + rx * 32}%`);
      av.style.setProperty("--sy", `${38 + ry * 26}%`);
      requestAnimationFrame(tick);
    };
    show(nearest(2, 1));
    if (!reduced) tick();
    // blink now and then, only while looking roughly ahead
    const blink = () => {
      if (!held && gaze.r === 1 && gaze.c >= 1 && gaze.c <= 3) play("blink", 130);
      setTimeout(blink, 2400 + Math.random() * 3600);
    };
    setTimeout(blink, 2000);
    // clicking cycles her reactions (the home script also changes the bubble)
    const moods = ["wink", "laugh", "surprised", "shush", "smile"].filter((m) => have.has(m));
    let mi = 0;
    av.addEventListener("click", () => { if (moods.length) { play(moods[mi % moods.length], 1500); mi++; } });
    av.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); av.click(); } });
    av.greet = () => play("wave", 1800) || play("smile", 1600);
  });

  $$(".avatar:not(.avatar--sprite)").forEach((av) => {
    if (!av.querySelector("img")) av.innerHTML = avatarSVG();
    const tilt = $(".avatar__tilt", av) || $("img", av);
    const pupils = $$(".pupil", av);
    const mouth = $(".mouth", av);
    // eyes + head follow the pointer
    const follow = () => {
      const r = av.getBoundingClientRect();
      const cx = r.left + r.width / 2, cy = r.top + r.height * .55;
      const dx = pointer.x - cx, dy = pointer.y - cy;
      const d = Math.hypot(dx, dy) || 1;
      const k = Math.min(1, d / 300);
      const mx = (dx / d) * 4.5 * k, my = (dy / d) * 4.5 * k;
      pupils.forEach((p) => (p.style.transform = `translate(${mx}px,${my}px)`));
      if (tilt) tilt.style.transform = `rotate(${(dx / innerWidth) * 10}deg) translateY(${(dy / innerHeight) * 4}px)`;
      requestAnimationFrame(follow);
    };
    if (!reduced) follow();
    // blink
    const blink = () => {
      av.classList.add("blink");
      setTimeout(() => av.classList.remove("blink"), 140);
      setTimeout(blink, 2200 + Math.random() * 3500);
    };
    setTimeout(blink, 1800);
    // expressions
    av.setExpression = (happy) => {
      av.classList.toggle("happy", happy);
      if (mouth) mouth.setAttribute("d", happy ? HAPPY : NEUTRAL);
    };
  });

  /* ---------- Home ---------- */
  const home = $(".scroller.home");
  if (home) {
    const bubbleWrap = $(".bubble-wrap");
    const bubble = $(".bubble__text");
    const av = $(".hero .avatar");
    const files = $$(".file");
    const say = (txt) => {
      bubble.textContent = txt;
      bubbleWrap.classList.remove("pop"); void bubbleWrap.offsetWidth; bubbleWrap.classList.add("pop");
    };

    // place icons on an ellipse around the avatar, sized to the stage
    const stage = $(".stage");
    const layout = () => {
      const w = stage.clientWidth, h = stage.clientHeight;
      const mobile = w < 640;
      const rx = mobile ? Math.min(w * .5 - 50, 150) : Math.min(w * .36, 470);
      const ry = mobile ? Math.min(h * .38, 270) : Math.min(h * .36, 290);
      files.forEach((f, i) => {
        if (f.dataset.dragged) return;
        const a = (i / files.length) * Math.PI * 2 - Math.PI / 2 + (mobile ? Math.PI / files.length : .35);
        const jitter = ((i * 37) % 11) - 5;
        f.style.setProperty("--x", `${Math.cos(a) * rx + jitter}px`);
        const push = w < 1000 && Math.sin(a) > .3 ? 46 : 0;   // keep lower icons clear of the intro line
        f.style.setProperty("--y", `${Math.sin(a) * ry + jitter + push}px`);
        f.style.setProperty("--r", `${i % 2 ? 14 : -14}deg`);
      });
    };
    layout(); addEventListener("resize", layout);

    // "loading" — counts real image loads, with a minimum feel-good duration
    const imgs = $$("img");
    const start = performance.now();
    let shown = 0;
    const progress = () => {
      const loaded = imgs.filter((i) => i.complete).length / Math.max(1, imgs.length);
      const timed = Math.min(1, (performance.now() - start) / 600);
      const target = Math.min(loaded, timed) * 100;
      shown += (target - shown) * .18;
      bubble.textContent = `loading ${Math.round(shown)}%`;
      if (shown > 99.4) {
        say(CONFIG.greetings[0]);
        if (av?.greet) av.greet();
        else { av?.setExpression(true); setTimeout(() => av?.setExpression(false), 1600); }
        document.body.classList.add("is-ready");
        files.forEach((f, i) => setTimeout(() => f.classList.remove("is-hidden"), 500 + i * 90));
      } else setTimeout(progress, 16);
    };
    reduced ? (shown = 100, progress()) : progress();

    // click the avatar to chat
    let gi = 0;
    av?.addEventListener("click", () => {
      gi = (gi + 1) % CONFIG.greetings.length;
      say(CONFIG.greetings[gi]);
      if (!av.play) { av.setExpression(true); clearTimeout(av._t); av._t = setTimeout(() => av.setExpression(false), 1400); }
    });

    // quick-look preview on hover
    const ql = document.createElement("div");
    ql.className = "ql"; ql.setAttribute("aria-hidden", "true");
    ql.innerHTML = `<img alt=""><div class="ql__meta"><div class="ql__row"><span class="ql__title"></span><span class="ql__kind"></span></div><p class="ql__line"></p></div>`;
    document.body.appendChild(ql);
    const qlPlace = () => {
      const x = Math.min(pointer.x + 22, innerWidth - 280);
      const y = Math.min(pointer.y + 22, innerHeight - 290);
      ql.style.left = `${x}px`; ql.style.top = `${y}px`;
    };
    files.forEach((f) => {
      f.addEventListener("pointerenter", () => {
        $("img", ql).src = f.dataset.qlImg;
        $(".ql__title", ql).textContent = f.dataset.qlTitle;
        $(".ql__kind", ql).textContent = f.dataset.qlKind;
        $(".ql__line", ql).textContent = f.dataset.qlLine;
        qlPlace(); ql.classList.add("is-on");
        say(f.dataset.qlLine.toLowerCase());
      });
      f.addEventListener("pointermove", qlPlace);
      f.addEventListener("pointerleave", () => ql.classList.remove("is-on"));

      // drag icons around (click still opens the project)
      let sx, sy, bx, by, dragging = false, moved = false;
      f.addEventListener("pointerdown", (e) => {
        if (e.button !== 0) return;
        sx = e.clientX; sy = e.clientY;
        bx = parseFloat(f.style.getPropertyValue("--x")); by = parseFloat(f.style.getPropertyValue("--y"));
        dragging = true; moved = false;
        f.setPointerCapture(e.pointerId);
      });
      f.addEventListener("pointermove", (e) => {
        if (!dragging) return;
        const dx = e.clientX - sx, dy = e.clientY - sy;
        if (!moved && Math.hypot(dx, dy) < 6) return;
        moved = true; f.classList.add("dragging"); ql.classList.remove("is-on");
        f.style.setProperty("--x", `${bx + dx}px`); f.style.setProperty("--y", `${by + dy}px`);
      });
      const end = () => { dragging = false; f.classList.remove("dragging"); if (moved) f.dataset.dragged = "1"; };
      f.addEventListener("pointerup", end);
      f.addEventListener("pointercancel", end);
      f.addEventListener("click", (e) => { if (moved) { e.preventDefault(); moved = false; } });
      f.addEventListener("dragstart", (e) => e.preventDefault());
    });
  }

  /* ---------- Word-by-word highlight on scroll ---------- */
  $$(".words").forEach((el) => {
    el.innerHTML = el.textContent.trim().split(/\s+/).map((w) => `<span class="w">${w}</span>`).join(" ");
  });
  const words = $$(".words");
  if (words.length && scroller) {
    const update = () => {
      words.forEach((el) => {
        const r = el.getBoundingClientRect();
        const p = Math.min(1, Math.max(0, (innerHeight * .85 - r.top) / (r.height + innerHeight * .35)));
        const ws = $$(".w", el);
        const n = Math.round(p * ws.length);
        ws.forEach((w, i) => w.classList.toggle("on", i < n));
      });
    };
    scroller.addEventListener("scroll", update, { passive: true });
    addEventListener("resize", update);
    setTimeout(update, 300);
  }

  /* ---------- Reveal on scroll ---------- */
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
  }, { root: scroller, threshold: .12 });
  $$(".reveal").forEach((el) => io.observe(el));

  /* ---------- Scroll button ---------- */
  $$("[data-scroll-to]").forEach((b) => b.addEventListener("click", () => {
    $(b.dataset.scrollTo)?.scrollIntoView({ behavior: "smooth", block: "start" });
  }));

  /* ---------- Works filters ---------- */
  $$("[data-filter]").forEach((btn) => btn.addEventListener("click", () => {
    const f = btn.dataset.filter;
    $$("[data-filter]").forEach((b) => b.classList.toggle("is-on", b === btn));
    $$(".works-grid .work").forEach((w) => w.classList.toggle("is-out", f !== "all" && !(w.dataset.kinds || "").split(" ").includes(f)));
  }));
  if (location.hash === "#cro" || location.hash === "#ux") $(`[data-filter="${location.hash.slice(1)}"]`)?.click();

  /* ---------- Gallery lightbox ---------- */
  const lb = $(".lightbox");
  if (lb) {
    $$(".shot").forEach((s) => s.addEventListener("click", () => {
      const img = $("img", lb); img.src = s.dataset.full; img.alt = $("img", s).alt;
      lb.showModal();
    }));
    lb.addEventListener("click", (ev) => { if (ev.target === lb || ev.target.closest("[data-close]")) lb.close(); });
  }

  /* ---------- Film ---------- */
  $$(".work__media--video").forEach((box) => {
    const v = $("video", box);
    const toggle = () => { if (v.paused) { v.muted = false; v.play(); box.classList.add("is-playing"); } else { v.pause(); box.classList.remove("is-playing"); } };
    $(".play", box).addEventListener("click", toggle);
    v.addEventListener("click", toggle);
  });

  /* ---------- Copy email ---------- */
  $$("[data-copy]").forEach((b) => b.addEventListener("click", async () => {
    try { await navigator.clipboard.writeText(b.dataset.copy); } catch { /* ignore */ }
    const label = b.querySelector(".copy-label");
    if (label) { const old = label.textContent; label.textContent = "Copied!"; setTimeout(() => (label.textContent = old), 1600); }
  }));

  /* ---------- Page transitions ---------- */
  document.body.classList.add("is-entering");
  requestAnimationFrame(() => requestAnimationFrame(() => document.body.classList.remove("is-entering")));
  document.addEventListener("click", (e) => {
    const a = e.target.closest("a[href]");
    if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || a.target === "_blank") return;
    const url = new URL(a.href, location.href);
    if (url.origin !== location.origin || url.pathname === location.pathname || a.hasAttribute("download")) return;
    e.preventDefault();
    document.body.classList.add("is-leaving");
    setTimeout(() => (location.href = url.href), reduced ? 0 : 320);
  });
  addEventListener("pageshow", (e) => { if (e.persisted) document.body.classList.remove("is-leaving"); });
})();
