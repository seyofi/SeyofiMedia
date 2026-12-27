// Cinema edition: each full-screen still holds while you scroll past it, with a slow push-in
// and its caption fading in and out. The hero still drifts as the page starts to move.
// Plain script; where motion is reduced the stills simply stand still.
(() => {
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const shots = [...document.querySelectorAll(".shot")];
  const chapters = [...document.querySelectorAll(".chapter")];
  const beats = document.querySelectorAll(".beat");
  const hero = document.querySelector(".hero .still");
  for (const img of document.querySelectorAll(".shot img, .hero .still")) {
    const ready = () => img.classList.add("loaded");
    if (img.complete && img.naturalWidth) ready();
    else img.addEventListener("load", ready, { once: true });
  }
  if (reduced || !("IntersectionObserver" in window)) {
    shots.forEach((s) => s.classList.add("still-mode"));
    document.documentElement.classList.add("no-motion");
    if (reduced) return;
  } else {
    const era = document.querySelector(".era");
    const eraWhen = era && era.querySelector(".era-when");
    const list = [...beats];
    const seen = new IntersectionObserver(
      (entries) => {
        for (const e of entries) {
          e.target.classList.toggle("in", e.isIntersecting);
          if (e.isIntersecting && eraWhen && eraWhen.textContent !== e.target.dataset.when) {
            era.classList.remove("tick");
            void era.offsetWidth;
            eraWhen.textContent = e.target.dataset.when;
            era.style.setProperty("--n", ((list.indexOf(e.target) + 1) / list.length).toFixed(3));
            era.classList.add("tick");
          }
        }
      },
      { threshold: 0.35 }
    );
    beats.forEach((b) => seen.observe(b));
    const story = document.querySelector(".story");
    if (era && story) {
      new IntersectionObserver((en) => era.classList.toggle("on", en[0].isIntersecting), { rootMargin: "-40% 0px -40% 0px" }).observe(story);
    }
  }
  const clamp = (v) => Math.min(1, Math.max(0, v));
  let ticking = false;
  const frame = () => {
    ticking = false;
    const h = innerHeight;
    if (hero) {
      const p = clamp(scrollY / h);
      hero.style.transform = `scale(${1.06 + p * 0.1}) translateY(${p * 6}%)`;
    }
    for (const c of chapters) {
      const box = c.getBoundingClientRect();
      if (box.bottom < -h || box.top > h * 2) continue;
      c.style.setProperty("--p", clamp(-box.top / Math.max(1, box.height - h)).toFixed(4));
    }
    for (const s of shots) {
      const box = s.getBoundingClientRect();
      if (box.bottom < -h || box.top > h * 2) continue;
      const p = clamp(-box.top / Math.max(1, box.height - h));
      s.style.setProperty("--p", p.toFixed(4));
      const text = clamp((p - 0.08) / 0.2) * clamp((0.95 - p) / 0.15);
      s.style.setProperty("--t", text.toFixed(3));
      const enter = clamp((h - box.top) / h);
      s.style.setProperty("--e", enter.toFixed(3));
    }
  };
  const onScroll = () => {
    if (!ticking) {
      ticking = true;
      requestAnimationFrame(frame);
    }
  };
  addEventListener("scroll", onScroll, { passive: true });
  addEventListener("resize", onScroll);
  frame();
})();
