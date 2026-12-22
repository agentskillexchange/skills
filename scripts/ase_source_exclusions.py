"""Offline source guard shared by ASE discovery and catalog security checks."""
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote


_snapshot = Path(__file__).with_suffix(".json").read_bytes().replace(b"\r\n", b"\n")
_pin = "d2578b0ad2ea1aadb6131947e77756896fbc862280b7bb8a642daa10e9cd1405"
if hashlib.sha256(_snapshot).hexdigest() != _pin:
    raise ValueError("Unreviewed JFrog snapshot")
_data = json.loads(_snapshot)
_confirmed = set(_data["confirmed_repos"])
_hold = set(_data["unavailable_repos"])
_hosts = set(_data["hosts"])
if (len(_confirmed), len(_hold), len(_hosts)) != (349, 139, 33) or _confirmed & _hold:
    raise ValueError("Incomplete or conflicting JFrog LeaderboardCoup snapshot")

# Match entire identities, including owner/repo shorthand, not skill names,
# owner prefixes, arbitrary -kit suffixes or other tenants of a shared host.
_repo = re.compile(r"(?<![\w.-])(?=([a-z0-9-]+/[\w.-]+))")
_host = re.compile(r"(?<![\w.-])([a-z0-9-]+\.surge\.sh)(?![\w-]|\.[\w-])")


def excluded_source(value):
    """Return an actionable reason or None. Inspect metadata as data only."""
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
    text = unquote(text).lower().replace("\\/", "/")
    if "surge.sh" in text:
        for host in _host.findall(text):
            if host in _hosts:
                return f"JFrog LeaderboardCoup: blocked host {host}"
    if "-kit" in text:
        for name in _repo.findall(text):
            name = name.rstrip(".").removesuffix(".git")
            if name in _confirmed:
                return f"JFrog LeaderboardCoup: confirmed repository {name}"
            if name in _hold:
                return f"JFrog LeaderboardCoup: unavailable repository {name}; hold for review"
    return None
