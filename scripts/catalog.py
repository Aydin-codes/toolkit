"""Shared helpers for the catalog scripts (load, save, normalise, licence rules).

Layout: catalog/<branch>.yaml, flat. Each file:
  branch, title, intro, notice (optional), entries: [ entry, ... ]
"""
import re
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog"
INBOX = CATALOG / "_inbox"
REJECTED = CATALOG / "_rejected.yaml"
GITHUB = re.compile(r"^https://github\.com/([^/\s]+)/([^/\s#?]+)")
COSTS = ("free", "freemium", "paid")
BUNDLE = ("yes", "install-only", "unknown")
ORDER = ("name", "url", "branch", "subcategory", "license", "cost", "install", "stack", "last_commit",
         "verified", "note", "pick_first", "search", "repo", "npm", "license_url", "verified_by",
         "hold", "problems", "checked", "facts")

OPEN = re.compile(r"\b(mit|zlib|apache|isc|ofl|bsd|cc0|unlicense|0bsd|public domain|sil open font)", re.I)
RESTRICTED = re.compile(r"(commons clause|custom|proprietary|not open source|source.?available|bsl|busl|"
                        r"elastic|sspl|gpl|agpl|lgpl|mpl|paid|commercial|free to use|itf|fab licen|"
                        r"cc.?by|odbl|w3c|hippocratic|link only|^list$|non.?commercial|ofl.*reserved)", re.I)
UNKNOWN_LIC = {"", "unknown", "noassertion", "other", "none", "see license", "various"}


def today():
    return date.today().isoformat()


def load(path):
    return yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}


def order_entry(e):
    out = {k: e[k] for k in ORDER if k in e and e[k] not in (None, "")}
    out.update({k: v for k, v in e.items() if k not in out and v not in (None, "")})
    if "verified" in e:
        out["verified"] = bool(e["verified"])
    return out


def save(path, data):
    if "entries" in data:
        data = {**data, "entries": [order_entry(e) for e in data["entries"]]}
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(
        yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=200), encoding="utf-8")


def branch_files():
    """Branch files the pages are built from (skips _inbox, _rejected and other _ files)."""
    return [p for p in sorted(CATALOG.glob("*.yaml")) if not p.name.startswith("_")]


def inbox_files():
    return sorted(INBOX.glob("*.yaml")) if INBOX.exists() else []


def entries_of(doc):
    return doc.get("entries") or []


def norm_url(u):
    u = (u or "").strip().lower().rstrip("/")
    return re.sub(r"^https?://(www\.)?", "", u)


def norm_name(n):
    return re.sub(r"[^a-z0-9]", "", (n or "").lower())


def repo_of(e):
    if e.get("repo"):
        return e["repo"]
    m = GITHUB.match(e.get("url", ""))
    return f"{m.group(1)}/{m.group(2).removesuffix('.git')}" if m else None


def is_code(e):
    return bool(repo_of(e) or e.get("npm"))


def bundle_of(e):
    """yes = can bundle (MIT/Apache/ISC/OFL and similar); install-only; unknown (unclear -> not verified)."""
    lic = str(e.get("license") or "").strip()
    if lic.lower() in UNKNOWN_LIC:
        return "unknown"
    if e.get("never_copy") or RESTRICTED.search(lic):
        return "install-only"
    if OPEN.search(lic):
        return "yes"
    return "unknown"


def cost_guess(e):
    s = (str(e.get("license", "")) + " " + str(e.get("note", "")) + " " + str(e.get("tier", ""))).lower()
    if re.search(r"\bpaid\b|subscription|commercial only", s):
        return "paid"
    if re.search(r"freemium|free tier|free plan|credits|free and paid|free \+ paid", s):
        return "freemium"
    return "free"
