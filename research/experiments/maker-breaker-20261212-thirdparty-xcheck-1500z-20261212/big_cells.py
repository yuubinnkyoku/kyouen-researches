#!/usr/bin/env python3
# big_cells.py — re-run the published brute.py on the 11 large n=4 cells that
# close k*(4,b) for b=1,2,3 (plus the remaining k>=3 cells that are not
# covered by the fill bound).  Asserts outcome/states/edges vs results.json.
# (4,6,3), (4,7,2), (4,7,3) are NOT re-run: their outcomes follow from the
# proved fill bound k + b(k-1) > n^2 (see fill_bound_check.py).
import json, time
from brute import Game
import os
HERE = os.path.dirname(os.path.abspath(__file__))

CELLS = [(4, 6, 1), (4, 7, 1), (4, 5, 2), (4, 6, 2), (4, 5, 3), (4, 4, 3),
         (4, 5, 1), (4, 4, 2), (4, 3, 3), (4, 3, 2), (4, 4, 1)]

def main():
    pub = {(c['n'], c['k'], c['b']): c
           for c in json.load(open(os.path.join(HERE, 'results.json')))['cells']}
    ok = bad = 0
    for (n, k, b) in CELLS:
        t0 = time.time()
        r = Game(n, k, b).solve()
        p = pub[(n, k, b)]
        match = (r['outcome'] == p['outcome'] and r['states'] == p['states']
                 and r['edges'] == p['edges'])
        ok += match
        bad += not match
        print(f"({n},{k},{b}): rerun={r['outcome']} {r['states']}/{r['edges']} "
              f"vs pub={p['outcome']} {p['states']}/{p['edges']} "
              f"[{time.time()-t0:.1f}s] -> {'MATCH' if match else 'BAD'}", flush=True)
    print(f"BIG_CELLS OK={ok} BAD={bad}")

if __name__ == '__main__':
    main()
