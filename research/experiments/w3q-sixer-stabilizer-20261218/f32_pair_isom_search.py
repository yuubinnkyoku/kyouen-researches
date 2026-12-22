"""Structured F_32-isomorphism search for the single open F32 profile collision
pair {66880, 70162} (K2961).

F32 geometry of both reps: 1185 points, 15 F32-lines, 15 F32-Eckardt points
(profile {(0,33):720, (1,65):450, (3,97):15}); each line contains exactly 3
Eckardt points, each line meets 6 other lines (45 intersecting line pairs /
105) - the incidence is the doily GQ(2,2): 15 Eckardt points, 15 lines, 3 per
line / 3 lines per point.

Search: take a basis of S = 66880 consisting of two Eckardt points P0,P1 on a
line l1 and two Eckardt points P2,P3 on a line l2 skew to l1.  Any F32
isomorphism maps it to a basis of T = 70162 of the same shape: Q0,Q1 on a line
l1' and Q2,Q3 on a line l2' skew to l1'.  For such a target tuple, the
projective map is determined up to the diagonal (c0..c3):

    M = [c0 Q0, c1 Q1, c2 Q2, c3 Q3] [P0,P1,P2,P3]^{-1}.

The ratio c1/c0 is determined by the requirement that the third Eckardt point
of l1 goes to the third Eckardt point of l1': in the coordinate t of
P0 + t P1 (t in F32) the map acts as t -> (c1/c0) t, so
    c1/c0 = t'/t  (t = coordinate of the third Eckardt of l1, t' the same for l1').
Similarly c3/c2 is determined by l2 -> l2'.  Setting c0 = 1 (global scale), the
only remaining freedom is c2 in F32* (31 choices), so the search is

    90 ordered Eckardt-pairs on l1'  x  48 ordered pairs on lines skew to l1'
    x  31 values of c2  =  133,920 candidates,

each tested by mapping sample points of X(F32) into X(F32), then the full
homogeneous check Fval(T, M p) = lambda Fval(S, p) on all 4369? no: on all
33825 points (or all xpts plus coefficient check).

Writes output/f32_isom_search_66880_70162.json.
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
import f32_tangent_profiles as P32  # noqa: E402

OUT = os.path.join(HERE, "output")
ADD = G32.ADD
MUL = G32.MUL
INV = G32.INV if hasattr(G32, "INV") else P32.INV
PTS = G32.PTS
NP = len(PTS)
SIZE = 32
ENC = P32.ENC
NORM = P32.NORM
CENC = P32.CENC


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


def matmul(A, B):
    return [[sum2([MUL[A[i][k]][B[k][j]] for k in range(4)]) for j in range(4)]
            for i in range(4)]


def matvec(M, x):
    return tuple(sum2([MUL[M[i][j]][x[j]] for j in range(4)]) for i in range(4))


def geom(rep):
    """F32 points (index set), lines, Eckardt points, ordered collinear pairs."""
    zidx = [i for i in range(NP) if G32.Fval(rep, PTS[i]) == 0]
    zset = set(zidx)
    zflag = bytearray(NP)
    for i in zidx:
        zflag[i] = 1
    encz = [ENC[i] for i in zidx]
    lines = set()
    for a in range(len(zidx)):
        ea = encz[a]
        for b in range(a + 1, len(zidx)):
            ib = zidx[b]
            if not zflag[NORM[ea ^ encz[b]]]:
                continue
            if not zflag[NORM[ea ^ CENC[ib]]]:
                continue
            q0, q1, q2, q3 = PTS[ib]
            L = {ib}
            for t in range(SIZE):
                raw = ea ^ (MUL[t][q0] | (MUL[t][q1] << 5) |
                            (MUL[t][q2] << 10) | (MUL[t][q3] << 15))
                L.add(NORM[raw])
            lines.add(frozenset(L))
    lines = [set(l) for l in lines]
    through = defaultdict(int)
    for l in lines:
        for p in l:
            through[p] += 1
    eck = {p for p in zidx if through[p] == 3}
    return {"zidx": zidx, "zset": zset, "lines": lines, "eck": eck,
            "through": through}


def coord_t(Z, E0, E1):
    """t in F32 with E2 ~ E0 + t E1 for each other point E2 on the line."""
    # brute force over t in F32 using field ops on full vectors
    out = {}
    for E2 in Z:
        if E2 == E0 or E2 == E1:
            continue
        found = None
        for t in range(SIZE):
            v = tuple(ADD[E0[k]][MUL[t][E1[k]]] for k in range(4))
            # proportional? find first nonzero of v and E2
            ok = True
            lam = None
            for k in range(4):
                if v[k] == 0:
                    if E2[k] != 0:
                        ok = False
                        break
                else:
                    if E2[k] == 0:
                        ok = False
                        break
                    r = MUL[E2[k]][INV[v[k]]]
                    if lam is None:
                        lam = r
                    elif lam != r:
                        ok = False
                        break
            if ok:
                found = t
                break
        out[E2] = found
    return out


def main():
    t0 = time.time()
    S, T = 66880, 70162
    GS = geom(S)
    GT = geom(T)
    print("geom done %.1fs" % (time.time() - t0), flush=True)
    for nm, G in (("S", GS), ("T", GT)):
        assert len(G["zidx"]) == 1185
        assert len(G["lines"]) == 15
        assert len(G["eck"]) == 15
        for l in G["lines"]:
            assert sum(1 for p in l if p in G["eck"]) == 3

    def line_of_pair(G, E0, E1):
        for i, l in enumerate(G["lines"]):
            if E0 in l and E1 in l:
                return i
        return None

    def skey(G):
        """ordered collinear Eckardt pairs: (E0,E1,line_idx, third_eck, t_of_third)"""
        out = []
        for li, l in enumerate(G["lines"]):
            es = sorted(p for p in l if p in G["eck"])
            assert len(es) == 3
            for E0 in es:
                for E1 in es:
                    if E0 == E1:
                        continue
                    third = [p for p in es if p != E0 and p != E1][0]
                    tv = PTS[third]
                    ct = coord_t([tv], PTS[E0], PTS[E1])[tv]
                    assert ct is not None
                    out.append((E0, E1, li, third, ct))
        return out

    PS = skey(GS)
    PT = skey(GT)
    print("ordered collinear pairs:", len(PS), len(PT), flush=True)
    # skew line pairs
    def skew_lines(G, li):
        ls = G["lines"][li]
        return [j for j in range(len(G["lines"])) if j != li and not (G["lines"][j] & ls)]

    # choose S basis: pair on line l1 with third eck; P2,P3 on a skew line
    l1S = 0
    P01 = [p for p in PS if p[2] == l1S][0]  # (P0,P1,line,third,t)
    P2 = None
    for li in skew_lines(GS, l1S):
        cand = [p for p in PS if p[2] == li]
        if cand:
            P23 = cand[0]
            break
    P0, P1, _, _, t1_third = P01
    P2v, P3v, l2S, _, t2_third = P23
    basisS = [PTS[P0], PTS[P1], PTS[P2v], PTS[P3v]]
    BS = [[basisS[j][i] for j in range(4)] for i in range(4)]
    BSinv = mat_inv(BS)
    assert BSinv is not None

    # precompute coordinates of all xpts w.r.t. S basis
    coordsS = {}
    for x in GS["zidx"]:
        px = PTS[x]
        coordsS[x] = tuple(sum2([MUL[BSinv[i][j]][px[j]] for j in range(4)])
                           for i in range(4))

    # ---------------- main enumeration ----------------
    DIAG = list(range(1, 32))
    # precompute per T tuple: r1 and r2
    cand = []
    for (Q0, Q1, l1, _, t1p) in PT:
        r1 = MUL[t1p][INV[t1_third]]
        for li in skew_lines(GT, l1):
            for (Q2, Q3, l2, _, t2p) in [p for p in PT if p[2] == li]:
                r2 = MUL[t2p][INV[t2_third]]
                cand.append((Q0, Q1, Q2, Q3, r1, r2))
    print("Q tuples:", len(cand), "elapsed %.1fs" % (time.time() - t0), flush=True)

    sample = GS["zidx"][:4]
    tset = GT["zset"]
    found = None
    tested = 0
    for (Q0, Q1, Q2, Q3, r1, r2) in cand:
        # M = [Q0, r1 Q1, c2 Q2, r2 c2 Q3] * BSinv
        # column vectors
        Qcols = [PTS[Q0], tuple(MUL[r1][v] for v in PTS[Q1]),
                 PTS[Q2], tuple(MUL[r2][v] for v in PTS[Q3])]
        # precompute Qc * BSinv for c2=1 case for cols 0,1,3 and Q2col for c2
        # Build M per c2:
        for c2 in DIAG:
            cols = [Qcols[0], Qcols[1], tuple(MUL[c2][v] for v in Qcols[2]),
                    tuple(MUL[c2][v] for v in Qcols[3])]
            # M = cols * BSinv  (4x4 * 4x4)
            M = [[sum2([MUL[cols[k][i]][BSinv[k][j]] for k in range(4)])
                  for j in range(4)] for i in range(4)]
            tested += 1
            ok = True
            for x in sample:
                y = matvec(M, PTS[x])
                # need Fval(T,y)==0: lookup y in xset? y is normalised? not necessarily
                # PTS are canonical normalised; Mx may not be normalised -> check Fval directly
                if G32.Fval(T, y) != 0:
                    ok = False
                    break
            if not ok:
                continue
            # fuller check: all xpts map into X
            bad = 0
            for x in GS["zidx"]:
                if G32.Fval(T, matvec(M, PTS[x])) != 0:
                    bad += 1
                    break
            if bad:
                continue
            # coefficient proportional check (quadratic/cubic form identity)
            # verify Fval(T, M p) == lam Fval(S,p) for all 33825 points? do on 200 random xpts
            lam = None
            okp = True
            for x in GS["zidx"]:
                a = 1  # F(S,x)=0
                pass
            # find lambda from one x in xpts: both zero -> no info; use off-X point
            for p in PTS[:200]:
                a = G32.Fval(S, p)
                b = G32.Fval(T, matvec(M, p))
                if a == 0:
                    if b != 0:
                        okp = False
                        break
                else:
                    r = MUL[b][INV[a]]
                    if lam is None:
                        lam = r
                    elif lam != r:
                        okp = False
                        break
            if not okp or lam is None:
                continue
            # full check over all 33825 points
            good = True
            for p in PTS:
                if G32.Fval(T, matvec(M, p)) != MUL[lam][G32.Fval(S, p)]:
                    good = False
                    break
            print("FOUND candidate after", tested, "tests", flush=True)
            found = {"M": M, "lambda": lam, "c2": c2, "Q": [Q0, Q1, Q2, Q3],
                     "r1": r1, "r2": r2, "full_check_ok": good, "tested": tested}
            break
        if found:
            break

    out = {
        "pair": [S, T],
        "basis_S": {"P0": P0, "P1": P1, "P2": P2v, "P3": P3v,
                    "t1_third": t1_third, "t2_third": t2_third},
        "n_q_tuples": len(cand),
        "n_candidates_tested": tested,
        "found": found is not None,
        "result": found,
        "seconds": round(time.time() - t0, 1),
        "method": "basis: 2 Eckardt points on a line + 2 Eckardt points on a skew "
                  "line; ratio c1/c0 and c3/c2 fixed by the third Eckardt point; "
                  "c2 in F32* enumerated (31).",
    }
    with open(os.path.join(OUT, "f32_isom_search_66880_70162.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("done: found =", found is not None, "tested", tested,
          "time %.1fs" % (time.time() - t0))
    if found:
        print("lambda", found["lambda"], "c2", found["c2"])
        print("M =", found["M"])


if __name__ == "__main__":
    main()
