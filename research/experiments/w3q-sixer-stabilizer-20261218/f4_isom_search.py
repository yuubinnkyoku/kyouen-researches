"""Exhaustive F_4-isomorphism search between two q=2 orbit representatives (K2953).

Given two 20-bit F_2 forms S, T (orbit reps of the 36 classes, K2950), decide
whether there is M in PGL_4(F_4) with T(M x) = lambda S(x) for some lambda in F4*.

Method ("frame search", exhaustive):
  * choose 4 F_4-points P0..P3 of X_S(F_4) that are linearly independent
    (a projective frame / basis of F4^4);
  * any isomorphism M maps them to 4 linearly independent F_4-points Q0..Q3 of
    X_T(F_4), and conversely M is determined by the Q_i and a diagonal scaling
    c_i in F4* (Q_i -> c_i Q_i), i.e. M = [c_i Q_i] * [P_i]^{-1};
  * enumerate all ordered independent 4-tuples (Q_i) of X_T(F_4) and all
    diagonal scalings c (3^4 = 81; as M is considered up to scalar, fixing c_0
    is not needed here since the proportionality lambda is checked);
  * cheap filter: M must map three further points of X_S(F_4) into X_T(F_4);
  * final check: T(M x) is a nonzero scalar multiple of S(x) (coefficient compare).

Every F_4-isomorphism is found by this enumeration.  If no candidate passes,
there is no F_4-isomorphism between the two base-changed surfaces.

Usage:
  uv run --locked python f4_isom_search.py REP_S REP_T [--out name.json]

The script also verifies a found M by evaluating T(M x) == lambda S(x) at all
85 points of PG(3,4) and by checking M is invertible.
"""
import argparse
import itertools
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import census  # noqa: E402

OUT = os.path.join(HERE, "output")
MONO = census.MONO
F4 = census.field(4)
ADD = [[F4.add(a, b) for b in range(4)] for a in range(4)]
MUL = [[F4.mul(a, b) for b in range(4)] for a in range(4)]
INV = [0, 1, 3, 2]


def norm(p):
    for x in p:
        if x:
            iv = INV[x]
            return tuple(MUL[iv][y] for y in p)
    raise ValueError("zero vector")


def addv(u, v):
    return norm(tuple(ADD[u[k]][v[k]] for k in range(4)))


def smul(t, v):
    return tuple(MUL[t][x] for x in v)


def build_pg34():
    pts = []
    for b in range(4):
        for c in range(4):
            for d in range(4):
                pts.append((1, b, c, d))
    for c in range(4):
        for d in range(4):
            pts.append((0, 1, c, d))
    for d in range(4):
        pts.append((0, 0, 1, d))
    pts.append((0, 0, 0, 1))
    pts = sorted(set(pts))
    assert len(pts) == 85
    return pts


PTS = build_pg34()


def Fval(mask, p):
    s = 0
    for i, e in enumerate(MONO):
        if (mask >> i) & 1:
            v = 1
            for k in range(4):
                for _ in range(e[k]):
                    v = MUL[v][p[k]]
            s = ADD[s][v]
    return s


def xset(mask):
    return [p for p in PTS if Fval(mask, p) == 0]


def sum2(xs):
    s = 0
    for x in xs:
        s = ADD[s][x]
    return s


def rank4(vs):
    m = [list(v) for v in vs]
    rk = 0
    for col in range(4):
        piv = None
        for r in range(rk, len(m)):
            if m[r][col]:
                piv = r
                break
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        iv = INV[m[rk][col]]
        m[rk] = [MUL[iv][x] for x in m[rk]]
        for r in range(len(m)):
            if r != rk and m[r][col]:
                f = m[r][col]
                m[r] = [ADD[m[r][c]][MUL[f][m[rk][c]]] for c in range(4)]
        rk += 1
    return rk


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


