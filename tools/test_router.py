import json
import subprocess
import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
class RouterTests(unittest.TestCase):
    def test_registry(self):
        subprocess.run([sys.executable, str(ROOT/"tools/check_registry.py")], check=True)
    def test_routes(self):
        manifest = json.loads((ROOT/"manifest.json").read_text())
        for product in manifest["profiles"]:
            for task in ("landing","motion","review","responsive","terminal"):
                with self.subTest(product=product, task=task):
                    result = subprocess.check_output([sys.executable,str(ROOT/"tools/route.py"),product,task],text=True)
                    route = json.loads(result)
                    names = [Path(p).parent.name for p in route["skills"]]
                    self.assertIn("markarian-brand-guardian",names)
                    self.assertIn("markarian-visual-qa",names)
                    self.assertFalse(set(names)&set(manifest["blocked"]))
                    self.assertFalse(route["policy"]["allowDeploy"])
                    self.assertFalse(route["policy"]["allowDependencyInstall"])
                    self.assertTrue(all(Path(p).is_file() for p in route["skills"]))
    def test_invalid_product(self):
        result = subprocess.run([sys.executable,str(ROOT/"tools/route.py"),"unknown","landing"],capture_output=True)
        self.assertNotEqual(result.returncode,0)
if __name__ == "__main__":
    unittest.main()
