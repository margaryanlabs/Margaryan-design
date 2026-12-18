// No dependencies, no scroll interception, no automatic initialization.
export function mountScenes(root) {
  const scenes = Array.from(root.querySelectorAll("[data-md-scene]"));
  const media = matchMedia("(prefers-reduced-motion: reduce)");
  if (!scenes.length || !window.IntersectionObserver) return () => {};
  const previous = new Map(scenes.map(s=>[s,s.getAttribute("data-md-active")]));
  const ratios = new Map();
  let active = null;
  function select() {
    const next = scenes.reduce((best,s)=>(ratios.get(s)||0)>(ratios.get(best)||0)?s:best,null);
    if(next===active)return;
    active=next;
    for(const s of scenes) {
      if(s===active)s.setAttribute("data-md-active","true");
      else s.removeAttribute("data-md-active");
    }
    root.dispatchEvent(new CustomEvent("md:scenechange",{detail:{index:scenes.indexOf(active),reducedMotion:media.matches}}));
  }
  const observer=new IntersectionObserver(entries=>{
    for(const e of entries)ratios.set(e.target,e.intersectionRatio);
    select();
  },{threshold:[0,.15,.3,.5,.7,.9,1]});
  scenes.forEach(s=>observer.observe(s));
  return ()=>{
    observer.disconnect();
    for(const [s,value] of previous) {
      if(value===null)s.removeAttribute("data-md-active");
      else s.setAttribute("data-md-active",value);
    }
  };
}
