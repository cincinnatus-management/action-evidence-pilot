# Real-scale send record (sample run output)

Demonstration record for the [Action-Evidence Pilot](../): what a working-scale
agent action-evidence trail looks like for outbound business operations,
read straight from the live business mailbox store, not hand-entered.

- `record.jsonl` - 59 outbound events (2026-11-23 to 2026-12-02),
  one row per message: id, thread, recipient, subject, timestamp, delivery status.
- `summary.json` - method, totals, dead-address list, coverage honesty.
- Generated 2026-12-02T20:41:31Z by Cincinnatus Management LLC's operations (pericles seat).

What makes this a real-scale record rather than a toy demo:

1. It is a read-only dump of the live message store of a real business
   mailbox (169 cached messages at read time; 59 outbound rows).
2. Delivery is not assumed: 9 rows are marked `bounced` after the
   2026-12-02 audit found 9 failure notices and 8 dead addresses.
3. 20 rows are additionally backed by send-time receipt files with
   SHA-256 hashes on the source machine; the rest carry the store row ids.
4. The record states its own bounds (store cache window, receipt coverage),
   rather than hiding them.

Verification at this scale is the product: same recorder, same store read,
one row per action. See the pilot README for the 4-action toy example and
ORDER.md for terms.
