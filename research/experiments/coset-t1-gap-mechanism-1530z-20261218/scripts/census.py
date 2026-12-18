#!/usr/bin/env python3
"""Class census for q0=2 type-c cosets B (m odd): W, D, failure status.

Regenerates census-<LIMIT>.json (rows = [m, |B|, W, D, fail], w2 = W=2 mod 4 non-failure
classes, failures). Runtime ~4 min for LIMIT=200000.
"""
import sys, json, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kyouen_lib import spf_sieve, coset_B, spans

def main():
    LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    spf = spf_sieve(LIMIT + 1)
    t0 = time.time()
    rows, w2, failures = [], [], []
    for m in range(1, LIMIT + 1, 2):
        B = coset_B(m, spf)
        if len(B) < 5: continue
        W, D = spans(B)
        fail = (W == D)
        rows.append([m, len(B), W, D, fail])
        if fail: failures.append([m, len(B), W, D])
        elif W % 4 == 2: w2.append([m, len(B), W, D, D - W])
    out = {"limit": LIMIT, "classes": len(rows), "failures": len(failures),
           "w2_gap_classes": len(w2), "rows": rows, "w2": w2, "failures": failures}
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", f"census-{LIMIT}.json")
    json.dump(out, open(path, "w"))
    print(f"limit {LIMIT} classes {len(rows)} failures {len(failures)} w2 {len(w2)} elapsed {round(time.time()-t0,1)}s")
    bad = [f for f in failures if f[2] % 8 != 0]
    print("failures with W%8 != 0:", len(bad))

if __name__ == "__main__":
    main()
