"""Compare measured baseline and candidate evidence; never deploy or modify products."""
import argparse,json,math
from pathlib import Path
VIEWPORTS=("mobile","fold_closed","fold_open","tablet","desktop")
def evaluate(baseline,candidate):
    failures=[]
    for name in VIEWPORTS:
        b=baseline.get(name,{}); c=candidate.get(name,{})
        for field in ("overflow_px","console_errors","broken_actions","accessibility_violations","lcp_ms"):
            x,y=b.get(field),c.get(field)
            if any(type(v) not in (int,float) or not math.isfinite(v) or v<0 for v in (x,y)):
                failures.append(f"{name}: missing/invalid {field}");continue
            limit=x if field!="lcp_ms" else x*1.1
            if y>limit:failures.append(f"{name}: regression {field}: {x} -> {y}")
        for field in ("brand_preserved","keyboard_pass","reduced_motion_pass","visual_review_pass"):
            if c.get(field) is not True:failures.append(f"{name}: unverified {field}")
    return {"passed":not failures,"failures":failures,"deployment_authorized":False}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("baseline",type=Path);p.add_argument("candidate",type=Path)
    a=p.parse_args()
    result=evaluate(json.loads(a.baseline.read_text()),json.loads(a.candidate.read_text()))
    print(json.dumps(result,indent=2));raise SystemExit(0 if result["passed"] else 1)
