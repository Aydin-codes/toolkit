#!/usr/bin/env python3
"""Move gated proposals from catalog/_inbox/ into catalog/<branch>.yaml.

  verified   -> appended to its branch file
  duplicate  -> dropped (same url or same name already in the catalog)
  unverified -> stays in the inbox for 2 more rounds; after 3 failed rounds it moves to
                catalog/_rejected.yaml with its reasons

  --keep-unverified   append unverified entries to the branch too (verified: false), so the
                      catalog can grow past what the strict gate passes. Duplicates are still dropped.
"""
import sys

from catalog import CATALOG, COSTS, cost_guess, REJECTED, branch_files, entries_of, inbox_files, load, norm_name, norm_url, save, today

PROPOSAL_ONLY = ("attempts", "branch_title", "tier", "section")


def existing():
    urls, names = set(), set()
    for p in branch_files():
        for e in entries_of(load(p)):
            urls.add(norm_url(e["url"]))
            names.add((p.stem, norm_name(e["name"])))
    return urls, names


def place(prop):
    b = prop["branch"].strip("/")
    path = CATALOG / f"{b}.yaml"
    doc = load(path) if path.exists() else {"branch": b, "title": prop.get("branch_title") or b.replace("-", " ").capitalize(),
                                           "intro": "", "entries": []}
    entry = {k: v for k, v in prop.items() if k not in PROPOSAL_ONLY}
    entry["branch"] = b
    doc.setdefault("entries", []).append(entry)
    save(path, doc)


def main():
    keep_unverified = "--keep-unverified" in sys.argv
    urls, names = existing()
    rejected = load(REJECTED).get("rejected", []) if REJECTED.exists() else []
    added = dup = kept = rej = 0
    for p in inbox_files():
        doc = load(p)
        keep = []
        for prop in doc.get("proposals") or []:
            if "subcategory" not in prop and prop.get("section"):
                prop["subcategory"] = prop["section"]
            if prop.get("use_when"):
                prop["note"] = " ".join(x for x in (prop.pop("use_when"), prop.get("note")) if x)
            prop.setdefault("cost", cost_guess(prop))
            if "status" in prop:
                prop["verified"] = prop.pop("status") == "verified"
            missing = [k for k in ("branch", "subcategory", "name", "url", "license", "search") if not prop.get(k)]
            if prop.get("cost") not in COSTS:
                missing.append("cost")
            if missing:
                rejected.append({**prop, "rejected": today(), "reasons": [f"missing/invalid {', '.join(missing)}"]})
                rej += 1
                continue
            link = (prop.get("facts") or {}).get("link")
            if link in (404, 410) or isinstance(link, str) and link != "?":
                rejected.append({**prop, "rejected": today(), "reasons": [f"dead link ({link})"]})
                rej += 1
                continue
            if not str(prop["url"]).startswith("https://"):
                prop["url"] = "https://" + str(prop["url"]).split("://")[-1]
            nk = (prop["branch"].strip("/"), norm_name(prop["name"]))
            if norm_url(prop["url"]) in urls or nk in names:
                dup += 1
                continue
            if prop.get("verified") is True or keep_unverified:
                prop["verified"] = bool(prop.get("verified"))
                place(prop)
                urls.add(norm_url(prop["url"]))
                names.add(nk)
                added += 1
                continue
            prop["attempts"] = prop.get("attempts", 0) + 1
            if prop["attempts"] >= 3:
                rejected.append({**prop, "rejected": today(), "reasons": prop.get("problems", [])})
                rej += 1
            else:
                keep.append(prop)
                kept += 1
        if keep:
            doc["proposals"] = keep
            save(p, doc)
        else:
            p.unlink()
    if rejected:
        save(REJECTED, {"rejected": rejected})
    print(f"merge: added {added}, duplicates {dup}, waiting {kept}, rejected {rej}")


if __name__ == "__main__":
    main()
