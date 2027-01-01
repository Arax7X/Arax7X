**Featured**

| | Project | What it does |
| --- | --- | --- |
| ⏱️ | **[atlas-cron](https://github.com/Arax7X/atlas-cron)** | Cron expressions done properly: next runs across time zones and daylight saving, plain-English explanations, and a job runner. Rust library + CLI |
| 📈 | **[atlas-chart](https://github.com/Arax7X/atlas-chart)** | Clean, accessible SVG charts with zero dependencies, from Rust or straight from CSV, including candlesticks for market data |
| 🧲 | **[trawl](https://github.com/Arax7X/trawl)** | Browser extension for Chrome and Firefox that finds every image, video, audio file and document on a page and downloads them, one by one or as a ZIP |
| 🗂️ | **[atlas-tabs](https://github.com/Arax7X/atlas-tabs)** | Chrome extension that saves a window's tabs as named workspaces and reopens them later, keyboard friendly and fully tested |

## Business and finance tools

| Project | Description | Stack |
|---|---|---|
| [paylint](https://github.com/Arax7X/paylint) | Checks SEPA payment files before the bank does | Python |
| [matchbook](https://github.com/Arax7X/matchbook) | Matches bank statement lines to ledger entries without guessing | Python |
| [dupepay](https://github.com/Arax7X/dupepay) | Finds invoices that are about to be paid twice | Python |
| [logscrub](https://github.com/Arax7X/logscrub) | Removes personal data and tokens from logs before you share them | Python |
| [certwatch](https://github.com/Arax7X/certwatch) | Warns before a TLS certificate expires | Python |

## Developer tools

| Project | Description | Stack |
|---|---|---|
| [atlas-cron](https://github.com/Arax7X/atlas-cron) | DST-aware cron scheduling, explanations and a job runner | Rust |
| [atlas-chart](https://github.com/Arax7X/atlas-chart) | Zero-dependency SVG charts and a CSV-to-chart CLI | Rust |
| [atlasbase](https://github.com/Arax7X/atlasbase) | Linter that catches risky Supabase migrations: missing row level security, unbounded deletes, locking changes | Rust |
| [mailhook](https://github.com/Arax7X/mailhook) | Send email over SMTP, Resend, Postmark or a webhook | Rust |
| [relaykit](https://github.com/Arax7X/relaykit) | Route signals to Discord, Slack or JSON webhooks | Rust |
| [spreadwatch](https://github.com/Arax7X/spreadwatch) | Forex and metals spread analysis from tick data: percentiles, hour-of-day profile, wide-spread episodes | Rust |
| [atlas-tools](https://github.com/Arax7X/atlas-tools) | Whitespace, merge-marker and secret checks for any repo | Python |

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

## Security checks for companies

Each one answers a single question about your own files or servers.

| Project | Description | Stack |
|---|---|---|
| [actions-audit](https://github.com/Arax7X/actions-audit) | Finds GitHub Actions workflows that let outsiders run code or steal secrets | Python |
| [mail-guard](https://github.com/Arax7X/mail-guard) | Checks whether other people can send email as your domain (SPF, DMARC, DKIM) | Python |
| [tls-grade](https://github.com/Arax7X/tls-grade) | Grades the TLS setup of your own servers | Python |
| [weblog-hunt](https://github.com/Arax7X/weblog-hunt) | Finds attack attempts in web logs and shows which ones got an answer | Python |
| [depconfuse](https://github.com/Arax7X/depconfuse) | Finds private package names that a stranger could publish on a public registry | Python |
| [payguard](https://github.com/Arax7X/payguard) | Holds suspicious outgoing payments for a second look | Python |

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
