import argparse
import shutil
from pathlib import Path

root = Path(__file__).resolve().parents[1]
p = argparse.ArgumentParser()
p.add_argument("project", type=Path)
p.add_argument("--apply", action="store_true")
a = p.parse_args()
project = a.project.resolve()
if not project.is_dir() or project == root or root in project.parents or project in root.parents:
    raise SystemExit("Choose a separate existing product directory.")
base = project / ".agents" / "skills"
names = ["frontend-design","animate","choreograph","review-animations","pick-ui-library","emil-design-eng","markarian-brand-guardian","markarian-visual-qa","markarian-responsive","markarian-performance"]
plan = []
for name in names:
    src = root / ".agents" / "skills" / name
    dst = base / name
    if not (src / "SKILL.md").is_file():
        raise SystemExit(f"Missing source: {src}")
    for f in sorted(src.rglob("*")):
        if f.is_symlink():
            raise SystemExit(f"Symlink source refused: {f}")
        if f.is_file():
            plan.append((f, dst / f.relative_to(src)))
plan.append((root / "licenses/emilkowalski-MIT.txt", base / "markarian-license-emil.txt"))
for src,dst in plan:
    if not src.is_file() or not dst.resolve().is_relative_to(project):
        raise SystemExit(f"Unsafe path: {dst}")
    if any(q.is_symlink() for q in [dst,*dst.parents] if q != project):
        raise SystemExit(f"Symlink destination refused: {dst}")
    if dst.exists() and (not dst.is_file() or dst.read_bytes()!=src.read_bytes()):
        raise SystemExit(f"Conflict, no writes performed: {dst}")
created=[]
try:
    for src,dst in plan:
        if dst.exists():
            continue
        print(("COPY" if a.apply else "WOULD COPY"), dst)
        if a.apply:
            dst.parent.mkdir(parents=True,exist_ok=True)
            with dst.open("xb") as out:
                created.append(dst)
                out.write(src.read_bytes())
except Exception:
    for f in reversed(created):
        f.unlink(missing_ok=True)
    raise
print("Applied" if a.apply else "Dry run only; pass --apply to copy.")
