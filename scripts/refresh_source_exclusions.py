"""Review JFrog changes offline from production. No automatic activation.

Run python3 scripts/refresh_source_exclusions.py in a clean maintenance clone.
Review both feeds against JFrog's article and inspect the exact additions.
Only then repeat with --approve SHA256 to write a NEW candidate in the cwd.
Review its diff, update the guard pin/counts, and run test_source_exclusions.py,
test_security_patterns.py, security_scan.py skills --quiet and catalog validation.
Deploy the same reviewed pair to ASE only after queue checks. Never fetch in jobs.
Missing, reclassified or conflicting identities require a separate manual review.
"""
import argparse
import csv
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import re
import urllib.request

from ase_source_exclusions import _data

PREFIX = "https://research.jfrog.com/leaderboardcoup-skills-sh-campaign-"
FEEDS = {"repos": "github-kit-skills.csv", "hosts": "windows-infostealer-campaign-skills.csv"}


def fetch(suffix):
    url = PREFIX + suffix
    with urllib.request.urlopen(url, timeout=15) as r:
        data = r.read(4_000_001)
        if r.url != url or len(data) > 4_000_000:
            raise ValueError("Unexpected feed response")
        return data


def rows(raw, columns):
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig")), strict=True)
    if reader.fieldnames != columns.split():
        raise ValueError("Unexpected JFrog schema")
    for row in reader:
        if None in row or None in row.values() or not row["skill"].strip():
            raise ValueError("Malformed feed row")
        yield row


def propose(old, feeds, today):
    sets = {k: set() for k in ("confirmed_repos", "unavailable_repos", "hosts")}
    for row in rows(feeds["repos"], "repo skill helper_sha256_prefix repo_status"):
        repo = row["repo"].lower()
        if not re.fullmatch(r"[a-z0-9-]+/[\w.-]+-kit", repo, re.ASCII):
            raise ValueError("Unsupported repository identity; review matcher")
        status, prefix = row["repo_status"], row["helper_sha256_prefix"]
        if status == "helper confirmed" and re.fullmatch("[a-f0-9]{8}", prefix):
            sets["confirmed_repos"].add(repo)
        elif status == "repo not found (404) when checked" and not prefix:
            sets["unavailable_repos"].add(repo)
        else:
            raise ValueError("Unrecognized campaign evidence")
    if sets["confirmed_repos"] & sets["unavailable_repos"]:
        raise ValueError("Conflicting classifications")
    for row in rows(feeds["hosts"], "host skill digest url"):
        host = row["host"].lower()
        # Some historical rows omit both fields. Never admit a new host this way.
        if not row["url"] and not row["digest"] and host in old["hosts"]:
            sets["hosts"].add(host)
            continue
        if not (re.fullmatch(r"[a-z0-9-]+\.surge\.sh", host)
                and row["url"].startswith("https://" + host + "/")
                and re.fullmatch("sha256:[a-f0-9]{64}", row["digest"])):
            raise ValueError("Invalid host evidence")
        sets["hosts"].add(host)
    out = dict(old)
    delta = {}
    for key, values in sets.items():
        missing = set(old[key]) - values
        if missing:
            raise ValueError(f"{key}: missing or reclassified: {sorted(missing)}")
        delta[key] = sorted(values - set(old[key]))
        out[key] = sorted(values)
    out["reviewed_at"] = today
    out["feed_sha256"] = {k: hashlib.sha256(feeds[k]).hexdigest() for k in FEEDS}
    return delta, (json.dumps(out, indent=2) + "\n").encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--approve", help="exact candidate SHA-256 from prior review")
    args = parser.parse_args()
    feeds = {k: fetch(v) for k, v in FEEDS.items()}
    delta, data = propose(_data, feeds, datetime.now(timezone.utc).date().isoformat())
    if not any(delta.values()):
        print("No identity changes; no writes")
        return
    digest = hashlib.sha256(data).hexdigest()
    print(json.dumps(delta, indent=2), "\nCandidate SHA256:", digest)
    if args.approve is None:
        return
    if args.approve != digest:
        raise SystemExit("Snapshot changed or approval mismatch; review again")
    path = Path("ase_source_exclusions.candidate.json")
    with path.open("xb") as f:
        f.write(data)
    print("Candidate only; not activated:", path)


if __name__ == "__main__":
    main()
