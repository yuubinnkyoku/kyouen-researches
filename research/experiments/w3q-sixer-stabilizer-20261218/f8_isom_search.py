"""Structured F_8-isomorphism search between q=2 orbit representatives (K2955).

For the 5 F_8 tangent-profile collision groups of K2954 we test whether the two
(or three) base changes are F_8-isomorphic, using the *rational geometry* to
restrict the frame search (plain frame search is infeasible: 57..121 F8-points).

Frame-search principle (same as f4_isom_search.py): choose a basis P0..P3 of
F_8^4 inside X_S(F_8); every F_8-isomorphism M maps it to an ordered independent
4-tuple Q of X_T(F_8) and is of the form M = [c_i Q_i] [P_i]^{-1} (c_i in F8*,
here c_0 = 1 by scalar redundancy).  Then T(Mx) must be proportional to S(x).

The rational geometry restricts both P and the Q candidates:
  mode eck4       : P and Q are 4 independent F8-Eckardt points (3 lines through).
                    Used for {66880,67144,69968} (15 Eckardt, 15 F8-lines).
  mode H_out      : S has a unique F8-Eckardt point E; H = tangent plane at E =
                    union of the 3 lines through E (25 pts).  Take P0=E, P1,P2
                    on two different lines through E, P3 outside H; images
                    likewise (isomorphism maps E->E', the 3-line star to a star,
                    outside H to outside H').  Used for {66913,67194},
                    {66881,67145}.
  mode line_type  : S has a unique F8-rational line L and no Eckardt point.
                    On L the points split by tangent type: 3 points of type
                    (1,9), 6 of type (1,17); the 48 off-line points all have
                    type (0,9).  Take P0,P1 from the 3 type-(1,9) line points
                    and P2,P3 from the off-line points; images likewise.
                    Used for {66891,69969}.
  mode G1_plane   : split F8 surface (27 F8-lines): all 13 Eckardt points lie in
                    a plane H; H cap X = 3 lines through a centre C (25 pts);
                    96 points outside H.  Take P0=C, P1,P2 on two different
                    lines of H cap X, P3 outside H; images likewise.
                    Used for {66912,67195}.

For every candidate Q and diagonal c: quick filter (M maps 3 further points of
X_S(F8) into X_T(F8)) then full coefficient check T(Mx) ~ S(x) and a check on
all 585 points of PG(3,8).  The point check is homogeneous:
Fval(T, M p) == lambda * Fval(S, p); do NOT normalize M p (over F8 scaling by s
multiplies a cubic by s^3, which is not 1 for all s in F8*).

Usage:
  uv run --locked python f8_isom_search.py MODE REP_S REP_T

Modes: eck4, H_out, line_type, G1_plane.
Writes output/f8_isom_<mode>_<S>_<T>.json.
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
import f8_base_change_geometry as G8  # noqa: E402

OUT = os.path.join(HERE, "output")
MONO = census.MONO
ADD = G8.ADD
MUL = G8.MUL
INV = G8.INV
PTS = G8.PTS
LINES = G8.LINES
F8 = census.field(8)


def Fval(c, p):
    return G8.Fval(c, p)


def grad(c, p):
    return G8.grad(c, p)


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
    """F8 rational geometry: xpts, xlines, incidence, tangent types."""
    xpts = [p for p in PTS if Fval(rep, p) == 0]
    xlines = [l for l in LINES if all(Fval(rep, q) == 0 for q in l)]
    through = {}
    for l in xlines:
        for p in l:
            through[p] = through.get(p, 0) + 1
    eck = [p for p in xpts if through.get(p, 0) == 3]
    online = [p for p in xpts if through.get(p, 0) >= 1]
    off = [p for p in xpts if through.get(p, 0) == 0]
    # tangent type of each point
    types = {}
    for p in xpts:
        g = grad(rep, p)
        mask = 0
        for i, q in enumerate(xpts):
            s = 0
            for k in range(4):
                s = ADD[s][MUL[g[k]][q[k]]]
            if s == 0:
                mask |= 1 << i
        a = sum(1 for l in xlines
                if all((mask >> xpts.index(q)) & 1 for q in l))
        types[p] = (a, mask.bit_count())
    return {"xpts": xpts, "xlines": xlines, "through": through,
            "eck": eck, "online": online, "off": off, "types": types}


def choose_basis_from(cands, wanted=None):
    """Return first 4 independent points from cands (optionally from subsets)."""
    if wanted is not None:
        cands = wanted
    for combo in itertools.combinations(cands, 4):
        if rank4(list(combo)) == 4:
            return list(combo)
    return None


def _plane_star(AS):
    """Split F8 surface geometry: the plane H containing all 13 Eckardt points,
    the 3 lines of X cap H (meeting at a centre C), and the 96 points outside H."""
    eck = AS["eck"]

    def dot(a, q):
        s = 0
        for k in range(4):
            s = ADD[s][MUL[a[k]][q[k]]]
        return s

    a = None
    for cand in PTS:
        if all(dot(cand, p) == 0 for p in eck):
            a = cand
            break
    assert a is not None
    H = set(q for q in PTS if dot(a, q) == 0)
    lines = [l for l in AS["xlines"] if l <= H]
    assert len(lines) == 3
    center = None
    for p in lines[0]:
        if all(p in l for l in lines[1:]):
            center = p
            break
    assert center is not None
    outside = [p for p in AS["xpts"] if p not in H]
    return {"H": H, "lines": lines, "center": center, "outside": outside}


def q_iter(mode, AS, AT):
    """Yield ordered candidate 4-tuples Q for the given mode."""
    if mode == "eck4":
        ES, ET = AS["eck"], AT["eck"]
        for Q in itertools.permutations(ET, 4):
            if rank4(list(Q)) == 4:
                yield Q
        return
    if mode == "H_out":
        # Unique Eckardt point E; H = tangent plane at E = union of the 3 lines
        # through E (25 F8-points); the other points are "outside H".
        # Basis: P0=E, P1 on line1\{E}, P2 on line2\{E}, P3 outside H.
        # An isomorphism maps E->E', the 3 lines through E to those through E'
        # (any permutation), and outside points to outside points.
        ET = AT["eck"]
        assert len(ET) == 1
        E = ET[0]
        linesT = [l for l in AT["xlines"] if E in l]
        assert len(linesT) == 3
        HT = set()
        for l in linesT:
            HT |= set(l)
        offT = [p for p in AT["xpts"] if p not in HT]
        for perm in itertools.permutations(range(3)):
            A0 = [q for q in linesT[perm[0]] if q != E]
            A1 = [q for q in linesT[perm[1]] if q != E]
            for Q1 in A0:
                for Q2 in A1:
                    for Q3 in offT:
                        Q = (E, Q1, Q2, Q3)
                        if rank4(list(Q)) == 4:
                            yield Q
        return
    if mode == "G1_plane":
        HT = _plane_star(AT)
        C = HT["center"]
        linesT = HT["lines"]
        offT = HT["outside"]
        for i in range(3):
            A0 = [q for q in linesT[i] if q != C]
            for j in range(3):
                if j == i:
                    continue
                A1 = [q for q in linesT[j] if q != C]
                for Q1 in A0:
                    for Q2 in A1:
                        for Q3 in offT:
                            Q = (C, Q1, Q2, Q3)
                            if rank4(list(Q)) == 4:
                                yield Q
        return
    if mode == "line_type":
        # special (1,9) points on the unique line
        S1 = [p for p in AS["online"] if AS["types"][p] == (1, 9)]
        T1 = [p for p in AT["online"] if AT["types"][p] == (1, 9)]
        offT = AT["off"]
        assert len(S1) == 3 and len(T1) == 3
        for Q0 in T1:
            for Q1 in T1:
                if Q1 == Q0:
                    continue
                for Q2 in offT:
                    for Q3 in offT:
                        if Q3 == Q2:
                            continue
                        Q = (Q0, Q1, Q2, Q3)
                        if rank4(list(Q)) == 4:
                            yield Q
        return
    raise ValueError(mode)


def basis_for(mode, AS):
    if mode == "eck4":
        P = choose_basis_from(AS["eck"])
        assert P is not None
        return P
    if mode == "H_out":
        ES = AS["eck"]
        assert len(ES) == 1
        E = ES[0]
        linesS = [l for l in AS["xlines"] if E in l]
        assert len(linesS) == 3
        HS = set()
        for l in linesS:
            HS |= set(l)
        offS = [p for p in AS["xpts"] if p not in HS]
        for perm in itertools.permutations(range(3)):
            A0 = [q for q in linesS[perm[0]] if q != E]
            A1 = [q for q in linesS[perm[1]] if q != E]
            for P1 in A0[:2]:
                for P2 in A1[:2]:
                    for P3 in offS[:8]:
                        P = [E, P1, P2, P3]
                        if rank4(P) == 4:
                            return P
        raise AssertionError("no basis")
    if mode == "G1_plane":
        HS = _plane_star(AS)
        C = HS["center"]
        linesS = HS["lines"]
        offS = HS["outside"]
        for i in range(3):
            A0 = [q for q in linesS[i] if q != C]
            for j in range(3):
                if j == i:
                    continue
                A1 = [q for q in linesS[j] if q != C]
                for P1 in A0[:2]:
                    for P2 in A1[:2]:
                        for P3 in offS[:8]:
                            P = [C, P1, P2, P3]
                            if rank4(P) == 4:
                                return P
        raise AssertionError("no basis")
    if mode == "line_type":
        S1 = [p for p in AS["online"] if AS["types"][p] == (1, 9)]
        offS = AS["off"]
        assert len(S1) == 3
        for P0 in S1:
            for P1 in S1:
                if P1 == P0:
                    continue
                for P2 in offS:
                    for P3 in offS:
                        if P3 == P2:
                            continue
                        P = [P0, P1, P2, P3]
                        if rank4(P) == 4:
                            return P
        raise AssertionError("no basis")
    raise ValueError(mode)


def search(mode, S, T, max_seconds=1800):
    AS = analyze(S)
    AT = analyze(T)
    P = basis_for(mode, AS)
    Pmat = [[P[j][i] for j in range(4)] for i in range(4)]
    Pinv = mat_inv(Pmat)
    rest = [p for p in AS["xpts"] if p not in P]
    coords = [[sum2([MUL[Pinv[i][j]][pe[j]] for j in range(4)]) for i in range(4)]
              for pe in rest]
    filt = list(zip(rest, coords))[:3]
    DIAGS = [(1, c1, c2, c3) for c1 in range(1, 8)
             for c2 in range(1, 8) for c3 in range(1, 8)]
    t0 = time.time()
    count = 0
    nQ = 0
    for Q in q_iter(mode, AS, AT):
        nQ += 1
        if nQ % 5000 == 0 and time.time() - t0 > max_seconds:
            return {"found": False, "timeout": True, "mode": mode,
                    "n_q_tuples": nQ, "n_candidates": count,
                    "seconds": round(time.time() - t0, 1), "basis": P}
        Qm = [[Q[j][i] for j in range(4)] for i in range(4)]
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
                    # homogeneous check Fval(T, M p) == lam * Fval(S, p).
                    # (Do NOT normalise M p: over F8, scaling by s changes
                    #  the cubic by s^3, and s^3 != 1 for some s in F8*.)
                    if Fval(T, mat_apply(M, p)) != MUL[lam][Fval(S, p)]:
                        ok2 = False
                        break
                return {"found": True, "mode": mode, "M": M, "lambda": lam,
                        "verified_all_585_points": ok2, "n_q_tuples": nQ,
                        "n_candidates": count, "basis": P,
                        "seconds": round(time.time() - t0, 1)}
    return {"found": False, "timeout": False, "mode": mode,
            "n_q_tuples": nQ, "n_candidates": count,
            "seconds": round(time.time() - t0, 1), "basis": P}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode")
    ap.add_argument("rep_s", type=int)
    ap.add_argument("rep_t", type=int)
    ap.add_argument("--max-seconds", type=int, default=1800)
    args = ap.parse_args()
    r = search(args.mode, args.rep_s, args.rep_t, max_seconds=args.max_seconds)
    r["pair"] = [args.rep_s, args.rep_t]
    name = "f8_isom_%s_%d_%d.json" % (args.mode, args.rep_s, args.rep_t)
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(r, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print(json.dumps({k: v for k, v in r.items() if k != "M"}, ensure_ascii=False))
    if r.get("found"):
        print("M =", r["M"])


if __name__ == "__main__":
    main()
