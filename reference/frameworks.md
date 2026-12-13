# Frameworks and app platforms

<!-- Generated from catalog/frameworks.yaml. Edit the YAML, then run: python scripts/build.py -->

Web, mobile, desktop and game frameworks, build tools, styling, state and forms.

★ = pick first. Within a group: free, then freemium, then paid.

## Browser extensions

- ★ [WXT](https://wxt.dev) (search: WXT web extension framework): You want one Vite-based codebase that builds extensions for Chrome, Firefox, Edge and Safari. Free. License: MIT. Install: `npx wxt@latest init`. (10.8k stars, last commit 2026-11)
- [Chrome Extensions docs](https://developer.chrome.com/docs/extensions) (search: Chrome for Developers extensions documentation): you need the Manifest V3 API reference and Chrome Web Store publishing rules. Free. License: free docs (Google terms; license not stated on page). **Licence unclear; check before use.** *(unverified)*
- [Extension.js](https://extension.js.org) (search: Extension.js Browser extensions): Zero-config tooling for cross-browser extensions. Free. License: MIT. Install: `npx extension create`. Stack: javascript, typescript. (5.2k stars, last commit 2026-12)
- [MDN WebExtensions](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions) (search: MDN browser extensions WebExtensions API): you need cross-browser API docs and Firefox-specific differences. Free. License: CC-BY-SA-2.5 (docs); CC0-1.0 / MIT (code samples). **Install only; never copy its files or code into another repo.** *(unverified)*
- [Plasmo](https://docs.plasmo.com/) (search: Plasmo browser extension framework): You want a React-first extension framework with file-based entry points. Free. License: MIT. Install: `npm create plasmo`. (13.3k stars, last commit 2026-11)
- [vite-plugin-web-extension](https://vite-plugin-web-extension.aklinker1.io) (search: vite-plugin-web-extension Browser extensions): Build web extensions from a manifest with Vite. Free. License: MIT. Install: `npm i -D vite-plugin-web-extension`. Stack: vite. (848 stars, last commit 2026-04)
- [webext-bridge](https://github.com/zikaari/webext-bridge) (search: webext-bridge Browser extensions): Messaging between extension contexts. Free. License: MIT. Install: `npm i webext-bridge`. Stack: javascript. (718 stars, last commit 2026-11)
- [webextension-polyfill](https://github.com/mozilla/webextension-polyfill) (search: webextension-polyfill Browser extensions): Promise-based browser namespace for Chrome and Firefox. Free. License: MPL-2.0. **Install only; never copy its files or code into another repo.** Install: `npm i webextension-polyfill`. Stack: javascript. (3.1k stars, last commit 2026-07) *(unverified)*

## Build tools

- ★ [Vite](https://vite.dev) (search: Vite frontend build tool). Free. License: MIT. Install: `npm create vite@latest`. (84.2k stars, last commit 2026-11)
- [awesome-vite](https://github.com/vitejs/awesome-vite) (search: vitejs awesome-vite). Free. License: list. **Install only; never copy its files or code into another repo.** (17.3k stars, last commit 2026-02) *(unverified)*
- [Bun](https://bun.com) (search: Bun JavaScript runtime bundler): You want one tool for runtime, package manager, bundler and test runner the npm package installs the Bun binary; the main install is the shell script. Free. License: MIT. Install: `curl -fsSL https://bun.sh/install | bash (or npm i -g bun)`. (97k stars, last commit 2026-11)
- [esbuild](https://esbuild.github.io/) (search: esbuild JavaScript bundler): You need a small, very fast bundler or transpiler for libraries, scripts or CLIs. Free. License: MIT. Install: `npm i -D esbuild`. (40.2k stars, last commit 2026-08)
- [Nx](https://nx.dev) (search: Nx Build tools): Monorepo build system with task graph and affected commands. Free. License: MIT. Install: `npx create-nx-workspace`. Stack: monorepo. (29.5k stars, last commit 2026-12)
- [Parcel](https://github.com/parcel-bundler/parcel) (search: Parcel Build tools): Zero-config bundler with built-in transforms. Free. License: MIT. Install: `npm i -D parcel`. Stack: javascript. (44k stars, last commit 2026-12)
- [Rolldown](https://rolldown.rs) (search: Rolldown Build tools): Rust bundler with a Rollup-compatible API, used by Vite. Free. License: MIT. Install: `npm i -D rolldown`. Stack: javascript. (14.2k stars, last commit 2026-12)
- [Rollup](https://rollupjs.org) (search: Rollup Build tools): ES module bundler, common for libraries. Free. License: MIT. Install: `npm i -D rollup`. Stack: javascript. (26.3k stars, last commit 2026-12)
- [Rsbuild](https://rsbuild.rs) (search: Rsbuild Build tools): Rspack-based build tool with webpack-compatible plugins. Free. License: MIT. Install: `npm create rsbuild@latest`. Stack: react, vue, svelte. (3.4k stars, last commit 2026-12)
- [Rspack](https://rspack.rs) (search: Rspack Rust webpack-compatible bundler): You are moving off webpack and want its config and loaders with a faster Rust core. Free. License: MIT. Install: `npm create rsbuild@latest`. (13k stars, last commit 2026-11)
- [SWC](https://swc.rs) (search: SWC Build tools): Rust compiler for TypeScript and JavaScript transforms. Free. License: Apache-2.0. Install: `npm i -D @swc/core`. Stack: javascript, typescript. (34.2k stars, last commit 2026-12)
- [tsdown](https://tsdown.dev) (search: tsdown Build tools): Library bundler built on Rolldown, successor in spirit to tsup. Free. License: MIT. Install: `npm i -D tsdown`. Stack: typescript. (4.4k stars, last commit 2026-12)
- [tsup](https://tsup.egoist.dev) (search: tsup Build tools): Bundle TypeScript libraries with esbuild; no longer actively maintained. Free. License: MIT. Install: `npm i -D tsup`. Stack: typescript. (11.5k stars, last commit 2026-12)
- [Turbopack](https://nextjs.org/docs/app/api-reference/turbopack) (search: Turbopack Next.js bundler): You are on Next.js; it is the Next.js bundler and is not used on its own repo is shared with Next.js, so its stars and activity are Next.js's. Free. License: MIT. Install: `built into next (next dev / next build); no separate package`. (143.8k stars, last commit 2026-11)
- [Turborepo](https://turborepo.dev) (search: Turborepo Build tools): Task runner and cache for JavaScript monorepos. Free. License: MIT. Install: `npm i -D turbo`. Stack: monorepo. (31.5k stars, 51814.6k npm/week, last commit 2026-12)
- [unbuild](https://github.com/unjs/unbuild) (search: unbuild Build tools): Rollup-based library build system with stubbing for dev. Free. License: MIT. Install: `npm i -D unbuild`. Stack: typescript. (2.9k stars, last commit 2026-12)
- [webpack](https://github.com/webpack/webpack) (search: webpack Build tools): Module bundler with a large plugin and loader ecosystem. Free. License: MIT. Install: `npm i -D webpack`. Stack: javascript. (66k stars, last commit 2026-12)

## Component tooling

- [Histoire](https://github.com/Akryum/histoire) (search: Histoire Component tooling): Component stories on Vite for Vue and Svelte. Free. License: MIT. Install: `npm i -D histoire`. Stack: vue, svelte. (3.6k stars, last commit 2026-12)
- [Storybook](https://storybook.js.org) (search: Storybook Component tooling): Develop and document UI components in isolation. Free. License: MIT. Install: `npx storybook@latest init`. Stack: react, vue, svelte, angular. (92k stars, last commit 2026-12)

## Desktop apps

- ★ [Tauri](https://github.com/tauri-apps/tauri) (search: Tauri desktop apps Rust web frontend): You want small, fast desktop apps with a web frontend and a Rust backend. Free. License: Apache-2.0 OR MIT. Install: `npm create tauri-app@latest`. (113.3k stars, last commit 2026-11)
- [awesome-tauri](https://github.com/tauri-apps/awesome-tauri) (search: awesome-tauri list). Free. License: MIT. (8.2k stars, last commit 2026-11)
- [Electron](https://github.com/electron/electron) (search: Electron desktop apps JavaScript): You want a Node.js backend and the same Chromium engine on every OS, and app size matters less. Free. License: MIT. Install: `npm i -D electron`. (124.2k stars, last commit 2026-11)
- [Electron Forge](https://github.com/electron/forge) (search: Electron Forge build package publish): You want the Electron team's own tool to scaffold, package and publish. Free. License: MIT. Install: `npx create-electron-app@latest`. (7.2k stars, last commit 2026-11)
- [electron-builder](https://www.electron.build/) (search: electron-builder package Electron app): You need installers, code signing and auto-update for an Electron app. Free. License: MIT. Install: `npm i -D electron-builder`. (14.7k stars, last commit 2026-11)
- [electron-updater](https://github.com/electron-userland/electron-builder) (search: electron-updater Desktop apps): Auto-update module from the electron-builder repo. Free. License: MIT. Install: `npm i electron-updater`. Stack: electron. (14.7k stars, last commit 2026-12)
- [electron-vite](https://electron-vite.org) (search: electron-vite Desktop apps): Vite-based build tooling for Electron. Free. License: MIT. Install: `npm create @quick-start/electron@latest`. Stack: electron, vite. (5.7k stars, last commit 2026-10)
- [Neutralinojs](https://neutralino.js.org/docs/cli/neu-cli) (search: Neutralinojs lightweight desktop apps): You want a very light desktop wrapper for a plain web app with no Rust or Go repo listed is the CLI; the framework repo was not checked. Free. License: MIT. Install: `npm i -g @neutralinojs/neu`. (118 stars, last commit 2026-11)
- [NW.js](https://github.com/nwjs/npm-installer) (search: NW.js Desktop apps): Desktop apps with Node and Chromium; npm installer package. Free. License: MIT. Install: `npm i nw`. Stack: javascript. (168 stars, last commit 2026-11)
- [Wails](https://wails.io) (search: Wails Go desktop apps): Your backend is in Go and you want a web frontend in a native window. Free. License: MIT. Install: `go install github.com/wailsapp/wails/v2/cmd/wails@latest`. (37.2k stars, last commit 2026-11)

## Forms and validation

- ★ [React Hook Form](https://react-hook-form.com) (search: React Hook Form). Free. License: MIT. Install: `npm i react-hook-form`. (44.9k stars, last commit 2026-11)
- [Ajv](https://ajv.js.org) (search: Ajv Forms and validation): JSON Schema validator that compiles schemas to functions. Free. License: MIT. Install: `npm i ajv`. Stack: javascript. (14.9k stars, last commit 2026-09)
- [ArkType](https://arktype.io) (search: ArkType Forms and validation): Validation with TypeScript-like type syntax. Free. License: MIT. Install: `npm i arktype`. Stack: typescript. (7.9k stars, last commit 2026-12)
- [awesome-react-components](https://github.com/brillout/awesome-react-components) (search: brillout awesome-react-components forms). Free. License: list. **Install only; never copy its files or code into another repo.** (49.1k stars, last commit 2026-01) *(unverified)*
- [Conform](https://conform.guide) (search: Conform progressive enhancement forms): You use server actions (React Router, Next.js) and want forms that work before JavaScript loads. Free. License: MIT. Install: `npm i @conform-to/react @conform-to/zod`. (2.6k stars, last commit 2026-11)
- [Felte](https://felte.dev) (search: Felte Forms and validation): Form library for Svelte and Solid. Free. License: MIT. Install: `npm i felte`. Stack: svelte, solid. (1.1k stars, last commit 2024-11) *(unverified)*
- [Final Form](https://github.com/final-form/final-form) (search: Final Form Forms and validation): Framework-agnostic form state; React Final Form wraps it. Free. License: MIT. Install: `npm i final-form`. Stack: javascript. (3k stars, last commit 2026-05)
- [Formik](https://formik.org) (search: Formik Forms and validation): React form state manager; low maintenance activity. Free. License: Apache-2.0. Install: `npm i formik`. Stack: react. (34.3k stars, last commit 2025-11) *(unverified)*
- [Joi](https://github.com/hapijs/joi) (search: Joi Forms and validation): Object schema validation from the hapi project. Free. License: BSD-3-Clause. Install: `npm i joi`. Stack: node. (21.2k stars, last commit 2026-11)
- [Superstruct](https://github.com/ianstormtaylor/superstruct) (search: Superstruct Forms and validation): Composable data validation structs. Free. License: MIT. Install: `npm i superstruct`. Stack: typescript. (7.1k stars, last commit 2024-10) *(unverified)*
- [TanStack Form](https://tanstack.com/form) (search: TanStack Form type-safe forms): You want fully typed form state that also works in Vue, Solid, Svelte and Angular. Free. License: MIT. Install: `npm i @tanstack/react-form`. (6.8k stars, last commit 2026-11)
- [Valibot](https://valibot.dev) (search: Valibot modular schema library): You want Zod-style schemas with a smaller bundle through tree-shaking. Free. License: MIT. Install: `npm i valibot`. (9.1k stars, last commit 2026-11)
- [VeeValidate](https://vee-validate.logaretm.com) (search: VeeValidate Forms and validation): Form validation for Vue with composables. Free. License: MIT. Install: `npm i vee-validate`. Stack: vue. (11.3k stars, last commit 2026-03)
- [Vuelidate](https://github.com/vuelidate/vuelidate) (search: Vuelidate Forms and validation): Model-based validation for Vue. Free. License: MIT. Install: `npm i @vuelidate/core`. Stack: vue. (6.9k stars, last commit 2025-06) *(unverified)*
- [Yup](https://github.com/jquense/yup) (search: Yup Forms and validation): Schema validation with type inference. Free. License: MIT. Install: `npm i yup`. Stack: javascript. (23.6k stars, last commit 2026-12)
- [Zod](https://zod.dev) (search: Zod TypeScript schema validation): You need a schema for validation and TypeScript types from one source (pairs with any form library). Free. License: MIT. Install: `npm i zod`. (44.5k stars, last commit 2026-11)

## Games

- [boardgame.io](https://github.com/boardgameio/boardgame.io) (search: boardgame.io Games): Turn-based game state and multiplayer framework. Free. License: MIT. Install: `npm i boardgame.io`. Stack: react, javascript. (12.5k stars, last commit 2026-10)
- [cannon-es](https://github.com/pmndrs/cannon-es) (search: cannon-es Games): 3D physics engine for the web. Free. License: MIT. Install: `npm i cannon-es`. Stack: three. (2.1k stars, last commit 2024-01) *(unverified)*
- [Colyseus](https://colyseus.io/) (search: Colyseus multiplayer game server Node.js): You need an authoritative multiplayer server with room and state sync. Free. License: MIT. Install: `npm create colyseus-app@latest`. (7.6k stars, last commit 2026-11)
- [Excalibur.js](https://github.com/excaliburjs/Excalibur) (search: Excalibur.js TypeScript game engine): You want a 2D engine written in TypeScript with types throughout. Free. License: BSD-2-Clause. Install: `npm i excalibur`. (2.4k stars, last commit 2026-11)
- [Godot](https://godotengine.org) (search: Godot game engine): You want a full 2D/3D engine with an editor, and can export to web, desktop and mobile. Free. License: MIT. Get it: download the editor. (121k stars, last commit 2026-11)
- [itch.io](https://itch.io/developers) (search: itch.io publish indie games): you want to publish a browser or downloadable game with a page and pay-what-you-want. Free. License: free to upload; seller sets revenue share 0-100% (default 10%) plus payment processor fees. **Licence unclear; check before use.** *(unverified)*
- [KAPLAY](https://kaplayjs.com/) (search: KAPLAY game library (Kaboom successor)): You want a small, beginner-friendly API for quick 2D games and jams community fork that continues Kaboom.js. Free. License: MIT. Install: `npm i kaplay`. (1.9k stars, last commit 2026-11)
- [Matter.js](https://brm.io/matter-js/) (search: Matter.js Games): 2D rigid body physics engine. Free. License: MIT. Install: `npm i matter-js`. Stack: javascript. (18.8k stars, last commit 2026-09)
- [melonJS](https://www.melonjs.org) (search: melonJS Games): Lightweight 2D HTML5 game engine. Free. License: MIT. Install: `npm i melonjs`. Stack: javascript. (6.6k stars, last commit 2026-12)
- [miniplex](https://github.com/hmans/miniplex) (search: miniplex Games): Entity component system for game logic. Free. License: MIT. Install: `npm i miniplex`. Stack: react, typescript. (1.1k stars, last commit 2026-04)
- [Phaser](https://phaser.io) (search: Phaser Games): 2D HTML5 game framework with Canvas and WebGL. Free. License: MIT. Install: `npm i phaser`. Stack: javascript, typescript. (41k stars, last commit 2026-12) *(unverified)*
- [PixiJS](https://pixijs.com/) (search: PixiJS 2D WebGL renderer): You only need a fast 2D renderer and will write your own game logic. Free. License: MIT. Install: `npm i pixi.js`. (48.9k stars, last commit 2026-11)
- [Planck.js](https://github.com/piqnt/planck.js) (search: Planck.js Games): Box2D rewrite for JavaScript. Free. License: MIT. Install: `npm i planck`. Stack: javascript. (5.3k stars, last commit 2026-11)

## Meta-frameworks

- [Analog](https://analogjs.org) (search: Analog Meta-frameworks): Full-stack meta-framework for Angular on Vite. Free. License: MIT. Install: `npm create analog@latest`. Stack: angular. (3.2k stars, last commit 2026-12)
- [Blitz.js](https://blitzjs.com) (search: Blitz.js Meta-frameworks): Toolkit layered on Next.js with RPC and auth helpers. Free. License: MIT. Install: `npm i blitz`. Stack: next, react. (14.1k stars, last commit 2025-11) *(unverified)*
- [Gatsby](https://github.com/gatsbyjs/gatsby) (search: Gatsby Meta-frameworks): React static site generator with a GraphQL data layer; slow release pace. Free. License: MIT. Install: `npm init gatsby`. Stack: react, graphql. (55.9k stars, last commit 2026-12)
- [RedwoodJS](https://github.com/redwoodjs/redwood) (search: RedwoodJS Meta-frameworks): Full-stack React framework with GraphQL and Prisma conventions. Free. License: MIT. Install: `npx create-redwood-app`. Stack: react, graphql. (17.6k stars, last commit 2026-11)

## Mobile apps

- ★ [Expo](https://github.com/expo/expo) (search: Expo React Native framework): You want iOS and Android apps from one React codebase with managed builds and updates. Free. License: MIT. Install: `npx create-expo-app@latest`. (53.8k stars, last commit 2026-11)
- [Capacitor](https://capacitorjs.com) (search: Capacitor native runtime web apps): You already have a web app and want to ship it as a native app with access to device APIs. Free. License: MIT. Install: `npm i @capacitor/core @capacitor/cli`. (17.2k stars, last commit 2026-11)
- [FlashList](https://shopify.github.io/flash-list/) (search: FlashList Mobile apps): Recycling list component for React Native. Free. License: MIT. Install: `npx expo install @shopify/flash-list`. Stack: react-native. (7.3k stars, last commit 2026-10)
- [Flutter](https://flutter.dev/) (search: Flutter SDK Dart cross-platform): You are fine writing Dart and want one UI toolkit for mobile, web and desktop. Free. License: BSD-3-Clause. Get it: download the Flutter SDK. (181.5k stars, last commit 2026-11)
- [Ionic Framework](https://ionicframework.com/) (search: Ionic Framework mobile UI components): You want mobile-styled UI components on top of Capacitor. Free. License: MIT. Install: `npm i @ionic/core (or @ionic/react, @ionic/vue, @ionic/angular)`. (52.8k stars, last commit 2026-11)
- [NativeScript](https://nativescript.org) (search: NativeScript Mobile apps): Native iOS and Android apps with direct platform API access. Free. License: Apache-2.0. Install: `npm i -g nativescript`. Stack: javascript, typescript. (25.7k stars, 37.8k npm/week, last commit 2026-12) *(unverified)*
- [NativeWind](https://nativewind.dev) (search: NativeWind Mobile apps): Tailwind classes for React Native. Free. License: MIT. Install: `npm i nativewind`. Stack: react-native, tailwind. (8.1k stars, last commit 2026-12)
- [Progressive Web Apps (web.dev)](https://web.dev/explore/progressive-web-apps) (search: web.dev progressive web apps guide): an installable web app is enough and you want to skip app stores. Free. License: free docs (Google terms; license not stated on page). **Licence unclear; check before use.** *(unverified)*
- [React Native](https://reactnative.dev/) (search: React Native framework): You need the bare React Native runtime without the Expo toolchain. Free. License: MIT. Install: `npm i react-native (usually through Expo)`. (127k stars, last commit 2026-11)
- [React Native Paper](https://callstack.github.io/react-native-paper) (search: React Native Paper Mobile apps): Material Design components for React Native. Free. License: MIT. Install: `npm i react-native-paper`. Stack: react-native. (14.5k stars, last commit 2026-12)
- [React Native Reanimated](https://docs.swmansion.com/react-native-reanimated) (search: React Native Reanimated Mobile apps): UI-thread animations for React Native. Free. License: MIT. Install: `npx expo install react-native-reanimated`. Stack: react-native. (11.1k stars, last commit 2026-12)
- [React Native Skia](https://github.com/Shopify/react-native-skia) (search: React Native Skia Mobile apps): 2D graphics with Skia in React Native. Free. License: MIT. Install: `npm i @shopify/react-native-skia`. Stack: react-native. (8.8k stars, 2890.9k npm/week, last commit 2026-12)
- [React Native Web](https://github.com/necolas/react-native-web) (search: React Native Web Mobile apps): Run React Native components in the browser. Free. License: MIT. Install: `npm i react-native-web`. Stack: react-native. (22.2k stars, last commit 2026-12)
- [Tamagui](https://github.com/tamagui/tamagui) (search: Tamagui Mobile apps): Cross-platform UI kit with an optimizing compiler. Free. License: MIT. Install: `npm create tamagui@latest`. Stack: react-native, react. (14.3k stars, last commit 2026-12)
- [vite-plugin-pwa](https://github.com/vite-pwa/vite-plugin-pwa) (search: vite-plugin-pwa service worker manifest): You build with Vite and want the manifest and service worker generated for a PWA. Free. License: MIT. Install: `npm i -D vite-plugin-pwa`. (4.3k stars, last commit 2026-10)
- [Apple Developer Program](https://developer.apple.com/programs/) (search: Apple Developer Program membership): Needed to publish on the App Store. Free option: ship as a PWA. Paid. License: paid ($99 per year). **Install only; never copy its files or code into another repo.** *(unverified)*
- [RevenueCat](https://www.revenuecat.com/pricing/) (search: RevenueCat in-app purchases subscriptions): Free option: use StoreKit and Google Play Billing directly. Paid. License: SDK MIT; service free up to $2,500 monthly tracked revenue, then 1%. Install: `npm i react-native-purchases`. (1.2k stars, last commit 2026-11)

## Routing

- [Expo Router](https://docs.expo.dev/routing/introduction/) (search: Expo Router Routing): File-based routing for native and web Expo apps. Free. License: MIT. Install: `npx expo install expo-router`. Stack: react-native, expo. (54.1k stars, last commit 2026-12)
- [React Navigation](https://reactnavigation.org) (search: React Navigation Routing): Stack, tab and drawer navigation for React Native. Free. License: MIT. Install: `npm i @react-navigation/native`. Stack: react-native. (24.5k stars, 7539.5k npm/week, last commit 2026-12)
- [React Router](https://github.com/remix-run/react-router) (search: React Router Routing): Declarative and data routing for React apps. Free. License: MIT. Install: `npm i react-router`. Stack: react. (56.7k stars, last commit 2026-12)
- [TanStack Router](https://tanstack.com/router) (search: TanStack Router Routing): Type-safe routing with search-param validation. Free. License: MIT. Install: `npm i @tanstack/react-router`. Stack: react, solid. (15.5k stars, last commit 2026-12)
- [Vue Router](https://router.vuejs.org) (search: Vue Router Routing): Official router for Vue with nested routes and guards. Free. License: MIT. Install: `npm i vue-router`. Stack: vue. (4.7k stars, last commit 2026-12)
- [Wouter](https://github.com/molefrog/wouter) (search: Wouter Routing): Minimal hook-based router for React and Preact. Free. License: Unlicense. Install: `npm i wouter`. Stack: react, preact. (7.9k stars, last commit 2026-11)

## State and data fetching

- ★ [TanStack Query](https://tanstack.com/query) (search: TanStack Query React Query server state). Free. License: MIT. Install: `npm i @tanstack/react-query`. (50.7k stars, last commit 2026-11)
- [Apollo Client](https://www.apollographql.com/docs/react/) (search: Apollo Client State and data fetching): GraphQL client with normalized cache. Free. License: MIT. Install: `npm i @apollo/client graphql`. Stack: react, graphql. (19.8k stars, last commit 2026-12)
- [awesome-react](https://github.com/enaqx/awesome-react) (search: enaqx awesome-react). Free. License: list. **Install only; never copy its files or code into another repo.** (75.4k stars, last commit 2026-09) *(unverified)*
- [Axios](https://axios-http.com) (search: Axios State and data fetching): Promise-based HTTP client for browser and Node. Free. License: MIT. Install: `npm i axios`. Stack: javascript. (109.5k stars, last commit 2026-12)
- [Jotai](https://jotai.org/) (search: Jotai atomic state React): You want state split into small atoms that components subscribe to one by one. Free. License: MIT. Install: `npm i jotai`. (21.4k stars, last commit 2026-11)
- [ky](https://github.com/sindresorhus/ky) (search: ky State and data fetching): Fetch wrapper with retries and hooks. Free. License: MIT. Install: `npm i ky`. Stack: javascript. (17.3k stars, 10695.5k npm/week, last commit 2026-12)
- [MobX](https://mobx.js.org) (search: MobX State and data fetching): Observable state with automatic derivations. Free. License: MIT. Install: `npm i mobx`. Stack: react, javascript. (28.2k stars, last commit 2026-12)
- [Nano Stores](https://github.com/nanostores/nanostores) (search: Nano Stores State and data fetching): Tiny framework-agnostic atomic stores. Free. License: MIT. Install: `npm i nanostores`. Stack: react, vue, svelte, solid. (7.8k stars, last commit 2026-10)
- [Pinia](https://pinia.vuejs.org) (search: Pinia State and data fetching): Official store for Vue. Free. License: MIT. Install: `npm i pinia`. Stack: vue. (14.8k stars, last commit 2026-12)
- [Redux](https://redux.js.org) (search: Redux State and data fetching): Predictable state container; use Redux Toolkit for new code. Free. License: MIT. Install: `npm i redux`. Stack: javascript. (61.4k stars, last commit 2026-11)
- [Redux Toolkit](https://redux-toolkit.js.org) (search: Redux Toolkit RTK Query): The app is large, already uses Redux, or needs strict, traceable state changes. Free. License: MIT. Install: `npm i @reduxjs/toolkit react-redux`. (11.2k stars, last commit 2026-11)
- [SWR](https://swr.vercel.app) (search: SWR React hooks data fetching): You want a lighter fetch-and-cache hook than TanStack Query. Free. License: MIT. Install: `npm i swr`. (32.5k stars, last commit 2026-10)
- [TanStack Store](https://tanstack.com/store) (search: TanStack Store State and data fetching): Framework-agnostic reactive store used by TanStack libraries. Free. License: MIT. Install: `npm i @tanstack/store`. Stack: react, vue, solid. (921 stars, last commit 2026-12)
- [tRPC](https://trpc.io) (search: tRPC end-to-end typesafe APIs): Client and server are both TypeScript and you want typed API calls without a schema file. Free. License: MIT. Install: `npm i @trpc/server @trpc/client`. (40.9k stars, last commit 2026-11)
- [urql](https://formidable.com/open-source/urql/docs/) (search: urql State and data fetching): Extensible GraphQL client with exchanges. Free. License: MIT. Install: `npm i urql graphql`. Stack: react, graphql. (9k stars, last commit 2026-12)
- [Valtio](https://github.com/pmndrs/valtio) (search: Valtio State and data fetching): Proxy-based mutable state with snapshots. Free. License: MIT. Install: `npm i valtio`. Stack: react. (10.3k stars, last commit 2026-12)
- [XState](https://github.com/statelyai/xstate) (search: XState State and data fetching): State machines and actors for app logic. Free. License: MIT. Install: `npm i xstate`. Stack: javascript, typescript. (30.6k stars, 9766.1k npm/week, last commit 2026-12)
- [Zustand](https://zustand.docs.pmnd.rs/) (search: Zustand React state management): You need a small global client-state store with hooks and little boilerplate. Free. License: MIT. Install: `npm i zustand`. (59k stars, last commit 2026-11)

## Static and content sites

- ★ [Astro](https://astro.build) (search: Astro web framework content sites). Free. License: MIT. Install: `npm create astro@latest`. (64.3k stars, last commit 2026-11)
- [Docusaurus](https://docusaurus.io/) (search: Docusaurus documentation site generator): You want a React docs site with versioning, i18n and a blog built in. Free. License: MIT. Install: `npx create-docusaurus@latest my-website classic`. (66.8k stars, last commit 2026-11)
- [Eleventy (Build Awesome)](https://www.11ty.dev/) (search: Eleventy 11ty Build Awesome static site generator): You want a plain, template-based static site with no client framework Eleventy is being renamed Build Awesome (v4); npm still lists @11ty/eleventy, repo field points to 11ty/buildawesome (11ty/eleventy redirects). Free. License: MIT. Install: `npm i -D @11ty/eleventy`. (20.1k stars, last commit 2026-11)
- [Fumadocs](https://fumadocs.dev) (search: Fumadocs Static and content sites): Documentation framework with search and MDX content sources. Free. License: MIT. Install: `npm create fumadocs-app`. Stack: next, react. (13.8k stars, last commit 2026-12)
- [Hugo](https://gohugo.io/) (search: Hugo static site generator Go): You want a single binary that builds large Markdown sites very fast, no Node needed. Free. License: Apache-2.0. Install: `prebuilt binary or package manager (brew install hugo); not on npm`. (90.6k stars, last commit 2026-11)
- [Nextra](https://github.com/shuding/nextra) (search: Nextra Static and content sites): Docs and blog sites on Next.js with MDX. Free. License: MIT. Install: `npm i nextra`. Stack: next. (14k stars, last commit 2026-07)
- [Starlight](https://starlight.astro.build) (search: Starlight Astro documentation theme): You are building a documentation site and want Astro underneath. Free. License: MIT. Install: `npm create astro@latest -- --template starlight`. (9.7k stars, last commit 2026-11)
- [VitePress](https://vitepress.dev/) (search: VitePress static site generator): You want a fast Markdown docs site with Vue components. Free. License: MIT. Install: `npm add -D vitepress`. (18.5k stars, last commit 2026-11)
- [VuePress](https://github.com/vuejs/vuepress) (search: VuePress Static and content sites): Vue-powered static site generator for docs. Free. License: MIT. Install: `npm i vuepress`. Stack: vue. (22.7k stars, last commit 2024-08) *(unverified)*

## Styling

- ★ [Tailwind CSS](https://tailwindcss.com) (search: Tailwind CSS utility-first framework). Free. License: MIT. Install: `npm i tailwindcss @tailwindcss/vite`. (98.9k stars, last commit 2026-11)
- [awesome-tailwindcss](https://github.com/aniftyco/awesome-tailwindcss) (search: aniftyco awesome-tailwindcss). Free. License: list. **Install only; never copy its files or code into another repo.** (15.2k stars, last commit 2026-12) *(unverified)*
- [Bootstrap](https://getbootstrap.com) (search: Bootstrap Styling): Component and grid CSS framework. Free. License: MIT. Install: `npm i bootstrap`. Stack: css. (175.2k stars, last commit 2026-12)
- [Bulma](https://bulma.io) (search: Bulma Styling): CSS-only framework based on flexbox, no JavaScript. Free. License: MIT. Install: `npm i bulma`. Stack: css. (50k stars, last commit 2026-11)
- [Emotion](https://github.com/emotion-js/emotion) (search: Emotion Styling): CSS-in-JS with object styles and a css prop. Free. License: MIT. Install: `npm i @emotion/react`. Stack: react. (18k stars, last commit 2026-10)
- [Linaria](https://github.com/callstack/linaria) (search: Linaria Styling): Zero-runtime CSS-in-JS extracted at build time. Free. License: MIT. Install: `npm i @linaria/core`. Stack: react. (12.4k stars, last commit 2026-12)
- [Open Props](https://open-props.style/) (search: Open Props CSS custom properties): You want ready design tokens as CSS variables on top of plain CSS. Free. License: MIT. Install: `npm i open-props`. (5.6k stars, last commit 2026-10)
- [Panda CSS](https://panda-css.com) (search: Panda CSS build-time CSS-in-JS): You want CSS-in-JS syntax and design tokens with no runtime cost. Free. License: MIT. Install: `npm i -D @pandacss/dev`. (6.3k stars, last commit 2026-11)
- [PostCSS](https://postcss.org) (search: PostCSS Styling): CSS transform pipeline with a plugin ecosystem. Free. License: MIT. Install: `npm i -D postcss`. Stack: css. (29k stars, last commit 2026-12)
- [Sass](https://github.com/sass/dart-sass) (search: Sass Styling): Reference implementation of the Sass CSS preprocessor. Free. License: MIT. Install: `npm i -D sass`. Stack: css. (4.2k stars, last commit 2026-12)
- [Stitches](https://stitches.dev) (search: Stitches Styling): Variant-based CSS-in-JS; no longer maintained. Free. License: MIT. Install: `npm i @stitches/react`. Stack: react. (7.8k stars, last commit 2025-02) *(unverified)*
- [styled-components](https://styled-components.com) (search: styled-components Styling): Tagged-template CSS-in-JS; project is in maintenance mode. Free. License: MIT. Install: `npm i styled-components`. Stack: react. (41k stars, last commit 2026-12)
- [Twind](https://twind.style) (search: Twind Styling): Tailwind syntax compiled at runtime without a build step. Free. License: MIT. Install: `npm i twind`. Stack: javascript. (3.9k stars, last commit 2026-12)
- [UnoCSS](https://unocss.dev) (search: UnoCSS atomic CSS engine): You want a Tailwind-like utility setup that is fully configurable through presets. Free. License: MIT. Install: `npm i -D unocss`. (19k stars, last commit 2026-11)
- [vanilla-extract](https://vanilla-extract.style/) (search: vanilla-extract zero-runtime CSS in TypeScript): You want type-safe styles written in TypeScript that compile to static CSS. Free. License: MIT. Install: `npm i @vanilla-extract/css`. (10.5k stars, last commit 2026-11)

## Testing

- [AVA](https://avajs.dev) (search: AVA Testing): Concurrent Node test runner with minimal API. Free. License: MIT. Install: `npm i -D ava`. Stack: javascript. (20.8k stars, last commit 2026-11)
- [Cypress](https://cypress.io) (search: Cypress Testing): Browser-based end-to-end and component testing. Free. License: MIT. Install: `npm i -D cypress`. Stack: javascript. (51.1k stars, last commit 2026-12)
- [Jest](https://jestjs.io) (search: Jest Testing): Unit test runner with mocking and snapshots. Free. License: MIT. Install: `npm i -D jest`. Stack: javascript. (45.5k stars, last commit 2026-12)
- [Mocha](https://mochajs.org) (search: Mocha Testing): Flexible test runner for Node and browsers. Free. License: MIT. Install: `npm i -D mocha`. Stack: javascript. (22.9k stars, last commit 2026-12)
- [Mock Service Worker](https://mswjs.io) (search: Mock Service Worker Testing): Mock HTTP and GraphQL requests at the network layer. Free. License: MIT. Install: `npm i -D msw`. Stack: javascript. (18.4k stars, 39036.7k npm/week, last commit 2026-12)
- [Testing Library](https://github.com/testing-library/react-testing-library) (search: Testing Library Testing): Test components by user-facing queries. Free. License: MIT. Install: `npm i -D @testing-library/react`. Stack: react. (19.7k stars, last commit 2026-08)
- [Vitest](https://vitest.dev) (search: Vitest Testing): Vite-native unit test runner with a Jest-compatible API. Free. License: MIT. Install: `npm i -D vitest`. Stack: vite, typescript. (17.7k stars, last commit 2026-12)
- [WebdriverIO](https://webdriver.io) (search: WebdriverIO Testing): WebDriver and BiDi automation for web and mobile tests. Free. License: MIT. Install: `npm init wdio@latest`. Stack: javascript. (9.9k stars, 3677.6k npm/week, last commit 2026-12)

## Web frameworks

- ★ [Next.js](https://nextjs.org) (search: Next.js React framework). Free. License: MIT. Install: `npx create-next-app@latest`. (143.8k stars, last commit 2026-11)
- [Alpine.js](https://alpinejs.dev) (search: Alpine.js Web frameworks): Light attribute-based behavior for server-rendered HTML. Free. License: MIT. Install: `npm i alpinejs`. Stack: vanilla. (32.1k stars, last commit 2026-12)
- [Angular](https://angular.dev) (search: Angular framework angular.dev): The team wants a full, opinionated framework with DI, forms and router built in. Free. License: MIT. Install: `npx @angular/cli new my-app`. (101.6k stars, last commit 2026-11)
- [awesome-nextjs](https://github.com/unicodeveloper/awesome-nextjs) (search: awesome-nextjs list). Free. License: list. **Install only; never copy its files or code into another repo.** (11.1k stars, last commit 2026-11) *(unverified)*
- [awesome-sveltekit](https://github.com/janosh/awesome-sveltekit) (search: janosh awesome-sveltekit). Free. License: list. **Install only; never copy its files or code into another repo.** (1.3k stars, last commit 2026-12) *(unverified)*
- [Ember.js](https://emberjs.com) (search: Ember.js Web frameworks): Convention-driven framework with stable upgrade path. Free. License: MIT. Install: `npm init ember-app`. Stack: ember. (22.6k stars, 444.7k npm/week, last commit 2026-12)
- [htmx](https://htmx.org) (search: htmx Web frameworks): HTML attributes for AJAX, SSE and partial page swaps without a JS framework. Free. License: 0BSD. Install: `npm i htmx.org`. Stack: vanilla. (49.7k stars, last commit 2026-12)
- [Lit](https://lit.dev) (search: Lit Web frameworks): Small base class for building web components. Free. License: BSD-3-Clause. Install: `npm i lit`. Stack: web-components. (21.9k stars, 11230k npm/week, last commit 2026-12)
- [Mitosis](https://github.com/BuilderIO/mitosis) (search: Mitosis Web frameworks): Write components once and compile to several frameworks. Free. License: MIT. Install: `npm i @builder.io/mitosis-cli`. Stack: react, vue, svelte, solid. (14.5k stars, last commit 2026-12)
- [Nuxt](https://nuxt.com) (search: Nuxt Vue framework): The project uses Vue and needs SSR, file routing and modules. Free. License: MIT. Install: `npm create nuxt@latest`. (61.1k stars, last commit 2026-11)
- [Preact](https://preactjs.com) (search: Preact Web frameworks): Small React-compatible library with a 3 kB core. Free. License: MIT. Install: `npm i preact`. Stack: preact. (39k stars, last commit 2026-12)
- [Qwik](https://qwik.dev/) (search: Qwik resumable framework): You need very little JavaScript sent on first load (resumability instead of hydration). Free. License: MIT. Install: `npm create qwik@latest`. (22.1k stars, last commit 2026-11)
- [React](https://react.dev) (search: React Web frameworks): Component UI library with hooks and a large ecosystem. Free. License: MIT. Install: `npm i react`. Stack: react. (252.5k stars, last commit 2026-12)
- [React Router (framework mode, formerly Remix)](https://reactrouter.com) (search: React Router framework mode Remix): You want a React full-stack app built on web standards (loaders, actions, forms) without Next.js Remix v2 merged into React Router v7; React Router v8 is out. Free. License: MIT. Install: `npx create-react-router@latest`. (56.7k stars, last commit 2026-11)
- [SolidJS](https://solidjs.com) (search: SolidJS Web frameworks): Fine-grained reactive UI with JSX and no virtual DOM. Free. License: MIT. Install: `npm i solid-js`. Stack: solid. (37.1k stars, last commit 2026-12)
- [SvelteKit](https://svelte.dev) (search: SvelteKit Svelte app framework): You prefer Svelte over React and want routing, SSR and adapters in one package. Free. License: MIT. Install: `npx sv create`. (20.9k stars, last commit 2026-11)
- [TanStack Start](https://tanstack.com/start) (search: TanStack Start full-stack React framework): You want type-safe routing from TanStack Router plus server functions, on Vite. Free. License: MIT. Install: `npm create @tanstack/start@latest`. (15.4k stars, last commit 2026-11)
- [Vue](https://vuejs.org) (search: Vue Web frameworks): Progressive framework with single-file components and reactivity. Free. License: MIT. Install: `npm create vue@latest`. Stack: vue. (55.2k stars, last commit 2026-12)
