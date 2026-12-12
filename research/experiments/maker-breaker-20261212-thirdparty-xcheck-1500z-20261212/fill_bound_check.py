#!/usr/bin/env python3
# fill_bound_check.py — the three n=4 cells NOT re-run by brute.py here,
# (4,6,3), (4,7,2), (4,7,3), are Breaker wins by the proved fill bound:
# before Maker's k-th move the board has k-1 Maker and b(k-1) Breaker
# stones, so if k + b*(k-1) > n^2 no point remains and Maker can never reach
# k.  This script checks (a) the bound holds for exactly those three cells
# among the 36 n=3,4 cells, (b) results.json indeed says breaker for them,
# and (c) no cell that results.json calls maker satisfies the bound.
import json
import os
HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    pub = {(c['n'], c['k'], c['b']): c
           for c in json.load(open(os.path.join(HERE, 'results.json')))['cells']}
    fills = sorted(x for x in pub if x[0] <= 4 and x[1] + x[2] * (x[1] - 1) > x[0] ** 2)
    expected = [(3, 4, 2), (3, 4, 3), (3, 5, 2), (3, 5, 3),
                (4, 5, 3), (4, 6, 3), (4, 7, 2), (4, 7, 3)]
    print("cells with k + b(k-1) > n^2 among n<=4:", fills)
    a = fills == expected
    b = all(pub[x]['outcome'] == 'breaker' for x in fills)
    contradiction = sorted(x for x in pub if x[0] <= 4 and x[1] + x[2] * (x[1] - 1) > x[0] ** 2
                           and pub[x]['outcome'] == 'maker')
    print("fill-bound cells all breaker in results.json:", b)
    print("maker cells satisfying the bound (must be empty):", contradiction)
    # monotonicity in k among completed cells (README claims 0 violations):
    # no (n,b) column has a maker cell above a breaker cell.
    by_nb = {}
    for x in pub:
        if pub[x]['status'] == 'ok':
            by_nb.setdefault((x[0], x[2]), []).append(x)
    violations = []
    for key, lst in by_nb.items():
        lst.sort()
        seen_breaker = False
        for x in lst:
            if pub[x]['outcome'] == 'breaker':
                seen_breaker = True
            elif seen_breaker:
                violations.append(x)
    print("monotonicity-in-k violations (must be empty):", violations)
    print("FILL_BOUND_CHECK OK" if (a and b and not contradiction and not violations) else "FILL_BOUND_CHECK BAD")

if __name__ == '__main__':
    main()
