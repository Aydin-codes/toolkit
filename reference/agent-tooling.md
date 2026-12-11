# Agent tooling and MCP servers

<!-- Generated from catalog/agent-tooling.yaml. Edit the YAML, then run: python scripts/build.py -->

MCP servers, skills and docs for coding agents.

★ = pick first. Within a group: free, then freemium, then paid.

## Docs for agents

- ★ [Context7](https://github.com/upstash/context7) (search: Context7 MCP up-to-date code docs): The agent needs current, version-specific docs and code examples for a library instead of its training data. Free. License: MIT (MCP server); the API backend and crawler are closed. Install: `npx ctx7 setup, or remote https://mcp.context7.com/mcp (API key recommended for higher limits)`. (65.6k stars, 964.2k npm/week, last commit 2026-11)

## MCP servers

- ★ [MCP TypeScript SDK](https://modelcontextprotocol.io) (search: Model Context Protocol TypeScript SDK): You want to build an MCP server or client in TypeScript with the official SDK. Free. License: MIT. Install: `npm i @modelcontextprotocol/sdk`. (13.8k stars, last commit 2026-11)
- [FastMCP](https://gofastmcp.com) (search: FastMCP Python MCP framework): You want a higher-level Python framework with less boilerplate than the official SDK. Free. License: Apache-2.0. Install: `uv add fastmcp`. (28.8k stars, last commit 2026-11)
- [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) (search: MCP Inspector debug MCP servers): You need to test and debug an MCP server in a browser, CLI or terminal UI. Free. License: see LICENSE in repo (npm says "SEE LICENSE IN LICENSE"). **Licence unclear; check before use.** Install: `npx @modelcontextprotocol/inspector`. (11.4k stars, last commit 2026-11) *(unverified)*
- [MCP Python SDK](https://py.sdk.modelcontextprotocol.io/) (search: Model Context Protocol Python SDK): Your server is in Python and you want the official SDK. Free. License: MIT. Install: `pip install mcp`. (25k stars, last commit 2026-11)
- [MCP reference servers](https://github.com/modelcontextprotocol/servers) (search: modelcontextprotocol servers reference implementations): You want working example servers to copy patterns from or run as-is. Free. License: see LICENSE in repo (npm says "SEE LICENSE IN LICENSE"). **Licence unclear; check before use.** Install: `npx -y @modelcontextprotocol/server-filesystem <dir>`. (92.3k stars, last commit 2026-11) *(unverified)*

## MCP servers and connectors

- [awesome-mcp-servers (punkpeye)](https://github.com/punkpeye/awesome-mcp-servers) (search: punkpeye awesome-mcp-servers): Web directory at https://glama.ai/mcp/servers. Free. License: MIT. (98.6k stars, last commit 2026-11)
- [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) (search: ChromeDevTools chrome-devtools-mcp): You want the agent to read console, network and performance traces from Chrome while debugging. Free. License: Apache-2.0. Install: `npx chrome-devtools-mcp@latest`. (59.6k stars, 2886.4k npm/week, last commit 2026-11)
- [GitHub MCP Server](https://github.com/github/github-mcp-server) (search: github-mcp-server official GitHub MCP): The agent needs to read and act on GitHub issues, pull requests, code and Actions. Free. License: MIT. Install: `remote https://api.githubcopilot.com/mcp/ or local Docker image with GITHUB_PERSONAL_ACCESS_TOKEN`. (34.8k stars, last commit 2026-11)
- [Next.js DevTools MCP](https://github.com/vercel/next-devtools-mcp) (search: vercel next-devtools-mcp): You build with Next.js and want the agent to read the dev server's errors and Next.js docs. Free. License: MIT. Install: `npx next-devtools-mcp@latest`. (835 stars, 175.5k npm/week, last commit 2026-09)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp) (search: microsoft playwright-mcp browser automation MCP): The agent needs to open, click through and check a real browser page through the accessibility tree. Free. License: Apache-2.0. Install: `claude mcp add playwright npx @playwright/mcp@latest`. (40.2k stars, 9696.3k npm/week, last commit 2026-11)
- [Sentry MCP](https://github.com/getsentry/sentry-mcp) (search: getsentry sentry-mcp): The agent should read production errors and issues from Sentry while fixing bugs npm package metadata points to getsentry/toolkit; GitHub page is getsentry/sentry-mcp. Free. License: FSL-1.1-ALv2 (source-available, becomes Apache-2.0 later). **Install only; never copy its files or code into another repo.** Install: `remote https://mcp.sentry.dev/mcp, or npx @sentry/mcp-server@latest --access-token=<token>`. (976 stars, 231.3k npm/week, last commit 2026-11)
- [shadcn MCP server](https://ui.shadcn.com/docs/mcp) (search: shadcn MCP server registry): You want the agent to browse, search and install components from shadcn and other registries set in components.json. Free. License: MIT. Install: `npx shadcn@latest mcp init --client claude`. (129.3k stars, 17931.4k npm/week, last commit 2026-11)
- [Supabase MCP Server](https://github.com/supabase/mcp) (search: Supabase MCP server mcp.supabase.com): The agent needs to manage tables, read config and query data in a Supabase project older links point to supabase-community/supabase-mcp. Free. License: Apache-2.0. Install: `remote https://mcp.supabase.com/mcp (OAuth login)`. (3k stars, 225.5k npm/week, last commit 2026-11)
- [Figma MCP server](https://github.com/figma/mcp-server-guide) (search: Figma MCP server Dev Mode guide): Full use needs a Dev or Full seat on a paid plan. Free option: export design tokens and screenshots by hand. Paid. License: Figma Developer Terms (not open source); free Starter use limited to 6 tool calls a month. **Install only; never copy its files or code into another repo.** Install: `claude mcp add --transport http figma https://mcp.figma.com/mcp`. (2.2k stars, last commit 2026-11)

## Skills

- [Agent Skills specification](https://agentskills.io) (search: Agent Skills open standard SKILL.md specification): You write a SKILL.md and need the exact format rules, best practices and the list of clients that load skills. Free. License: Apache-2.0 (code), CC-BY-4.0 (docs). **Install only; never copy its files or code into another repo.** Install: `read https://agentskills.io/specification.md`. (27.7k stars, last commit 2026-11)
- [skills-ref](https://github.com/agentskills/agentskills) (search: agentskills skills-ref validator): You want to check a skill folder against the spec before publishing it an npm package named skills-ref (MIT) exists but its metadata has no repository link; not confirmed to be the same tool. Free. License: Apache-2.0. Install: `from the skills-ref/ folder of agentskills/agentskills`. (27.7k stars, last commit 2026-11)
