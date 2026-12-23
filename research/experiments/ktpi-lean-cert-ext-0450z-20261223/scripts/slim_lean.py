#!/usr/bin/env python3
"""slim_lean.py — lean-record slimming for ktpi lean certificates.

Replaces the huge integer fields (minTT, Xw, Xd) of a lean-scan record with
{sha256, digits}, keeping every other field. Same convention as
ktpi-shadow-1600z-20261219/outputs/lean-131-266-slim.jsonl (the j<=266
certificate publication), so the two slim files can be concatenated.

Usage: slim_lean.py IN OUT
"""
import json, hashlib, sys


def slim_record(r):
    out = {}
    for k, v in r.items():
        if k in ("minTT", "Xw", "Xd") and isinstance(v, str):
            out[k] = {"sha256": hashlib.sha256(v.encode()).hexdigest(),
                      "digits": len(v.lstrip("0") or "0")}
        else:
            out[k] = v
    return out


def main():
    inp, outp = sys.argv[1], sys.argv[2]
    n = 0
    with open(inp) as f, open(outp, "w") as g:
        for line in f:
            line = line.strip()
            if not line:
                continue
            g.write(json.dumps(slim_record(json.loads(line)), sort_keys=True) + "\n")
            n += 1
    print("slim:", n, "records ->", outp)


if __name__ == "__main__":
    main()
