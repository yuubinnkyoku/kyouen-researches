#!/usr/bin/env python3
"""Independent cross-check of the m=52 sweep outputs (reclaim4, 1303z session).

Deliberately does NOT reuse agg_m33plus.py code paths: re-derives every
invariant from the raw files with independent logic.
  X1. family: 24 files, per (Y) exactly-once ia tiling of [0, 22100),
      per-Y configs sum == 22100^2, witness counters (a0,a1,a2) all zero,
      3Y safe totals identical (row-mirror symmetry), deep totals reported.
  X2. fast: dx52_x.jsonl has exactly 13 lines, in profiles13.txt order,
      every line mode=fast, m=52, count present; all counts zero.
  X3. closure: closure_check_52.jsonl verdict closed, lemma_not_killed 0.
  X4. temp files: all 13 dx52_tmp_*.json individually valid (mode/m/prof).
Prints PASS/BAD per check and a final verdict line.
"""
import json, os, sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
M = 52
NSUB = comb(M, 3)

def bad(tag, msg):
    print(f"BAD {tag}: {msg}")
    return 1

def main():
    rc = 0
    # X1 family
    fam = {}
    for Y in (0, 1, 2):
        rows = []
        for c in range(8):
            fn = os.path.join(HERE, f"family_{M}_Y{Y}_c{c}.raw")
            if not os.path.exists(fn):
                rc |= bad("X1", f"missing {fn}"); continue
            d = json.loads(open(fn).read().strip().splitlines()[-1])
            if d["m"] != M or d["Y"] != Y:
                rc |= bad("X1", f"{fn}: m/Y mismatch {d}")
            rows.append(d)
        rows.sort(key=lambda d: d["ia"][0])
        pos = 0
        for d in rows:
            lo, hi = d["ia"]
            if lo != pos:
                rc |= bad("X1", f"Y={Y}: tiling gap at {lo} (expected {pos})")
            pos = hi
        if pos != NSUB:
            rc |= bad("X1", f"Y={Y}: covered to {pos} != {NSUB}")
        cfg = sum(d["configs"] for d in rows)
        if cfg != NSUB * NSUB:
            rc |= bad("X1", f"Y={Y}: configs {cfg} != {NSUB*NSUB}")
        wit = sum(d["a0"] + d["a1"] + d["a2"] for d in rows)
        if wit != 0:
            rc |= bad("X1", f"Y={Y}: witness counters sum {wit} != 0")
        fam[Y] = {"configs": cfg, "safe": sum(d["safe"] for d in rows),
                  "deep": sum(d["deep"] for d in rows), "chunks": len(rows)}
        print(f"X1 Y={Y}: chunks={len(rows)} configs={cfg} safe={fam[Y]['safe']} deep={fam[Y]['deep']} witnesses=0")
    safes = {fam[Y]["safe"] for Y in (0, 1, 2)}
    if len(safes) != 1:
        rc |= bad("X1", f"3Y safe totals differ: {safes}")
    else:
        print(f"X1 3Y-safe-identity: {safes.pop()} (row-mirror symmetry consistent)")

    # X2 fast assembled file
    xfile = os.path.join(HERE, f"dx{M}_x.jsonl")
    profs = [l.strip() for l in open(os.path.join(HERE, "profiles13.txt")) if l.strip()]
    if not os.path.exists(xfile):
        rc |= bad("X2", f"missing {xfile}")
    else:
        lines = [l for l in open(xfile).read().splitlines() if l.startswith("{")]
        if len(lines) != 13:
            rc |= bad("X2", f"dx{M}_x.jsonl has {len(lines)} lines != 13")
        for i, (p, l) in enumerate(zip(profs, lines)):
            d = json.loads(l)
            if d.get("mode") != "fast" or d.get("m") != M or d.get("prof") != p:
                rc |= bad("X2", f"line {i}: expected fast/{M}/{p}, got {d}")
            if d.get("count") != 0:
                rc |= bad("X2", f"profile {p}: count {d.get('count')} != 0")
        if len(set(json.loads(l)["prof"] for l in lines)) != 13:
            rc |= bad("X2", "duplicate profiles in dx file")
        print(f"X2 fast: 13/13 lines in profiles13.txt order, all count=0")

    # X4 temp files individually
    for p in profs:
        tf = os.path.join(HERE, f"dx{M}_tmp_{p.replace(',','_')}.json")
        if not os.path.exists(tf):
            rc |= bad("X4", f"missing temp {tf}"); continue
        d = json.loads(open(tf).read().strip())
        if d.get("mode") != "fast" or d.get("m") != M or d.get("prof") != p or d.get("count") != 0:
            rc |= bad("X4", f"temp {p}: {d}")
    print("X4 temps: 13/13 valid")

    # X3 closure
    cfile = os.path.join(HERE, f"closure_check_{M}.jsonl")
    if not os.path.exists(cfile):
        rc |= bad("X3", f"missing {cfile}")
    else:
        rows = [json.loads(l) for l in open(cfile) if l.startswith("{")]
        ok = len(rows) == 1 and rows[0].get("verdict") == "closed" and rows[0].get("lemma_not_killed") == 0
        if not ok:
            rc |= bad("X3", f"closure ledger: {rows}")
        else:
            print(f"X3 closure: verdict=closed lemma_not_killed=0 ({rows[0].get('killed','?')}/{rows[0].get('total','?')} killed)")

    print("XCHECK " + ("ALL PASS" if rc == 0 else "FAILED"))
    sys.exit(rc)

if __name__ == "__main__":
    main()
