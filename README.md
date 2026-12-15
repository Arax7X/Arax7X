# Arax7X

I build developer tools, infrastructure utilities, and practical interfaces.

## Featured work

### Developer infrastructure

| Project | Description | Stack |
|---|---|---|
| [atlasbase](https://github.com/Arax7X/atlasbase) | Supabase project diagnostics and migration workflows | Rust |
| [spreadwatch](https://github.com/Arax7X/spreadwatch) | Forex bid/ask spread recorder and threshold monitor | Rust |
| [relaykit](https://github.com/Arax7X/relaykit) | Priority-based routing for structured signals | Rust |
| [mailhook](https://github.com/Arax7X/mailhook) | Typed email payload and HTTP provider client | Rust |
| [atlas-tools](https://github.com/Arax7X/atlas-tools) | Dependency-light text and repository utilities | Bash / Python |

### Defensive security

| Project | Description | Stack |
|---|---|---|
| [sentinel-kit](https://github.com/Arax7X/sentinel-kit) | Local Linux posture and exposure auditor | Rust |
| [repo-shield](https://github.com/Arax7X/repo-shield) | Offline supply-chain and repository preflight scanner | Python |
| [proc-lens](https://github.com/Arax7X/proc-lens) | Read-only Linux process provenance and deleted-binary inspector | Rust |
| [packet-scope](https://github.com/Arax7X/packet-scope) | Offline PCAP protocol and DNS summary analyzer | Python |
| [log-sentinel](https://github.com/Arax7X/log-sentinel) | Offline Linux authentication-log baseline analyzer | Python |
| [event-fuse](https://github.com/Arax7X/event-fuse) | Offline cross-log incident correlation | Python |
| [policy-lens](https://github.com/Arax7X/policy-lens) | Offline authorization-policy risk auditor | Python |
| [container-lens](https://github.com/Arax7X/container-lens) | Offline Dockerfile and container build risk auditor | Python |
| [kube-lens](https://github.com/Arax7X/kube-lens) | Offline Kubernetes manifest risk auditor | Python |

## Defensive security suite

The cybersecurity-focused projects form a local-first, read-only workflow:

1. **[sentinel-kit](https://github.com/Arax7X/sentinel-kit)** checks Linux posture and exposure.
2. **[proc-lens](https://github.com/Arax7X/proc-lens)** inspects process provenance and deleted binaries.
3. **[log-sentinel](https://github.com/Arax7X/log-sentinel)** baselines authentication-log activity.
4. **[packet-scope](https://github.com/Arax7X/packet-scope)** summarizes offline packet captures.
5. **[repo-shield](https://github.com/Arax7X/repo-shield)** preflights source repositories for supply-chain risks.
6. **[event-fuse](https://github.com/Arax7X/event-fuse)** correlates defensive events across JSONL log sources.
7. **[policy-lens](https://github.com/Arax7X/policy-lens)** audits authorization-policy wildcard and condition risks.
8. **[container-lens](https://github.com/Arax7X/container-lens)** audits Dockerfiles for root, remote, and unpinned build risks.
9. **[kube-lens](https://github.com/Arax7X/kube-lens)** audits Kubernetes manifests for privileged containers and unsafe host access.

These tools avoid remote scanning, exploit execution, packet crafting, and credential collection.

## Example defensive workflow

1. Run `sentinel-kit` for local Linux posture.
2. Use `proc-lens --deleted-only` to inspect deleted executable references.
3. Review authentication activity with `log-sentinel`.
4. Analyze owned packet captures with `packet-scope`.
5. Run `repo-shield` before merging or publishing repository changes.

See [QUICKSTART.md](QUICKSTART.md) for clone-and-run commands.
See [EXAMPLES.md](EXAMPLES.md) for synthetic report output.
See [STATUS.md](STATUS.md) for the defensive project status table.
See [defensive-suite.json](defensive-suite.json) for machine-readable suite metadata.

### Interfaces and visualization

| Project | Description | Stack |
|---|---|---|
| [atlasgraph](https://github.com/Arax7X/atlasgraph) | Interactive architecture graph interface | React / Vite |
| [atlas-chat](https://github.com/Arax7X/atlas-chat) | API-backed chat interface | Next.js |
| [atlas-splits](https://github.com/Arax7X/atlas-splits) | Match and speedrun split dashboard | Next.js / Python |

### System and desktop tools

| Project | Description | Stack |
|---|---|---|
| [atlaspackages](https://github.com/Arax7X/atlaspackages) | Arch Linux package repository structure and build tooling | Bash / PKGBUILD |
| [atlas-tabs](https://github.com/Arax7X/atlas-tabs) | Browser workspace and tab manager | JavaScript |
| [atlas-nvim](https://github.com/Arax7X/atlas-nvim) | Compact Neovim configuration | Lua |
| [atlas-image](https://github.com/Arax7X/atlas-image) | Local image inspection and resizing CLI | Rust |

## Focus

- Rust CLIs and typed developer SDKs
- Infrastructure, monitoring, and configuration tooling
- Browser, editor, and terminal productivity
- Small, reproducible tools with clear exit codes and JSON output

## Stack

`Rust` `TypeScript` `JavaScript` `Python` `Lua` `Bash`

`React` `Next.js` `Vite` `GitHub Actions` `Arch Linux`

## Project manifest

The canonical published-project list is maintained in [`portfolio.json`](portfolio.json).
