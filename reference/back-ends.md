# Back ends

<!-- Generated from catalog/back-ends.yaml. Edit the YAML, then run: python scripts/build.py -->

Databases, hosting back ends, storage, email, search, analytics and monitoring.

★ = pick first. Within a group: free, then freemium, then paid.

## Analytics

- ★ [Plausible](https://plausible.io) (search: Plausible privacy-friendly analytics): You want simple, cookie-free page analytics Cloud from $9/month with a 30-day free trial; self-hosted Community Edition is free (https://plausible.io/self-hosted-web-analytics). Paid. License: AGPL-3.0 (Community Edition); tracker MIT; cloud is paid. **Install only; never copy its files or code into another repo.** Install: `script tag, or npm i @plausible-analytics/tracker; self-host with https://github.com/plausible/community-edition/`. (30k stars, last commit 2026-11)
- [Vercel Web Analytics](https://vercel.com/docs/analytics) (search: Vercel Web Analytics): Your site is already on Vercel and you want page views with no extra service Hobby plan includes 50K events a month. Paid. License: free tier, then paid. **Install only; never copy its files or code into another repo.** Install: `npm i @vercel/analytics`.

## Error tracking and monitoring

- [Uptime Kuma](https://github.com/louislam/uptime-kuma) (search: Uptime Kuma self-hosted uptime monitor): You want a self-hosted uptime monitor and status page Demo (data wiped after 10 minutes): https://demo.kuma.pet/start-demo. Free. License: MIT. Install: `docker run -d --restart=always -p 3001:3001 -v uptime-kuma:/app/data --name uptime-kuma louislam/uptime-kuma:2`. (95k stars, last commit 2026-11)
- ★ [Sentry](https://github.com/getsentry/sentry-javascript) (search: Sentry error tracking free tier): You want error reports with stack traces from the browser and server Free tier limits and pricing page not checked yet. Paid. License: free tier, then paid; JS SDK is MIT. **Install only; never copy its files or code into another repo.** Install: `npm i @sentry/browser (or @sentry/nextjs, npx @sentry/wizard)`. (8.8k stars, last commit 2026-11)
- [Vercel Observability](https://vercel.com/products/observability) (search: Vercel Observability logs traces): Your app is on Vercel and you want function logs and traces without another service Hobby keeps runtime logs for 1 day and traces for 3 days. Paid. License: free tier, then paid. **Install only; never copy its files or code into another repo.**
