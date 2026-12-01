"""Build W(3,q) lines file for small q (light checks only) - used for
sanity-testing the local search against the known values
tau(W(3,3)) = 11 = q^2+q-1 and tau(W(3,5)) = 29 = q^2+q-1.

usage: python build_wq.py q
writes w<q>_lines.txt
"""
import sys
from pathlib import Path

q = int(sys.argv[1])
OUT = Path(__file__).resolve().parent


def canon(v):
    for c in v:
        c %= q
        if c:
            inv = pow(c, -1, q)
            return tuple((x * inv) % q for x in v)
    return None


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


pset = {canon((a, b, c, d))
        for a in range(q) for b in range(q) for c in range(q) for d in range(q)
        if (a, b, c, d) != (0, 0, 0, 0)}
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

deg = [0] * n
for L in lines:
    for p in L:
        deg[p] += 1
print(f"q={q}: {n} points, {len(lines)} lines, line sizes {sorted({len(L) for L in lines})}, "
      f"degrees {sorted(set(deg))}, expected v=(q+1)(q^2+1)={ (q+1)*(q*q+1) }")
(OUT / f"w{q}_lines.txt").write_text(
    "\n".join(" ".join(str(p) for p in L) for L in lines) + "\n", encoding="utf-8")
