"""Exercise the manual install example without git, npm or a real agent."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


HERE = Path(__file__).resolve().parent
STEPS = (HERE / "manual-install.txt").read_text(encoding="utf-8").strip()


class ManualInstall(unittest.TestCase):
    def test_documented_copies(self):
        for path, slug in [("README.md", "<slug>"), ("CONTRIBUTING.md", "my-skill-name"),
                           ("template/SKILL.md", "your-skill-slug")]:
            text = (HERE.parent / path).read_text(encoding="utf-8")
            self.assertIn(STEPS.replace("<slug>", slug), text, path)

    def test_fresh_home_and_repeat(self):
        with tempfile.TemporaryDirectory(prefix="ase test ") as temp:
            root = Path(temp)
            home = root / "empty home"
            home.mkdir()
            src = root / "skills/skills/sample"
            (src / "scripts").mkdir(parents=True)
            (src / "SKILL.md").write_text("original")
            (src / "scripts/helper.txt").write_text("helper")

            def copy(slug):
                return subprocess.run(["sh", "-c", STEPS.replace("<slug>", slug)],
                                      env={"HOME": str(home), "PATH": os.defpath},
                                      cwd=root, capture_output=True)

            dest = home / ".agent-skills/sample"
            self.assertNotEqual(copy("absent").returncode, 0)
            self.assertFalse(dest.parent.exists())
            result = copy("sample")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual((dest / "SKILL.md").read_text(), "original")
            self.assertEqual((dest / "scripts/helper.txt").read_text(), "helper")
            (dest / "SKILL.md").write_text("local edits")
            self.assertNotEqual(copy("sample").returncode, 0)
            self.assertEqual((dest / "SKILL.md").read_text(), "local edits")
            self.assertFalse((dest / "sample").exists())

    def test_endpoint_examples(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "skills.json").write_text('{"skills":[]}')
            subprocess.run([sys.executable, str(HERE / "generate-agent-endpoints.py"), temp],
                           capture_output=True, check=True)
            self.assertIn(STEPS, (root / "llms.txt").read_text(encoding="utf-8"))
            manifest = json.loads((root / "openclaw.json").read_text(encoding="utf-8"))
            self.assertTrue(manifest["install"]["manual"].endswith(" && " + " ".join(STEPS.splitlines())))


if __name__ == "__main__":
    unittest.main()
