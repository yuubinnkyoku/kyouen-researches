#!/usr/bin/env python3
# subgame_5x4_1.py — verify the single n=5 completed cell (5,4,1) without
# building the full 19.9M-state memo (which OOM-kills inside a 1 GB cgroup).
# Maker moves first, so W(5,4,1) = maker iff SOME first move p wins; and the
# winning-first-move property is D4-invariant, so it suffices to evaluate one
# representative per D4 orbit of the 25 points.  For each representative p we
# solve the fixed-first-move subgame g.winner(1 << p, 0, BREAKER, 1) with a
# fresh Game (fresh memo, ~3M states each, well under the memory cap).
# Expected (published): maker for every orbit, first_moves_winning = all 25.
import json, time
from brute import Game, MAKER, BREAKER
import os
HERE = os.path.dirname(os.path.abspath(__file__))

# D4 orbit representatives on the 5x5 grid, index = x + 5*y:
#   0  corner          {0,4,20,24}
#   1  axial near corner {1,3,5,9,15,19,21,23}
#   2  edge midpoint   {2,10,14,22}
#   6  diagonal neighbour of centre {6,8,16,18}
#   7  axial neighbour of centre {7,11,13,17}
#   12 centre          {12}
def orbit(p, n=5):
    x, y = p % n, p // n
    idx = lambda a, b: a + n * b
    return {idx(a, b) for (a, b) in
            ((x, y), (y, x), (n-1-x, y), (x, n-1-y), (n-1-x, n-1-y),
             (n-1-y, x), (y, n-1-x), (n-1-y, n-1-x))}

def main():
    pub = [c for c in json.load(open(os.path.join(HERE, 'results.json')))['cells']
           if c['n'] == 5 and c['k'] == 4 and c['b'] == 1][0]
    reps = [0, 1, 2, 6, 7, 12]
    covered = set()
    results = {}
    for p in reps:
        t0 = time.time()
        g = Game(5, 4, 1)
        w = g.winner(1 << p, 0, BREAKER, 1)
        res = 'maker' if w == MAKER else 'breaker'
        results[p] = {'outcome': res, 'states': len(g.memo), 'edges': g.edges,
                      'seconds': round(time.time() - t0, 1)}
        covered |= orbit(p)
        print(f"orbit rep p={p}: {res} states={len(g.memo)} edges={g.edges} "
              f"[{results[p]['seconds']}s]", flush=True)
    assert covered == set(range(25)), "orbit reps must cover all 25 points"
    all_maker = all(r['outcome'] == 'maker' for r in results.values())
    fm_ok = sorted(pub['first_moves_winning']) == list(range(25))
    print(f"covered points: {len(covered)}/25")
    print(f"all orbits maker: {all_maker}  (published (5,4,1) outcome: {pub['outcome']})")
    print(f"published first_moves_winning == all 25: {fm_ok}")
    print(f"SUBGAME_5X4_1 {'OK' if (all_maker and pub['outcome'] == 'maker' and fm_ok) else 'BAD'}")
    json.dump({'orbits': {str(k): v for k, v in results.items()},
               'all_maker': all_maker,
               'published_outcome': pub['outcome'],
               'published_first_moves_all25': fm_ok},
              open(os.path.join(HERE, 'subgame_5x4_1.json'), 'w'), indent=1)

if __name__ == '__main__':
    main()
