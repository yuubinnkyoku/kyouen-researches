"""Structured F_16-isomorphism search for the last open F16 candidate pair
(K2962): the F4 classes {66880,66881} ~ {66882,66891} (we test 66880 -> 66882;
66880~66881 and 66882~66891 are F4-isomorphic hence F16-isomorphic).

F16 geometry of 66880 and 66882 (identical): 369 points, 27 F16-lines,
45 F16-Eckardt points; each line has 5 Eckardt points and meets 10 other lines
(135 intersecting pairs / 351); the Eckardt-line incidence is the generalized
quadrangle GQ(4,2): 45 points, 27 lines, 5 points per line, 3 lines per point.

Search (analogous to the F32 search K2961):
  basis P0,P1 = 2 Eckardt points on a line l1; P2,P3 = 2 Eckardt points on a
  line l2 skew to l1 (two skew lines -> projective basis).
  For a target tuple Q0,Q1 on l1', Q2,Q3 on l2' (l2' skew to l1'):
    M = [c0 Q0, c1 Q1, c2 Q2, c3 Q3] [P0..P3]^{-1}.
  * c1/c0: the 5 Eckardt points of l1 have coordinates {0, inf} U A (|A|=3);
    the map acts as t -> (c1/c0) t, so c1/c0 must send A to A' (the 3
    coordinates of the other Eckardt points on l1').  Enumerate the (few)
    ratios with r*A = A'.
  * c3/c2: same for l2 -> l2'.
  * c2: use a point R in the tangent plane T_{P0} (an Eckardt point not on
    l1).  M(T_{P0}) must equal T_{Q0}, so M(c2) R must lie in T_{Q0}; this is
    a LINEAR condition on c2 (usually a unique solution).
  Then test M: sample points of X(F16) must map to X(F16); then the full
  homogeneous check Fval(T, M p) = lambda Fval(S,p) on all 4369 points.

Writes output/f16_isom_search_66880_66882.json.
"""
import json
import os
import sys
import time
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import f16_base_change_geometry as G16  # noqa: E402

OUT = os.path.join(HERE, "output")
ADD = G16.ADD
MUL = G16.MUL
INV = G16.INV
PTS = G16.PTS
NP = len(PTS)
SIZE = 16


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


def matvec(M, x):
    return tuple(sum2([MUL[M[i][j]][x[j]] for j in range(4)]) for i in range(4))


def geom(rep):
    xpts = [i for i, p in enumerate(PTS) if G16.Fval(rep, p) == 0]
    ys = [PTS[i] for i in xpts]
    # lines via pair test (F16)
    lines = set()
    n = len(xpts)
    for a in range(n):
        P = ys[a]
        for b in range(a + 1, n):
            Q = ys[b]
            if G16.Fval(rep, G16.addp(P, Q)) != 0:
                continue
            if G16.Fval(rep, G16.addp(P, G16.smulp(2, Q))) != 0:
                continue
            L = frozenset(
                G16.norm(G16.addp(P, G16.smulp(t, Q))) for t in range(SIZE))
            lines.add(L | {Q})
    lines = [set(l) for l in lines]
    idx = {p: i for i, p in enumerate(PTS)}
    lines = [set(idx[p] for p in l) for l in lines]
    through = defaultdict(int)
    for l in lines:
        for p in l:
            through[p] += 1
    eck = {p for p in xpts if through[p] == 3}
    return {"xpts": xpts, "lines": lines, "eck": eck, "through": through}


def coord_in_line(E0, E1, E2):
    """t in F16 with E2 ~ E0 + t E1 (vectors are tuples in PTS)."""
    v0 = PTS[E0]
    v1 = PTS[E1]
    v2 = PTS[E2]
    for t in range(SIZE):
        v = tuple(ADD[v0[k]][MUL[t][v1[k]]] for k in range(4))
        # proportional to v2?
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


def ratio_candidates(Aset, Bset):
    out = []
    for r in range(1, SIZE):
        if {MUL[r][a] for a in Aset} == Bset:
            out.append(r)
    return out


