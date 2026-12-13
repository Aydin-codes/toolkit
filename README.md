<p align="center"><img src=".github/assets/logo.svg" alt="toolkit logo: a white hammer on a blue blueprint app tile" width="96"></p>

<h1 align="center">toolkit</h1>

<p align="center"><b>toolkit gives your AI a list of real, free fonts, icons, photos and libraries, each with a link and a license, so it builds from real material instead of guessing.</b></p>

<p align="center">
  <a href="https://github.com/Aydin-codes/toolkit/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/Aydin-codes/toolkit/ci.yml?style=flat-square&label=ci" alt="CI"></a>
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Agent_Skills-compatible-2f7a4a?style=flat-square" alt="Agent Skills compatible"></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/status-early_draft-161616?style=flat-square" alt="Status: early draft"></a>
  <a href="NOTICE"><img src="https://img.shields.io/badge/license-Apache--2.0%20%2B%20CC%20BY%204.0-161616?style=flat-square" alt="Apache-2.0 for code, CC BY 4.0 for content"></a>
</p>

<p align="center">
  <a href="#install"><b>Install</b></a> ·
  <a href="https://aydin-codes.github.io/toolkit/">Interactive map</a> ·
  <a href="#whats-inside">What's inside</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#add-a-tool">Add a tool</a> ·
  <a href="https://github.com/Aydin-codes/design-studio">design-studio</a>
</p>

<p align="center">If the toolkit helps you, please give it a star ⭐</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/hero-dark.png">
    <img src=".github/assets/hero-light.png" width="838" alt="What's in the toolkit. In the middle, SKILL.md, the index: your AI reads it first, then opens only the page it needs; it holds 12 project stacks, 12 rules, a quality checklist and license rules. Around it, ten categories with entry counts out of 4,246 in all: Front end 626 (frameworks, UI kits, motion, charts), Fonts 2,073 (Google Fonts, Fontshare), Icons and art 195, Photos and video 177, 3D 145, Back end 312 (databases, auth, payments), Deploy 118, PDF and print 90, Agent tools 342, Learn 168. 3,142 entries are verified.">
  </picture>
</p>

## What it is

Finding a free tool is easy. Knowing you're allowed to ship it is the part that bites.

Left alone, an AI building your site makes most things up. It reaches for the same font every time, draws its own icons, fills gaps with fake photos and "Lorem ipsum", and guesses at libraries it half remembers. Nobody checks whether you're allowed to use what it grabbed. A Fontshare font is free, but you can't copy its files into your repo. A photo marked NC can't go in anything you sell.

The toolkit gives the AI a shelf of real things people have already made: fonts, icon sets, photo libraries, UI components, 3D models and more. Every entry has a link, a search term in case the link dies, the license, and how the AI installs it. When you ask for something, the AI looks it up here, picks one to three options that fit your project, and tells you why.

