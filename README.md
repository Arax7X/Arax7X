<img src="assets/banner.svg" alt="Arax7X: developer tools, trading systems and security" width="100%">

### Hi, I'm Arax7X 👋

I build practical developer tools: Rust CLIs, browser extensions, and offline security auditors that are small, tested, and do one job well. The featured projects below ship with tests, CI and downloadable releases.

**Featured**

| | Project | What it does | Latest |
| --- | --- | --- | --- |
| ⏱️ | **[atlas-cron](https://github.com/Arax7X/atlas-cron)** | Cron expressions done properly: next runs across time zones and daylight saving, plain-English explanations, and a job runner. Rust library + CLI | [![release](https://img.shields.io/github/v/release/Arax7X/atlas-cron?label=&color=1a1e38&labelColor=1a1e38)](https://github.com/Arax7X/atlas-cron/releases/latest) |
| 📈 | **[atlas-chart](https://github.com/Arax7X/atlas-chart)** | Clean, accessible SVG charts with zero dependencies, from Rust or straight from CSV, including candlesticks for market data | [![release](https://img.shields.io/github/v/release/Arax7X/atlas-chart?label=&color=1a1e38&labelColor=1a1e38)](https://github.com/Arax7X/atlas-chart/releases/latest) |
| 🧲 | **[trawl](https://github.com/Arax7X/trawl)** | Browser extension for Chrome and Firefox that finds every image, video, audio file and document on a page and downloads them, one by one or as a ZIP | [![release](https://img.shields.io/github/v/release/Arax7X/trawl?label=&color=1a1e38&labelColor=1a1e38)](https://github.com/Arax7X/trawl/releases/latest) |
| 🗂️ | **[atlas-tabs](https://github.com/Arax7X/atlas-tabs)** | Chrome extension that saves a window's tabs as named workspaces and reopens them later, keyboard friendly and fully tested | [![release](https://img.shields.io/github/v/release/Arax7X/atlas-tabs?label=&color=1a1e38&labelColor=1a1e38)](https://github.com/Arax7X/atlas-tabs/releases/latest) |

## Developer tools

| Project | Description | Stack |
|---|---|---|
| [atlas-cron](https://github.com/Arax7X/atlas-cron) | DST-aware cron scheduling, explanations and a job runner | Rust |
| [atlas-chart](https://github.com/Arax7X/atlas-chart) | Zero-dependency SVG charts and a CSV-to-chart CLI | Rust |
| [atlasbase](https://github.com/Arax7X/atlasbase) | Linter that catches risky Supabase migrations: missing row level security, unbounded deletes, locking changes | Rust |
| [mailhook](https://github.com/Arax7X/mailhook) | Typed email payload and HTTP provider client | Rust |
| [relaykit](https://github.com/Arax7X/relaykit) | Priority-based routing for structured signals | Rust |
| [spreadwatch](https://github.com/Arax7X/spreadwatch) | Forex and metals spread analysis from tick data: percentiles, hour-of-day profile, wide-spread episodes | Rust |
| [atlas-tools](https://github.com/Arax7X/atlas-tools) | Dependency-light text and repository utilities | Bash / Python |

## Browser and desktop

| Project | Description | Stack |
|---|---|---|
| [trawl](https://github.com/Arax7X/trawl) | Media finder and bulk downloader with ZIP export and a hover Save button | JavaScript (MV3) |
| [atlas-tabs](https://github.com/Arax7X/atlas-tabs) | Save and restore browser windows as named workspaces, no duplicates | JavaScript (MV3) |
| [atlas-image](https://github.com/Arax7X/atlas-image) | Batch resize, crop and convert images for the web; upright phone photos, no accidental overwrites | Rust |
| [atlas-nvim](https://github.com/Arax7X/atlas-nvim) | Compact Neovim configuration that still starts when plugins can't download | Lua |
| [atlaspackages](https://github.com/Arax7X/atlaspackages) | Arch Linux package repository and build tooling | Bash / PKGBUILD |

## Interfaces

| Project | Description | Stack |
|---|---|---|
| [atlasgraph](https://github.com/Arax7X/atlasgraph) | Interactive architecture map with JSON import and SVG export · [live demo](https://arax7x.github.io/atlasgraph/) | React / Vite |
| [atlas-chat](https://github.com/Arax7X/atlas-chat) | Streaming chat for any OpenAI-compatible API or local model, with saved conversations | Next.js |
| [atlas-splits](https://github.com/Arax7X/atlas-splits) | Speedrun stats from LiveSplit files: PB, sum of best, time saves · [live demo](https://arax7x.github.io/atlas-splits/) | Next.js / Python |

## Defensive security suite

Nine local-first, read-only tools that work together. None of them scan remote hosts, run exploits, craft packets or collect credentials.

| Step | Project | Checks | Stack |
|---|---|---|---|
| 1 | [sentinel-kit](https://github.com/Arax7X/sentinel-kit) | Linux posture and exposure | Rust |
| 2 | [proc-lens](https://github.com/Arax7X/proc-lens) | Process provenance and deleted binaries | Rust |
| 3 | [log-sentinel](https://github.com/Arax7X/log-sentinel) | Authentication-log baselines | Python |
| 4 | [packet-scope](https://github.com/Arax7X/packet-scope) | Offline packet-capture summaries | Python |
| 5 | [repo-shield](https://github.com/Arax7X/repo-shield) | Supply-chain preflight for repositories | Python |
| 6 | [event-fuse](https://github.com/Arax7X/event-fuse) | Cross-log incident correlation | Python |
| 7 | [policy-lens](https://github.com/Arax7X/policy-lens) | Authorization-policy wildcards and conditions | Python |
| 8 | [container-lens](https://github.com/Arax7X/container-lens) | Dockerfile build risks | Python |
| 9 | [kube-lens](https://github.com/Arax7X/kube-lens) | Kubernetes manifest risks | Python |

[Quickstart](QUICKSTART.md) · [Example output](EXAMPLES.md) · [Project status](STATUS.md) · [Suite metadata](defensive-suite.json)

## How I build

- Small tools with clear exit codes, JSON output and no surprises
- Tests that cover the edge cases (daylight saving, leap years, real browsers)
- CI on every push and automated releases
- Minimal permissions and dependencies

`Rust` `TypeScript` `JavaScript` `Python` `Lua` `Bash` · `React` `Next.js` `Vite` `GitHub Actions` `Arch Linux`

<sub>The full project list is kept in [`portfolio.json`](portfolio.json).</sub>
