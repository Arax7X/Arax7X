# Defensive security suite quickstart

Run only on systems and captures you own or are authorized to inspect.

## SentinelKit

```bash
git clone https://github.com/Arax7X/sentinel-kit
cd sentinel-kit
cargo run
```

## ProcLens

```bash
git clone https://github.com/Arax7X/proc-lens
cd proc-lens
cargo run -- --deleted-only
```

## LogSentinel

```bash
git clone https://github.com/Arax7X/log-sentinel
cd log-sentinel
python3 log_sentinel.py examples/auth.log
```

## PacketScope

```bash
git clone https://github.com/Arax7X/packet-scope
cd packet-scope
python3 packet_scope.py examples/dns.pcap
```

## RepoShield

```bash
git clone https://github.com/Arax7X/repo-shield
cd repo-shield
python3 repo_shield.py examples
```

## EventFuse

```bash
git clone https://github.com/Arax7X/event-fuse
cd event-fuse
python3 event_fuse.py examples/events.jsonl
```

## PolicyLens

```bash
git clone https://github.com/Arax7X/policy-lens
cd policy-lens
python3 policy_lens.py examples/wildcard-policy.json
```

## ContainerLens

```bash
git clone https://github.com/Arax7X/container-lens
cd container-lens
python3 container_lens.py examples/Dockerfile
```

## KubeLens

```bash
git clone https://github.com/Arax7X/kube-lens
cd kube-lens
pip install pyyaml
python3 kube_lens.py examples/risky-pod.yaml
```

## Print the suite overview

```bash
python3 scripts/suite_report.py
```
