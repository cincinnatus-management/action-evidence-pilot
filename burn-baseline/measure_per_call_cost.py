#!/usr/bin/env python3
"""Per-call machine-cost baseline for AI agent activity (burn-elimination harness).

Reads a council-style cost ledger (JSON: {"entries": [...]}) and computes
activity-normalized attributable machine cost per agent call:

    machine_usd_per_call = sum(machine_usd) / sum(all_agent_calls)

over trailing windows. Fixed subscription cost (subscription_usd) is EXCLUDED
from the per-call metric: it does not scale with activity and is not
card-route-reducible. Denominator is all_agent_calls (all host agent calls),
not council-only calls, so zombie/legacy burn stays attributable.

Usage:
  export COUNCIL_LEDGER_PATH=/path/to/council-ledger.json
  python measure_per_call_cost.py [--days 7] [--out baseline.json]
"""
import argparse, collections, datetime, json, os, sys, time


def load_entries(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f).get("entries", [])


def iso(ts):
    return datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def aggregate(entries):
    calls = sum(int(e.get("all_agent_calls", 0)) for e in entries)
    machine = sum(float(e.get("machine_usd", 0.0)) for e in entries)
    subscription = sum(float(e.get("subscription_usd", 0.0)) for e in entries)
    return {
        "all_agent_calls": calls,
        "machine_usd": round(machine, 4),
        "subscription_usd_excluded": round(subscription, 4),
        "machine_usd_per_call": round(machine / calls, 6) if calls else None,
    }


def main():
    ap = argparse.ArgumentParser(description="Per-call machine-cost baseline harness")
    ap.add_argument("--ledger", default=os.environ.get("COUNCIL_LEDGER_PATH", ""))
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--out", default=None, help="optional path to write result JSON")
    args = ap.parse_args()
    if not args.ledger:
        sys.exit("set COUNCIL_LEDGER_PATH or pass --ledger <path>")
    entries = load_entries(args.ledger)
    ref = time.time()
    windows = {}
    for label, secs in (("trailing_24h", 86400), ("trailing_%dd" % args.days, args.days * 86400)):
        sel = [e for e in entries if float(e.get("from", 0)) >= ref - secs]
        windows[label] = aggregate(sel)
    by_day = collections.defaultdict(list)
    for e in entries:
        by_day[iso(float(e["from"]))[:10]].append(e)
    per_day = {d: aggregate(by_day[d]) for d in sorted(by_day)[-args.days:]}
    result = {
        "generated_utc": iso(ref),
        "denominator": "all_agent_calls",
        "method": "sum(machine_usd)/sum(all_agent_calls); fixed subscription_usd excluded",
        "windows": windows,
        "per_day_utc": per_day,
    }
    line = json.dumps(result)
    print(line)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(line + "\n")


if __name__ == "__main__":
    main()
