# Deploy

<!-- Generated from catalog/deploy.yaml. Edit the YAML, then run: python scripts/build.py -->

Hosting, CI, SEO and sharing.

★ = pick first. Within a group: free, then freemium, then paid.

## CI

- [Buildbot](https://www.buildbot.net) (search: Buildbot Python CI framework): Python framework for building custom CI pipelines on your own workers. Free. License: GPL-2.0. **Install only; never copy its files or code into another repo.** Install: `pip install buildbot`. (5.5k stars, last commit 2026-12)
- [Concourse](https://concourse-ci.org) (search: Concourse CI pipelines): Container-based CI/CD system with pipelines defined in YAML. Free. License: Apache-2.0. (7.9k stars, last commit 2026-12)
- [Gitea Actions](https://gitea.com) (search: Gitea Actions CI runner): GitHub Actions compatible workflows built into the self-hosted Gitea forge. Free. License: MIT. (59.6k stars, last commit 2026-12)
- [Tekton](https://tekton.dev) (search: Tekton pipelines Kubernetes CI/CD): Kubernetes-native CI/CD building blocks defined as custom resources. Free. License: Apache-2.0. (9.1k stars, last commit 2026-12)

## CI and automation

- [act](https://nektosact.com) (search: act run GitHub Actions locally): Run GitHub Actions workflows locally in Docker. Free. License: MIT. Install: `brew install act`. Stack: docker. (72.9k stars, last commit 2026-12)
- [Changesets](https://changesets.dev) (search: Changesets versioning changelog monorepo): You publish npm packages (often a monorepo) and want versioning and changelogs from small change files. Free. License: MIT. Install: `npm i -D @changesets/cli`. (12.6k stars, last commit 2026-11)
- [Dagger](https://dagger.io) (search: Dagger CI pipelines as code): Write pipelines in code that run the same locally and in CI. Free. License: Apache-2.0. Install: `curl -fsSL https://dl.dagger.io/dagger/install.sh | sh`. Stack: go, typescript, python. (16.7k stars, last commit 2026-12)
- [Earthly](https://earthly.dev) (search: Earthly build): Containerised builds with Dockerfile-like syntax; check maintenance status before adopting. Free. License: MPL-2.0. **Install only; never copy its files or code into another repo.** Install: `brew install earthly`. Stack: docker. (12.1k stars, last commit 2026-10)
- [Forgejo](https://forgejo.org) (search: Forgejo git forge): Community Gitea fork with built-in Actions CI. Free. License: GPL-3.0. **Install only; never copy its files or code into another repo.** Install: `docker or binary`. Stack: go. *(unverified)*
- [gitlab-ci-local](https://github.com/firecow/gitlab-ci-local) (search: gitlab-ci-local run GitLab pipelines locally): You want to run .gitlab-ci.yml jobs on your machine before pushing. Free. License: MIT. Install: `npm i -g gitlab-ci-local`. (4.2k stars, last commit 2026-11)
- [Jenkins](https://www.jenkins.io) (search: Jenkins CI): Long-standing self-hosted automation server with many plugins. Free. License: MIT. Install: `docker run jenkins/jenkins:lts`. Stack: java. (26.9k stars, last commit 2026-12)
- [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci) (search: Lighthouse CI performance budgets): You want Lighthouse scores checked on every PR and fail the build when they drop. Free. License: Apache-2.0. Install: `npm i -D @lhci/cli`. (7.2k stars, last commit 2026-11)
- [release-please](https://github.com/googleapis/release-please) (search: release-please conventional commits release PR): You use conventional commits and want a release PR that bumps versions and writes the changelog. Free. License: Apache-2.0. Install: `googleapis/release-please-action in GitHub Actions, or npm i -g release-please`. (7.8k stars, last commit 2026-11)
- [Renovate](https://docs.renovatebot.com/) (search: Renovate dependency update bot): You want automatic dependency update PRs with grouping and schedules, on GitHub, GitLab or others Hosted app: https://docs.renovatebot.com/mend-hosted/overview/ (Community tier is free). Free. License: AGPL-3.0-only. **Install only; never copy its files or code into another repo.** Install: `Mend Renovate GitHub app (free), or npx renovate`. (23.3k stars, last commit 2026-11)
- [semantic-release](https://github.com/semantic-release/semantic-release) (search: semantic-release automated versioning): You want fully automatic version bumps and publishing on every merge, with no release PR. Free. License: MIT. Install: `npm i -D semantic-release`. (24.2k stars, last commit 2026-11)
- [Woodpecker CI](https://woodpecker-ci.org) (search: Woodpecker CI): Self-hosted container-based CI. Free. License: Apache-2.0. Install: `docker compose`. Stack: docker, yaml. (8.4k stars, last commit 2026-12)
- [Buildkite](https://buildkite.com) (search: Buildkite CI): Hosted pipeline control with your own build agents; free personal plan. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `install buildkite-agent`. Stack: yaml.
- [CircleCI](https://circleci.com) (search: CircleCI): Hosted CI with a free monthly credit allowance. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `add .circleci/config.yml`. Stack: yaml.
- [Codemagic](https://codemagic.io) (search: Codemagic mobile CI): CI/CD for mobile apps with free build minutes. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `add codemagic.yaml`. Stack: flutter, react-native, ios, android.
- [GitHub Actions](https://github.com/features/actions) (search: GitHub Actions): CI/CD built into GitHub with free minutes for public repos. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `add .github/workflows/*.yml`. Stack: yaml. *(unverified)*
- [Healthchecks](https://healthchecks.io) (search: Healthchecks cron monitoring): Cron job and scheduled task monitoring via ping URLs. Freemium. License: BSD-3-Clause. Install: `docker or hosted`. Stack: python. (10.6k stars, last commit 2026-12)
- [n8n](https://n8n.io) (search: n8n workflow automation): Self-hostable workflow automation; fair-code licence limits commercial resale. Freemium. License: Sustainable Use License 1.0 (plus separate Enterprise licence for .ee files). **Licence unclear; check before use.** Install: `npx n8n`. Stack: node. (213.8k stars, 126.7k npm/week, last commit 2026-12) *(unverified)*
- [Nx Cloud](https://nx.dev/ci) (search: Nx Cloud remote cache): Remote caching and distributed task execution for monorepos. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `npx nx connect`. Stack: monorepo, javascript.
- [GitLab CI/CD](https://about.gitlab.com/) (search: GitLab CI/CD pipelines): your code lives on GitLab and you want built-in pipelines Free tier compute minutes not checked yet. Paid. License: free tier, then paid. **Install only; never copy its files or code into another repo.** *(unverified)*

## Containers

- [Buildah](https://buildah.io) (search: Buildah OCI image build): Builds OCI images without a daemon. Free. License: Apache-2.0. (9.2k stars, last commit 2026-12)
- [BuildKit](https://github.com/moby/buildkit) (search: BuildKit Docker builder): Cache-efficient concurrent image builder behind docker build. Free. License: Apache-2.0. (10.5k stars, last commit 2026-12)
- [Cloud Native Buildpacks](https://buildpacks.io) (search: Cloud Native Buildpacks pack CLI): Build OCI images from source without writing a Dockerfile. Free. License: Apache-2.0. (3k stars, last commit 2026-12)
- [Colima](https://colima.run) (search: Colima container runtime macOS Linux): Run Docker or containerd in a lightweight VM on macOS and Linux. Free. License: MIT. Install: `brew install colima`. (32k stars, last commit 2026-10)
- [containerd](https://containerd.io) (search: containerd container runtime): Container runtime used under Docker and Kubernetes. Free. License: Apache-2.0. (21.6k stars, last commit 2026-12)
- [Harbor](https://goharbor.io) (search: Harbor container registry): Self-hosted container image registry with scanning and access control. Free. License: Apache-2.0. (30.2k stars, last commit 2026-12)
- [Nixpacks](https://nixpacks.com) (search: Nixpacks image builder): Auto-detects an app and builds an OCI image without a Dockerfile. Free. License: MIT. (3.6k stars, last commit 2026-10)
- [Rancher](https://rancher.com) (search: Rancher Kubernetes management): Web UI for managing many Kubernetes clusters. Free. License: Apache-2.0. (26.4k stars, last commit 2026-12)
- [Rancher Desktop](https://rancherdesktop.io) (search: Rancher Desktop containers Kubernetes): Desktop app with local Kubernetes and a Docker or containerd runtime. Free. License: Apache-2.0. (7.4k stars, last commit 2026-12)

## Containers and orchestration

- [Argo CD](https://argo-cd.readthedocs.io) (search: Argo CD GitOps): GitOps continuous delivery that syncs clusters to Git. Free. License: Apache-2.0. Install: `kubectl apply -n argocd -f install.yaml`. Stack: kubernetes. (24.8k stars, last commit 2026-12)
- [Dive](https://github.com/wagoodman/dive) (search: dive docker image layers): Explore Docker image layers and find wasted space. Free. License: MIT. Install: `brew install dive`. Stack: docker. (54.8k stars, last commit 2026-12)
- [Docker](https://www.docker.com) (search: Docker engine): Container runtime and tooling; Docker Desktop has paid tiers for larger companies. Free. License: Apache-2.0. Install: `Docker Engine package or Docker Desktop`. Stack: containers. (72.4k stars, last commit 2026-12)
- [Docker Compose](https://docs.docker.com/compose/) (search: Docker Compose): Define and run multi-container apps from one YAML file. Free. License: Apache-2.0. Install: `docker compose`. Stack: docker. (39.3k stars, last commit 2026-12)
- [Flux](https://fluxcd.io) (search: Flux CD GitOps): GitOps toolkit that keeps Kubernetes in sync with Git. Free. License: Apache-2.0. Install: `brew install fluxcd/tap/flux`. Stack: kubernetes. (8.8k stars, last commit 2026-12)
- [Hadolint](https://github.com/hadolint/hadolint) (search: hadolint Dockerfile linter): Dockerfile linter that also checks inline shell with ShellCheck. Free. License: GPL-3.0. **Install only; never copy its files or code into another repo.** Install: `brew install hadolint`. Stack: docker. (12.6k stars, last commit 2026-12)
- [Helm](https://helm.sh) (search: Helm Kubernetes package manager): Package manager and templating for Kubernetes manifests. Free. License: Apache-2.0. Install: `brew install helm`. Stack: kubernetes. (30.8k stars, last commit 2026-12)
- [K3s](https://k3s.io) (search: K3s lightweight Kubernetes): Single-binary lightweight Kubernetes for small servers and edge. Free. License: Apache-2.0. Install: `curl -sfL https://get.k3s.io | sh -`. Stack: kubernetes. (34.7k stars, last commit 2026-12)
- [k9s](https://k9scli.io) (search: k9s Kubernetes terminal UI): Terminal UI to browse and manage Kubernetes resources. Free. License: Apache-2.0. Install: `brew install k9s`. Stack: kubernetes. (35.3k stars, last commit 2026-12)
- [kind](https://kind.sigs.k8s.io) (search: kind Kubernetes in Docker): Local Kubernetes clusters using Docker containers as nodes. Free. License: Apache-2.0. Install: `go install sigs.k8s.io/kind@latest`. Stack: kubernetes, docker. (15.7k stars, last commit 2026-12)
- [Kubernetes](https://kubernetes.io) (search: Kubernetes): Standard container orchestrator for clusters. Free. License: Apache-2.0. Install: `kubectl`. Stack: containers. (128.9k stars, last commit 2026-12)
- [Lazydocker](https://github.com/jesseduffield/lazydocker) (search: lazydocker terminal UI): Terminal UI for containers. Free. License: MIT. Install: `brew install lazydocker`. Stack: docker. (53.6k stars, last commit 2026-11)
- [Minikube](https://minikube.sigs.k8s.io) (search: minikube local Kubernetes): Run a local single-node Kubernetes cluster for development. Free. License: Apache-2.0. Install: `brew install minikube`. Stack: kubernetes. (32.3k stars, last commit 2026-12)
- [Nomad](https://www.nomadproject.io) (search: HashiCorp Nomad): Simple scheduler for containers and plain binaries; source-available licence. Free. License: BUSL-1.1. **Install only; never copy its files or code into another repo.** Get it: download binary. Stack: containers, vm. (17.2k stars, last commit 2026-12)
- [Podman](https://podman.io) (search: Podman containers): Daemonless rootless container engine with a Docker-compatible CLI. Free. License: Apache-2.0. Install: `dnf install podman`. Stack: containers. (33.5k stars, last commit 2026-12)
- [Trivy](https://trivy.dev) (search: Trivy vulnerability scanner): Scans images. Free. License: Apache-2.0. Install: `brew install trivy`. Stack: docker, kubernetes. (40.1k stars, last commit 2026-12)

## DNS

- [Cloudflare Tunnel](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/) (search: Cloudflare Tunnel cloudflared): Expose a local service to the internet without opening ports. Free. License: Apache-2.0. Install: `brew install cloudflared`. Stack: networking. (17k stars, last commit 2026-12)
- [deSEC](https://desec.io) (search: deSEC free DNS hosting): Free non-profit DNS hosting with DNSSEC and an API. Free. License: MIT. Install: `register at desec.io`. Stack: dns. (719 stars, last commit 2026-12)
- [DNSControl](https://docs.dnscontrol.org) (search: DNSControl): Manage DNS records from code across many providers. Free. License: MIT. Install: `brew install dnscontrol`. Stack: dns. (4k stars, last commit 2026-12)
- [Cloudflare](https://www.cloudflare.com) (search: Cloudflare DNS CDN): Free DNS. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `change nameservers`. Stack: dns, cdn.
- [Tailscale](https://tailscale.com) (search: Tailscale VPN): WireGuard mesh VPN to reach servers privately; free personal plan. Freemium. License: BSD-3-Clause. Install: `curl -fsSL https://tailscale.com/install.sh | sh`. Stack: networking. (40.7k stars, last commit 2026-12)
- [Bunny.net](https://bunny.net) (search: Bunny CDN): Low-cost pay-as-you-go CDN. Paid. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `create a pull zone`. Stack: cdn, storage.
- [Namecheap](https://www.namecheap.com) (search: Namecheap domains): Domain registrar with free WHOIS privacy. Paid. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `register a domain`. Stack: domains. *(unverified)*
- [Porkbun](https://porkbun.com) (search: Porkbun domain registrar): Low-price domain registrar with free WHOIS privacy and SSL. Paid. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `register a domain`. Stack: domains. *(unverified)*

## Hosting

- [Codeberg Pages](https://codeberg.page/) (search: Codeberg Pages static hosting): you want free static hosting from a Codeberg repo instead of GitHub. Free. License: free (non-profit service). **Licence unclear; check before use.** *(unverified)*
- ★ [Vercel](https://vercel.com) (search: Vercel hosting Hobby plan): You deploy a Next.js or other frontend app and want git push deploys with preview URLs Hobby is $0 with hard caps (1M function invocations, 100 GB transfer, 1 seat a month) and no paid overage; see https://vercel.com/docs/limits/fair-use-guidelines and https://vercel.com/legal/terms. Paid. License: free tier (Hobby), then paid; CLI is Apache-2.0. **Install only; never copy its files or code into another repo.** Install: `npm i -g vercel`. (16.7k stars, last commit 2026-11)
- [Cloudflare Pages](https://developers.cloudflare.com/pages/) (search: Cloudflare Pages static hosting): You want static or full-stack hosting on Cloudflare's network with a generous free tier Free tier limits not checked yet; Cloudflare's own pricing page needed for license_url. Paid. License: free tier, then paid; Wrangler CLI is MIT OR Apache-2.0. **Install only; never copy its files or code into another repo.** Install: `npm i -D wrangler`. (4.8k stars, last commit 2026-11)
- [Cloudflare Workers](https://developers.cloudflare.com/workers/) (search: Cloudflare Workers serverless): You need small serverless functions or APIs that run at the edge Free tier limits not checked yet. Paid. License: free tier, then paid; Wrangler CLI is MIT OR Apache-2.0. **Install only; never copy its files or code into another repo.** Install: `npm i -D wrangler`. (4.8k stars, last commit 2026-11)
- [Netlify CLI](https://github.com/netlify/cli) (search: Netlify hosting netlify-cli): You host a static site or Jamstack app on Netlify and want to deploy from the terminal Pricing page URL not checked yet. Paid. License: MIT (CLI); Netlify hosting has a free tier, then paid. **Install only; never copy its files or code into another repo.** Install: `npm i -g netlify-cli`. (1.9k stars, last commit 2026-11)
- [Railway CLI](https://github.com/railwayapp/cli) (search: Railway app hosting CLI): you need a backend, worker or database running next to your app without managing servers Pricing page not checked yet. Paid. License: ISC (CLI); Railway hosting is paid after a trial. **Install only; never copy its files or code into another repo.** Install: `npm i -g @railway/cli`. (634 stars, 447.1k npm/week, last commit 2026-12) *(unverified)*

## Infrastructure as code

- [Ansible](https://www.ansible.com) (search: Ansible automation): Agentless server configuration and deployment over SSH. Free. License: GPL-3.0. **Install only; never copy its files or code into another repo.** Install: `pip install ansible`. Stack: python, yaml. (71.8k stars, last commit 2026-12)
- [AWS CDK](https://aws.amazon.com/cdk/) (search: AWS CDK): Define AWS resources in code that compiles to CloudFormation. Free. License: Apache-2.0. Install: `npm i -g aws-cdk`. Stack: typescript, python, aws. (13k stars, 8192.8k npm/week, last commit 2026-12)
- [Checkov](https://www.checkov.io) (search: Checkov IaC scanner): Static security scanning of Terraform. Free. License: Apache-2.0. Install: `pip install checkov`. Stack: terraform, kubernetes. (9.2k stars, last commit 2026-12)
- [OpenTofu](https://opentofu.org) (search: OpenTofu Terraform fork): Open source Terraform fork under the Linux Foundation. Free. License: MPL-2.0. **Install only; never copy its files or code into another repo.** Install: `brew install opentofu`. Stack: hcl. (31.2k stars, last commit 2026-12)
- [Terraform](https://www.terraform.io) (search: HashiCorp Terraform): Declarative infrastructure provisioning; source-available BUSL licence. Free. License: BUSL-1.1. **Install only; never copy its files or code into another repo.** Install: `brew install terraform`. Stack: hcl. (50.5k stars, last commit 2026-12)
- [Terragrunt](https://terragrunt.gruntwork.io) (search: Terragrunt): Wrapper that keeps Terraform configs DRY across environments. Free. License: MIT. Install: `brew install terragrunt`. Stack: terraform, opentofu. (10k stars, last commit 2026-12)
- [tflint](https://github.com/terraform-linters/tflint) (search: tflint Terraform linter): Linter that finds errors and bad practices in Terraform code. Free. License: MPL-2.0. **Install only; never copy its files or code into another repo.** Install: `brew install tflint`. Stack: terraform. (5.9k stars, last commit 2026-12)
- [Pulumi](https://www.pulumi.com) (search: Pulumi infrastructure as code): Infrastructure as code in general-purpose languages; hosted state has a free tier. Freemium. License: Apache-2.0. Install: `brew install pulumi`. Stack: typescript, python, go. (26k stars, last commit 2026-12)
- [Spacelift](https://spacelift.io) (search: Spacelift IaC platform): Hosted CI/CD for infrastructure code with a free tier. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `connect a Git repo`. Stack: terraform, opentofu, pulumi. *(unverified)*

## Preview and release

- [pkg.pr.new](https://github.com/stackblitz-labs/pkg.pr.new) (search: pkg.pr.new continuous releases): Installable preview builds of npm packages from pull requests. Free. License: MIT. Install: `npx pkg-pr-new publish`. Stack: npm. (1.9k stars, last commit 2026-11)
- [release-it](https://github.com/release-it/release-it) (search: release-it): Bump versions. Free. License: MIT. Install: `npm i -D release-it`. Stack: javascript. (9.1k stars, 1058.8k npm/week, last commit 2026-12)
- [GoReleaser](https://goreleaser.com) (search: GoReleaser): Build and publish Go binaries. Freemium. License: MIT. Install: `brew install goreleaser`. Stack: go. (16.2k stars, last commit 2026-12)

## Self-hosted PaaS

- [CapRover](https://caprover.com) (search: CapRover PaaS): Docker Swarm based PaaS with a web UI and one-click apps. Free. License: Apache-2.0. Install: `npm i -g caprover`. Stack: docker. (15.2k stars, 11.3k npm/week, last commit 2026-12)
- [Coolify](https://coolify.io) (search: Coolify self-hosted PaaS): Self-hosted Heroku and Netlify alternative with Git deploys and databases. Free. License: Apache-2.0. Install: `curl -fsSL https://cdn.coollabs.io/coolify/install.sh | bash`. Stack: docker. (68.2k stars, last commit 2026-12)
- [Dockge](https://dockge.kuma.pet) (search: Dockge compose manager): Web manager for docker compose stacks from the Uptime Kuma author. Free. License: MIT. Install: `docker compose up -d`. Stack: docker. (25k stars, last commit 2026-10)
- [Dokku](https://dokku.com) (search: Dokku PaaS): Small Heroku-style PaaS on one server using git push. Free. License: MIT. Install: `install script on Ubuntu or Debian`. Stack: docker, buildpacks. (32.3k stars, last commit 2026-12)
- [Dokploy](https://dokploy.com) (search: Dokploy self-hosted): Self-hosted PaaS for apps and databases with Docker Compose support. Free. License: Apache-2.0. Install: `curl -sSL https://dokploy.com/install.sh | sh`. Stack: docker. (39k stars, last commit 2026-12)
- [Kamal](https://kamal-deploy.org) (search: Kamal deploy Docker): Deploys containerised apps to plain servers over SSH with zero downtime. Free. License: MIT. Install: `gem install kamal`. Stack: docker, ruby. (14.8k stars, last commit 2026-12)
- [Cloudron](https://www.cloudron.io) (search: Cloudron self-hosting platform): Server platform for installing and updating self-hosted apps. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `install script on Ubuntu`. Stack: docker.
- [Easypanel](https://easypanel.io) (search: Easypanel server control panel): Docker based server panel with templates; free for personal use. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `docker run easypanel/easypanel setup`. Stack: docker.
- [Portainer](https://www.portainer.io) (search: Portainer container management): Web UI to manage Docker. Freemium. License: Zlib. Install: `docker run -d -p 9443:9443 portainer/portainer-ce`. Stack: docker, kubernetes. (39k stars, last commit 2026-12)

## SEO and sharing

- [astro-seo](https://github.com/jonasmerlin/astro-seo) (search: astro-seo): Component for meta. Free. License: MIT. Install: `npm i astro-seo`. Stack: astro. (1.4k stars, 151.1k npm/week, last commit 2026-08)
- [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview) (search: Lighthouse audits): Audits performance. Free. License: Apache-2.0. Install: `npm i -g lighthouse`. Stack: web. (31.4k stars, last commit 2026-12)
- [next-seo](https://github.com/garmeeh/next-seo) (search: next-seo meta tags JSON-LD Next.js): You want meta tags and JSON-LD structured data components for Next.js. Free. License: MIT. Install: `npm i next-seo`. (8.5k stars, last commit 2026-07)
- [next-sitemap](https://github.com/iamvishnusankar/next-sitemap) (search: next-sitemap sitemap robots.txt Next.js): You want sitemap.xml and robots.txt generated at build time for a Next.js site Next.js App Router also has a built-in sitemap file convention. Free. License: MIT. Install: `npm i -D next-sitemap`. (3.8k stars, last commit 2026-05)
- [Nuxt SEO](https://nuxtseo.com) (search: Nuxt SEO module): Sitemap. Free. License: MIT. Install: `npx nuxi module add seo`. Stack: nuxt. (1.5k stars, 173.2k npm/week, last commit 2026-12)
- [Open Graph Protocol](https://ogp.me) (search: Open Graph protocol): Reference for the og meta tags used for link previews. Free. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `add og meta tags`. Stack: html. *(unverified)*
- [Rich Results Test](https://search.google.com/test/rich-results) (search: Google Rich Results Test): Checks whether a page's structured data is eligible for rich results. Free. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `paste a URL`. Stack: seo.
- [Satori](https://github.com/vercel/satori) (search: vercel satori HTML to SVG OG image): You want to render Open Graph images from JSX/HTML to SVG in any JS runtime. Free. License: MPL-2.0. **Install only; never copy its files or code into another repo.** Install: `npm i satori`. (14.2k stars, 7951.4k npm/week, last commit 2026-11)
- [schema-dts](https://opensource.google/projects/schema-dts) (search: schema-dts TypeScript schema.org JSON-LD types): You write schema.org JSON-LD by hand in TypeScript and want it type-checked. Free. License: Apache-2.0. Install: `npm i -D schema-dts`. (1.3k stars, last commit 2026-11)
- [Schema.org](https://schema.org) (search: Schema.org structured data): Vocabulary reference for JSON-LD structured data. Free. License: CC-BY-SA-3.0. **Install only; never copy its files or code into another repo.** Install: `add JSON-LD`. Stack: html. (6.3k stars, last commit 2026-12) *(unverified)*
- [Unhead](https://unhead.unjs.io) (search: Unhead head manager): Framework-agnostic manager for head tags and SEO meta. Free. License: MIT. Install: `npm i unhead`. Stack: vue, react, svelte. (1.3k stars, last commit 2026-12)
- [unlighthouse](https://unlighthouse.dev) (search: unlighthouse): Runs Lighthouse across every page of a site and reports in one view. Free. License: MIT. Install: `npx unlighthouse --site https://example.com`. Stack: lighthouse. (5k stars, 40.2k npm/week, last commit 2026-12)

## Serverless

- [Apache OpenWhisk](https://openwhisk.apache.org/) (search: Apache OpenWhisk serverless platform): Open source serverless platform that runs functions in response to events. Free. License: Apache-2.0. (6.8k stars, last commit 2026-11)
- [Fission](https://fission.io) (search: Fission serverless functions Kubernetes): Serverless functions on Kubernetes with fast cold starts. Free. License: Apache-2.0. (9k stars, last commit 2026-12)
- [Knative](https://knative.dev/docs/serving/) (search: Knative Serving serverless Kubernetes): Scale-to-zero serverless workloads on Kubernetes. Free. License: Apache-2.0. (6.1k stars, last commit 2026-12)
- [OpenFaaS](https://www.openfaas.com) (search: OpenFaaS serverless functions Kubernetes): Functions on Kubernetes; Community Edition has terms limiting commercial use. Freemium. License: OpenFaaS CE EULA (OpenFaaS contributions); MIT for third-party contributions. **Install only; never copy its files or code into another repo.** (26.3k stars, last commit 2026-10)
- [Railway](https://railway.com) (search: Railway app deploy platform): Hosted platform that builds and runs apps. Freemium. License: Proprietary service. **Install only; never copy its files or code into another repo.** *(unverified)*

## Serverless and edge

- [Deno](https://deno.com) (search: Deno runtime): TypeScript runtime with permissions and built-in tooling. Free. License: MIT. Install: `curl -fsSL https://deno.land/install.sh | sh`. Stack: typescript. (109.2k stars, last commit 2026-12)
- [Nitro](https://nitro.build) (search: Nitro server engine deploy presets): Server toolkit with deploy presets for many hosts and runtimes. Free. License: MIT. Install: `npx giget nitro`. Stack: typescript. (11.6k stars, 4153.1k npm/week, last commit 2026-12)
- [OpenNext](https://opennext.js.org) (search: OpenNext Next.js AWS): Open adapter that runs Next.js on AWS Lambda and Cloudflare. Free. License: MIT. Install: `npx create-sst`. Stack: nextjs, aws. (5.1k stars, last commit 2026-12)
- [SST](https://sst.dev) (search: SST serverless framework): Define AWS and Cloudflare infrastructure in TypeScript with live dev. Free. License: MIT. Install: `npx sst init`. Stack: typescript, aws. (26.5k stars, 1975.7k npm/week, last commit 2026-11)
- [Wrangler](https://developers.cloudflare.com/workers/wrangler/) (search: Wrangler Cloudflare CLI): CLI to develop and deploy Workers. Free. License: MIT. Install: `npm i -D wrangler`. Stack: cloudflare, typescript. (4.8k stars, 54354.9k npm/week, last commit 2026-12) *(unverified)*
- [Netlify Functions](https://docs.netlify.com/build/functions/overview/) (search: Netlify Functions): Serverless functions deployed with a Netlify site. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `add files under netlify/functions`. Stack: node.
- [Serverless Framework](https://www.serverless.com) (search: Serverless Framework): YAML-driven deploys of functions; V4 needs a licence for larger companies. Freemium. License: MIT. Install: `npm i -g serverless`. Stack: node, aws. (46.9k stars, 1800.4k npm/week, last commit 2026-12) *(unverified)*
- [Supabase Edge Functions](https://supabase.com/edge-functions) (search: Supabase Edge Functions): Deno-based edge functions next to a Supabase database. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `supabase functions new`. Stack: deno, typescript. (116k stars, last commit 2026-12) *(unverified)*
- [Vercel Functions](https://vercel.com/docs/functions) (search: Vercel Functions): Serverless and edge functions deployed alongside a Vercel project. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `add files under api/ or app routes`. Stack: node, edge.

## SSL and reverse proxy

- [acme.sh](https://acme.sh) (search: acme.sh ACME client): Pure shell ACME client with many DNS provider plugins. Free. License: GPL-3.0. **Install only; never copy its files or code into another repo.** Install: `curl https://get.acme.sh | sh`. Stack: shell. (48k stars, last commit 2026-12)
- [Caddy](https://caddyserver.com) (search: Caddy web server): Web server and reverse proxy with automatic HTTPS. Free. License: Apache-2.0. Install: `brew install caddy`. Stack: go. (80.2k stars, last commit 2026-12)
- [Certbot](https://certbot.eff.org) (search: Certbot): EFF ACME client for issuing and renewing Let's Encrypt certificates. Free. License: Apache-2.0. Install: `snap install --classic certbot`. Stack: ssl, nginx, apache. (33.4k stars, last commit 2026-12) *(unverified)*
- [Let's Encrypt](https://letsencrypt.org) (search: Let's Encrypt free certificates): Free automated TLS certificates from a non-profit CA. Free. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `use certbot or an ACME client`. Stack: ssl. *(unverified)*
- [mkcert](https://github.com/FiloSottile/mkcert) (search: mkcert local certificates): Locally trusted HTTPS certificates for development. Free. License: BSD-3-Clause. Install: `brew install mkcert`. Stack: dev. (60.1k stars, last commit 2024-08) *(unverified)*
- [Nginx Proxy Manager](https://nginxproxymanager.com) (search: Nginx Proxy Manager): Web UI for nginx proxy hosts with Let's Encrypt. Free. License: MIT. Install: `docker compose up -d`. Stack: docker, nginx. (35k stars, last commit 2026-12)
- [Traefik](https://traefik.io/traefik/) (search: Traefik proxy): Reverse proxy that configures itself from Docker and Kubernetes labels. Free. License: MIT. Install: `docker run traefik`. Stack: docker, kubernetes. (66.1k stars, last commit 2026-12)

## Static and frontend hosting

- [GitHub Pages](https://pages.github.com) (search: GitHub Pages static hosting): Free static hosting from a GitHub repository with custom domains. Free. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `push to a branch or use Actions`. Stack: static.
- [Azure Static Web Apps](https://azure.microsoft.com/products/app-service/static) (search: Azure Static Web Apps): Static front end plus managed API with a free plan. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `az staticwebapp create`. Stack: static, azure.
- [Deno Deploy](https://deno.com/deploy) (search: Deno Deploy edge hosting): Edge hosting for JavaScript and TypeScript apps from Deno. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `deno deploy`. Stack: deno, typescript.
- [Firebase Hosting](https://firebase.google.com/docs/hosting) (search: Firebase Hosting): Static and SPA hosting on Google CDN with preview channels. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `npm i -g firebase-tools`. Stack: static, spa. (5695.9k npm/week) *(unverified)*
- [Fly.io](https://fly.io) (search: Fly.io deploy apps): Runs containers as Firecracker VMs in many regions; the flyctl CLI is open source. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `curl -L https://fly.io/install.sh | sh`. Stack: docker. (1.7k stars, last commit 2026-12) *(unverified)*
- [Google App Engine](https://cloud.google.com/appengine) (search: Google App Engine): Managed PaaS on Google Cloud with daily free quota. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `gcloud app deploy`. Stack: python, node, go.
- [Koyeb](https://www.koyeb.com) (search: Koyeb serverless platform): Serverless container platform with a free instance. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `connect a Git repo or Docker image`. Stack: docker.
- [Netlify](https://www.netlify.com) (search: Netlify hosting): Git-based static and frontend hosting with functions and deploy previews. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `npm i -g netlify-cli`. Stack: static, jamstack.
- [Render](https://render.com) (search: Render cloud hosting): PaaS for web services. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `connect a Git repo`. Stack: node, python, docker.
- [Surge](https://surge.sh) (search: Surge static hosting CLI): Publish a folder to a URL with one CLI command. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `npm i -g surge`. Stack: static. (3.1k stars, last commit 2026-12) *(unverified)*
- [Zeabur](https://zeabur.com) (search: Zeabur deploy): Deploy from Git with automatic framework detection. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `connect a Git repo`. Stack: node, docker. *(unverified)*
- [Zoho Catalyst](https://catalyst.zoho.com) (search: Catalyst by Zoho): Full-stack serverless platform with a free tier. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `npm i -g zcatalyst-cli`. Stack: node, java.
- [Heroku](https://www.heroku.com) (search: Heroku PaaS): Original buildpack PaaS; no free tier now. Paid. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `npm i -g heroku`. Stack: node, python, ruby. (888 stars, last commit 2026-12) *(unverified)*

## Static hosting

- [Nginx](https://nginx.org) (search: nginx web server reverse proxy): Web server and reverse proxy for serving static sites and proxying apps. Free. License: BSD-2-Clause. (34.5k stars, last commit 2026-12)
- [Neocities](https://neocities.org) (search: Neocities static site hosting): Hand-built static site hosting with a web editor and file upload. Freemium. License: Proprietary service. **Install only; never copy its files or code into another repo.** *(unverified)*

## Uptime and status

- [Cachet](https://cachethq.io) (search: Cachet status page): Open source status page system. Free. License: BSD-3-Clause. Install: `composer or docker`. Stack: php, laravel. (15.3k stars, last commit 2026-12) *(unverified)*
- [Gatus](https://gatus.io) (search: Gatus health dashboard): Config-file driven health checks with a status page. Free. License: Apache-2.0. Install: `docker run twinproduction/gatus`. Stack: go, docker. (13.1k stars, last commit 2026-12)
- [Upptime](https://upptime.js.org) (search: Upptime GitHub status page): Uptime monitor and status page run entirely on GitHub Actions and Pages. Free. License: MIT. Install: `use the template repository`. Stack: github-actions. (17.2k stars, last commit 2026-12)
- [Checkly](https://www.checklyhq.com) (search: Checkly monitoring as code): Synthetic monitoring written as Playwright code. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `npm create checkly`. Stack: playwright. (97 stars, last commit 2026-12) *(unverified)*
- [Instatus](https://instatus.com) (search: Instatus status page): Hosted status page service with a free plan. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `create a status page`. Stack: saas. *(unverified)*
- [UptimeRobot](https://uptimerobot.com) (search: UptimeRobot): Hosted uptime checks with a free plan and status pages. Freemium. License: proprietary. **Install only; never copy its files or code into another repo.** Install: `add a monitor`. Stack: monitoring.
