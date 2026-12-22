"""Structured F_16-isomorphism search for the 3 candidate F16 merge pairs (K2957).

K2956 leaves 3 candidate pairs where F4-distinct classes share the F16 tangent
profile and the F16 two-point invariant:
   A  {66880,66881} ~ {66882,66891}   (369 pts, 27 F16-lines, 45 Eckardt)
   B  67176 ~ {67194,67195}            (225 pts, 0 F16-lines)
   C  69968 ~ 69969                    (321 pts, 9 F16-lines, 6 Eckardt)

For B and C we use a finer intrinsic invariant: the **local two-point profile**
of a point P = multiset over Q != P of |X(F16) cap T_P X cap T_Q X|.  An
isomorphism maps a point to a point with the same local profile, so points are
partitioned into "local types" (verified equal for both members of a pair).

  mode local8 : B: unique point (local type of size 1) + 3 points from the
                local type of size 8.
  mode local6 : C: 4 points from the local type of size 6 (the 6 Eckardt points).

Frame search: basis P0..P3 from the allowed set; any F16-isomorphism maps it to
an ordered independent 4-tuple Q of the same local types; M = [c_i Q_i][P_i]^-1
with c0=1 (c1,c2,c3 in F16*; 15^3 = 3375).  3-point filter, coefficient
proportionality T(Mx) ~ S(x), and the homogeneous check
Fval(T, M p) = lambda Fval(S, p) on all 4369 points of PG(3,16).

Writes output/f16_isom_<mode>_<S>_<T>.json.

Usage:
  uv run --locked python f16_isom_search.py MODE REP_S REP_T
Modes: local8, local6.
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
import f16_base_change_geometry as G16  # noqa: E402

OUT = os.path.join(HERE, "output")
MONO = census.MONO
ADD = G16.ADD
MUL = G16.MUL
INV = G16.INV
PTS = G16.PTS


def Fval(c, p):
    return G16.Fval(c, p)


def grad(c, p):
    return G16.grad(c, p)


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


def analyze(rep):
    """F16 geometry + local two-point profile types."""
    xpts = [p for p in PTS if Fval(rep, p) == 0]
    masks = []
    for p in xpts:
        g = grad(rep, p)
        assert any(g)
        m = 0
        for i, q in enumerate(xpts):
            s = 0
            for k in range(4):
                s = ADD[s][MUL[g[k]][q[k]]]
            if s == 0:
                m |= 1 << i
        masks.append(m)
    local = []
    for i in range(len(xpts)):
        h = {}
        mi = masks[i]
        for j in range(len(xpts)):
            if j == i:
                continue
            v = (mi & masks[j]).bit_count()
            h[v] = h.get(v, 0) + 1
        local.append(tuple(sorted(h.items())))
    types = {}
    for i, key in enumerate(local):
        types.setdefault(key, []).append(i)
    return {"xpts": xpts, "masks": masks, "local": local, "types": types}


def mode_spec(mode, AS):
    """Return (basis indices, list of candidate-index sets per basis slot)."""
    types = AS["types"]
    if mode == "local8":
        # unique point (size 1) + 3 points of the size-8 local type
        small = [k for k, v in types.items() if len(v) == 1]
        eight = [k for k, v in types.items() if len(v) == 8]
        assert len(small) == 1 and len(eight) == 1
        u = types[small[0]][0]
        S8 = types[eight[0]]
        # find 3 points of S8 such that {u} U triple is a basis
        for tri in itertools.combinations(S8, 3):
            P = [u] + list(tri)
            if rank4([AS["xpts"][i] for i in P]) == 4:
                return P, [("one", u), ("pool", S8), ("pool", S8), ("pool", S8)]
        raise AssertionError("no basis")
    if mode == "local6":
        six = [k for k, v in types.items() if len(v) == 6]
        assert len(six) == 1
        S6 = types[six[0]]
        for quad in itertools.combinations(S6, 4):
            if rank4([AS["xpts"][i] for i in quad]) == 4:
                return list(quad), [("pool", S6)] * 4
        raise AssertionError("no basis")
    raise ValueError(mode)


def q_iter(mode, AS, AT, specT):
    """Yield ordered candidate 4-tuples of T indices from the mode's pools."""
    if mode == "local8":
        pools = specT
        u = pools[0][1]
        S8 = pools[1][1]
        for tri in itertools.permutations(S8, 3):
            Q = (u,) + tri
            yield Q
        return
    if mode == "local6":
        S6 = specT[0][1]
        yield from itertools.permutations(S6, 4)
        return
    raise ValueError(mode)


