"""Offline parity and boundary tests for the pinned campaign snapshot."""
import json
import unittest
from pathlib import Path

from ase_source_exclusions import excluded_source


class SourceChecks(unittest.TestCase):
    def test_snapshot(self):
        data = json.loads(Path(__file__).with_name("ase_source_exclusions.json").read_text())
        for key, expected in (("confirmed_repos", "confirmed"), ("unavailable_repos", "hold")):
            for repo in data[key]:
                for value in (repo, f"https://github.com/{repo.upper()}.git",
                              f"https://api.github.com/repos/{repo}/contents/file"):
                    self.assertIn(expected, excluded_source(value) or "", value)
        for host in data["hosts"]:
            self.assertIn("blocked host", excluded_source({"docs": f"https://{host}/"}) or "")

    def test_boundaries(self):
        repo = "sotamullins7189/github-turborepo-kit"
        self.assertTrue(excluded_source({"meta": {"ase_source_url": repo.replace("/", "%2F")}}))
        for value in ("other/github-turborepo-kit", "github-turborepo-kit", "x" + repo,
                      repo + "-tools", "example.surge.sh", "ai-video-gen-kit.surge.sh.example.org"):
            self.assertIsNone(excluded_source(value), value)


if __name__ == "__main__":
    unittest.main()
