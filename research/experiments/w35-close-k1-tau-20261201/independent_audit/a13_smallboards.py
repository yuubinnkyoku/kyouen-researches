"""Recompute ranks of PG(2,2), PG(2,3), AG(2,2), AG(2,3) and check the
W_24 / W_22 moment claims quoted in K1472.

Read-only.
"""
import itertools
import json
import os
from fractions import Fraction

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))


def rank_q(M):
    M = [[Fraction(x) for x in row] for row in M]
    r = 0
    rows, cols = len(M), len(M[0])
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r


def pg2(q):
    # points = 1-dim subspaces of F_q^3
    pts = []
    for v in itertools.product(range(q), repeat=3):
        if any(v):
            c = tuple(x * pow(next(y for y in v if y), -1, q) % q for x in v)
            if c not in pts:
                pts.append(c)
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for p in pts:
        for qv in pts:
            if p == qv:
                continue
            span = set()
            for a in range(q):
                for b in range(q):
                    if a == 0 and b == 0:
                        continue
                    w = tuple((a * x + b * y) % q for x, y in zip(p, qv))
                    w = tuple(z * pow(next(t for t in w if t), -1, q) % q for z in w)
                    span.add(idx[w])
            if len(span) == q + 1:
                lines.add(frozenset(span))
    lines = [sorted(L) for L in lines]
    return pts, lines


def ag2(q):
    pts = [(i, j) for i in range(q) for j in range(q)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for p in pts:
        for d in [(1, 0), (0, 1)] + ([(1, a) for a in range(1, q)] if q > 2 else []) + \
                 ([(1, a) for a in range(1, q)]):
            pass
    # directions: (1,0) and (0,1) and (1,a) for a in F_q
    dirs = [(1, 0), (0, 1)] + [(1, a) for a in range(q)]
    seen = set()
    for p in pts:
        for d in dirs:
            if d in seen:
                pass
            L = []
            for t in range(q):
                w = ((p[0] + t * d[0]) % q, (p[1] + t * d[1]) % q)
                L.append(idx[w])
            lines.add(frozenset(L))
    lines = [sorted(L) for L in lines]
    return pts, lines


for name, builder in (("PG(2,2)", lambda: pg2(2)), ("PG(2,3)", lambda: pg2(3)),
                      ("AG(2,2)", lambda: ag2(2)), ("AG(2,3)", lambda: ag2(3))):
    pts, lines = builder()
    A = [[1 if p in L else 0 for p in range(len(pts))] for L in lines]
    r = rank_q(A)
    print(f"{name}: v={len(pts)} b={len(lines)} k={sorted({len(L) for L in lines})} "
          f"rank={r} corank={len(pts)-r}")

print()
print("== W_24 artifact moment check")
d = json.load(open(os.path.join(
    ROOT, "research/experiments/cis-constant-intersection-20261201/independent_w24/result.json"),
    encoding="utf-8"))
print("  v,b,k:", d["board"]["v"] if "v" in d.get("board", {}) else None,
      d.get("board"))
print("  moment_check:", json.dumps(d.get("moment_check"), ensure_ascii=False)[:1200])

print()
print("== W_22 artifact moment check")
d = json.load(open(os.path.join(
    ROOT, "research/experiments/cis-constant-intersection-20261201/independent_w2223/result.json"),
    encoding="utf-8"))
b22 = d["boards"]["W_22"]
print("  v,b,k,r,lambda:", b22["v"], b22["b"], b22["k"], b22["r"], b22["lambda"])
print("  moment:", json.dumps(b22.get("moment"), ensure_ascii=False)[:1200])
print("  keys:", list(b22))

print()
print("== arithmetic")
print("W_24 lambda2 = C(22,3)/C(6,3) =", Fraction(1540, 20))
print("W_24 lambda3 = C(21,2)/C(5,2) =", Fraction(210, 10))
print("j=2: lambda2*C(3t,2) = b*C(t,2) ->",
      "77*3t(3t-1)/2 = 759*t(t-1)/2 -> 231(3t-1)=759(t-1) -> 693t-231=759t-759 -> 66t=528")
print("j=3 quadratic 32t^2-285t+232 discriminant:",
      285 ** 2 - 4 * 32 * 232, "sqrt:", 227, "roots:", (285 + 227) / 64, (285 - 227) / 64)
print("W_22: 77*C(3,2) =", 77 * 3, " 5*C(11,2) =", 5 * 55)
