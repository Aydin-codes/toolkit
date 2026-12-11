#!/usr/bin/env python3
"""Build reference/<branch>.md and catalog/index.json from catalog/<branch>.yaml.

Sort order inside a page: subcategory, then free before freemium before paid, then pick_first, then name.

  python scripts/build.py          write the pages
  python scripts/build.py --check  fail if a page is stale or an entry is invalid (used in CI)
"""
import json
import sys
from itertools import groupby

from catalog import CATALOG, COSTS, ROOT, branch_files, bundle_of, entries_of, load
from validate import schema_errors

OUT = ROOT / "reference"
INDEX = CATALOG / "index.json"


def short(n):
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def sort_key(e):
    return (e["subcategory"].lower(), COSTS.index(e["cost"]), not e.get("pick_first"), e["name"].lower())


def facts_text(e):
    f = e.get("facts") or {}
    bits = []
    if f.get("stars"):
        bits.append(f"{short(f['stars'])} stars")
    if f.get("npm_weekly"):
        bits.append(f"{short(f['npm_weekly'])} npm/week")
    if e.get("last_commit"):
        bits.append(f"last commit {e['last_commit'][:7]}")
    return f" ({', '.join(bits)})" if bits else ""


def line(e):
    star = "★ " if e.get("pick_first") else ""
    s = f"- {star}[{e['name']}]({e['url']}) (search: {e['search']})"
    if e.get("note"):
        s += f": {e['note'].rstrip('.')}"
    s += f". {e['cost'].capitalize()}. License: {e['license']}."
    b = bundle_of(e)
    if b == "install-only":
        s += " **Install only; never copy its files or code into another repo.**"
    elif b == "unknown":
        s += " **Licence unclear; check before use.**"
    if e.get("install"):
        i = str(e["install"])
        s += f" Get it: {i}." if i.startswith(("download", "CDN", "self-host")) else f" Install: `{i}`."
    if e.get("stack"):
        st = e["stack"] if isinstance(e["stack"], str) else ", ".join(e["stack"])
        s += f" Stack: {st}."
    s += facts_text(e)
    if not e["verified"]:
        s += " *(unverified)*"
    return s


def render(doc, src):
    out = [f"# {doc['title']}", "", f"<!-- Generated from {src}. Edit the YAML, then run: python scripts/build.py -->"]
    if (doc.get("intro") or "").strip():
        out += ["", doc["intro"].strip()]
    if doc.get("notice"):
        out += ["", f"> **Note:** {doc['notice'].strip()}"]
    out += ["", "★ = pick first. Within a group: free, then freemium, then paid.", ""]
    ents = sorted(entries_of(doc), key=sort_key)
    if not ents:
        out += ["*No entries yet.*", ""]
    for sub, grp in groupby(ents, key=lambda e: e["subcategory"]):
        out += [f"## {sub}", ""] + [line(e) for e in grp] + [""]
    return "\n".join(out).rstrip() + "\n"


def main():
    check = "--check" in sys.argv
    errors, _ = schema_errors()
    for e in errors:
        print("ERROR", e)
    if errors:
        sys.exit(1)
    stale, index, counts = [], [], {True: 0, False: 0}
    for path in branch_files():
        rel = path.relative_to(ROOT).as_posix()
        doc = load(path)
        for e in entries_of(doc):
            counts[e["verified"]] += 1
            f = e.get("facts") or {}
            index.append({k: v for k, v in {
                "name": e["name"], "url": e["url"], "branch": e["branch"], "subcategory": e["subcategory"],
                "license": e["license"], "cost": e["cost"], "bundle": bundle_of(e), "verified": e["verified"],
                "pick_first": e.get("pick_first"), "note": e.get("note"), "install": e.get("install"),
                "stack": e.get("stack"), "last_commit": e.get("last_commit"),
                "stars": f.get("stars"), "npm_weekly": f.get("npm_weekly"),
            }.items() if v not in (None, "", False) or k == "verified"})
        target, text = OUT / f"{doc['branch']}.md", render(doc, rel)
        if check:
            if not target.exists() or target.read_text(encoding="utf-8") != text:
                stale.append(target.relative_to(ROOT).as_posix())
        else:
            OUT.mkdir(exist_ok=True)
            target.write_text(text, encoding="utf-8")
    index_text = json.dumps(index, ensure_ascii=False, indent=0) + "\n"
    if check:
        if not INDEX.exists() or INDEX.read_text(encoding="utf-8") != index_text:
            stale.append("catalog/index.json")
    else:
        INDEX.write_text(index_text, encoding="utf-8")
    for s in stale:
        print("OUT OF DATE", s, "(run: python scripts/build.py)")
    print(f"entries: {len(index)} (verified {counts[True]}, unverified {counts[False]})")
    sys.exit(1 if stale else 0)


if __name__ == "__main__":
    main()
