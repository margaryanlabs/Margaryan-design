import {mountReveal} from "./motion/reveal.js";
import {mountScenes} from "./cinema/scenes.js";
import {mountParallax} from "./immersion/parallax.js";
export function mountDesign(root,{motion=false,cinema=false,immersion=false}={}){
  if(!root?.querySelectorAll)throw new TypeError("Root element required");
  const cleanups=[];
  const dispose=()=>{while(cleanups.length)cleanups.pop()();};
  try{
    if(motion)cleanups.push(mountReveal(root));
    if(cinema)cleanups.push(mountScenes(root));
    if(immersion)for(const el of root.querySelectorAll("[data-md-parallax]"))cleanups.push(mountParallax(el));
  }catch(error){dispose();throw error;}
  return dispose;
}
