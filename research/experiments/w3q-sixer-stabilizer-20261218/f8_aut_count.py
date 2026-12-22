"""|Aut_F8(66880)| by complete structured enumeration (K2988).

F8 geometry of 66880 (from f8_base_change_geometry): 105 points, 15 lines
(9 points each), 15 Eckardt points, 3 Eckardt per line; lines form the doily
GQ(2,2) (45 intersecting pairs / 60 skew pairs; each line meets 6 others).

Enumeration identical in shape to f32_aut_count.py (T = S, no early exit):
  basis P0,P1 = 2 Eckardt on line l1; P2,P3 = 2 Eckardt on a skew line l2.
  For each target tuple Q (90 ordered collinear Eckardt pairs x 48 ordered
  pairs on lines skew to l1' = 4320 tuples):
    r1 = c1/c0 = t'/t from the third-Eckardt coordinate of the line,
    r2 = c3/c2 likewise; c2 enumerated over F8* (7 values).
  -> 4320*7 = 30240 candidates.  Sample 12 points filter, then exact
  polynomial identity F(Mx)=lambda F(x) via coefficient expansion.

Each F8-automorphism (projective map) corresponds to exactly one parameter
tuple, so the number of hits equals |Aut_F8(66880)|.

Writes output/f8_aut_count_66880.json.
"""
import json
import os
import sys
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import f8_base_change_geometry as G8  # noqa: E402

OUT = os.path.join(HERE, "output")
ADD = G8.ADD
MUL = G8.MUL
PTS = G8.PTS
MONO = G8.MONO
INV = G8.INV
SIZE = 8
REP = 66880


def sum2(xs):
    s = 0
    for x in xs:
        s = ADD[s][x]
    return s


def mat_inv(A):
    a = [list(row) + [1 if i == j else 0 for j in range(4)] for i, row in enumerate(A)]
    for col in range(4):
        piv = None
        for r in range(col, 4):
            if a[r][col]:
                piv = r
                break
        if piv is None:
            return None
        a[col], a[piv] = a[piv], a[col]
        iv = INV[a[col][col]]
        a[col] = [MUL[iv][x] for x in a[col]]
        for r in range(4):
            if r != col and a[r][col]:
                f = a[r][col]
                a[r] = [ADD[a[r][c]][MUL[f][a[col][c]]] for c in range(8)]
    return [row[4:] for row in a]


def poly_mul(p, q):
    r = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = (e1[0] + e2[0], e1[1] + e2[1], e1[2] + e2[2], e1[3] + e2[3])
            r[e] = ADD[r.get(e, 0)][MUL[c1][c2]]
    return {e: c for e, c in r.items() if c}


def transform_cubic(mask, M):
    lin = []
    for i in range(4):
        lin.append({tuple(1 if k == j else 0 for k in range(4)): M[i][j]
                    for j in range(4) if M[i][j]})
    out = {}
    for j, e in enumerate(MONO):
        if (mask >> j) & 1:
            p = {(0, 0, 0, 0): 1}
            for i in range(4):
                for _ in range(e[i]):
                    p = poly_mul(p, lin[i])
            for ee, c in p.items():
                out[ee] = ADD[out.get(ee, 0)][c]
    return {e: c for e, c in out.items() if c}


def proportional_ok(tr, Smask):
    ss = {MONO[j]: 1 for j in range(20) if (Smask >> j) & 1}
    lam = None
    for e in set(tr) | set(ss):
        a = tr.get(e, 0)
        b = ss.get(e, 0)
        if b == 0:
            if a:
                return None
        else:
            if a == 0:
                return None
            r = MUL[a][INV[b]]
            if lam is None:
                lam = r
            elif lam != r:
                return None
    return lam


