(() => {
  "use strict";

  const root = document.documentElement;
  const $ = (sel, ctx = document) => ctx.querySelector(sel);
  const $$ = (sel, ctx = document) => Array.from(ctx.querySelectorAll(sel));
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const finePointer = window.matchMedia("(pointer: fine)").matches;

  /* ------------------------------------------------------------------ */
  /* Split text: the name into letters, headings into words             */
  /* ------------------------------------------------------------------ */
  let letter = 0;
  $$(".name .ln").forEach((line) => {
    const text = line.textContent.trim();
    line.textContent = "";
    for (const c of text) {
      const s = document.createElement("span");
      s.className = "ch";
      s.style.setProperty("--i", letter++);
      s.textContent = c;
      line.appendChild(s);
    }
    line.classList.add("is-split");
  });

  $$(".split").forEach((h) => {
    const words = h.textContent.trim().split(/\s+/);
    h.setAttribute("aria-label", words.join(" "));
    h.textContent = "";
    words.forEach((word, i) => {
      const outer = document.createElement("span");
      outer.className = "w";
      outer.setAttribute("aria-hidden", "true");
      outer.style.setProperty("--i", i);
      const inner = document.createElement("span");
      inner.textContent = word;
      outer.appendChild(inner);
      h.appendChild(outer);
      if (i < words.length - 1) h.appendChild(document.createTextNode(" "));
    });
  });

  /* ------------------------------------------------------------------ */
  /* Intro: start once fonts are ready                                  */
  /* ------------------------------------------------------------------ */
  const start = () => root.classList.add("is-loaded");
  if (document.fonts && document.fonts.ready) {
    Promise.race([document.fonts.ready, new Promise((r) => setTimeout(r, 900))])
      .then(() => requestAnimationFrame(start));
  } else {
    start();
  }

  /* ------------------------------------------------------------------ */
  /* Theme: light by default, dark on request, remembered next visit    */
  /* ------------------------------------------------------------------ */
  const KEY = "nt-theme";
  const toggle = $("#theme-toggle");
  const metaColor = $("#theme-color");
  const BAR = { light: "#F7F9FC", dark: "#081226" };

  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    if (toggle) {
      toggle.setAttribute("aria-pressed", String(theme === "dark"));
      toggle.setAttribute("aria-label", theme === "dark" ? "Switch to light theme" : "Switch to dark theme");
    }
    if (metaColor) metaColor.setAttribute("content", BAR[theme]);
  }
  applyTheme(root.getAttribute("data-theme") === "dark" ? "dark" : "light");

  if (toggle) {
    toggle.addEventListener("click", () => {
      const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      try { localStorage.setItem(KEY, next); } catch (e) {}
      if (!document.startViewTransition || reduce) { applyTheme(next); return; }

      const box = toggle.getBoundingClientRect();
      const x = box.left + box.width / 2;
      const y = box.top + box.height / 2;
      const radius = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
      const transition = document.startViewTransition(() => applyTheme(next));
      transition.ready.then(() => {
        root.animate(
          { clipPath: [`circle(0px at ${x}px ${y}px)`, `circle(${radius}px at ${x}px ${y}px)`] },
          { duration: 750, easing: "cubic-bezier(.7,0,.2,1)", pseudoElement: "::view-transition-new(root)" }
        );
      }).catch(() => {});
    });
  }

  /* ------------------------------------------------------------------ */
  /* Reveal on scroll (+ counters)                                      */
  /* ------------------------------------------------------------------ */
  $$("[data-stagger]").forEach((group) => {
    Array.from(group.children).forEach((child, i) => child.style.setProperty("--d", `${i * 110}ms`));
  });

  function countUp(el) {
    const to = parseInt(el.dataset.to, 10) || 0;
    if (reduce || to === 0) { el.textContent = to; return; }
    const dur = 1500, t0 = performance.now();
    const tick = (now) => {
      const p = Math.min(1, (now - t0) / dur);
      el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(tick);
    };
    el.textContent = "0";
    requestAnimationFrame(tick);
  }

  function reveal(el) {
    el.classList.add("is-in");
    if (el.classList.contains("rv")) {
      const delay = parseFloat(getComputedStyle(el).getPropertyValue("--d")) || 0;
      setTimeout(() => el.classList.add("is-done"), 1100 + delay * (/ms/.test(getComputedStyle(el).getPropertyValue("--d")) ? 1 : 1000));
    }
    $$(".count", el).forEach(countUp);
  }

  const targets = $$(".rv, .split");
  if (!("IntersectionObserver" in window) || reduce) {
    targets.forEach((el) => { el.classList.add("is-in", "is-done"); });
  } else {
    const io = new IntersectionObserver((list) => {
      list.forEach((entry) => {
        if (!entry.isIntersecting) return;
        reveal(entry.target);
        io.unobserve(entry.target);
      });
    }, { threshold: 0.18, rootMargin: "0px 0px -6% 0px" });
    targets.forEach((el) => io.observe(el));
  }

  /* ------------------------------------------------------------------ */
  /* Scroll-driven bits: progress bar, nav, timeline line, blobs        */
  /* ------------------------------------------------------------------ */
  const nav = $("#nav");
  const progress = $("#progress");
  const tl = $("#tl");
  const fill = $("#tl-fill");
  const nodes = $$(".tl-node");
  const blobs = $$(".bg__blob");
  let ticking = false;

  function update() {
    ticking = false;
    const y = window.scrollY;
    const max = Math.max(1, document.documentElement.scrollHeight - innerHeight);
    if (progress) progress.style.setProperty("--sp", (y / max).toFixed(4));
    if (nav) nav.classList.toggle("is-scrolled", y > 8);

    if (tl && fill) {
      const r = tl.getBoundingClientRect();
      const trigger = innerHeight * 0.6;
      const p = reduce ? 1 : Math.min(1, Math.max(0, (trigger - r.top) / r.height));
      fill.style.setProperty("--p", p.toFixed(4));
      nodes.forEach((n) => {
        const nb = n.getBoundingClientRect();
        n.classList.toggle("is-in", reduce || nb.top + nb.height / 2 < trigger);
      });
    }

    if (!reduce) blobs.forEach((b) => { b.style.translate = `0 ${(y * parseFloat(b.dataset.speed || "0")).toFixed(1)}px`; });
  }
  const request = () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
  update();
  window.addEventListener("scroll", request, { passive: true });
  window.addEventListener("resize", request);
  window.addEventListener("load", request);


  /* ------------------------------------------------------------------ */
  /* Nav: sliding highlight follows the section you are reading         */
  /* ------------------------------------------------------------------ */
  const ink = $("#nav-ink");
  const navLinks = $$(".nav__links a");
  if (ink && navLinks.length) {
    const sections = navLinks.map((a) => $(a.getAttribute("href")));
    const place = (a) => {
      if (!a) { ink.style.opacity = "0"; return; }
      ink.style.opacity = "1";
      ink.style.width = a.offsetWidth + "px";
      ink.style.transform = `translateX(${a.offsetLeft - 5}px)`;
    };
    let current = null;
    const pick = () => {
      const probe = innerHeight * 0.4;
      let hit = null;
      sections.forEach((sec, i) => {
        if (!sec) return;
        const r = sec.getBoundingClientRect();
        if (r.top <= probe && r.bottom > probe) hit = navLinks[i];
      });
      if (hit !== current) {
        navLinks.forEach((a) => a.classList.toggle("is-active", a === hit));
        current = hit; place(hit);
      }
    };
    window.addEventListener("scroll", pick, { passive: true });
    window.addEventListener("resize", () => place(current));
    pick();
    navLinks.forEach((a) => {
      a.addEventListener("pointerenter", () => place(a));
      a.addEventListener("pointerleave", () => place(current));
    });
  }

  /* ------------------------------------------------------------------ */
  /* Strips speed up with scrolling, then settle                        */
  /* ------------------------------------------------------------------ */
  if (!reduce) {
    const anims = $$(".marq__track").map((t) => t.getAnimations()[0]).filter(Boolean);
    if (anims.length) {
      let lastY = window.scrollY, boost = 0, running = false;
      const loop = () => {
        const y = window.scrollY;
        boost += (Math.min(Math.abs(y - lastY), 90) / 9 - boost) * 0.12;
        lastY = y;
        anims.forEach((a) => { a.playbackRate = 1 + boost; });
        if (boost > 0.02 || Math.abs(y - lastY) > 0) requestAnimationFrame(loop);
        else { anims.forEach((a) => { a.playbackRate = 1; }); running = false; }
      };
      window.addEventListener("scroll", () => { if (!running) { running = true; requestAnimationFrame(loop); } }, { passive: true });
    }
  }

  /* ------------------------------------------------------------------ */
  /* Pointer effects (mouse and trackpad only)                          */
  /* ------------------------------------------------------------------ */
  if (finePointer && !reduce) {
    // soft light that follows the cursor
    const glow = $("#glow");
    let tx = 0, ty = 0, gx = 0, gy = 0, glowRunning = false;
    const glide = () => {
      gx += (tx - gx) * 0.12; gy += (ty - gy) * 0.12;
      glow.style.setProperty("--gx", gx.toFixed(1) + "px");
      glow.style.setProperty("--gy", gy.toFixed(1) + "px");
      if (Math.abs(tx - gx) > 0.5 || Math.abs(ty - gy) > 0.5) requestAnimationFrame(glide);
      else glowRunning = false;
    };

    // a light that follows the pointer inside each card
    document.addEventListener("pointermove", (e) => {
      if (glow) {
        glow.classList.add("is-on");
        tx = e.clientX; ty = e.clientY;
        if (!glowRunning) { glowRunning = true; requestAnimationFrame(glide); }
      }
      const card = e.target.closest && e.target.closest(".spot");
      if (card) {
        const b = card.getBoundingClientRect();
        card.style.setProperty("--mx", (e.clientX - b.left) + "px");
        card.style.setProperty("--my", (e.clientY - b.top) + "px");
      }
    }, { passive: true });
    document.addEventListener("pointerleave", () => glow && glow.classList.remove("is-on"));

    // the portrait tilts towards the pointer
    const stage = $("#stage");
    const tilt = $("#tilt");
    if (stage && tilt) {
      stage.addEventListener("pointermove", (e) => {
        const b = stage.getBoundingClientRect();
        const px = (e.clientX - b.left) / b.width - 0.5;
        const py = (e.clientY - b.top) / b.height - 0.5;
        tilt.style.transform = `rotateY(${(px * 10).toFixed(2)}deg) rotateX(${(-py * 8).toFixed(2)}deg)`;
      });
      stage.addEventListener("pointerleave", () => { tilt.style.transform = ""; });
    }

    // buttons lean towards the pointer
    $$(".mag").forEach((el) => {
      el.addEventListener("pointermove", (e) => {
        const b = el.getBoundingClientRect();
        const dx = (e.clientX - (b.left + b.width / 2)) * 0.18;
        const dy = (e.clientY - (b.top + b.height / 2)) * 0.28;
        el.style.translate = `${dx.toFixed(1)}px ${dy.toFixed(1)}px`;
      });
      el.addEventListener("pointerleave", () => { el.style.translate = ""; });
    });
  }

  /* ------------------------------------------------------------------ */
  /* Copy the email address                                             */
  /* ------------------------------------------------------------------ */
  const copyBtn = $("#copy-email");
  const copyLabel = $("#copy-label");
  const copyStatus = $("#copy-status");
  if (copyBtn && copyLabel) {
    const original = copyLabel.textContent;
    let timer;
    const done = (ok) => {
      copyLabel.textContent = ok ? "Email address copied" : "Press Ctrl+C to copy";
      if (copyStatus) copyStatus.textContent = ok ? "Email address copied" : "";
      clearTimeout(timer);
      timer = setTimeout(() => { copyLabel.textContent = original; }, 2600);
    };
    copyBtn.addEventListener("click", async () => {
      const text = copyBtn.dataset.email || "";
      try {
        await navigator.clipboard.writeText(text);
        done(true);
      } catch (e) {
        const area = document.createElement("textarea");
        area.value = text; area.setAttribute("readonly", "");
        area.style.position = "fixed"; area.style.opacity = "0";
        document.body.appendChild(area); area.select();
        let ok = false;
        try { ok = document.execCommand("copy"); } catch (_) {}
        document.body.removeChild(area);
        done(ok);
      }
    });
  }

  const year = $("#year");
  if (year) year.textContent = new Date().getFullYear();
})();