def main():
    t0 = time.time()
    S, T = 66880, 66882
    GS = geom(S)
    GT = geom(T)
    print("geom %.1fs; pts %d/%d lines %d/%d eck %d/%d" % (
        time.time() - t0, len(GS["xpts"]), len(GT["xpts"]),
        len(GS["lines"]), len(GT["lines"]), len(GS["eck"]), len(GT["eck"])),
        flush=True)
    for G in (GS, GT):
        assert len(G["xpts"]) == 369 and len(G["lines"]) == 27 and len(G["eck"]) == 45
        for l in G["lines"]:
            assert sum(1 for p in l if p in G["eck"]) == 5

    def pairs(G):
        """ordered collinear Eckardt pairs: (E0,E1,line_idx,A,t_tuple)"""
        out = []
        for li, l in enumerate(G["lines"]):
            es = sorted(p for p in l if p in G["eck"])
            assert len(es) == 5
            for E0 in es:
                for E1 in es:
                    if E0 == E1:
                        continue
                    A = frozenset(coord_in_line(E0, E1, E2)
                                  for E2 in es if E2 not in (E0, E1))
                    assert len(A) == 3 and None not in A
                    out.append((E0, E1, li, A))
        return out

    PS = pairs(GS)
    PT = pairs(GT)
    print("ordered collinear pairs", len(PS), len(PT), flush=True)

    # choose S basis: pair on line l1 and pair on a skew line l2
    def skew_lines(G, li):
        ls = G["lines"][li]
        return [j for j in range(len(G["lines"])) if j != li and not (G["lines"][j] & ls)]

    l1S = 0
    P01 = [p for p in PS if p[2] == l1S][0]
    sk = skew_lines(GS, l1S)
    l2S = sk[0]
    P23 = [p for p in PS if p[2] == l2S][0]
    P0, P1, _, A1S = P01
    P2, P3, _, A2S = P23
    basisS = [PTS[P0], PTS[P1], PTS[P2], PTS[P3]]
    BS = [[basisS[j][i] for j in range(4)] for i in range(4)]
    BSinv = mat_inv(BS)
    assert BSinv is not None
    print("S basis", [P0, P1, P2, P3], "lines", l1S, l2S, flush=True)

    # R: an Eckardt point in T_{P0} not on l1
    gP0 = G16.grad(S, PTS[P0])
    TP0 = {q for q in GS["xpts"]
           if sum2([MUL[gP0[k]][PTS[q][k]] for k in range(4)]) == 0}
    R = min(q for q in GS["eck"] if q in TP0 and q not in GS["lines"][l1S])
    cR = tuple(sum2([MUL[BSinv[i][j]][PTS[R][j]] for j in range(4)])
               for i in range(4))
    print("R", R, "coords", cR, "|TP0|", len(TP0), flush=True)

    # precompute T gradients at all Eckardt points of T
    gradT = {q: G16.grad(T, PTS[q]) for q in GT["eck"]}
    # precompute skew lines for all T lines
    skewT = {i: skew_lines(GT, i) for i in range(len(GT["lines"]))}
    # group T pairs by line
    PT_byline = defaultdict(list)
    for p in PT:
        PT_byline[p[2]].append(p)

    # sample points for early filtering
    sample = GS["xpts"][:3]
    xset = set(GT["xpts"])
    # precompute coordinates of sample points in S basis
    csamp = []
    for x in sample:
        csamp.append(tuple(sum2([MUL[BSinv[i][j]][PTS[x][j]] for j in range(4)])
                           for i in range(4)))

    tested = 0
    tuple_cnt = 0
    r1_mult = defaultdict(int)
    found = None
    tloop = time.time()
    for (Q0, Q1, l1T, A1T) in PT:
        r1s = ratio_candidates(A1S, A1T)
        r1_mult[len(r1s)] += 1
        if not r1s:
            continue
        gQ0 = gradT[Q0]
        for l2T in skewT[l1T]:
            for (Q2, Q3, _, A2T) in PT_byline[l2T]:
                r2s = ratio_candidates(A2S, A2T)
                if not r2s:
                    continue
                tuple_cnt += 1
                q0v = PTS[Q0]
                q2v = PTS[Q2]
                q3v = PTS[Q3]
                for r1 in r1s:
                    q1v = tuple(MUL[r1][v] for v in PTS[Q1])
                    for r2 in r2s:
                        # a = cR0 Q0 + cR1 r1 Q1 ; b = cR2 Q2 + cR3 r2 Q3
                        a = tuple(ADD[MUL[cR[0]][q0v[k]]][MUL[cR[1]][q1v[k]]]
                                  for k in range(4))
                        b = tuple(ADD[MUL[cR[2]][q2v[k]]][MUL[cR[3]][MUL[r2][q3v[k]]]]
                                  for k in range(4))
                        ga = sum2([MUL[gQ0[k]][a[k]] for k in range(4)])
                        gb = sum2([MUL[gQ0[k]][b[k]] for k in range(4)])
                        if gb != 0:
                            # ga + c2 gb = 0
                            c2 = MUL[ga][INV[gb]]
                            c2list = [c2] if c2 != 0 else []
                        elif ga == 0:
                            c2list = list(range(1, SIZE))
                        else:
                            continue
                        for c2 in c2list:
                            tested += 1
                            cols = [q0v, q1v,
                                    tuple(MUL[c2][v] for v in q2v),
                                    tuple(MUL[MUL[c2][r2]][v] for v in q3v)]
                            # M = cols * BSinv : columns of M are cols[k] weighted by BSinv[k][j]
                            M = [[sum2([MUL[cols[k][i]][BSinv[k][j]] for k in range(4)])
                                  for j in range(4)] for i in range(4)]
                            ok = True
                            for c in csamp:
                                y = tuple(sum2([MUL[cols[k][i]][c[k]] for k in range(4)])
                                          for i in range(4))
                                if G16.Fval(T, y) != 0:
                                    ok = False
                                    break
                            if not ok:
                                continue
                            # full check
                            lam = None
                            okp = True
                            for p in PTS:
                                a2 = G16.Fval(S, p)
                                b2 = G16.Fval(T, matvec(M, p))
                                if a2 == 0:
                                    if b2 != 0:
                                        okp = False
                                        break
                                else:
                                    rr = MUL[b2][INV[a2]]
                                    if lam is None:
                                        lam = rr
                                    elif lam != rr:
                                        okp = False
                                        break
                            if okp and lam is not None and lam != 0:
                                found = {"M": M, "lambda": lam, "c2": c2,
                                         "Q": [Q0, Q1, Q2, Q3], "r1": r1, "r2": r2,
                                         "tested": tested}
                                print("FOUND at tested", tested, "lambda", lam,
                                      "c2", c2, flush=True)
                                break
                        if found:
                            break
                    if found:
                        break
                if found:
                    break
            if found:
                break
        if found:
            break

    out = {
        "pair": [S, T],
        "basis_S": {"P0": P0, "P1": P1, "P2": P2, "P3": P3,
                    "lines": [l1S, l2S], "R": R},
        "n_ordered_pairs_S": len(PS), "n_ordered_pairs_T": len(PT),
        "r1_multiplicity_histogram": dict(r1_mult),
        "n_q_tuples_with_r": tuple_cnt,
        "n_candidates_tested": tested,
        "found": found is not None,
        "result": found,
        "seconds": round(time.time() - t0, 1),
        "method": "2 Eckardt on line + 2 Eckardt on skew line; c1/c0 & c3/c2 from "
                  "3-point Eckardt coordinate sets; c2 from linear tangent-plane "
                  "condition at an Eckardt point in T_{P0}.",
    }
    with open(os.path.join(OUT, "f16_isom_search_66880_66882.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("done found=%s tested=%d tuples=%d time=%.1fs" % (
        found is not None, tested, tuple_cnt, time.time() - t0))
    if found:
        print("M=", found["M"], "lambda", found["lambda"])


if __name__ == "__main__":
    main()
