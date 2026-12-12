# burn-baseline

Per-call machine-cost measurement harness for the local offload / burn-elimination lane.

- `measure_per_call_cost.py` - stdlib-only CLI. Point it at a council-style cost ledger
  via `--ledger` or `COUNCIL_LEDGER_PATH`; emits activity-normalized attributable
  machine cost per agent call (denominator: all_agent_calls; fixed subscription cost
  excluded) for trailing-24h / trailing-Nd windows plus a per-day breakdown.
- `baseline-2026-12-12.json` - committed pre-intervention baseline. Anchor:
  **$0.000323 per call** (proposal failure_condition gate value for m2). The
  committed dispatch-anchored window measures $0.000315/call (calls and
  machine_usd in baseline-2026-12-12.json); trailing-24h windows ending later
  the same day place the same-day baseline at $0.000325/call, bracketing the
  anchor. m2 compares against 0.000323 per the lane's failure_condition.

Success gate for the lane: machine_usd_per_call at the 168h close at least 15% below
baseline, evidenced by a named committed intervention with before/after samples.
No secrets, no host paths, no personal identifiers: the ledger path is a runtime argument.
