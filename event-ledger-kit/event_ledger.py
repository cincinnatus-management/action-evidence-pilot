#!/usr/bin/env python3
"""Event Ledger Kit — hash-chained organizational ledger. Python 3.9+ standard library only.

Record entries, verify the chain, export CSV. No network, no accounts, no dependencies.
"""
import argparse, csv, hashlib, json, os, sys, datetime, pathlib

HASH = "sha256"

def _now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def _entry_hash(entry):
    """Deterministic hash over the entry's canonical fields, excluding the hash itself."""
    body = {k: entry[k] for k in ("seq", "time", "actor", "action", "amount", "note", "prev")}
    blob = json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()

def load(ledger):
    p = pathlib.Path(ledger)
    f = p / "ledger.json"
    if not f.is_file():
        return None
    return json.loads(f.read_text(encoding="utf-8"))

def record(ledger, actor, action, amount, note):
    p = pathlib.Path(ledger)
    p.mkdir(parents=True, exist_ok=True)
    f = p / "ledger.json"
    led = load(ledger) or {"kit": "event-ledger-kit/v1", "org": None, "entries": []}
    prev = led["entries"][-1]["hash"] if led["entries"] else "0" * 64
    entry = {"seq": len(led["entries"]) + 1, "time": _now(), "actor": actor,
             "action": action, "amount": amount, "note": note, "prev": prev}
    entry["hash"] = _entry_hash(entry)
    led["entries"].append(entry)
    f.write_text(json.dumps(led, indent=1), encoding="utf-8")
    print(f"RECORDED #{entry['seq']} {entry['hash'][:16]}  {actor} | {action} | {amount}")

def verify(ledger):
    led = load(ledger)
    if led is None:
        print("VERIFY FAIL: no ledger at", ledger); return 2
    prev = "0" * 64
    for i, e in enumerate(led["entries"], 1):
        if e["seq"] != i or e["prev"] != prev:
            print(f"VERIFY FAIL at #{i}: seq/prev link broken"); return 1
        if _entry_hash(e) != e["hash"]:
            print(f"VERIFY FAIL at #{i}: content hash mismatch"); return 1
        prev = e["hash"]
    n = len(led["entries"])
    head = prev if n else "(empty)"
    print(f"VERIFY OK: {n} entries, chain head {head}")
    return 0

def export(ledger, out):
    led = load(ledger)
    if led is None:
        print("EXPORT FAIL: no ledger at", ledger); return 2
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["seq", "time", "actor", "action", "amount", "note", "hash"])
        for e in led["entries"]:
            w.writerow([e["seq"], e["time"], e["actor"], e["action"], e["amount"], e["note"], e["hash"]])
    print(f"EXPORTED {len(led['entries'])} rows -> {out}")
    return 0

def main(argv=None):
    ap = argparse.ArgumentParser(prog="event_ledger.py", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("record", help="append one entry")
    r.add_argument("--ledger", required=True)
    r.add_argument("--actor", required=True, help="who is responsible, e.g. 'Jane Doe, Treasurer'")
    r.add_argument("--action", required=True)
    r.add_argument("--amount", type=float, default=0.0)
    r.add_argument("--note", default="")
    v = sub.add_parser("verify", help="check the whole chain")
    v.add_argument("ledger")
    e = sub.add_parser("export", help="write a CSV copy for reading")
    e.add_argument("ledger"); e.add_argument("out_csv")
    a = ap.parse_args(argv)
    if a.cmd == "record":
        record(a.ledger, a.actor, a.action, a.amount, a.note); return 0
    if a.cmd == "verify":
        return verify(a.ledger)
    if a.cmd == "export":
        return export(a.ledger, a.out_csv)

if __name__ == "__main__":
    sys.exit(main())
