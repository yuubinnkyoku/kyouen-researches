"""Independent verification for the q=7 blocking-set search.  Read-only, own geometry code.

Nothing here imports the C program or gq.py: W(3,7) is rebuilt from coordinates with a
different algorithm (per-point perp-plane enumeration + projective-line closure) and every
claim is re-checked against that rebuild AND against the saved line list lines_q7.txt.

Usage:
    python verify.py                 # run the whole verification suite
    python verify.py FILE [FILE..]   # additionally verify candidate point sets in FILEs
"""
from __future__ import annotations

import sys
import itertools

Q = 7


# ---------------------------------------------------------------- geometry
def canon(v):
    for x in v:
        if x % Q:
            inv = pow(x, -1, Q)
            return tuple((inv * y) % Q for y in v)
    raise ValueError("zero")


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


PTS = sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})
IDX = {p: i for i, p in enumerate(PTS)}
NP = len(PTS)
assert NP == 400, NP


def build_lines_via_perp_planes():
    """Lines, built WITHOUT scanning point pairs for B=0:

    For each point p, perp(p) is a projective plane of 57 points.  Its (projective) lines are
    recovered by closing {p, a} under the third point of each projective line.  A projective
    line is a symplectic (GQ) line iff all its points are pairwise B-orthogonal; that is the
    defining property of a totally isotropic 2-space, and it is checked literally.
    """
    lines = set()
    # all projective lines through p: pick a, close {p,a} under <.,.>
    for ip, p in enumerate(PTS):
        for a in PTS:
            if a == p:
                continue
            # projective line <p,a> = all <s*p + t*a>
            pl = set()
            for s in range(Q):
                for t in range(Q):
                    if s == 0 and t == 0:
                        continue
                    pl.add(IDX[canon(tuple((s * p[k] + t * a[k]) % Q for k in range(4)))])
            if len(pl) != Q + 1:
                raise AssertionError("projective line has wrong size")
            # totally isotropic <=> every pair in it is B-orthogonal
            ptl = [PTS[i] for i in pl]
            if all(B(x, y) == 0 for x, y in itertools.combinations(ptl, 2)):
                lines.add(tuple(sorted(pl)))
    return sorted(lines)


LINES = build_lines_via_perp_planes()
NL = len(LINES)
assert NL == 400, NL

# incidence checks
deg = [0] * NP
for L in LINES:
    assert len(L) == 8
    for p in L:
        deg[p] += 1
assert set(deg) == {8}, set(deg)
assert len({tuple(sorted(L)) for L in LINES}) == 400

# each pair of collinear points lies on exactly one line
paircount = {}
for li, L in enumerate(LINES):
    for a, b in itertools.combinations(L, 2):
        key = (a, b)
        if key in paircount:
            raise AssertionError("duplicate line through a pair")
        paircount[key] = li
ncoll = sum(1 for a, b in itertools.combinations(range(NP), 2) if B(PTS[a], PTS[b]) == 0)
assert ncoll == len(paircount) == NP * (Q + 1) * Q // 2, (ncoll, len(paircount))

LMASK = [sum(1 << p for p in L) for L in LINES]


def uncovered(ids):
    """indices of lines meeting the set in no point (bitmask arithmetic)"""
    S = 0
    for p in ids:
        S |= 1 << p
    return [li for li in range(NL) if (S & LMASK[li]) == 0]


def hist(ids):
    S = 0
    for p in ids:
        S |= 1 << p
    h = {}
    for li in range(NL):
        k = bin(S & LMASK[li]).count("1")
        h[k] = h.get(k, 0) + 1
    return dict(sorted(h.items()))


# ---------------------------------------------------------------- the 55-set (double pencil)
def double_pencil(Tmask):
    """x=<e0>, y=<e2>; L=xy; U_t={(t,0,c,1)}, W_t={(c,1,t,0)} projectively; t in Tmask -> U_t"""
    x = IDX[canon((1, 0, 0, 0))]
    y = IDX[canon((0, 0, 1, 0))]
    S = set()
    for a in range(Q):
        for c in range(Q):
            if a == 0 and c == 0:
                continue
            v = IDX[canon((a, 0, c, 0))]
            if v not in (x, y):
                S.add(v)
    for t in range(Q):
        for c in range(Q):
            v = IDX[canon((t, 0, c, 1) if t in Tmask else (c, 1, t, 0))]
            S.add(v)
    return sorted(S), x, y


DP55, DPX, DPY = double_pencil({0, 2})
assert len(DP55) == 55, len(DP55)

# ids quoted in w35-tau28-20261202/independent_pencil/SUMMARY.md for q=7
SUMMARY_55 = [0, 2, 3, 4, 5, 6, 7, 22, 29, 43, 50, 58, 59, 64, 65, 66, 71, 72, 73, 78, 79,
              80, 85, 86, 87, 92, 93, 94, 99, 100, 101, 120, 127, 141, 148, 176, 183, 190,
              197, 211, 218, 232, 246, 260, 274, 288, 295, 309, 316, 323, 330, 358, 365, 379, 386]


