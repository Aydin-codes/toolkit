#!/usr/bin/env python3
"""Generate catalog/fonts-google.yaml and catalog/fonts-fontshare.yaml from font metadata (data only).

  python scripts/gen_fonts.py --gfm <dir with google-font-metadata data/*.json> [--fontshare <fontshare api json>]

Get the data without running package code:
  npm pack google-font-metadata && tar -xzf google-font-metadata-*.tgz   (then --gfm package/data)
  curl https://api.fontshare.com/v2/fonts -o fontshare.json
google-font-metadata is MIT; the fonts are OFL, Apache or Ubuntu licensed per family (read from its licenses.json).
These two files are marked `generated: true`: their links are not checked one by one and they are
reported apart from the curated entries.
"""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import quote_plus

from catalog import CATALOG, save, today

CAT = {"sans-serif": "Sans serif", "serif": "Serif", "display": "Display", "handwriting": "Handwriting", "monospace": "Monospace"}


def spdx(t):
    t = (t or "").lower()
    if "open font" in t or t.startswith("ofl"):
        return "OFL-1.1"
    if "apache" in t:
        return "Apache-2.0"
    if "ubuntu" in t:
        return "Ubuntu Font Licence 1.0"
    return t.strip() and re.sub(r"\s+", " ", t).strip() or "unknown"


def google(d):
    api = json.loads((d / "api-response.json").read_text(encoding="utf-8"))
    lic = json.loads((d / "licenses.json").read_text(encoding="utf-8"))
    out = []
    for f in api:
        fid = re.sub(r"[^a-z0-9]", "", f["family"].lower())
        l = lic.get(fid) or lic.get(f["family"].lower().replace(" ", "-")) or {}
        t = (l.get("license") or {}).get("type")
        out.append({
            "name": f["family"], "url": "https://fonts.google.com/specimen/" + quote_plus(f["family"]).replace("+", "+"),
            "branch": "fonts-google", "subcategory": CAT.get(f.get("category"), str(f.get("category", "Other")).title()),
            "license": spdx(t) if t else "unknown", "cost": "free",
            "install": f"npm i @fontsource/{re.sub(r'[^a-z0-9]+', '-', f['family'].lower()).strip('-')}",
            "stack": ["css", "web"], "last_commit": f.get("lastModified"),
            "verified": bool(t) and spdx(t) in ("OFL-1.1", "Apache-2.0"), "verified_by": "auto",
            "note": f"{', '.join(f.get('subsets', [])[:4])}; {len(f.get('variants', []))} styles.",
            "search": f"{f['family']} Google Fonts",
        })
    return out


def fontshare(p):
    d = json.loads(p.read_text(encoding="utf-8"))
    return [{
        "name": f["name"], "url": "https://www.fontshare.com/fonts/" + f["slug"], "branch": "fonts-fontshare",
        "subcategory": f.get("category") or "Other", "license": "ITF Free Font License (install only)", "cost": "free",
        "install": "CDN link from fontshare.com", "stack": ["css", "web"], "verified": True, "verified_by": "auto",
        "note": "Free for personal and commercial use from Fontshare; do not redistribute the files.",
        "search": f"{f['name']} Fontshare", "never_copy": True,
    } for f in d.get("fonts", [])]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gfm", required=True)
    ap.add_argument("--fontshare")
    a = ap.parse_args()
    g = google(Path(a.gfm))
    save(CATALOG / "fonts-google.yaml", {"branch": "fonts-google", "title": "Google Fonts (full list)", "generated": True,
         "intro": f"Every family in the Google Fonts API, generated {today()} from the google-font-metadata npm package (MIT). Licence per family; self-host with Fontsource.", "entries": g})
    print("google", len(g), "verified", sum(e["verified"] for e in g))
    if a.fontshare:
        f = fontshare(Path(a.fontshare))
        save(CATALOG / "fonts-fontshare.yaml", {"branch": "fonts-fontshare", "title": "Fontshare (full list)", "generated": True,
             "intro": f"Fonts listed by the Fontshare API on {today()}. ITF Free Font License: load from Fontshare, never copy the files into another repo.", "entries": f})
        print("fontshare", len(f))


if __name__ == "__main__":
    main()
