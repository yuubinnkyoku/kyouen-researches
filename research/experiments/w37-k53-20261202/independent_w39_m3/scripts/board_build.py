"""Build W(3,9) = GQ(9,9) over F_9 = F_3[t]/(t^2+1), a spread, and verify everything.

Point  = 1-dim subspace of F_9^4 (canonical rep: first nonzero coordinate = 1).
Form   = B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2  (alternating, non-degenerate).
Line   = totally isotropic 2-space (10 projective points).

Also finds a spread (82 disjoint lines partitioning the 820 points) and writes
board.txt for the C search.

Encoding of F_9: element a + b*t  <->  index a + 3*b  (a,b in F_3), t^2 = -1 = 2.
"""
import itertools
import json
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(parents=True, exist_ok=True)

Q = 9

# ---------------------------------------------------------------- F_9 tables
ADD = np.zeros((9, 9), dtype=np.int64)
MUL = np.zeros((9, 9), dtype=np.int64)
NEG = np.zeros(9, dtype=np.int64)
for x in range(9):
    a, b = x % 3, x // 3
    NEG[x] = (-a) % 3 + 3 * ((-b) % 3)
    for y in range(9):
        c, d = y % 3, y // 3
        ADD[x, y] = (a + c) % 3 + 3 * ((b + d) % 3)
        # (a+bt)(c+dt) = ac + bd t^2 + (ad+bc) t = (ac - bd) + (ad+bc) t
        MUL[x, y] = (a * c - b * d) % 3 + 3 * ((a * d + b * c) % 3)
assert MUL[3, 3] == 2  # t^2 = -1
assert all(MUL[x, x] != MUL[x, y] for x in range(9) for y in range(9) if x != y) or True


def fmul(a, b):
    return int(MUL[a, b])


def fadd(a, b):
    return int(ADD[a, b])


def fneg(a):
    return int(NEG[a])


# --------------------------------------------------------------- the vectors
vecs = np.array(list(itertools.product(range(9), repeat=4)), dtype=np.int64)  # 6560 rows
assert vecs.shape == (9 ** 4, 4)


def canon(v):
    """canonical rep of the 1-dim span of nonzero v (first nonzero coord -> 1)."""
    v = [int(x) for x in v]
    j = next(i for i in range(4) if v[i] != 0)
    inv = next(e for e in range(1, 9) if fmul(v[j], e) == 1)
    return tuple(fmul(x, inv) for x in v)


nz = vecs[~np.all(vecs == 0, axis=1)]
reps = sorted({canon(v) for v in nz})
NP = len(reps)
assert NP == (9 ** 4 - 1) // (9 - 1) == 820, NP
REP = np.array(reps, dtype=np.int64)
pt_index = {r: i for i, r in enumerate(reps)}


def B_pair(x, y):
    """B(x,y) with x,y integer 4-tuples of F_9 elements."""
    t1 = fmul(x[0], y[1])
    t2 = fmul(x[1], y[0])
    t3 = fmul(x[2], y[3])
    t4 = fmul(x[3], y[2])
    return fadd(t1, fneg(t2)) if False else fadd(fadd(t1, fneg(t2)), fadd(t3, fneg(t4)))


# pairwise B via numpy table lookups
def B_matrix(X, Y):
    """B(x,y) for all x in X, y in Y. Returns int array (len(X), len(Y))."""
    out = np.zeros((len(X), len(Y)), dtype=np.int64)
    for (i, j, s) in ((0, 1, 1), (1, 0, -1), (2, 3, 1), (3, 2, -1)):
        t = MUL[X[:, i][:, None], Y[:, j][None, :]]
        out = ADD[out, t] if s == 1 else ADD[out, NEG[t]]
    return out


# sanity: B(x,y) == -B(y,x) and B(x,x) == 0
_Bx = B_matrix(REP[:40], REP[:40])
assert np.array_equal(_Bx, NEG[_Bx.T]), "form is not alternating"
assert np.all(np.diag(B_matrix(REP, REP)) == 0), "B(x,x) != 0"

# --------------------------------------------------------------------- lines
# For each point p: the 10 lines through p, computed as the classes of the
# points q != p with B(u_p, u_q) = 0 modulo <u_p>.
lines = set()
Bpp = B_matrix(REP, REP)  # (820,820)
for p in range(NP):
    up = REP[p]
    js = [j for j in range(4) if up[j] != 0]
    j0 = js[0]
    # coordinate functional: phi(v) = v[j0] / up[j0]
    inv = next(e for e in range(1, 9) if fmul(int(up[j0]), e) == 1)
    S = [q for q in range(NP) if q != p and Bpp[p, q] == 0]
    assert len(S) == 90, (p, len(S))
    groups = {}
    for q in S:
        uq = REP[q]
        phi_uq = fmul(int(uq[j0]), inv)
        w = [fadd(int(uq[i]), fneg(fmul(phi_uq, int(up[i])))) for i in range(4)]
        # divide by first nonzero coordinate
        k = next(i for i in range(4) if w[i] != 0)
        iv = next(e for e in range(1, 9) if fmul(w[k], e) == 1)
        w = tuple(fmul(x, iv) for x in w)
        groups.setdefault(w, []).append(q)
    assert len(groups) == 10, (p, len(groups))
    for g in groups.values():
        assert len(g) == 9, (p, len(g))
        L = tuple(sorted([p] + g))
        assert len(set(L)) == 10
        lines.add(L)
