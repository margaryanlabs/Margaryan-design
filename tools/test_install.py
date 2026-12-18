import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
class InstallTests(unittest.TestCase):
    def run_install(self, project, apply=False):
        return subprocess.run([sys.executable,str(ROOT/"tools/install.py"),str(project)]+(["--apply"] if apply else []),capture_output=True,text=True)
    def test_dry_run_apply_repeat(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            guard=p/"AGENTS.md"
            guard.write_text("Existing product rules")
            self.assertEqual(self.run_install(p).returncode,0)
            self.assertFalse((p/".agents").exists())
            result=self.run_install(p,True)
            self.assertEqual(result.returncode,0,result.stderr)
            files={f.relative_to(p):f.read_bytes() for f in p.rglob("*") if f.is_file()}
            self.assertEqual(self.run_install(p,True).returncode,0)
            self.assertEqual(files,{f.relative_to(p):f.read_bytes() for f in p.rglob("*") if f.is_file()})
            self.assertEqual(guard.read_text(),"Existing product rules")
    def test_conflict(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            f=p/".agents/skills/frontend-design/SKILL.md"
            f.parent.mkdir(parents=True)
            f.write_text("Existing skill")
            self.assertNotEqual(self.run_install(p,True).returncode,0)
            self.assertEqual(f.read_text(),"Existing skill")
            self.assertEqual([x for x in p.rglob("*") if x.is_file()],[f])
if __name__=="__main__":
    unittest.main()
