# Defensive suite example output

## SentinelKit

```text
SentinelKit local posture report
Host: example-host
Security score: 82/100
[medium] SSH password authentication — PasswordAuthentication yes
```

## ProcLens

```text
  1042 uid=0 suspicious-demo /usr/bin/example (deleted)
       WARNING: executable path is deleted
```

## LogSentinel

```text
Log: examples/auth.log
SSH failed: 6
SSH accepted: 1
Score: 77/100
[high] root-login-attempt
```

## PacketScope

```text
Packets: 1
Protocols:
  IPv4: 1
  UDP: 1
  DNS: 1
DNS queries:
  example.com: 1
```

## RepoShield

```text
RepoShield score: 85/100
[high] supply-chain package.json — postinstall lifecycle script detected
```

## EventFuse

```text
Events: 4
Score: 77/100
[high] privilege-and-auth-correlation
[medium] repeated-auth-source
```

These are synthetic examples. Real findings vary by host, capture, and repository.
