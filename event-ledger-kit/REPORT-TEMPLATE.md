# [Organization Name] — Ledger Integrity Report

**Period covered:** ____ to ____
**Prepared by:** ____, [role]  
**Chain head at report date:** `____________` (paste the last line of `python event_ledger.py verify <ledger>`)

## Summary

| Item | Value |
|---|---|
| Entries in period | ____ |
| Opening balance | $____ |
| Total in | $____ |
| Total out | $____ |
| Closing balance | $____ |
| Verification result | VERIFY OK / VERIFY FAIL |

## Who recorded what

| Actor | Entries | In | Out |
|---|---|---|---|
| | | | |
| | | | |

## Restricted-fund movements in period

| # | Date | From | To | Amount | Authority (motion/minutes ref) |
|---|---|---|---|---|---|
| | | | | | |

## How a reviewer verifies this report

1. Obtain the ledger folder from the treasurer.
2. Run `python event_ledger.py verify <folder>`. The output must read `VERIFY OK` and the chain head must match the one printed above.
3. Run `python event_ledger.py export <folder> check.csv` and compare the totals to this report.
4. Any mismatch is a finding. Stop and ask the treasurer to explain before relying on the figures.

## Statement

This report was produced from the organization's Event Ledger Kit. The kit's verification shows the ledger file has not been altered since each entry was recorded. The figures are the organization's own entries; the kit does not audit them.

Signed: ______________________  Date: ________
