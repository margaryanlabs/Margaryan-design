import json
from pathlib import Path
root = Path(__file__).resolve().parents[1]
m = json.loads((root / "manifest.json").read_text())
errors = []
for name, profile in m["profiles"].items():
    for skill in profile["skills"] + profile["motion"]:
        if skill in m["blocked"]:
            errors.append(f"{name}: blocked skill {skill}")
        p = root / ".agents" / "skills" / skill / "SKILL.md"
        if not p.is_file() or not p.read_text().strip():
            errors.append(f"{name}: missing {p}")
for path in [m["entrypoint"], "AGENTS.md", "licenses/emilkowalski-MIT.txt", ".agents/skills/animate/RECIPES.md", ".agents/skills/choreograph/RECIPES.md", ".agents/skills/review-animations/STANDARDS.md"]:
    if not (root / path).is_file():
        errors.append(f"Missing {path}")
if errors:
    raise SystemExit("\n".join(errors))
print("Registry integrity OK; this does not certify product or browser quality.")