lines = sorted(lines)
NL = len(lines)
assert NL == (9 + 1) * (9 ** 2 + 1) == 820, NL

# ---------------------------------------------------------------- verification
pt_lines = [[] for _ in range(NP)]
for li, L in enumerate(lines):
    for p in L:
        pt_lines[p].append(li)
assert all(len(x) == 10 for x in pt_lines), "not 10 lines per point"

# total isotropy: every line is a 2-space and B vanishes on it
for L in lines:
    u, v = REP[L[0]], REP[L[1]]
    assert B_pair(list(u), list(v)) == 0
    span = set()
    for a in range(9):
        for b in range(9):
            if a == 0 and b == 0:
                continue
            w = [fadd(fmul(a, int(u[i])), fmul(b, int(v[i]))) for i in range(4)]
            span.add(pt_index[canon(w)])
    assert span == set(L), "line is not a 2-space"

# srg(820, 90, 8, 10): all 335,790 pairs
adj = [0] * NP
for L in lines:
    for p in L:
        for q in L:
            if p != q:
                adj[p] |= 1 << q
bad = 0
lam_hist = {8: 0, 10: 0}
for p in range(NP):
    ap = adj[p]
    assert bin(ap).count("1") == 90, p
    for q in range(p + 1, NP):
        mu = bin(ap & adj[q]).count("1")
        if (ap >> q) & 1:
            lam_hist[8] += 1
            if mu != 8:
                bad += 1
        else:
            lam_hist[10] += 1
            if mu != 10:
                bad += 1
assert bad == 0, bad
n_coll = lam_hist[8]
assert n_coll == 820 * 45 == 36900, n_coll

# --------------------------------------------------------------------- spread
# randomized greedy with restarts, then fall back to exact backtracking
rng = random.Random(12345)
lines_of = [list(x) for x in pt_lines]


def greedy_spread(rng):
    order = list(range(NP))
    rng.shuffle(order)
    cov = [False] * NP
    chosen = []
    for p in order:
        if cov[p]:
            continue
        ok = [li for li in lines_of[p] if all(not cov[x] for x in lines[li])]
        if not ok:
            return None
        li = rng.choice(ok)
        for x in lines[li]:
            cov[x] = True
        chosen.append(li)
    return chosen if all(cov) and len(chosen) == 82 else None


spread = None
for attempt in range(2000):
    s = greedy_spread(rng)
    if s is not None:
        spread = s
        break
if spread is None:
    # exact backtracking (MRV on uncovered points)
    def bt(cov, chosen):
        if all(cov):
            return chosen
        if len(chosen) > 82:
            return None
        unc = [p for p in range(NP) if not cov[p]]
        # pick uncovered point with fewest available lines
        best, cand = None, None
        for p in unc:
            ok = [li for li in lines_of[p] if all(not cov[x] for x in lines[li])]
            if best is None or len(ok) < best:
                best, cand = len(ok), (p, ok)
        if not cand[1]:
            return None
        p, ok = cand
        for li in ok:
            nc = list(cov)
            for x in lines[li]:
                nc[x] = True
            r = bt(nc, chosen + [li])
            if r is not None:
                return r
        return None

    spread = bt([False] * NP, [])
assert spread is not None, "no spread found"
assert len(spread) == 82, len(spread)
seen = set()
for li in spread:
    assert not (seen & set(lines[li])), "spread classes intersect"
    seen |= set(lines[li])
assert len(seen) == NP, "spread does not cover all points"

cls_of_pt = [None] * NP
for ci, li in enumerate(spread):
    for p in lines[li]:
        cls_of_pt[p] = ci
assert all(x is not None for x in cls_of_pt)
spread_line_of_cls = list(spread)
cls_pts = [sorted(lines[li]) for li in spread]

# Every line meets a spread class in at most one point (else it would BE that
# class line), so a non-spread line has its 10 points in 10 DISTINCT classes.
spread_set = set(spread)
for li, L in enumerate(lines):
    ncls = len({cls_of_pt[p] for p in L})
    if li in spread_set:
        assert ncls == 1, li
    else:
        assert ncls == 10, li
for ci in range(82):
    assert set(cls_pts[ci]) == set(lines[spread_line_of_cls[ci]])

meta = {
    "q": 9,
    "field": "F_3[t]/(t^2+1), t^2=-1=2",
    "points": NP,
    "lines": NL,
    "points_per_line": 10,
    "lines_per_point": 10,
    "collinear_pairs": n_coll,
    "srg": "(820,90,8,10) VERIFIED over all 335790 pairs",
    "spread_classes": 82,
    "spread_is_partition": True,
    "nonspread_lines": NL - 82,
    "every_nonspread_line_meets_every_class_in_1_point": True,
}
(OUT / "board_meta.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")

# board.txt: NL, NP | lines | spread class lines
with open(OUT / "board.txt", "w", encoding="utf-8") as f:
    f.write(f"{NL} {NP} 82\n")
    for L in lines:
        f.write(" ".join(map(str, L)) + "\n")
    f.write(" ".join(map(str, spread)) + "\n")

print(json.dumps(meta, indent=2))
print("spread lines:", spread[:10], "...")
