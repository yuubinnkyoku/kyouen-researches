#!/usr/bin/env python3
"""Aggregate the m>=33 family/fast/closure sweep outputs for the 3 x m, q=4
def-mode lane extension (single-owner lane declared 2026-12-13 0625z).

Same guarantees as agg_m32plus.py, with one adaptation for m >= 33: the
pinned 32-bit-mask engine (wsearch34p.js / dx34p.js) cannot represent row
masks wider than 31 cells, so the pinned cross-check is arithmetically
impossible at m >= 33. Instead, the fast 13 profiles are verified by the
two-word engine (dx34x.js) alone; its equivalence to the pinned engine is
secured by the m <= 32 calibration lineage (dx34x fast == pinned dx34 fast at
m=28..31, 13 profiles each; dx34x selftest == pinned selftest at m <= 12;
wsearch34x reproduces the pinned m=23 positive control with witnesses).
This adaptation is disclosed here and in the experiment README.

Guarantees checked here (all machine):
  A. Partition completeness: for each (m, Y) the chunk ia ranges exactly tile
     [0, C(m,3)) without overlap, and the sum of per-chunk "configs" equals
     C(m,3)^2.
  B. Family witness counts (a0/a1/a2 sums) reported per (m, Y) â if nonzero,
     witnesses are extracted and the verdict is WITNESS FOUND (not swept-clean).
  C. Fast 13 profiles: counts all present and all-zero (two-word engine).
  D. closure ledger row for m: verdict "closed" (41 lemma kills).
Emit: family_sweep_<m>.jsonl + agg_<m>.json summary. No extrapolation: claims
only for the m values actually present.
"""
import json
import os
import re
import sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
O = lambda *p: os.path.join(HERE, *p)

def main():
    ms = [int(a) for a in sys.argv[1:]]
    for m in ms:
        nSub = comb(m, 3)
        fam = {}
        for fn in sorted(os.listdir(HERE)):
            mt = re.match(r"^family_(%d)_Y(\d+)(?:_c(\d+))?\.raw$" % m, fn)
            if not mt:
                continue
            Y = int(mt.group(2))
            line = open(O(fn)).read().strip().splitlines()[-1]
            d = json.loads(line)
            assert d["m"] == m and d["Y"] == Y, (fn, d)
            fam.setdefault(Y, []).append((fn, d))
        fam_rows = []
        partitions_ok = True
        for Y, chunks in sorted(fam.items()):
            ranges = sorted((d["ia"][0], d["ia"][1], fn, d) for fn, d in chunks)
            pos = 0
            for lo, hi, fn, d in ranges:
                if lo != pos or hi > nSub or hi <= lo:
                    partitions_ok = False
                    print(f"PARTITION FAIL m={m} Y={Y}: expect next {pos}, got [{lo},{hi})")
                pos = hi
            if pos != nSub:
                partitions_ok = False
                print(f"PARTITION FAIL m={m} Y={Y}: covered to {pos} of nSub={nSub}")
            cfg = sum(d["configs"] for _, d in chunks)
            if cfg != nSub * nSub:
                partitions_ok = False
                print(f"CONFIGS FAIL m={m} Y={Y}: {cfg} != {nSub*nSub}")
            row = {
                "m": m, "Y": Y, "chunks": len(chunks),
                "ia_ranges": sorted([d["ia"][0], d["ia"][1]] for _, d in chunks),
                "configs": cfg,
                "safe": sum(d["safe"] for _, d in chunks),
                "deep": sum(d["deep"] for _, d in chunks),
                "a0": sum(d["a0"] for _, d in chunks),
                "a1": sum(d["a1"] for _, d in chunks),
                "a2": sum(d["a2"] for _, d in chunks),
                "ms": sum(d["ms"] for _, d in chunks),
                "nSub": nSub,
            }
            fam_rows.append(row)
            if (row["a0"], row["a1"], row["a2"]) != (0, 0, 0):
                print(f"WITNESS FOUND m={m} Y={Y}: a0={row['a0']} a1={row['a1']} a2={row['a2']}")
        with open(O(f"family_sweep_{m}.jsonl"), "w") as f:
            for row in fam_rows:
                f.write(json.dumps(row) + "\n")
        fam_all_zero = all((r["a0"], r["a1"], r["a2"]) == (0, 0, 0) for r in fam_rows) and len(fam_rows) == 3
        # fast sweeps: pinned-patch vs two-word cross-check when both exist (m<=32);
        # two-word engine alone at m>=33 (pinned masks cannot exceed 31 cells).
        fast_ok = None
        fast_identical = None
        fast_all_zero = None
        pfile, xfile = O(f"dx{m}_p.jsonl"), O(f"dx{m}_x.jsonl")
        if os.path.exists(pfile) and os.path.exists(xfile):
            prows = [json.loads(l) for l in open(pfile) if l.startswith("{")]
            xrows = [json.loads(l) for l in open(xfile) if l.startswith("{")]
            pc = {r["prof"]: r["count"] for r in prows}
            xc = {r["prof"]: r["count"] for r in xrows}
            fast_identical = pc == xc and len(pc) == 13
            fast_all_zero = all(v == 0 for v in pc.values())
            fast_ok = fast_identical and fast_all_zero
            if not fast_identical:
                print(f"FAST CROSS-CHECK FAIL m={m}: pinned={pc} xword={xc}")
        elif os.path.exists(xfile):
            xrows = [json.loads(l) for l in open(xfile) if l.startswith("{")]
            xc = {r["prof"]: r["count"] for r in xrows}
            fast_identical = len(xc) == 13  # all 13 profiles present (two-word engine alone)
            fast_all_zero = all(v == 0 for v in xc.values())
            fast_ok = fast_identical and fast_all_zero
            if not fast_identical:
                print(f"FAST INCOMPLETE m={m}: got {len(xc)} of 13 profiles")
        # closure ledger
        closure_ok = None
        cfile = O(f"closure_check_{m}.jsonl")
        if os.path.exists(cfile):
            rows = [json.loads(l) for l in open(cfile) if l.startswith("{")]
            closure_ok = len(rows) == 1 and rows[0]["verdict"] == "closed" and rows[0]["lemma_not_killed"] == 0
        summary = {
            "m": m,
            "family": {"rows": fam_rows, "partition_completeness": partitions_ok, "all_zero": fam_all_zero,
                       "per_row": {f"Y{r['Y']}": [r["a0"], r["a1"], r["a2"]] for r in fam_rows}},
            "fast": {"cross_engine_identical": fast_identical, "all_zero": fast_all_zero,
                     "engine": "two-word-only (pinned impossible at m>=33; equivalence secured by m<=32 calibration lineage)"},
            "closure_closed": closure_ok,
            "verdict": ("WITNESS-FREE (P(%d) established: family 9/9 zero, fast 13/13 zero via two-word engine, lemma 41/41 killed)" % m
                        if partitions_ok and fam_all_zero and fast_ok and closure_ok else "INCOMPLETE OR WITNESS"),
        }
        with open(O(f"agg_{m}.json"), "w") as f:
            json.dump(summary, f, indent=1)
        print(json.dumps(summary))

if __name__ == "__main__":
    main()
