import argparse
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
CATALOG={
"motion":"engines/motion/reveal.js",
"cinema":"engines/cinema/scenes.js",
"immersion":"engines/immersion/parallax.js",
"showcase":"engines/showcase/device.css",
"editorial":"engines/editorial/composition.css",
"living-ui":"engines/living-ui/task-state.js",
"adaptive":"engines/adaptive/layout.css"}
def recommend(product,task,reduced_motion=False):
    routes={"landing":["editorial","adaptive"],"story":["cinema","motion"],"depth":["immersion"],"demo":["showcase","adaptive"],"dashboard":["adaptive","living-ui"],"interaction":["living-ui","motion"]}
    names=routes[task][:]
    if product=="veto" or reduced_motion:
        names=[n for n in names if n not in ("motion","immersion","cinema")]
    if not names:names=["adaptive"]
    return {"product":product,"task":task,"modules":[{"name":n,"path":CATALOG[n],"status":"candidate"} for n in names],"preserve_brand":True,"requires_baseline":True,"requires_review":True,"auto_install":False}
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("product",choices=["atelvian","veto","sofia"])
    p.add_argument("task",choices=["landing","story","depth","demo","dashboard","interaction"])
    p.add_argument("--reduced-motion",action="store_true")
    a=p.parse_args()
    result=recommend(a.product,a.task,a.reduced_motion)
    for m in result["modules"]:
        if not (ROOT/m["path"]).is_file():raise SystemExit("Missing module: "+m["path"])
    print(json.dumps(result,indent=2))
