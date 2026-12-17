"""Regression coverage for obsolete count matching in generated files."""
import runpy
import tempfile
import unittest
from pathlib import Path


CHECK = runpy.run_path(str(Path(__file__).with_name("apply-frontmatter-verification-overlay.py")))["stale_count_refs"]


class StaleCountTests(unittest.TestCase):
    def test_numeric_popularity_fields_only(self):
        for name in ('skills.json', 'openclaw.json', 'codex.json'):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                path = root / name
                path.write_text('{"signals": {\n  "npm_weekly_downloads": 2466,\n'
                                '  "github_stars": 2466, "parent_repo_stars": 2466}}')
                self.assertEqual(CHECK(root), [])
                for other in ('"total": 2466', '"security_reviewed": 2466',
                              '"description": "2,466 skills"', '"other": 2466'):
                    path.write_text('{"npm_weekly_downloads": 2466, ' + other + '}')
                    self.assertEqual(len(CHECK(root)), 1)
                path.write_text('{"npm_weekly_downloads": "2466"}')
                self.assertEqual(len(CHECK(root)), 1)

    def test_stale_counts_remain_blocked(self):
        for text in ('Published: 2466 skills', '2,466 skills', 'badge/2%2C466', '{"total": 2466}'):
            with self.subTest(text=text), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                (root / 'README.md').write_text(text)
                self.assertEqual(len(CHECK(root)), 1)

    def test_larger_metrics_do_not_match(self):
        for value in (32466313, 12466, 24660, 124660):
            with self.subTest(value=value), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                (root / 'skills.json').write_text('{"npm_weekly_downloads": %d}' % value)
                self.assertEqual(CHECK(root), [])

    def test_reports_file_and_line(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'CATALOG.md').write_text('Catalog\nPublished: 2,466 skills\n')
            self.assertEqual(CHECK(root), ['CATALOG.md:2:Published: 2,466 skills'])


if __name__ == '__main__':
    unittest.main()