def main():
    t0 = time.time()
    index = {tuple(p): i for i, p in enumerate(PTS)}
    xpts = [i for i, p in enumerate(PTS) if G8.Fval(REP, tuple(p)) == 0]
    assert len(xpts) == 105
    xset = set(xpts)
    lines = []
    for l in G8.LINES:
        li = frozenset(index[tuple(p)] for p in l)
        if li <= xset:
            lines.append(li)
    assert len(lines) == 15 and all(len(l) == 9 for l in lines)
    through = Counter()
    for l in lines:
        for p in l:
            through[p] += 1
    eck = {p for p in xpts if through[p] >= 3}
    assert len(eck) == 15
    for l in lines:
        assert sum(1 for p in l if p in eck) == 3

    def skew_lines(li):
        ls = lines[li]
        return [j for j in range(len(lines)) if j != li and not (lines[j] & ls)]

    def coord(E0, E1, E2):
        v0 = PTS[E0]
        v1 = PTS[E1]
        v2 = PTS[E2]
        for t in range(SIZE):
            v = tuple(ADD[v0[k]][MUL[t][v1[k]]] for k in range(4))
            lam = None
            ok = True
            for k in range(4):
                if v[k] == 0:
                    if v2[k] != 0:
                        ok = False
                        break
                else:
                    if v2[k] == 0:
                        ok = False
                        break
                    r = MUL[v2[k]][INV[v[k]]]
                    if lam is None:
                        lam = r
                    elif lam != r:
                        ok = False
                        break
            if ok:
                return t
        return None

    # ordered collinear Eckardt pairs: (E0, E1, line, third_eck, t_of_third)
    skey = []
    for li, l in enumerate(lines):
        es = sorted(p for p in l if p in eck)
        for E0 in es:
            for E1 in es:
                if E0 != E1:
                    third = [p for p in es if p not in (E0, E1)][0]
                    tv = coord(E0, E1, third)
                    assert tv is not None
                    skey.append((E0, E1, li, third, tv))
    assert len(skey) == 90
    print("geometry: 105 pts, 15 lines, 15 eckardt; skey 90", flush=True)

    l1 = 0
    P01 = [p for p in skey if p[2] == l1][0]
    l2 = skew_lines(l1)[0]
    P23 = [p for p in skey if p[2] == l2][0]
    P0, P1, _, _, t1b = P01
    P2, P3, _, _, t2b = P23
    basis = [PTS[P0], PTS[P1], PTS[P2], PTS[P3]]
    BS = [[basis[j][i] for j in range(4)] for i in range(4)]
    BSinv = mat_inv(BS)
    assert BSinv is not None
    print("basis", [P0, P1, P2, P3], "lines", l1, l2, "t1b", t1b, "t2b", t2b, flush=True)

    n = len(xpts)
    sample = [xpts[(i * 53) % n] for i in range(12)]
    csamp = [tuple(sum2([MUL[BSinv[i][j]][PTS[x][j]] for j in range(4)])
                   for i in range(4)) for x in sample]

    tested = 0
    hits = []
    lamhist = defaultdict(int)
    t1 = time.time()
    for (Q0, Q1, l1T, _, t1p) in skey:
        r1 = MUL[t1p][INV[t1b]]
        q0v = PTS[Q0]
        q1v = tuple(MUL[r1][v] for v in PTS[Q1])
        for l2T in skew_lines(l1T):
            for (Q2, Q3, _, _, t2p) in [p for p in skey if p[2] == l2T]:
                r2 = MUL[t2p][INV[t2b]]
                q2base = PTS[Q2]
                q3base = tuple(MUL[r2][v] for v in PTS[Q3])
                for c2 in range(1, SIZE):
                    tested += 1
                    cols = [q0v, q1v,
                            tuple(MUL[c2][v] for v in q2base),
                            tuple(MUL[c2][v] for v in q3base)]
                    ok = True
                    for c in csamp:
                        y = tuple(sum2([MUL[cols[k][i]][c[k]] for k in range(4)])
                                  for i in range(4))
                        if G8.Fval(REP, y) != 0:
                            ok = False
                            break
                    if not ok:
                        continue
                    M = [[sum2([MUL[cols[k][i]][BSinv[k][j]] for k in range(4)])
                          for j in range(4)] for i in range(4)]
                    tr = transform_cubic(REP, M)
                    lam = proportional_ok(tr, REP)
                    if lam is not None and lam != 0:
                        hits.append({"lambda": lam, "M": M,
                                     "Q": [Q0, Q1, Q2, Q3],
                                     "r1": r1, "r2": r2, "c2": c2})
                        lamhist[lam] += 1
    dt = time.time() - t1
    mats = {tuple(map(tuple, h["M"])) for h in hits}
    out = {
        "rep": REP,
        "n_aut_f8": len(hits),
        "n_distinct_matrices": len(mats),
        "n_candidates_tested": tested,
        "seconds": round(time.time() - t0, 1),
        "seconds_loop": round(dt, 1),
        "lambdas": dict(sorted(lamhist.items())),
        "basis": [P0, P1, P2, P3],
        "n_xpts": 105,
        "n_lines": 15,
        "n_eckardt": 15,
        "all_hits": hits,
    }
    with open(os.path.join(OUT, "f8_aut_count_66880.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("rep", REP, "|Aut_F8| =", len(hits), "distinct", len(mats),
          " tested", tested, " time %.1fs" % (time.time() - t0))
    print(" lambdas:", dict(lamhist))
    return out


if __name__ == "__main__":
    main()