def transform(Tmask, M):
    """Coefficient dict of the polynomial T(M x) over F4."""
    ys = []
    for i in range(4):
        y = {}
        for j in range(4):
            if M[i][j]:
                e = [0, 0, 0, 0]
                e[j] = 1
                y[tuple(e)] = M[i][j]
        ys.append(y)

    def pmul(p, q):
        r = {}
        for e1, c1 in p.items():
            for e2, c2 in q.items():
                e = (e1[0] + e2[0], e1[1] + e2[1], e1[2] + e2[2], e1[3] + e2[3])
                r[e] = ADD[r.get(e, 0)][MUL[c1][c2]]
        return {e: c for e, c in r.items() if c}

    out = {}
    for i, e in enumerate(MONO):
        if (Tmask >> i) & 1:
            p = {(0, 0, 0, 0): 1}
            for k in range(4):
                for _ in range(e[k]):
                    p = pmul(p, ys[k])
            for ex, c in p.items():
                out[ex] = ADD[out.get(ex, 0)][c]
    return {e: c for e, c in out.items() if c}


def proportional_ok(tr, Smask):
    ss = {MONO[i]: 1 for i in range(20) if (Smask >> i) & 1}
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


def mat_apply(M, x):
    return tuple(sum2([MUL[M[i][j]][x[j]] for j in range(4)]) for i in range(4))


def search(cS, cT, max_seconds=900, verbose=True):
    xS = xset(cS)
    xT = xset(cT)
    # basis P0..P3 of F4^4 lying on X_S(F4)
    P = None
    for combo in itertools.combinations(range(len(xS)), 4):
        if rank4([xS[i] for i in combo]) == 4:
            P = [xS[i] for i in combo]
            break
    assert P is not None
    Pmat = [[P[j][i] for j in range(4)] for i in range(4)]
    Pinv = mat_inv(Pmat)
    rest = [p for p in xS if p not in P]
    coords = [[sum2([MUL[Pinv[i][j]][pe[j]] for j in range(4)]) for i in range(4)]
              for pe in rest]
    filt = list(zip(rest, coords))[:3]
    DIAGS = list(itertools.product([1, 2, 3], repeat=4))
    t0 = time.time()
    count = 0
    nQ = 0
    for Q in itertools.permutations(xT, 4):
        nQ += 1
        if nQ % 20000 == 0 and time.time() - t0 > max_seconds:
            return {"found": False, "timeout": True, "n_q_tuples": nQ,
                    "n_candidates": count, "seconds": round(time.time() - t0, 1)}
        Qm = [[Q[j][i] for j in range(4)] for i in range(4)]
        if rank4(Q) != 4:
            continue
        for cs in DIAGS:
            ok = True
            for pe, a in filt:
                da = [MUL[cs[j]][a[j]] for j in range(4)]
                y = tuple(sum2([MUL[Qm[i][j]][da[j]] for j in range(4)])
                          for i in range(4))
                if Fval(cT, norm(y)) != 0:
                    ok = False
                    break
            if not ok:
                continue
            count += 1
            M = [[sum2([MUL[Qm[i][j]][MUL[cs[j]][Pinv[j][k]]] for j in range(4)])
                  for k in range(4)] for i in range(4)]
            tr = transform(cT, M)
            lam = proportional_ok(tr, cS)
            if lam is not None:
                # independent check: evaluate at all 85 points
                ok2 = True
                for p in PTS:
                    lhs = Fval(cS, p)
                    # T(Mp) * ? : T(M x) = lam S(x)
                    y = norm(mat_apply(M, p))
                    rhs = MUL[lam][Fval(cS, p)]
                    if Fval(cT, y) != rhs:
                        ok2 = False
                        break
                return {"found": True, "M": M, "lambda": lam,
                        "verified_all_85_points": ok2,
                        "n_q_tuples": nQ, "n_candidates": count,
                        "seconds": round(time.time() - t0, 1)}
    return {"found": False, "timeout": False, "n_q_tuples": nQ,
            "n_candidates": count, "seconds": round(time.time() - t0, 1)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("rep_s", type=int)
    ap.add_argument("rep_t", type=int)
    ap.add_argument("--max-seconds", type=int, default=900)
    args = ap.parse_args()
    r = search(args.rep_s, args.rep_t, max_seconds=args.max_seconds)
    r["pair"] = [args.rep_s, args.rep_t]
    name = "f4_isom_%d_%d.json" % (args.rep_s, args.rep_t)
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(r, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print(json.dumps({k: v for k, v in r.items() if k != "M"}, ensure_ascii=False))
    if r.get("found"):
        print("M =", r["M"])


if __name__ == "__main__":
    main()
