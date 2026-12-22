"""Count F_16-automorphisms of a q=2 orbit representative by structured
enumeration (K2968).

For a representative S with 27 F16-lines / 45 F16-Eckardt points (the split
F16 classes), the same basis-frame enumeration as f16_pair_isom_search.py is
run with T = S and ALL candidate frames are tested (no early exit):

  basis P0,P1 = 2 Eckardt on a line l1; P2,P3 = 2 Eckardt on a skew line l2.
  For each target tuple Q (from S itself): c1/c0 from the 3-point coordinate
  sets of the remaining Eckardt points; c3/c2 similarly; c2 from the linear
  tangent-plane condition (degenerate branch: all 15 nonzero c2).
  Candidate M is tested on sample points of X(F16); survivors are verified
  as polynomial identities Fval(S, M p) = lambda Fval(S, p) on all 4369 points.

Each F16-automorphism corresponds to exactly one (Q tuple, r1, r2, c2)
(images of the basis + scalars), so the number of survivors equals |Aut_F16(S)|.

Writes output/f16_aut_count_<rep>.json.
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
import f16_pair_isom_search as F16S  # noqa: E402

OUT = os.path.join(HERE, "output")
ADD = G16.ADD
MUL = G16.MUL
INV = G16.INV
PTS = G16.PTS
SIZE = 16


def sum2(xs):
    return F16S.sum2(xs)


def coord_in_line(E0, E1, E2):
    return F16S.coord_in_line(E0, E1, E2)


def ratio_candidates(Aset, Bset):
    return F16S.ratio_candidates(Aset, Bset)


MONO = G16.MONO


def poly_mul(p, q):
    r = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = (e1[0] + e2[0], e1[1] + e2[1], e1[2] + e2[2], e1[3] + e2[3])
            r[e] = ADD[r.get(e, 0)][MUL[c1][c2]]
    return {e: c for e, c in r.items() if c}


def transform_cubic(mask, M):
    """Coefficient dict of F_T(M x) as a polynomial in x."""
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


def aut_count(rep):
    t0 = time.time()
    G = F16S.geom(rep)
    assert len(G["xpts"]) == 369 and len(G["lines"]) == 27 and len(G["eck"]) == 45
    pairs = []
    for li, l in enumerate(G["lines"]):
        es = sorted(p for p in l if p in G["eck"])
        for E0 in es:
            for E1 in es:
                if E0 == E1:
                    continue
                A = frozenset(coord_in_line(E0, E1, E2) for E2 in es
                              if E2 not in (E0, E1))
                pairs.append((E0, E1, li, A))

    def skew_lines(li):
        ls = G["lines"][li]
        return [j for j in range(len(G["lines"]))
                if j != li and not (G["lines"][j] & ls)]

    l1 = 0
    P01 = [p for p in pairs if p[2] == l1][0]
    l2 = skew_lines(l1)[0]
    P23 = [p for p in pairs if p[2] == l2][0]
    P0, P1 = P01[0], P01[1]
    P2, P3 = P23[0], P23[1]
    A1S, A2S = P01[3], P23[3]
    basis = [PTS[P0], PTS[P1], PTS[P2], PTS[P3]]
    BS = [[basis[j][i] for j in range(4)] for i in range(4)]
    BSinv = F16S.mat_inv(BS)
    gP0 = G16.grad(rep, PTS[P0])
    TP0 = {q for q in G["xpts"]
           if sum2([MUL[gP0[k]][PTS[q][k]] for k in range(4)]) == 0}
    R = min(q for q in G["eck"] if q in TP0 and q not in G["lines"][l1])
    cR = tuple(sum2([MUL[BSinv[i][j]][PTS[R][j]] for j in range(4)])
               for i in range(4))
    gradG = {q: G16.grad(rep, PTS[q]) for q in G["eck"]}
    skew = {i: skew_lines(i) for i in range(27)}
    byline = defaultdict(list)
    for p in pairs:
        byline[p[2]].append(p)

    # sample points for quick filtering (deterministic spread)
    n = len(G["xpts"])
    sample = [G["xpts"][(i * 53) % n] for i in range(12)]
    csamp = []
    for x in sample:
        csamp.append(tuple(sum2([MUL[BSinv[i][j]][PTS[x][j]] for j in range(4)])
                           for i in range(4)))
    xs = G["xpts"]

    tested = 0
    hits = []
    t1 = time.time()
    for (Q0, Q1, l1T, A1T) in pairs:
        r1s = ratio_candidates(A1S, A1T)
        if not r1s:
            continue
        gQ0 = gradG[Q0]
        for l2T in skew[l1T]:
            for (Q2, Q3, _, A2T) in byline[l2T]:
                r2s = ratio_candidates(A2S, A2T)
                if not r2s:
                    continue
                q0v = PTS[Q0]
                q2v = PTS[Q2]
                q3v = PTS[Q3]
                for r1 in r1s:
                    q1v = tuple(MUL[r1][v] for v in PTS[Q1])
                    for r2 in r2s:
                        a = tuple(ADD[MUL[cR[0]][q0v[k]]][MUL[cR[1]][q1v[k]]]
                                  for k in range(4))
                        b = tuple(ADD[MUL[cR[2]][q2v[k]]]
                                  [MUL[cR[3]][MUL[r2][q3v[k]]]]
                                  for k in range(4))
                        ga = sum2([MUL[gQ0[k]][a[k]] for k in range(4)])
                        gb = sum2([MUL[gQ0[k]][b[k]] for k in range(4)])
                        if gb != 0:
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
                            ok = True
                            for c in csamp:
                                y = tuple(sum2([MUL[cols[k][i]][c[k]]
                                                for k in range(4)])
                                          for i in range(4))
                                if G16.Fval(rep, y) != 0:
                                    ok = False
                                    break
                            if not ok:
                                continue
                            M = [[sum2([MUL[cols[k][i]][BSinv[k][j]]
                                        for k in range(4)]) for j in range(4)]
                                 for i in range(4)]
                            # verify by exact polynomial identity F_T(M x) = lam F_S(x)
                            tr = transform_cubic(rep, M)
                            lam = proportional_ok(tr, rep)
                            if lam is not None and lam != 0:
                                hits.append({"lambda": lam, "M": M,
                                             "Q": [Q0, Q1, Q2, Q3],
                                             "r1": r1, "r2": r2, "c2": c2})
    dt = time.time() - t1
    out = {
        "rep": rep,
        "n_aut_f16": len(hits),
        "n_candidates_tested": tested,
        "seconds": round(time.time() - t0, 1),
        "seconds_loop": round(dt, 1),
        "lambdas": dict(sorted({k: sum(1 for h in hits if h["lambda"] == k)
                                for k in set(h["lambda"] for h in hits)}.items())),
        "hits_sample": hits[:3],
        "all_hits": hits,
        "basis": [P0, P1, P2, P3],
    }
    with open(os.path.join(OUT, "f16_aut_count_%d.json" % rep), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("rep", rep, "|Aut_F16| =", len(hits), " tested", tested,
          " time %.1fs" % (time.time() - t0))
    print(" lambdas:", out["lambdas"])
    return out


if __name__ == "__main__":
    reps = [int(x) for x in sys.argv[1:]] or [66880]
    for r in reps:
        aut_count(r)
