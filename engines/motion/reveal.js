// Opt-in progressive enhancement. No global styles or automatic initialization.
export function mountReveal(root, {duration=650, distance=20, threshold=0.15}={}) {
  if (!root?.querySelectorAll) throw new TypeError("A valid root is required");
  const nodes = [...root.querySelectorAll("[data-md-reveal]")];
  const media = window.matchMedia("(prefers-reduced-motion: reduce)");
  const running = new Map();
  let observer;
  const cancel = () => { observer?.disconnect(); for (const a of running.values()) a.cancel(); running.clear(); };
  if (media.matches || !window.IntersectionObserver || !Element.prototype.animate) return cancel;
  observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      const el = entry.target;
      observer.unobserve(el);
      if (media.matches || el.contains(document.activeElement)) continue;
      const animation = el.animate(
        [{opacity:0.65,transform:"translateY("+distance+"px)"},{opacity:1,transform:"translateY(0)"}],
        {duration:Math.max(0,Math.min(duration,1200)),easing:"cubic-bezier(.22,1,.36,1)"}
      );
      running.set(el,animation);
      animation.onfinish = animation.oncancel = () => running.delete(el);
    }
  },{threshold});
  nodes.forEach(el=>observer.observe(el));
  const change = () => { if(media.matches) cancel(); };
  const focus = e => { for(const [el,a] of running) if(el.contains(e.target)) a.cancel(); };
  media.addEventListener("change",change);
  root.addEventListener("focusin",focus);
  return () => { cancel(); media.removeEventListener("change",change); root.removeEventListener("focusin",focus); };
}
