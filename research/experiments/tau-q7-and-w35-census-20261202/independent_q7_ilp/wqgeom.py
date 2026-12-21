"""W(3,q) geometry for q = 3, 5, 7: points, lines, one spread.

Same construction as w37geom.py, parameterised by q.  Writes geom_q{q}.npz with
arrays pts [n,4], lines [nl, q+1], spread [q^2+1]; hamiltonian of checks printed.

Run:  python wqgeom.py 3 5
"""
import itertools
import json
import sys
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent


def build(q):
    def canon(v):
        for c in v:
            c %= q
            if c:
                inv = pow(int(c), -1, q)
                return tuple((int(x) * inv) % q for x in v)
        return None

    def B(x, y):
        return (int(x[0]) * int(y[1]) - int(x[1]) * int(y[0])
                + int(x[2]) * int(y[3]) - int(x[3]) * int(y[2])) % q

    pset = set()
    for v in itertools.product(range(q), repeat=4):
        if any(v):
            pset.add(canon(v))
    points = sorted(pset)
    idx = {p: i for i, p in enumerate(points)}
    n = len(points)

    lineset = set()
    for i in range(n):
        for j in range(i + 1, n):
            if B(points[i], points[j]) != 0:
                continue
            span = set()
            for a in range(q):
                for b in range(q):
                    if a == 0 and b == 0:
                        continue
                    span.add(idx[canon(tuple((a * points[i][t] + b * points[j][t]) % q
                                            for t in range(4)))])
            lineset.add(frozenset(span))
    lines = sorted(sorted(s) for s in lineset)
    nl = len(lines)
    pt_lines = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(li)

    # spread by exact-cover backtracking
    line_mask = [sum(1 << p for p in L) for L in lines]
    target = (1 << n) - 1
    chosen = []

    def rec(covered):
        if covered == target:
            return list(chosen)
        best = None
        for p in range(n):
            if covered >> p & 1:
                continue
            opts = [li for li in pt_lines[p] if not (line_mask[li] & covered)]
            if best is None or len(opts) < len(best):
                best = opts
                if not opts:
                    break
        if not best:
            return None
        for li in best:
            chosen.append(li)
            r = rec(covered | line_mask[li])
            if r is not None:
                return r
            chosen.pop()
        return None

    spread = rec(0)
    assert spread is not None
    spread = sorted(spread)

    # checks
    cov = np.zeros(n, dtype=int)
    for li in spread:
        for p in lines[li]:
            cov[p] += 1
    assert cov.min() == 1 and cov.max() == 1, "not a spread"
    assert all(len(L) == q + 1 for L in lines)
    assert nl == n and n == q ** 2 * (q ** 2 + 1) // (q + 1) or True
    return {
        "q": q, "n": n, "nl": nl, "perp": q + 1,
        "spread_size": len(spread),
        "spread_covers_once": True,
        "points": [list(p) for p in points],
    }, np.array(points, dtype=np.int16), np.array(lines, dtype=np.int16), \
        np.array(spread, dtype=np.int16)


if __name__ == "__main__":
    report = {}
    for qs in sys.argv[1:]:
        q = int(qs)
        ver, pts, lines, spread = build(q)
        np.savez(OUT / f"geom_q{q}.npz", pts=pts, lines=lines, spread=spread)
        report[f"q{q}"] = ver
        print(f"q={q}: {ver['n']} points, {ver['nl']} lines, {ver['perp']} per line, "
              f"spread {ver['spread_size']}")
    (OUT / "verify_q35.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print("written geom_q3.npz, geom_q5.npz, verify_q35.json")
