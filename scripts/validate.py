#!/usr/bin/env python3
"""Validate the catalog: schema, duplicates, missing licence, dead links. Runs in CI.

  python scripts/validate.py                       schema, duplicates, licence (offline, fast)
  python scripts/validate.py --links               also HEAD every url and license_url
  python scripts/validate.py --links --since REF   only urls added or changed since git ref REF (for pull requests)

Exit 1 on any error. Links: only 404 and 410 are errors. Everything else (403, 429, 5xx,
timeouts, DNS or connection failures, SSL) is a warning, because CI runners get blocked or
fail DNS on sites that are fine. The weekly link job re-checks the whole catalog.
"""
import re
import subprocess
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

from catalog import BUNDLE, COSTS, ROOT, bundle_of, branch_files, entries_of, load, norm_name, norm_url

REQUIRED = ("name", "url", "branch", "subcategory", "license", "cost", "search")
UA = {"User-Agent": "Mozilla/5.0 (toolkit validate)"}


def schema_errors(files=None):
    errs, warns = [], []
    urls, seen_files = {}, files or branch_files()
    gen_urls = {}  # generated lists may repeat a curated pick; they only have to be unique among themselves
    for p in seen_files:
        doc = load(p)
        rel = p.relative_to(ROOT).as_posix()
        for k in ("branch", "title", "entries"):
            if k not in doc:
                errs.append(f"{rel}: missing '{k}'")
        if doc.get("branch") != p.stem:
            errs.append(f"{rel}: branch '{doc.get('branch')}' must equal the file name '{p.stem}'")
        names = set()
        pool = gen_urls if doc.get("generated") else urls
        for i, e in enumerate(entries_of(doc)):
            w = f"{rel} > {e.get('name', i)}"
            errs += [f"{w}: missing '{k}'" for k in REQUIRED if not e.get(k)]
            if e.get("branch") and e["branch"] != doc.get("branch"):
                errs.append(f"{w}: entry branch '{e['branch']}' is in the wrong file")
            if e.get("cost") and e["cost"] not in COSTS:
                errs.append(f"{w}: cost must be one of {COSTS}")
            if not isinstance(e.get("verified"), bool):
                errs.append(f"{w}: verified must be true or false")
            for key in ("url", "license_url"):
                if e.get(key) and not str(e[key]).startswith("https://"):
                    errs.append(f"{w}: {key} must start with https://")
            if e.get("last_commit") and not re.fullmatch(r"\d{4}-\d\d-\d\d", str(e["last_commit"])):
                errs.append(f"{w}: last_commit must be YYYY-MM-DD")
            if e.get("note"):
                if "\n" in str(e["note"]).strip() or len(str(e["note"])) > 300:
                    errs.append(f"{w}: note must be one line (max 300 chars)")
            else:
                warns.append(f"{w}: no note")
            if e.get("license") and bundle_of(e) == "unknown" and e.get("verified") is True:
                errs.append(f"{w}: licence '{e['license']}' is unclear, so verified must be false")
            n, u = norm_name(e.get("name")), norm_url(e.get("url"))
            if n in names:
                errs.append(f"{w}: duplicate name in this branch")
            names.add(n)
            if u in pool:
                errs.append(f"{w}: duplicate url (also {pool[u]})")
            pool[u] = f"{rel} > {e.get('name')}"
    return errs, warns


def check_url(u):
    last = "?"
    for attempt in range(2):
        for method in ("HEAD", "GET"):
            try:
                req = urllib.request.Request(u, method=method, headers=UA)
                with urllib.request.urlopen(req, timeout=20) as r:
                    return u, r.status
            except urllib.error.HTTPError as e:
                last = e.code
                if method == "HEAD" and e.code in (400, 403, 405, 501):
                    continue
                if e.code in (404, 410):
                    return u, e.code
                break
            except urllib.error.URLError as e:
                last = f"conn:{type(e.reason).__name__}"
            except Exception as e:
                last = f"err:{type(e).__name__}"
    return u, last


def changed_urls(ref):
    out = subprocess.run(["git", "diff", "-U0", ref, "--", "catalog"], cwd=ROOT, capture_output=True, text=True).stdout
    return set(re.findall(r"^\+\s*(?:-\s*)?(?:url|license_url):\s*['\"]?(https://\S+?)['\"]?\s*$", out, re.M))


def link_errors(since=None):
    targets = {}
    only = changed_urls(since) if since else None
    for p in branch_files():
        doc = load(p)
        if doc.get("generated"):
            continue
        for e in entries_of(doc):
            for key in ("url", "license_url"):
                u = e.get(key)
                if u and (only is None or u in only):
                    targets[u] = f"{p.stem} > {e['name']}"
    print(f"checking {len(targets)} links")
    errs, warns = [], []
    with ThreadPoolExecutor(16) as pool:
        for u, st in pool.map(check_url, targets):
            if st in (200, 206):
                continue
            msg = f"{targets[u]}: {u} -> {st}"
            if st in (404, 410):
                errs.append(msg)
            else:
                warns.append(msg)
    return errs, warns


def main():
    errs, warns = schema_errors()
    if "--links" in sys.argv:
        since = sys.argv[sys.argv.index("--since") + 1] if "--since" in sys.argv else None
        e2, w2 = link_errors(since)
        errs += e2
        warns += w2
    for w in warns:
        print("WARN ", w)
    for e in errs:
        print("ERROR", e)
    total = sum(len(entries_of(load(p))) for p in branch_files())
    print(f"validate: {total} entries, {len(errs)} errors, {len(warns)} warnings")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
