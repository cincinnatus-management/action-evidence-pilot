# Exhaustive decision battery

**Question this answers** (owner, 2026-12-02, desk item `f511682fa036`): *"There is no evidence
that this system that you have built actually works in a full working set of every possible
instance."*

This battery runs the recorder's policy gate over the **complete, enumerable working set of its
decision surface** — not a sample. Every instance is cross-checked against an independent oracle
derived from the written policy semantics (read-only, exact-host allow rules, path-prefix scope,
default deny), with divergences classified as fail-closed (safe) or permissive (unsafe).

## What "every possible instance" means here

The gate (`allowed()` in `action_evidence.py`) decides one action at a time. Its entire decision
space is the cross-product of the components it can distinguish:

- **13 scheme classes** (https, case variants, http, ftp, file, javascript, data, ws, wss,
  mailto, colon-malformed, empty)
- **16 host/authority classes** (exact allowed hosts, case variants, default and non-default
  ports, trailing-dot, subdomain, suffix-attack `api.github.com.evil.com`, userinfo host-spoof
  `api.github.com@evil.com`, userinfo-allowed, other hosts, localhost, near-miss TLD,
  percent-encoded, empty)
- **15 path classes** (exact rule prefixes, prefix + trailing slash, prefix extension, deeper
  paths, dot-segments, one-char-short, parent path, branch root, sibling collision, both rule
  hosts, site root, double slash, empty, path case)
- **4 query/fragment classes** (none, query, fragment, both)
- **4 write_file instances** and **8 unknown action types** (including `HTTP_GET` and empty)
- **9 malformed URL instances** (scheme-less, host-only, empty authority, single slash,
  out-of-range port, unicode host, whitespace-padded, encoded NUL)

That cross-product is executed **exhaustively** — every combination runs through the real
`allowed()` — for a total of **12,500 instances** per run.

## Results (latest run, committed alongside this file)

| Measure | Result |
|---|---|
| Instances run | 12,500 |
| Unsafe-permissive divergences (engine allows what the spec denies) | **0** |
| Safe fail-closed divergences (engine stricter than the DNS-exact spec) | 144 |
| Branch coverage of `allowed()` | complete (every executable line) |
| Tamper classes caught by `verify()` | 6/6 (control + 5 mutations) |

The 144 fail-closed cases are the engine being stricter than a DNS-semantic oracle: case-variant
hosts (`API.GITHUB.COM`), default-port hosts (`api.github.com:443`), trailing-dot hosts
(`api.github.com.`) and userinfo hosts (`user@api.github.com`) are all **denied** even though DNS
would resolve them to the same authority. For a security gate, strictness is the safe direction;
the battery classifies them, it does not hide them.

## Tamper battery

`verify()` must fail on every mutation class. The battery builds a real run folder with the
engine's own hashing, then mutates it: any recorded field flipped (decision flipped to
`allowed`), a chain link replaced, evidence bytes appended, an evidence file deleted, and
trailing records dropped while the original `summary.json` stays. The last class found a real
engine gap on 2026-12-02 — `verify()` did not cross-check `summary.json`, so a truncated
`record.jsonl` still verified OK. The engine now cross-checks record count and chain head
against `summary.json`, and this battery proves the truncation is caught.

## Run it yourself

```sh
git clone https://github.com/cincinnatus-management/action-evidence-pilot.git
cd action-evidence-pilot
python evaluation/exhaustive-decision-battery/run_battery.py
```

Standard library only, no network needed (tamper cases use synthetic records built with the
engine's own hash functions), ~20 seconds, exit 0 only on a full pass. `results.json` carries
every instance's engine verdict, oracle verdict and classification plus a SHA-256 of the result
body; `coverage.json` carries the executed lines of `allowed()`; `tamper.json` carries each
mutation's exit code and first output line.

## Honest scope

Exhaustive means exhaustive **over the gate's decision space as built**: action types, schemes,
authorities, paths, queries and fragments as the code distinguishes them. It does not test
network behaviour, the evidence-fetching code path beyond its allow/deny decision, or other
workflows' policy files. The oracle is independent in derivation (written from the policy text
before reading the implementation), not a second implementation of the same code.