def search(mode, S, T, max_seconds=1800):
    AS = analyze(S)
    AT = analyze(T)
    # local-type partitions must agree (sizes and values) for an iso to be possible
    assert sorted(len(v) for v in AS["types"].values()) == \
        sorted(len(v) for v in AT["types"].values())
    P, specS = mode_spec(mode, AS)
    specT = mode_spec(mode, AT)[1]
    Ppts = [AS["xpts"][i] for i in P]
    Pmat = [[Ppts[j][i] for j in range(4)] for i in range(4)]
    Pinv = mat_inv(Pmat)
    rest = [AS["xpts"][i] for i in range(len(AS["xpts"])) if i not in P]
    coords = [[sum2([MUL[Pinv[i][j]][pe[j]] for j in range(4)]) for i in range(4)]
              for pe in rest]
    filt = list(zip(rest, coords))[:3]
    DIAGS = [(1, c1, c2, c3) for c1 in range(1, 16)
             for c2 in range(1, 16) for c3 in range(1, 16)]
    t0 = time.time()
    nQ = 0
    count = 0
    for Qidx in q_iter(mode, AS, AT, specT):
        nQ += 1
        if nQ % 200 == 0 and time.time() - t0 > max_seconds:
            return {"found": False, "timeout": True, "mode": mode,
                    "n_q_tuples": nQ, "n_candidates": count,
                    "seconds": round(time.time() - t0, 1)}
        Qpts = [AT["xpts"][i] for i in Qidx]
        if rank4(Qpts) != 4:
            continue
        Qm = [[Qpts[j][i] for j in range(4)] for i in range(4)]
        for cs in DIAGS:
            ok = True
            for pe, a in filt:
                da = [MUL[cs[j]][a[j]] for j in range(4)]
                y = tuple(sum2([MUL[Qm[i][j]][da[j]] for j in range(4)])
                          for i in range(4))
                if Fval(T, y) != 0:
                    ok = False
                    break
            if not ok:
                continue
            count += 1
            M = [[sum2([MUL[Qm[i][j]][MUL[cs[j]][Pinv[j][k]]] for j in range(4)])
                  for k in range(4)] for i in range(4)]
            tr = transform(T, M)
            lam = proportional_ok(tr, S)
            if lam is not None:
                ok2 = True
                for p in PTS:
                    if Fval(T, mat_apply(M, p)) != MUL[lam][Fval(S, p)]:
                        ok2 = False
                        break
                if not ok2:
                    continue
                return {"found": True, "mode": mode, "M": M, "lambda": lam,
                        "verified_all_4369_points": ok2,
                        "n_q_tuples": nQ, "n_candidates": count,
                        "basis": Ppts, "seconds": round(time.time() - t0, 1)}
    return {"found": False, "timeout": False, "mode": mode,
            "n_q_tuples": nQ, "n_candidates": count,
            "seconds": round(time.time() - t0, 1)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode")
    ap.add_argument("rep_s", type=int)
    ap.add_argument("rep_t", type=int)
    ap.add_argument("--max-seconds", type=int, default=1800)
    args = ap.parse_args()
    r = search(args.mode, args.rep_s, args.rep_t, max_seconds=args.max_seconds)
    r["pair"] = [args.rep_s, args.rep_t]
    name = "f16_isom_%s_%d_%d.json" % (args.mode, args.rep_s, args.rep_t)
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(r, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print(json.dumps({k: v for k, v in r.items() if k != "M"}, ensure_ascii=False))
    if r.get("found"):
        print("M =", r["M"])


if __name__ == "__main__":
    main()
