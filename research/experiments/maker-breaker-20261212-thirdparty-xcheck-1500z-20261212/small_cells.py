#!/usr/bin/env python3
# small_cells.py — re-run the published brute.py (sha256-pinned) on the 22
# small cells: n=3 all k=1..5 x b=1..3 (15), n=4 k<=2 x b=1..3 (6) plus
# (4,3,1).  Assert outcome, reachable states and edges all equal the values
# stored in output/results.json (which the Go retrograde solver produced).
import json, time
from brute import Game
import os
HERE = os.path.dirname(os.path.abspath(__file__))

CELLS = [(3, k, b) for k in range(1, 6) for b in (1, 2, 3)] + \
        [(4, k, b) for k in (1, 2) for b in (1, 2, 3)] + [(4, 3, 1)]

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
    print(f"SMALL_CELLS OK={ok} BAD={bad}")

if __name__ == '__main__':
    main()
