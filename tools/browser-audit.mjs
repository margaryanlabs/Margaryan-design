// Requires Playwright already installed in the audit environment.
import {chromium} from "playwright";
import {mkdir,writeFile} from "node:fs/promises";
const url=process.argv[2],out=process.argv[3]||"audit-output";
if(!url)throw Error("Usage: node tools/browser-audit.mjs URL OUTPUT");
await mkdir(out,{recursive:true});
const browser=await chromium.launch();
const results={};
try{
 for(const [name,width,height] of [["mobile",390,844],["fold_closed",360,800],["fold_open",768,900],["tablet",1024,1366],["desktop",1440,900]]){
  const page=await browser.newPage({viewport:{width,height}});
  const errors=[];
  page.on("pageerror",e=>errors.push(e.message));
  page.on("console",m=>{if(m.type()==="error")errors.push(m.text());});
  await page.addInitScript(()=>{window.__mdLcp=null;try{new PerformanceObserver(list=>{for(const e of list.getEntries())window.__mdLcp=e.startTime;}).observe({type:"largest-contentful-paint",buffered:true});}catch{}});
  try{
   const response=await page.goto(url,{waitUntil:"load",timeout:30000});
   if(!response?.ok())throw Error("HTTP navigation failed");
   await page.evaluate(()=>document.fonts.ready);
   await page.waitForTimeout(1200);
   const metrics=await page.evaluate(()=>({overflow_px:Math.max(0,document.documentElement.scrollWidth-innerWidth),lcp_ms:window.__mdLcp}));
   await page.screenshot({path:out+"/"+name+".png",fullPage:true,animations:"disabled"});
   results[name]={...metrics,console_errors:errors.length,error_details:errors,broken_actions:null,accessibility_violations:null,brand_preserved:null,keyboard_pass:null,reduced_motion_pass:null,visual_review_pass:null};
  }finally{await page.close();}
 }
}finally{await browser.close();await writeFile(out+"/evidence.json",JSON.stringify(results,null,2));}
