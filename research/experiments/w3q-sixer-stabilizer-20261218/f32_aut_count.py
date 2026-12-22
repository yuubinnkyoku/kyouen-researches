"""|Aut_F32(66880)| by complete structured enumeration (K2969).

F32 class {66880, 70162}: F32 geometry has 15 F32-lines and 15 F32-Eckardt
points (doily GQ(2,2): 3 Eckardt per line, each line meets 6 others).

Enumeration as in f32_pair_isom_search.py, but T = S and ALL candidates are
tested (no early exit):
  basis P0,P1 = 2 Eckardt on line l1; P2,P3 = 2 Eckardt on a skew line l2.
  For each target tuple Q (90 ordered collinear Eckardt pairs x 48 ordered
  pairs on lines skew to l1' = 4320 tuples):
    r1 = c1/c0 = t'/t from the coordinate of the third Eckardt point of the
    line; r2 = c3/c2 likewise; c2 enumerated over F32* (31 values).
  -> 4320*31 = 133,920 candidates.  Sample 12 points filter, then exact
  polynomial identity F(Mx)=lambda F(x) via coefficient expansion.

Each F32-automorphism (projective map) corresponds to exactly one parameter
tuple, so the number of hits equals |Aut_F32(66880)|.

Writes output/f32_aut_count_66880.json.
"""
import json
import os
import sys
import time
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import f32_base_change_geometry as G32  # noqa: E402
import f32_pair_isom_search as F32S  # noqa: E402

OUT = os.path.join(HERE, "output")
ADD = G32.ADD
MUL = G32.MUL
PTS = G32.PTS
MONO = G32.MONO
SIZE = 32
INV = F32S.INV

F32S_ADD = F32S.ADD
F32S_MUL = F32S.MUL


def sum2(xs):
    return F32S.sum2(xs)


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
    rep = 66880
    t0 = time.time()
    G = F32S.geom(rep)
    zidx = G["zidx"]
    lines = G["lines"]
    eck = G["eck"]
    assert len(zidx) == 1185 and len(lines) == 15 and len(eck) == 15
    for l in lines:
        assert sum(1 for p in l if p in eck) == 3

    def skey():
        out = []
        for li, l in enumerate(lines):
            es = sorted(p for p in l if p in eck)
            assert len(es) == 3
            for E0 in es:
                for E1 in es:
                    if E0 == E1:
                        continue
                    third = [p for p in es if p not in (E0, E1)][0]
                    tv = PTS[third]
                    ct = F32S.coord_t([tv], PTS[E0], PTS[E1])[tv]
                    assert ct is not None
                    out.append((E0, E1, li, third, ct))
        return out

    def skew_lines(li):
        ls = lines[li]
        return [j for j in range(len(lines)) if j != li and not (lines[j] & ls)]

    P = skey()
    assert len(P) == 90
    # basis: pair on line 0 and pair on a skew line
    l1 = 0
    P01 = [p for p in P if p[2] == l1][0]
    l2 = skew_lines(l1)[0]
    P23 = [p for p in P if p[2] == l2][0]
    P0, P1, _, _, t1b = P01
    P2, P3, _, _, t2b = P23
    basis = [PTS[P0], PTS[P1], PTS[P2], PTS[P3]]
    BS = [[basis[j][i] for j in range(4)] for i in range(4)]
    BSinv = F32S.mat_inv(BS)
    assert BSinv is not None
    print("basis", [P0, P1, P2, P3], "lines", l1, l2, "t1b", t1b, "t2b", t2b,
          flush=True)

    n = len(zidx)
    sample = [zidx[(i * 53) % n] for i in range(12)]
    csamp = []
    for x in sample:
        csamp.append(tuple(sum2([MUL[BSinv[i][j]][PTS[x][j]] for j in range(4)])
                           for i in range(4)))

    tested = 0
    hits = []
    t1 = time.time()
    for (Q0, Q1, l1T, _, t1p) in P:
        r1 = MUL[t1p][INV[t1b]]
        gskew = skew_lines(l1T)
        q0v = PTS[Q0]
        q1v = tuple(MUL[r1][v] for v in PTS[Q1])
        for l2T in gskew:
            for (Q2, Q3, _, _, t2p) in [p for p in P if p[2] == l2T]:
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
                        if G32.Fval(rep, y) != 0:
                            ok = False
                            break
                    if not ok:
                        continue
                    M = [[sum2([MUL[cols[k][i]][BSinv[k][j]] for k in range(4)])
                          for j in range(4)] for i in range(4)]
                    tr = transform_cubic(rep, M)
                    lam = proportional_ok(tr, rep)
                    if lam is not None and lam != 0:
                        hits.append({"lambda": lam, "M": M,
                                     "Q": [Q0, Q1, Q2, Q3],
                                     "r1": r1, "r2": r2, "c2": c2})
    dt = time.time() - t1
    lamhist = defaultdict(int)
    for h in hits:
        lamhist[h["lambda"]] += 1
    out = {
        "rep": rep,
        "n_aut_f32": len(hits),
        "n_candidates_tested": tested,
        "seconds": round(time.time() - t0, 1),
        "seconds_loop": round(dt, 1),
        "lambdas": dict(sorted(lamhist.items())),
        "basis": [P0, P1, P2, P3],
        "all_hits": hits,
    }
    with open(os.path.join(OUT, "f32_aut_count_66880.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("rep", rep, "|Aut_F32| =", len(hits), " tested", tested,
          " time %.1fs" % (time.time() - t0))
    print(" lambdas:", dict(lamhist))
    return out


if __name__ == "__main__":
    main()
