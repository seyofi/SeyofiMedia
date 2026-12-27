// Scroll motion for every page: the progress bar, sections that rise into view, and cards
// that tilt toward the pointer. Plain script; it does nothing harmful where motion is reduced.
(() => {
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const bar = document.querySelector(".progress span");

  const onScroll = () => {
    const max = document.documentElement.scrollHeight - innerHeight;
    const share = max > 0 ? scrollY / max : 0;
    if (bar) bar.style.transform = `scaleX(${share})`;
    document.body.classList.toggle("scrolled", scrollY > 40);
  };
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  const reveal = document.querySelectorAll("main > section, .facts");
  if (reduced || !("IntersectionObserver" in window)) {
    reveal.forEach((el) => el.classList.add("in"));
  } else {
    document.documentElement.classList.add("motion");
    const seen = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) {
            entry.target.classList.add("in");
            seen.unobserve(entry.target);
          }
        }
      },
      { rootMargin: "0px 0px -12% 0px" }
    );
    reveal.forEach((el) => seen.observe(el));
  }

  if (!reduced && matchMedia("(hover: hover)").matches) {
    for (const card of document.querySelectorAll(".poster, .card, .facets article, .steps li")) {
      card.addEventListener("pointermove", (e) => {
        const box = card.getBoundingClientRect();
        const x = (e.clientX - box.left) / box.width - 0.5;
        const y = (e.clientY - box.top) / box.height - 0.5;
        card.style.transform = `perspective(900px) rotateY(${x * 8}deg) rotateX(${-y * 8}deg) translateZ(6px)`;
      });
      card.addEventListener("pointerleave", () => {
        card.style.transform = "";
      });
    }
  }
})();
