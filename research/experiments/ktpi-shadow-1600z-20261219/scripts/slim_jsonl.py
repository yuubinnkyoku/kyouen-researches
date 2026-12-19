#!/usr/bin/env python3
"""slim_jsonl.py — replace exact-integer string fields with sha256+digit count.

Usage: slim_jsonl.py IN OUT [FIELDS ...]   (default fields: the big-int set)
Raw values are exactly reproducible from the kit scripts (deterministic).
"""
import sys, json, hashlib

BIG = ["minTT", "Xw", "Xd", "Wshadow", "Dshadow", "Wdiag", "Ddiag"]


def slim(rec, fields):
    out = {}
    for k, v in rec.items():
        if k in fields and isinstance(v, str) and v.lstrip("-").isdigit():
            h = hashlib.sha256(v.encode()).hexdigest()
            out[k] = {"sha256": h, "digits": len(v.lstrip("-"))}
        else:
            out[k] = v
    return out


def main():
    src, dst = sys.argv[1], sys.argv[2]
    fields = sys.argv[3:] or BIG
    n = 0
    with open(src) as f, open(dst, "w") as g:
        for line in f:
            g.write(json.dumps(slim(json.loads(line), fields)) + "\n")
            n += 1
    print("slimmed %d records -> %s" % (n, dst))


if __name__ == "__main__":
    main()
