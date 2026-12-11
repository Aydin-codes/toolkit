# Deploy

<!-- Generated from catalog/deploy.yaml. Edit the YAML, then run: python scripts/build.py -->

Hosting, CI, SEO and sharing.

★ = pick first. Within a group: free, then freemium, then paid.

## CI and automation

- [Changesets](https://changesets.dev) (search: Changesets versioning changelog monorepo): You publish npm packages (often a monorepo) and want versioning and changelogs from small change files. Free. License: MIT. Install: `npm i -D @changesets/cli`. (12.6k stars, last commit 2026-11)
- [gitlab-ci-local](https://github.com/firecow/gitlab-ci-local) (search: gitlab-ci-local run GitLab pipelines locally): You want to run .gitlab-ci.yml jobs on your machine before pushing. Free. License: MIT. Install: `npm i -g gitlab-ci-local`. (4.2k stars, last commit 2026-11)
- [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci) (search: Lighthouse CI performance budgets): You want Lighthouse scores checked on every PR and fail the build when they drop. Free. License: Apache-2.0. Install: `npm i -D @lhci/cli`. (7.2k stars, last commit 2026-11)
- [release-please](https://github.com/googleapis/release-please) (search: release-please conventional commits release PR): You use conventional commits and want a release PR that bumps versions and writes the changelog. Free. License: Apache-2.0. Install: `googleapis/release-please-action in GitHub Actions, or npm i -g release-please`. (7.8k stars, last commit 2026-11)
- [Renovate](https://docs.renovatebot.com/) (search: Renovate dependency update bot): You want automatic dependency update PRs with grouping and schedules, on GitHub, GitLab or others Hosted app: https://docs.renovatebot.com/mend-hosted/overview/ (Community tier is free). Free. License: AGPL-3.0-only. **Install only; never copy its files or code into another repo.** Install: `Mend Renovate GitHub app (free), or npx renovate`. (23.3k stars, last commit 2026-11)
- [semantic-release](https://github.com/semantic-release/semantic-release) (search: semantic-release automated versioning): You want fully automatic version bumps and publishing on every merge, with no release PR. Free. License: MIT. Install: `npm i -D semantic-release`. (24.2k stars, last commit 2026-11)

## Hosting

- ★ [Vercel](https://vercel.com) (search: Vercel hosting Hobby plan): You deploy a Next.js or other frontend app and want git push deploys with preview URLs Hobby is $0 with hard caps (1M function invocations, 100 GB transfer, 1 seat a month) and no paid overage; see https://vercel.com/docs/limits/fair-use-guidelines and https://vercel.com/legal/terms. Paid. License: free tier (Hobby), then paid; CLI is Apache-2.0. **Install only; never copy its files or code into another repo.** Install: `npm i -g vercel`. (16.7k stars, last commit 2026-11)
- [Cloudflare Pages](https://developers.cloudflare.com/pages/) (search: Cloudflare Pages static hosting): You want static or full-stack hosting on Cloudflare's network with a generous free tier Free tier limits not checked yet; Cloudflare's own pricing page needed for license_url. Paid. License: free tier, then paid; Wrangler CLI is MIT OR Apache-2.0. **Install only; never copy its files or code into another repo.** Install: `npm i -D wrangler`. (4.8k stars, last commit 2026-11)
- [Cloudflare Workers](https://developers.cloudflare.com/workers/) (search: Cloudflare Workers serverless): You need small serverless functions or APIs that run at the edge Free tier limits not checked yet. Paid. License: free tier, then paid; Wrangler CLI is MIT OR Apache-2.0. **Install only; never copy its files or code into another repo.** Install: `npm i -D wrangler`. (4.8k stars, last commit 2026-11)
- [Netlify CLI](https://github.com/netlify/cli) (search: Netlify hosting netlify-cli): You host a static site or Jamstack app on Netlify and want to deploy from the terminal Pricing page URL not checked yet. Paid. License: MIT (CLI); Netlify hosting has a free tier, then paid. **Install only; never copy its files or code into another repo.** Install: `npm i -g netlify-cli`. (1.9k stars, last commit 2026-11)

## SEO and sharing

- [next-seo](https://github.com/garmeeh/next-seo) (search: next-seo meta tags JSON-LD Next.js): You want meta tags and JSON-LD structured data components for Next.js. Free. License: MIT. Install: `npm i next-seo`. (8.5k stars, last commit 2026-07)
- [next-sitemap](https://github.com/iamvishnusankar/next-sitemap) (search: next-sitemap sitemap robots.txt Next.js): You want sitemap.xml and robots.txt generated at build time for a Next.js site Next.js App Router also has a built-in sitemap file convention. Free. License: MIT. Install: `npm i -D next-sitemap`. (3.8k stars, last commit 2026-05)
- [Satori](https://github.com/vercel/satori) (search: vercel satori HTML to SVG OG image): You want to render Open Graph images from JSX/HTML to SVG in any JS runtime. Free. License: MPL-2.0. **Install only; never copy its files or code into another repo.** Install: `npm i satori`. (14.2k stars, 7951.4k npm/week, last commit 2026-11)
- [schema-dts](https://opensource.google/projects/schema-dts) (search: schema-dts TypeScript schema.org JSON-LD types): You write schema.org JSON-LD by hand in TypeScript and want it type-checked. Free. License: Apache-2.0. Install: `npm i -D schema-dts`. (1.3k stars, last commit 2026-11)
