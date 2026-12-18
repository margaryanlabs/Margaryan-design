import argparse
import json
from pathlib import Path
root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "manifest.json").read_text())
parser = argparse.ArgumentParser(description="Read-only Markarian skill selector")
parser.add_argument("product", choices=manifest["profiles"])
parser.add_argument("task", choices=["landing","motion","review","responsive","terminal"])
args = parser.parse_args()
profile = manifest["profiles"][args.product]
routes = {
    "landing": ["frontend-design"],
    "motion": profile["motion"][:1],
    "review": ["review-animations"],
    "responsive": [],
    "terminal": ["frontend-design"],
}
guards = ["markarian-brand-guardian", "markarian-visual-qa"]
if args.task == "responsive": guards.append("markarian-responsive")
if args.product == "veto": guards.append("markarian-performance")
selected = list(dict.fromkeys(guards + routes[args.task]))
for name in selected:
    path = root / ".agents" / "skills" / name / "SKILL.md"
    if name in manifest["blocked"] or not path.is_file():
        raise SystemExit("Unavailable skill: " + name)
print(json.dumps({"product":args.product,"task":args.task,"skills":[str(root / ".agents" / "skills" / n / "SKILL.md") for n in selected],"guardrails":str(root / "AGENTS.md"),"entrypoint":str(root / manifest["entrypoint"]),"policy":manifest["defaults"]},indent=2))
