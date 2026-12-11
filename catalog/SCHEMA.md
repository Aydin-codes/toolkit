# Catalog format

One file per branch: `catalog/<branch>.yaml`, flat. `python scripts/build.py` turns it into `reference/<branch>.md`. Edit the YAML, never the generated page.

```yaml
branch: motion                 # must equal the file name
title: Motion and animation
intro: One or two lines on what this branch covers.
notice: Optional warning shown at the top.
entries:
  - name: Motion
    url: https://motion.dev
    branch: motion
    subcategory: Animation libraries
    license: MIT
    cost: free                 # free | freemium | paid
    install: npm i motion
    stack: [react, vanilla]
    last_commit: 2026-11-30    # filled by enrich.py from the GitHub API
    verified: true             # set by gate.py, never by hand (unless verified_by: human)
    note: Spring and layout animations in React with a small API.
    pick_first: true           # optional: the obvious first choice in its subcategory
    search: Motion animation library React
    repo: motiondivision/motion
    npm: motion
    license_url: https://github.com/motiondivision/motion/blob/main/LICENSE.md
```

## Fields

| Field | Required | Meaning |
| --- | --- | --- |
| `name`, `url` | yes | Tool name and official page (`https://` only) |
| `branch` | yes | The branch (file) the entry lives in |
| `subcategory` | yes | Group inside the page |
| `license` | yes | SPDX id for code (MIT, Apache-2.0, ...), or the plain licence name for fonts, art and services |
| `cost` | yes | `free`, `freemium` (free tier with limits) or `paid` |
| `search` | yes | What to search if the link breaks |
| `verified` | yes | `true` only when `gate.py` passed it (or `verified_by: human`) |
| `note` | no (warned) | One line: when to pick it, caveats |
| `install` | no | npm package, `npx shadcn add ...`, MCP command, download, CDN |
| `stack` | no | Frameworks or languages it works with |
| `last_commit` | no | Date of the last push, from `enrich.py` |
| `pick_first` | no | Marks the first choice; sorts first among entries of the same cost |
| `repo`, `npm`, `license_url` | no | Evidence for `enrich.py` and `gate.py`; `license_url` is required for anything that isn't code |
| `never_copy` | no | Forces `install-only` |
| `hold` | no | Keeps the entry unverified until a person removes it |

## Sort order on the page

Subcategory, then free before freemium before paid, then `pick_first` first, then name.

## Licence rule (derived, `bundle_of()` in `scripts/catalog.py`)

| Licence | Bundle? |
| --- | --- |
| MIT, Apache, ISC, BSD, Zlib, CC0, Unlicense, OFL | `yes`: can be bundled |
| Commons Clause, custom, proprietary, GPL family, CC-BY and similar, Fontshare/ITF, paid | `install-only`: install or link, never copy into another repo |
| Missing or unclear | `unknown`: `verified` must be `false` |

## Pipeline

```
harvester agents --> catalog/_inbox/*.yaml
   enrich.py (facts) --> gate.py (verified) --> merge.py (place or reject) --> build.py (pages + index.json)
                                                      |
                                           catalog/_rejected.yaml
validate.py: schema, duplicates, licence, dead links (CI)
```

Proposals in the inbox are `proposals: [entry, ...]` with the same fields as an entry. `python scripts/pipeline.py` runs enrich, gate, merge and build and writes a report to `runs/`. `merge.py --keep-unverified` also places entries that fail the gate, as `verified: false`. `python scripts/find.py "<need>"` searches every entry.