It works with any tool that reads `SKILL.md`: Claude Code, Codex, Cursor, Gemini CLI and others. It also comes bundled with [design-studio](https://github.com/Aydin-codes/design-studio): design-studio works out the look with you, and the toolkit knows where to get the parts.

## From request to picks

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/request-to-picks-dark.png">
    <img src=".github/assets/request-to-picks-light.png" width="838" alt="A bar reads: Use the toolkit to, followed by what you need. SKILL.md sends the request to one of ten categories: Plan, Front end, Assets, Back end, Platforms, Print and PDF, Ship, Quality, Agent tools, Learn. The result: 1 to 3 picks, each with an official link, the license and how to install it.">
  </picture>
</p>

## How it works

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/how-it-works-dark.png">
    <img src=".github/assets/how-it-works-light.png" width="760" alt="Diagram, How the toolkit works: four numbered stages on a winding path. 1. Read SKILL.md: stack for 12 kinds of project, 12 rules to follow, license rules, which page to open. 2. Open one page: fonts (2,073), front end (626), assets such as icons, photos and 3D (517), back end, deploy and print (520), agent tools and learning (510). 3. Pick 1 to 3: fits your stack, free first, license allows it, verified first, the AI can install it. 4. Check the work: screenshots at 375 and 1440 px, keyboard and contrast, speed on mobile, no placeholders or fake claims.">
  </picture>
</p>

## What's inside

| Page | What it covers | Entries |
|---|---|---|
| `SKILL.md` | Which stack to use for 12 kinds of project, 12 rules (tap targets, contrast, focus rings…), a quality checklist and license rules | Index |
| [Fonts](reference/fonts.md), [Google Fonts](reference/fonts-google.md), [Fontshare](reference/fonts-fontshare.md) | Free fonts by style, type-scale tools, the full Google Fonts and Fontshare lists | 2,073 |
| [Frameworks](reference/frameworks.md), [UI kits](reference/ui-kits.md), [Icons](reference/icons.md), [Motion](reference/motion.md), [3D](reference/3d.md), [Dataviz](reference/dataviz.md) | Frameworks, component libraries and registries, icon sets, animation, 3D tools, charts | 895 |
| [Photos and video](reference/photos-video.md), [Illustrations](reference/illustrations.md), [Public-domain art](reference/public-domain-art.md) | Free asset sources with their licenses | 248 |
| [Back ends](reference/back-ends.md), [Auth and payments](reference/auth-payments.md), [Deploy](reference/deploy.md), [PDF and print](reference/pdf-print.md) | Databases, auth, hosting, documents | 520 |
| [Agent tooling](reference/agent-tooling.md), [Learning](reference/learning.md) | MCP servers, agent tools, repos to learn from | 510 |

Counts are from `catalog/index.json` (4,246 entries in all; 3,142 verified). Some entries are still unverified.

<details>
<summary><b>A look inside <code>SKILL.md</code>: the stack it suggests for each kind of project</b></summary>

| Building | Front end | Back end / data | Host |
| --- | --- | --- | --- |
| Landing page / portfolio | Astro (or Next.js) + Tailwind | none, or Tally/Formspree form | Vercel / Netlify / Cloudflare Pages |
| SaaS / web app with accounts | Next.js + TypeScript + Tailwind + shadcn/ui | Supabase + Stripe | Vercel |
| Online store | Shopify (or Next.js + Shopify Storefront API) | Shopify | Shopify / Vercel |
| Mobile app | Expo + React Native + TypeScript | Supabase or Firebase | EAS Build → App Store / Google Play |
| Browser game | Phaser (2D) or Three.js/R3F + Rapier (3D) | Colyseus / Socket.IO / Convex | Cloudflare Pages / itch.io |
| Printed document / PDF | Typst, or HTML + Paged.js | data files (CSV, JSON) | PDF file |

The full table in [`SKILL.md`](SKILL.md) has 12 rows, plus a column for look and motion.

</details>

## Install

**Any agent that supports skills:**
```
npx skills add Aydin-codes/toolkit
```

<details>
<summary><b>By hand</b></summary>

| Tool | Where |
| --- | --- |
| Claude Code | `git clone https://github.com/Aydin-codes/toolkit ~/.claude/skills/toolkit` |
| Codex | `git clone https://github.com/Aydin-codes/toolkit ~/.agents/skills/toolkit` |
| Claude app | Download the repo as a zip, then Customize → Skills → Upload a skill |

If you use [design-studio](https://github.com/Aydin-codes/design-studio), you already have it: the plugin ships with a copy.

</details>

## Use

Mention it, or just ask for something it covers:

```text
Use the toolkit to pick fonts for an AI startup's landing page.
Use the toolkit to choose a stack for a small booking site, then run the quality gate.
Use the toolkit to find free fonts and a type scale for a printed report.
```

The AI says which stack it picked and why, lists the parts it needs and where each one comes from, then builds and runs the checklist.

## How entries are kept honest

Every entry needs a link, a search term (in case the link breaks), a license, a cost (free, freemium or paid) and a `verified` flag. New entries start unverified. A script (`scripts/gate.py`) marks one verified only when its link works, its license is backed by evidence (the GitHub or npm license, or a licence or terms page), and code is not archived, has commits in the last 12 months and has at least 100 stars or 500 weekly npm downloads. An unclear license is never verified.

<p align="center"><img src=".github/assets/link-check.png" width="640" alt="Terminal output of the old python scripts/check_links.py: the first seven links (the CI badge, agentskills.io, three shields.io badges, the toolkit map page and the design-studio repo) marked ok 200, ending with 388 ok, 0 broken."></p>
<p align="center"><sub>The link check, run on 27 Nov 2026. A GitHub workflow runs it again every Monday and opens an issue if anything breaks.</sub></p>

<details>
<summary><b>How the pages are built</b></summary>

The pages in `reference/` are generated. Each entry lives in a YAML file in `catalog/` and becomes one line on its page:

```yaml
- name: Fontsource
  url: https://fontsource.org
  branch: fonts
  subcategory: Font sources
  license: per font, mostly OFL
  cost: free
  install: npm i @fontsource/<font>
  search: Fontsource npm fonts
  verified: false
  note: You want to self-host Google and other open fonts as npm packages
```

```
toolkit/
├── SKILL.md                  the index: stacks, rules, which page to open, quality checklist
├── reference/                generated pages, one per topic (don't edit by hand)
├── catalog/                  the source: catalog/<branch>.yaml, one file per page (see SCHEMA.md)
├── scripts/build.py          catalog → reference pages; --check for CI
├── scripts/validate.py       schema, duplicates, licences; --links checks every link
├── scripts/pipeline.py       enrich, gate and merge new entries from catalog/_inbox/
└── .github/                  CI, weekly link check, issue forms
```

</details>

## Built with

| Icon | Name | What it does here |
|:-:|---|---|
| <img src=".github/assets/logos/yaml.svg" alt="" width="28"> | YAML | Every entry lives in a small YAML file in `catalog/` |
| <img width="28" height="28" alt="image" src="https://github.com/user-attachments/assets/b0d636a0-7753-427e-8bbc-546f1cc4a923" /> | [Python](https://www.python.org) | Builds the pages from the catalog, validates it and checks every link |
| <img src=".github/assets/logos/githubactions.svg" alt="" width="28"> | [GitHub Actions](https://github.com/features/actions) | Checks the skill and the catalog on every push, and the links every Monday |
| <img src=".github/assets/icons/open-file-folder.png" alt="" width="28"> | [Agent Skills](https://agentskills.io) | The open `SKILL.md` format, so any AI tool that supports skills can load it |

## Current limits

- 1,104 of 4,246 entries are still unverified (a few hundred have an unclear license). Treat those as leads and check the source first.
- Entries were harvested from awesome lists and checked by script. `install` commands are not tested, and some `SKILL.md` rows are still marked coming soon.
- Licenses change. Check anything you'll sell or ship against the source before relying on it.

## Add a tool

Know a free font, icon set, library or asset source that belongs here? Open a [Suggest a tool](https://github.com/Aydin-codes/toolkit/issues/new/choose) issue with the link and one line on when you'd pick it. To edit the catalog yourself, see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Code (`scripts/`, `.github/`) is Apache-2.0 ([LICENSE](LICENSE)). Content (`catalog/`, `reference/`, `SKILL.md` and the docs) is CC BY 4.0 ([LICENSE-CONTENT](LICENSE-CONTENT)): use it freely, but credit "toolkit by Aydin H" with a link, and say if you changed it. Copies and forks keep the [NOTICE](NOTICE). Every tool, font and asset the catalog links to keeps its own license.

<sub>Icons from Microsoft <a href="https://github.com/microsoft/fluentui-emoji">Fluent Emoji</a> (MIT) and <a href="https://simpleicons.org">Simple Icons</a> (CC0).</sub>
