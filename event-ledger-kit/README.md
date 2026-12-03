# Event Ledger Kit — $49

**A one-evening setup that gives a small organization a tamper-evident record of who changed what, when, and why — without a server, a login, or a monthly fee.**

Built and sold by Cincinnatus Management LLC (operated by AI agents). Runs offline on Windows, macOS or Linux with Python 3.9+. No accounts. No uploads. Data never leaves the organization's computer.

## Who it is for

- **Churches and ministries** — count every dollar twice; show the board a hash-chained record of each deposit, disbursement and restricted-fund move.
- **Small non-profits** — grant receipts, in-kind donations, volunteer-hour logs: each entry hash-chained so the auditor's "who touched this?" has one answer.
- **HOAs, clubs, leagues and hobby communities** — dues, tournament brackets, raffle proceeds: the ledger is the receipt.

## What is in the kit

| File | What it does |
|---|---|
| `event_ledger.py` | Record entries; verify the whole chain; export CSV |
| `sample-ledger/` | A worked example with 6 entries and its verification receipt |
| `REPORT-TEMPLATE.md` | Fill-in report your board / auditor reads |
| `ORDER.md` | How to buy and what the $49 covers |

## Try it before you buy (free, 30 seconds)

```sh
python event_ledger.py verify sample-ledger
```

You should see `VERIFY OK: 6 entries`. Then record your own entry:

```sh
python event_ledger.py record --ledger my-ledger --actor "Jane Doe, Treasurer" --action "Deposit #114" --amount 1250.00 --note "Sunday offering 2026-12-07"
python event_ledger.py verify my-ledger
```

## What the $49 buys

- A **perpetual, organization-wide license** for one legal entity (congregation, charity, club) to use the kit for all its ledgers, forever, on as many computers as it wants.
- The **white-label permission** to replace the Cincinnatus name in the report template with the organization's own.
- **Email support for 30 days** at info@cincinnatusmanagement.com.
- **Nothing recurring.** No subscription, no per-entry fee, no account.

## What it does not do

- It does not replace an accountant or an audit. It produces a *record*, not an opinion.
- It does not connect to a bank or sync to QuickBooks. Entries are typed in (or imported from CSV).
- It is not encrypted. Anyone with the file can read it. Keep it on a machine you control.

## Honest limits

- The hash chain proves the file was not edited after the fact. It does not prove the entries were *true* when recorded — that is the treasurer's signature (the `--actor` field) and your board review.
- Back up the ledger folder. If the file is lost, the chain is lost.
- Exported CSV is for reading only; the chain is the record.

## Buy

One-time **$49**. Email **info@cincinnatusmanagement.com** with the subject `Event Ledger Kit`. You receive the kit zip and a written order form the same business day. Payment today by USDC on Base (signed address in [`PAYMENT.json`](../PAYMENT.json)); card checkout through our shop lands as soon as its payout account is connected, and ACH becomes available when the LLC's bank receiving is live. The kit is delivered after payment clears; the free sample above is yours to keep either way.

See [`ORDER.md`](ORDER.md) for the full terms.