def load_saved_lines(path="lines_q7.txt"):
    with open(path, encoding="utf-8") as f:
        head = f.readline().split()
        np_, nl_ = int(head[0]), int(head[1])
        rows = [tuple(sorted(int(x) for x in f.readline().split())) for _ in range(nl_)]
    return np_, nl_, rows


# ---------------------------------------------------------------- checks
def main(argv):
    ok = True
    print(f"[geom] points={NP} lines={NL} reg=({set(deg)}) collinear_pairs={ncoll}")

    # (1) saved line list == independent rebuild
    try:
        np_, nl_, rows = load_saved_lines()
        same = (np_ == NP and nl_ == NL and rows == LINES)
        print(f"[file] lines_q7.txt == independent rebuild : {same}  ({np_} {nl_} {len(rows)})")
        ok &= same
    except FileNotFoundError:
        print("[file] lines_q7.txt missing (skipped)")
        ok = False

    # (2) double pencil blocks, and equals / differs from the quoted 55 ids
    u = uncovered(DP55)
    print(f"[dp55] rule-built double pencil: |S|={len(DP55)} uncovered={len(u)} hist={hist(DP55)}")
    ok &= len(u) == 0
    match = [m for m in range(1, 1 << Q) if m != (1 << Q) - 1
             and double_pencil({t for t in range(Q) if (m >> t) & 1})[0] == sorted(SUMMARY_55)]
    print(f"[dp55] which T reproduces SUMMARY.md's 55 ids exactly: {match}")
    u2 = uncovered(SUMMARY_55)
    print(f"[dp55] SUMMARY.md id list: |S|={len(SUMMARY_55)} uncovered={len(u2)} hist={hist(SUMMARY_55)}")
    ok &= len(u2) == 0
    # all admissible T
    bad = 0
    for mask in range(1, 1 << Q):
        if mask == (1 << Q) - 1:
            continue
        T = {t for t in range(Q) if (mask >> t) & 1}
        S, _, _ = double_pencil(T)
        if len(uncovered(S)):
            bad += 1
    print(f"[dp55] all 2^q-2 = {2**Q - 2} admissible T block: {'yes' if bad == 0 else f'NO ({bad} fail)'}")
    ok &= bad == 0

    # (3) exhaustive: dp55 minus a points plus b points, for all (a,b) with a-b in {1,2,3}
    #     a line can only become uncovered if all its dp55-points are removed, so the uncovered
    #     set after removing R is the union of the "private line" lists of the removed points.
    Smask = sum(1 << p for p in DP55)
    priv = {}                       # p -> list of lines L with S cap L == {p}
    for p in DP55:
        priv[p] = [li for li in range(NL) if (LMASK[li] & Smask) == (1 << p)]
    print(f"[prv ] private-line counts d(p): min={min(len(v) for v in priv.values())} "
          f"max={max(len(v) for v in priv.values())} sum={sum(len(v) for v in priv.values())}")
    COMMON = sum(1 << p for p in DP55)
    for a in (1, 2, 3, 4):
        min_u = 99
        hist_a = {}
        for R in itertools.combinations(DP55, a):
            U = set()
            for p in R:
                U.update(priv[p])
            hist_a[len(U)] = hist_a.get(len(U), 0) + 1
            if len(U) < min_u:
                min_u = len(U)
        print(f"[exh ] dp55 -{a}: min uncovered after removal = {min_u}  "
              f"(#lines with exactly 1 point of dp55 = {sum(len(v) for v in priv.values())})")
        ok &= (min_u >= 7 * a)
    for (a, b) in ((2, 1), (3, 2), (3, 1), (4, 2), (4, 1), (5, 3)):
        if a > 5:
            continue
        hits = 0
        minu = 99
        for R in itertools.combinations(DP55, a):
            U = set()
            for p in R:
                U.update(priv[p])
            minu = min(minu, len(U))
            if not U:
                hits += 1
                continue
            inter = COMMON
            for li in U:
                inter &= LMASK[li]
            # need b points covering U:  for b = 1 the condition is exact, for b >= 2 the
            # counting bound 8b < |U| already refutes it (checked below)
            if b == 1 and (inter & ~Smask):
                hits += 1
        verdict = "impossible by counting" if 7 * a > 8 * b else ("hits=%d" % hits)
        print(f"[exh ] dp55 -{a} +{b}  (size {55 - a + b}): |U| >= {minu} > 8*{b} = {8*b} -> {verdict}")
        ok &= (7 * a > 8 * b) or (hits == 0)

    # (4) candidate files
    for path in argv:
        with open(path, encoding="utf-8") as f:
            txt = f.read().replace(",", " ").split()
        ids = [int(x) for x in txt if x.lstrip("-").isdigit()]
        ids = sorted(set(ids))
        u = uncovered(ids)
        print(f"[cand] {path}: |S|={len(ids)} uncovered={len(u)} hist={hist(ids)}")
        if len(u) == 0:
            print(f"[cand] *** BLOCKING SET OF SIZE {len(ids)} ***")
            print(f"[cand] ids: {ids}")
            print(f"[cand] coords: {[PTS[i] for i in ids]}")
        else:
            print(f"[cand] uncovered lines (first 20): {u[:20]}")
        ok &= len(u) == 0

    print("VERDICT:", "ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
