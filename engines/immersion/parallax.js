// Apply CSS variables --md-x and --md-y to a dedicated decorative layer.
export function mountParallax(root,{strength=12}={}) {
  const media=matchMedia("(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)");
  const amount=Number.isFinite(strength)?Math.max(0,Math.min(24,strength)):12;
  const old=["--md-x","--md-y"].map(k=>[k,root.style.getPropertyValue(k),root.style.getPropertyPriority(k)]);
  let frame=0,x=0,y=0;
  function paint(){frame=0;root.style.setProperty("--md-x",x+"px");root.style.setProperty("--md-y",y+"px");}
  function queue(){if(!frame)frame=requestAnimationFrame(paint);}
  function reset(){x=0;y=0;queue();}
  function move(e){
    if(!media.matches||e.pointerType==="touch")return;
    const r=root.getBoundingClientRect();
    if(!r.width||!r.height)return;
    x=Math.max(-1,Math.min(1,2*(e.clientX-r.left)/r.width-1))*amount;
    y=Math.max(-1,Math.min(1,2*(e.clientY-r.top)/r.height-1))*amount;
    queue();
  }
  root.addEventListener("pointermove",move,{passive:true});
  root.addEventListener("pointerleave",reset);
  root.addEventListener("pointercancel",reset);
  media.addEventListener("change",reset);
  return ()=>{
    cancelAnimationFrame(frame);
    root.removeEventListener("pointermove",move);
    root.removeEventListener("pointerleave",reset);
    root.removeEventListener("pointercancel",reset);
    media.removeEventListener("change",reset);
    for(const [k,v,p] of old){if(v)root.style.setProperty(k,v,p);else root.style.removeProperty(k);}
  };
}
