# Real-scale send record (sample run output)

Demonstration record for the [Action-Evidence Pilot](../): what a working-scale
agent action-evidence trail looks like for outbound business operations,
generated from real machine receipts.

- `record.jsonl` - 38 distinct outbound events (Nov 23 - Dec 2, 2026),
  each with its receipt file and receipt SHA-256 prefix on the source machine.
- `summary.json` - totals, method, coverage honesty, dead-address list.
- Generated 2026-12-02T20:37:39Z by Cincinnatus Management LLC's operations (pericles seat).

What makes this a real-scale record rather than a toy demo:

1. Every row is backed by a receipt file with a hash, produced at send time.
2. Delivery is not assumed: 3 rows are marked `bounced` after a
   read-only audit of the live mailbox store found the failure notices
   (60 outbound rows, 9 failures, 8 dead addresses - see summary.json).
3. The two sources (receipt files vs live mailbox store) are reported as
   overlapping, not identical; the gaps are named, not hidden.

Verification on this scale is the product: same recorder, same hash chain,
one row per action. See the pilot README for the 4-action toy example and
ORDER.md for terms.
