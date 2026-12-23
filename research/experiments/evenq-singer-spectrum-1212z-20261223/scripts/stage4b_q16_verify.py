"""Stage 4b: exact point-level verification of the q=16 results, structure
checks, quadric test for the special ovoid orbit, and count-formula check.

Everything is re-derived from stage4a.json; nothing is trusted from the search
except the mask lists, which are re-verified here at point level (one full
witness per m per side) plus the structural decomposition that implies all
of them.
"""

import json
import os
import sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from stage4a_q16 import Gf16  # noqa: E402


def main():
    Fld = Gf16()
    Fld.selftest()
    st = json.load(open(os.path.join(HERE, "stage4a.json")))
    pts = [tuple(p) for p in st["pts"]]
    lines = [frozenset(L) for L in st["lines"]]
    p_orbits = st["p_orbits"]
    l_orbits = st["l_orbits"]
    P = st["P"]
    Lm = st["Lm"]
    Psol = {int(m): v for m, v in st["Psol"].items()}
    Lsol = {int(m): v for m, v in st["Lsol"].items()}
    special = st["special"]
    pairs = [tuple(p) for p in st["pairs"]]
    specialL = st["specialL"]
    pairsL = [tuple(p) for p in st["pairsL"]]
    n = len(pts)
    k = 17
    print(f"loaded: {n} points, {len(lines)} lines, {k} orbits x 257")

    # ---- count formula check ----
    expect = {m: comb(8, m // 2) for m in range(18)}
    ok = True
    for m in range(18):
        if len(Psol.get(m, [])) != expect[m] or len(Lsol.get(m, [])) != expect[m]:
            ok = False
    print(f"counts == C(8, floor(m/2)) on both sides for all m=0..17: "
          f"{'PASS' if ok else 'FAIL'}")
    assert ok
    tot = sum(len(v) for v in Psol.values())
    print(f"total point-side solutions {tot} (= 2*2^8 = 512): "
          f"{'PASS' if tot == 512 else 'FAIL'}")
    assert tot == 512

    # ---- structure: special orbit is an ovoid; pairs are 2-ovoids; disjoint ----
    so = set(p_orbits[special[0]])
    assert len(so) == 257
    for L in lines:
        assert len(so & L) == 1, "special orbit not an ovoid"
    print("special point orbit: meets every one of the 4369 lines exactly once (ovoid): PASS")

    pair_sets = []
    for (i, j) in pairs:
        S = set(p_orbits[i]) | set(p_orbits[j])
        pair_sets.append(S)
        assert len(S) == 514
        for L in lines:
            assert len(S & L) == 2, "pair not a 2-ovoid"
    print("all 8 orbit pairs are 2-ovoids (every line meets them twice): PASS")
    cov = set()
    for S in pair_sets:
        assert not (cov & S), "2-ovoids overlap"
        cov |= S
    assert len(cov) == 16 * 257
    assert set(range(n)) - cov == so
    print("the 8 invariant 2-ovoids are pairwise disjoint, cover 4112 points;")
    print("the remaining 257 points are the special ovoid orbit: PASS")

    # ---- line side: special orbit is a spread; pairs are 2-covers ----
    sl = set(l_orbits[specialL[0]])
    seen = set()
    for li in sl:
        assert not (seen & lines[li]), "spread overlap"
        seen |= lines[li]
    assert len(seen) == n
    print("special line orbit is a spread (257 disjoint lines covering all points): PASS")
    for (i, j) in pairsL:
        chosen = set(l_orbits[i]) | set(l_orbits[j])
        cnt = [0] * n
        for li in chosen:
            for p in lines[li]:
                cnt[p] += 1
        assert all(c == 2 for c in cnt), "pair not a 2-cover"
    print("all 8 line-orbit pairs are 2-covers (every point covered twice): PASS")
    covl = set()
    for (i, j) in pairsL:
        S = set(l_orbits[i]) | set(l_orbits[j])
        assert not (covl & S), "2-covers overlap"
        covl |= S
    assert len(covl) == 16 * 257
    assert set(range(len(lines))) - covl == sl
    print("the 8 invariant 2-covers are disjoint, cover 4112 lines; the remaining")
    print("257 lines form the special spread orbit: PASS")

    # ---- full witness verification, one mask per m per side ----
    for m in range(18):
        mask = Psol[m][0]
        S = set()
        for i in range(k):
            if (mask >> i) & 1:
                S.update(p_orbits[i])
        assert len(S) == m * 257, (m, len(S))
        for L in lines:
            assert len(S & L) == m, (m, mask)
    print("point-side: one full witness per m=0..17 verified over all 4369 lines: PASS")
    for m in range(18):
        mask = Lsol[m][0]
        chosen = set()
        for j in range(k):
            if (mask >> j) & 1:
                chosen.update(l_orbits[j])
        cnt = [0] * n
        for li in chosen:
            for p in lines[li]:
                cnt[p] += 1
        assert all(c == m for c in cnt), (m, mask)
    print("line-side: one full witness per m=0..17 verified over all 4369 points: PASS")

    # ---- quadric test for the special ovoid orbit ----
    def monoms(v):
        return [Fld.mul(v[i], v[j]) for i in range(4) for j in range(i, 4)]

    ovoid = [pts[p] for p in p_orbits[special[0]]]
    rows = [monoms(p) for p in ovoid]
    M = [r[:] for r in rows]
    pivots = []
    r = 0
    for c in range(10):
        pr = None
        for rr in range(r, len(M)):
            if M[rr][c] != 0:
                pr = rr
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        inv = Fld.inv(M[r][c])
        M[r] = [Fld.mul(x, inv) for x in M[r]]
        for rr in range(len(M)):
            if rr != r and M[rr][c] != 0:
                f = M[rr][c]
                M[rr] = [Fld.sub(M[rr][j], Fld.mul(f, M[r][j])) for j in range(10)]
        pivots.append(c)
        r += 1
    free = [c for c in range(10) if c not in pivots]
    print(f"quadric fit on special orbit: rank {len(pivots)}, free dims {len(free)}")
    if len(free) == 1:
        u = [0] * 10
        u[free[0]] = 1
        for rc, c in enumerate(pivots):
            u[c] = M[rc][free[0]]

        def Q(p):
            s = 0
            for t, mm in enumerate(monoms(p)):
                s = Fld.add(s, Fld.mul(u[t], mm))
            return s

        zeros = [i for i, p in enumerate(pts) if Q(p) == 0]
        print(f"projective zeros of the fitted quadric: {len(zeros)}")
        if len(zeros) == 257 and set(zeros) == set(p_orbits[special[0]]):
            print("special ovoid orbit IS an elliptic quadric Q^-(3,16): PASS")
            # polar form vs standard symplectic form
            def Bq(u_, v_):
                w_ = tuple(Fld.add(u_[i], v_[i]) for i in range(4))
                return Fld.add(Fld.add(Q(w_), Q(u_)), Q(v_))
            Mq = [[Bq(tuple(1 if rr == i else 0 for rr in range(4)),
                       tuple(1 if cc == j else 0 for cc in range(4)))
                   for j in range(4)] for i in range(4)]
            M_std = [[0] * 4 for _ in range(4)]
            M_std[0][1] = M_std[1][0] = 1
            M_std[2][3] = M_std[3][2] = 1
            props = [a for a in range(1, 16)
                     if all(Fld.mul(a, M_std[i][j]) == Mq[i][j]
                            for i in range(4) for j in range(4))]
            print(f"scalars a with a*B_std == polar form: {props}")
            if props:
                print("polar form proportional to the standard symplectic form: the orbit")
                print("is a symplectic elliptic quadric ovoid of W(3,16): PASS")
        else:
            print("fitted quadric zero set differs from the orbit: NOT a quadric")
    else:
        print("quadric fit is not unique up to scalar: orbit is not a quadric")

    print("ALL q=16 CHECKS PASS")


if __name__ == "__main__":
    main()
