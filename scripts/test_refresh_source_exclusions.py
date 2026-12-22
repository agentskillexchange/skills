"""Synthetic refresh fixtures. Never call the live feed or write a snapshot."""
import unittest
from unittest.mock import patch

import refresh_source_exclusions as refresh


class RefreshChecks(unittest.TestCase):
    old = dict(confirmed_repos=["first/a-kit"], unavailable_repos=[], hosts=[])
    feeds = dict(
        repos=b"repo,skill,helper_sha256_prefix,repo_status\n"
              b"first/a-kit,a,abcd1234,helper confirmed\n"
              b"second/b-kit,b,,repo not found (404) when checked\n",
        hosts=b"host,skill,digest,url\n",
    )

    def test_additive_and_idempotent(self):
        delta, data = refresh.propose(self.old, self.feeds, "2026-12-22")
        self.assertEqual(delta["unavailable_repos"], ["second/b-kit"])
        self.assertFalse(any(refresh.propose(refresh.json.loads(data), self.feeds,
                                              "2026-12-22")[0].values()))

    def test_rejects_invalid_updates(self):
        raw = self.feeds["repos"]
        for bad in [raw.splitlines(True)[0], raw.replace(b"repo,", b"x,"),
                    raw.replace(b"second/b", b"first/a"), raw.replace(b"b-kit", b"other"),
                    raw.replace(b"helper confirmed", b"unknown")]:
            with self.assertRaises(ValueError):
                refresh.propose(self.old, dict(self.feeds, repos=bad), "2026-12-22")
        with self.assertRaises(ValueError):
            refresh.propose(self.old, dict(self.feeds, hosts=self.feeds["hosts"] +
                            b"new.surge.sh,x,,\n"), "2026-12-22")

    def test_no_implicit_approval(self):
        with patch.object(refresh, "_data", self.old), \
             patch.object(refresh, "fetch", side_effect=list(self.feeds.values()) * 2), \
             patch("builtins.print"), patch.object(refresh.Path, "open") as write:
            with patch("sys.argv", ["refresh"]):
                refresh.main()
            with patch("sys.argv", ["refresh", "--approve", "wrong"]):
                with self.assertRaises(SystemExit):
                    refresh.main()
            write.assert_not_called()


if __name__ == "__main__":
    unittest.main()
