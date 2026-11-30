#!/usr/bin/env python3
# K1475 probe: complete census of quadrics meeting the monomial curve
# M_6 = {(t^6, t, 1)} + INF + N in >= 6 (and >= 8) points, for
# q = 8, 16, 32 (full brute census + family census + K1469 calibration),
# q = 64 (full + family), q = 128 (family only; the Segre hyperoval row).
#
# Math chain (PROOF.md):
#  * quadric F = aX^2+bXY+cXZ+eY^2+fYZ+g0Z^2; on the affine part of M_6,
#    g(x) = F(t^6,t,1) = a x^12 + b x^7 + c x^6 + e x^2 + f x + g0,
#    k = #roots(g) + [a==0] (INF) + [e==0] (N).
#  * projective normalisation splits all quadrics into cases
#    A (a!=0,b!=0) monic a=1 with b-slices, B (a!=0,b=0) with c-slices,
#    C (a=0,b!=0) projective b=1 with c-slices, D (a=b=0,c=1), E rest.
#  * sigma_l: (X,Y,Z) -> (l^6 X, l Y, Z) is a collineation with
#    F' = l^-12 F(sigma_l) meeting M_6 in the same k; monic coordinates
#    (b,c,e,f,g0) -> (b l^-5, c l^-6, e l^-10, f l^-11, g0 l^-12);
#    projective-b=1 coordinates (c,e,f,g0) -> (c l^-1, e l^-5, f l^-6,
#    g0 l^-7).  So the census count N is constant along these orbits:
#    case A: N constant on b-cosets of image(x^5) (index gcd(5,q-1));
#    case B: on c-cosets of image(x^6) (index gcd(6,q-1));
#    case C: c -> c l^-1 is bijective, so all c!=0 give one slice x (q-1).
#  * Frobenius (squaring every coefficient) preserves k and maps the
#    solution set at (e,f) bijectively to the one at (e^2,f^2) PROVIDED
#    every fixed slice coefficient is in {0,1} (0^2=0, 1^2=1).  Slices
#    with a representative not in {0,1} (q=16 case A b-reps, q=16/64 case
#    B c-reps beyond the first) are censused without the Frobenius filter.
#  * grid census (case A/B): fixed (e,f), root condition linear in
#    (c,g0): g0 = R(x) ^ c*x^6; each root candidate x marks a line of q
#    cells in the (c,g0) grid; per-cell hits = #roots of that cell.
#  * tally census (B/C/D slices with c fixed): only g0 free -> counter.
#  * char-2 quadric type: polar matrix [[0,b,c],[b,0,f],[c,f,0]] is
#    alternating; rank 0 iff b=c=f=0 (double line), else radical point
#    nu=(f,c,b), conic iff Q(nu) = a f^2 + e c^2 + g0 b^2 + bcf != 0.
#  * calibration: K1469 (independent kit, independent algorithm) gives
#    conic k>=6 counts for d=6: q=8 {9:1}, q=32 {6:16368, 7:1023, 8:930}.
#
# Sections (pure Python; run separately):
#   S1 full census q=8/16/32 + family q=8/16/32 + identity + K1469
#   S2 full census q=64
#   S3 family census q=64 + identity vs S2
#   S4 family census q=128
#   S5 examples/orbits/spot checks + final out/probe_k1475.json

import json
import sys

KHIST = 16
NTYP = 3
TYPENAME = ["conic", "line_pair", "double_line"]
CAP_SOL = 500000


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# ---------------- GF(2^h) ----------------

def clmod(a, modulus, h):
    while a.bit_length() > h:
        a ^= modulus << (a.bit_length() - (h + 1))
    return a


def clmul_mod(a, b, modulus, h):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
    return clmod(r, modulus, h)


def find_primitive_moduli(h, want):
    q = 1 << h
    found = []
    pats = sorted(range(1, q), key=lambda v: (bin(v).count("1"), v))
    for low in pats:
        modulus = (1 << h) | low
        p = 2
        order = 1
        seen = set()
        ok = True
        while p != 1:
            if p in seen:
                ok = False
                break
            seen.add(p)
            p = clmul_mod(p, 2, modulus, h)
            order += 1
            if order > q:
                ok = False
                break
        if ok and order == q - 1:
            found.append(modulus)
            if len(found) >= want:
                break
    return found


def gf_from_modulus(h, modulus):
    q = 1 << h
    order = 1
    p = 2
    while p != 1:
        p = clmul_mod(p, 2, modulus, h)
        order += 1
    assert order == q - 1, ("not primitive", hex(modulus))
    LOG = [0] * q
    EXP = [0] * q
    p = 1
    for i in range(q - 1):
        EXP[i] = p
        LOG[p] = i
        p = clmul_mod(p, 2, modulus, h)
    EXP[q - 1] = EXP[0]
    MUL = []
    for a in range(q):
        if a == 0:
            MUL.append([0] * q)
        else:
            la = LOG[a]
            row = [0] * q
            for b in range(1, q):
                row[b] = EXP[(la + LOG[b]) % (q - 1)]
            MUL.append(row)
    INV = [0] * q
    for a in range(1, q):
        INV[a] = EXP[(q - 1 - LOG[a]) % (q - 1)]

    def pw(a, k):
        if a == 0:
            return 0
        return EXP[(LOG[a] * k) % (q - 1)]

    SQ = [MUL[x][x] for x in range(q)]
    return dict(h=h, q=q, modulus=modulus, MUL=MUL, LOG=LOG, EXP=EXP,
                INV=INV, pw=pw, SQ=SQ)


# ---------------- helpers ----------------

def powvec(F, k):
    return [F["pw"](x, k) for x in range(F["q"])]


def frob_canon_pair(F, e, f):
    SQ = F["SQ"]
    pts = [(e, f)]
    ce, cf = SQ[e], SQ[f]
    for _ in range(F["h"] - 1):
        pts.append((ce, cf))
        ce, cf = SQ[ce], SQ[cf]
    return (min(pts) == (e, f)), len(set(pts))


def frob_canon_triple(F, b, c, e):
    SQ = F["SQ"]
    pts = [(b, c, e)]
    cb, cc, ce = SQ[b], SQ[c], SQ[e]
    for _ in range(F["h"] - 1):
        pts.append((cb, cc, ce))
        cb, cc, ce = SQ[cb], SQ[cc], SQ[ce]
    return (min(pts) == (b, c, e)), len(set(pts))


def frob_canon_single(F, e):
    SQ = F["SQ"]
    pts = [e]
    ce = SQ[e]
    for _ in range(F["h"] - 1):
        pts.append(ce)
        ce = SQ[ce]
    return (min(pts) == e), len(set(pts))


def quad_type(F, key):
    a, b, c, e, f, g0 = key
    if b == 0 and c == 0 and f == 0:
        return 2
    MUL = F["MUL"]
    t = MUL[a][MUL[f][f]] ^ MUL[e][MUL[c][c]] ^ MUL[g0][MUL[b][b]]
    if b and c and f:
        t ^= MUL[MUL[b][c]][f]
    return 0 if t != 0 else 1


def k_on_Md(F, key, d=6):
    q = F["q"]
    MUL = F["MUL"]
    pw = F["pw"]
    a, b, c, e, f, g0 = key
    cnt = 0
    for t in range(q):
        td = pw(t, d)
        v = (MUL[a][MUL[td][td]] ^ MUL[b][MUL[td][t]] ^ MUL[c][td]
             ^ MUL[e][MUL[t][t]] ^ MUL[f][t] ^ g0)
        if v == 0:
            cnt += 1
    if a == 0:
        cnt += 1
    if e == 0:
        cnt += 1
    return cnt


def poly6_roots(F, key):
    q = F["q"]
    MUL = F["MUL"]
    pw = F["pw"]
    a, b, c, e, f, g0 = key
    roots = []
    for x in range(q):
        x6 = pw(x, 6)
        v = (MUL[a][MUL[x6][x6]] ^ MUL[b][MUL[x6][x]] ^ MUL[c][x6]
             ^ MUL[e][MUL[x][x]] ^ MUL[f][x] ^ g0)
        if v == 0:
            roots.append(x)
    return roots


def xor_closed(roots):
    if not roots:
        return False, 0
    t0 = roots[0]
    S = set(r ^ t0 for r in roots)
    if len(S) != len(roots) or 0 not in S:
        return False, 0
    L = list(S)
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            if (L[i] ^ L[j]) not in S:
                return False, 0
    n = len(S)
    return (n & (n - 1)) == 0, n.bit_length() - 1


def new_slice():
    return dict(hist=[0] * KHIST,
                hist6=[[0] * NTYP for _ in range(KHIST)],
                hist6_untyped=[0] * KHIST,
                sols=[], sol_overflow=False, max_k=0, n_ge8=0)


def finish_hist(B, q):
    return [B.count(v) for v in range(13)]


# ---------------- family censuses ----------------

def cens_grid(F, bval, frob_ok):
    """case A slice: a=1, b=bval fixed; census over (c,e,f,g0) with grid
    (c,g0).  g = x^12 + b x^7 + c x^6 + e x^2 + f x + g0.
    k = hits + [g0==0] + [e==0]."""
    q = F["q"]
    MUL = F["MUL"]
    X2 = powvec(F, 2)
    X6 = powvec(F, 6)
    X7 = powvec(F, 7)
    X12 = powvec(F, 12)
    B7row = MUL[bval]
    sl = new_slice()
    hist = sl["hist"]
    hist6 = sl["hist6"]
    sols = sl["sols"]
    for e in range(q):
        E2row = MUL[e]
        kf = 1 if e == 0 else 0
        thr = 5 - kf
        for f in range(q):
            if frob_ok:
                ok, osz = frob_canon_pair(F, e, f)
                if not ok:
                    continue
            else:
                osz = 1
            F1row = MUL[f]
            R = [X12[x] ^ B7row[X7[x]] ^ E2row[X2[x]] ^ F1row[x]
                 for x in range(1, q)]
            B = [0] * (q * q)
            for i, x in enumerate(range(1, q)):
                Rx = R[i]
                M6row = MUL[X6[x]]
                row = [c * q + (Rx ^ M6row[c]) for c in range(q)]
                for idx in row:
                    B[idx] += 1
            cnts = finish_hist(B, q)
            col = B[0::q]
            colcnts = [col.count(v) for v in range(13)]
            for v in range(13):
                base = cnts[v] - colcnts[v]
                hist[v + kf] += osz * base
                hist[v + kf + 1] += osz * colcnts[v]
            if any(cnts[v] for v in range(thr, 13)):
                for v in range(thr, 13):
                    if not cnts[v]:
                        continue
                    pos = 0
                    for _ in range(cnts[v]):
                        idx = B.index(v, pos)
                        pos = idx + 1
                        cc = idx // q
                        g0 = idx % q
                        k = v + (1 if g0 == 0 else 0) + kf
                        if k >= 6:
                            if k > sl["max_k"]:
                                sl["max_k"] = k
                            t = quad_type(F, (1, bval, cc, e, f, g0))
                            hist6[k][t] += osz
                            if k >= 8:
                                sl["n_ge8"] += osz
                                if len(sols) < CAP_SOL:
                                    sols.append((cc, e, f, g0, k))
                                else:
                                    sl["sol_overflow"] = True
    return sl


def cens_tally(F, A, acoef, bcoef, cval, inf_flag, frob_ok):
    """slice with (a,b,c) fixed; census over (e,f,g0).
    g = A(x) + e x^2 + f x + g0;  k = hits + [g0==0] + [e==0] + inf_flag."""
    q = F["q"]
    MUL = F["MUL"]
    X2 = powvec(F, 2)
    sl = new_slice()
    hist = sl["hist"]
    hist6 = sl["hist6"]
    sols = sl["sols"]
    thr = 4 - inf_flag
    for e in range(q):
        E2row = MUL[e]
        kf = 1 if e == 0 else 0
        for f in range(q):
            if frob_ok:
                ok, osz = frob_canon_pair(F, e, f)
                if not ok:
                    continue
            else:
                osz = 1
            F1row = MUL[f]
            C = [0] * q
            for i, x in enumerate(range(1, q)):
                C[A[i] ^ E2row[X2[x]] ^ F1row[x]] += 1
            for g0 in range(q):
                k = C[g0] + (1 if g0 == 0 else 0) + kf + inf_flag
                hist[k] += osz
            if max(C) >= thr:
                for g0 in range(q):
                    v = C[g0]
                    if v >= thr:
                        k = v + (1 if g0 == 0 else 0) + kf + inf_flag
                        if k >= 6:
                            if k > sl["max_k"]:
                                sl["max_k"] = k
                            t = quad_type(F, (acoef, bcoef, cval, e, f, g0))
                            hist6[k][t] += osz
                            if k >= 8:
                                sl["n_ge8"] += osz
                                if len(sols) < CAP_SOL:
                                    sols.append((e, f, g0, k))
                                else:
                                    sl["sol_overflow"] = True
    return sl


def census_caseE(F):
    """a=b=c=0 quadrics (k <= 4 always): direct."""
    q = F["q"]
    MUL = F["MUL"]
    hist = [0] * KHIST
    # E1: e=1, (f,g0) free: g = x^2 + f x + g0; k = hits + [g0==0] + 1(INF)
    for f in range(q):
        F1row = MUL[f]
        C = [0] * q
        for x in range(1, q):
            C[MUL[x][x] ^ F1row[x]] += 1
        for g0 in range(q):
            k = C[g0] + (1 if g0 == 0 else 0) + 1
            hist[k] += 1
    # E2: e=0, f=1, g0 free: g = x + g0 has exactly one root;
    # k = 1 (root) + 1 (INF) + 1 (N)
    for g0 in range(q):
        hist[3] += 1
    # E3: F = Z^2
    hist[0] += 1
    return dict(hist=hist, hist6=[[0] * NTYP for _ in range(KHIST)],
                hist6_untyped=[0] * KHIST, sols=[], sol_overflow=False,
                max_k=max(k for k in range(KHIST) if hist[k]),
                n_ge8=0)


def family_census(F):
    q = F["q"]
    EXP = F["EXP"]
    pw = F["pw"]
    MUL = F["MUL"]
    gb = gcd(5, q - 1)
    gc6 = gcd(6, q - 1)
    sb = (q - 1) // gb
    sc = (q - 1) // gc6
    fam = {}

    # ---- case A: b-slices reps EXP[0..gb-1], weight sb each ----
    caseA = dict(slices=[], hist=[0] * KHIST,
                 hist6=[[0] * NTYP for _ in range(KHIST)],
                 sols=[], sol_overflow=False, max_k=0, n_ge8=0)
    for j in range(gb):
        b = EXP[j]
        frob_ok = (b in (0, 1))
        sl = cens_grid(F, b, frob_ok)
        sl["slice_key"] = b
        sl["weight"] = sb
        caseA["slices"].append(sl)
        for k in range(KHIST):
            caseA["hist"][k] += sb * sl["hist"][k]
            for t in range(NTYP):
                caseA["hist6"][k][t] += sb * sl["hist6"][k][t]
        caseA["max_k"] = max(caseA["max_k"], sl["max_k"])
        caseA["n_ge8"] += sb * sl["n_ge8"]
        caseA["sol_overflow"] = caseA["sol_overflow"] or sl["sol_overflow"]
        for s in sl["sols"]:
            caseA["sols"].append((b, s[0], s[1], s[2], s[3], s[4]))
    fam["A"] = caseA

    # ---- case B: c-slices {0} + reps EXP[0..gc6-1], weight sc ----
    caseB = dict(slices=[], hist=[0] * KHIST,
                 hist6=[[0] * NTYP for _ in range(KHIST)],
                 sols=[], sol_overflow=False, max_k=0, n_ge8=0)
    for cval in [0] + [EXP[j] for j in range(gc6)]:
        w = 1 if cval == 0 else sc
        A = [pw(x, 12) ^ MUL[cval][pw(x, 6)] for x in range(1, q)]
        sl = cens_tally(F, A, 1, 0, cval, 0, cval in (0, 1))
        sl["slice_key"] = cval
        sl["weight"] = w
        caseB["slices"].append(sl)
        for k in range(KHIST):
            caseB["hist"][k] += w * sl["hist"][k]
            for t in range(NTYP):
                caseB["hist6"][k][t] += w * sl["hist6"][k][t]
        caseB["max_k"] = max(caseB["max_k"], sl["max_k"])
        caseB["n_ge8"] += w * sl["n_ge8"]
        caseB["sol_overflow"] = caseB["sol_overflow"] or sl["sol_overflow"]
        for s in sl["sols"]:
            caseB["sols"].append((cval, s[0], s[1], s[2], s[3]))
    fam["B"] = caseB

    # ---- case C: projective b=1; c-slices {0} (w 1) and {1} (w q-1) ----
    caseC = dict(slices=[], hist=[0] * KHIST,
                 hist6=[[0] * NTYP for _ in range(KHIST)],
                 sols=[], sol_overflow=False, max_k=0, n_ge8=0)
    for cval, w in [(0, 1), (1, q - 1)]:
        A = [pw(x, 7) ^ MUL[cval][pw(x, 6)] for x in range(1, q)]
        sl = cens_tally(F, A, 0, 1, cval, 1, True)
        sl["slice_key"] = cval
        sl["weight"] = w
        caseC["slices"].append(sl)
        for k in range(KHIST):
            caseC["hist"][k] += w * sl["hist"][k]
            for t in range(NTYP):
                caseC["hist6"][k][t] += w * sl["hist6"][k][t]
        caseC["max_k"] = max(caseC["max_k"], sl["max_k"])
        caseC["n_ge8"] += w * sl["n_ge8"]
        caseC["sol_overflow"] = caseC["sol_overflow"] or sl["sol_overflow"]
        for s in sl["sols"]:
            caseC["sols"].append((cval, s[0], s[1], s[2], s[3]))
    fam["C"] = caseC

    # ---- case D: (a,b,c) = (0,0,1) ----
    A = [pw(x, 6) for x in range(1, q)]
    sl = cens_tally(F, A, 0, 0, 1, 1, True)
    sl["slice_key"] = 1
    sl["weight"] = 1
    caseD = dict(slices=[sl], hist=sl["hist"], hist6=sl["hist6"],
                 sols=[(1, s[0], s[1], s[2], s[3]) for s in sl["sols"]],
                 sol_overflow=sl["sol_overflow"], max_k=sl["max_k"],
                 n_ge8=sl["n_ge8"])
    fam["D"] = caseD

    # ---- case E ----
    fam["E"] = census_caseE(F)
    fam["E"]["slices"] = []
    return fam


def fam_total_khist(fam):
    tot = [0] * KHIST
    for case in "ABCDE":
        for k in range(KHIST):
            tot[k] += fam[case]["hist"][k]
    return tot


# ---------------- full brute census ----------------

def full_census(F):
    """all projective quadrics (canonical first-nonzero=1), k on M_6.
    Grid (f,g0) per fixed (a,b,c,e) prefix; Frobenius-canonical loops
    (all fixed prefix values are 0/1)."""
    q = F["q"]
    MUL = F["MUL"]
    X2 = powvec(F, 2)
    X6 = powvec(F, 6)
    X7 = powvec(F, 7)
    X12 = powvec(F, 12)
    INV1 = [F["INV"][x] for x in range(q)]
    hist = [0] * KHIST
    hist6 = [[0] * NTYP for _ in range(KHIST)]
    total = [0]

    def grid_prefix(A, a, b, c, e, weight):
        kf = (1 if a == 0 else 0) + (1 if e == 0 else 0)
        thr = 5 - kf
        B = [0] * (q * q)
        for i, x in enumerate(range(1, q)):
            Ax = A[i]
            Mrow = MUL[x]
            row = [fv * q + (Ax ^ Mrow[fv]) for fv in range(q)]
            for idx in row:
                B[idx] += 1
        cnts = [B.count(v) for v in range(13)]
        col = B[0::q]
        colcnts = [col.count(v) for v in range(13)]
        for v in range(13):
            base = cnts[v] - colcnts[v]
            hist[v + kf] += weight * base
            hist[v + kf + 1] += weight * colcnts[v]
        total[0] += weight * q * q
        if any(cnts[v] for v in range(thr, 13)):
            for v in range(thr, 13):
                if not cnts[v]:
                    continue
                pos = 0
                for _ in range(cnts[v]):
                    idx = B.index(v, pos)
                    pos = idx + 1
                    fv = idx // q
                    g0 = idx % q
                    k = v + (1 if g0 == 0 else 0) + kf
                    if k >= 6:
                        t = quad_type(F, (a, b, c, e, fv, g0))
                        hist6[k][t] += weight

    # branch a=1: canonical triples (b,c,e)
    for b in range(q):
        B7 = MUL[b]
        for c in range(q):
            C6 = MUL[c]
            base = [X12[x] ^ B7[X7[x]] ^ C6[X6[x]] for x in range(1, q)]
            for e in range(q):
                ok, osz = frob_canon_triple(F, b, c, e)
                if not ok:
                    continue
                E2 = MUL[e]
                A = [base[i] ^ E2[X2[x]]
                     for i, x in enumerate(range(1, q))]
                grid_prefix(A, 1, b, c, e, osz)
    # branch a=0, b=1: canonical pairs (c,e)
    for c in range(q):
        C6 = MUL[c]
        base = [X7[x] ^ C6[X6[x]] for x in range(1, q)]
        for e in range(q):
            ok, osz = frob_canon_pair(F, c, e)
            if not ok:
                continue
            E2 = MUL[e]
            A = [base[i] ^ E2[X2[x]] for i, x in enumerate(range(1, q))]
            grid_prefix(A, 0, 1, c, e, osz)
    # branch a=0, b=0, c=1: canonical e
    for e in range(q):
        ok, osz = frob_canon_single(F, e)
        if not ok:
            continue
        E2 = MUL[e]
        A = [X6[x] ^ E2[X2[x]] for x in range(1, q)]
        grid_prefix(A, 0, 0, 1, e, osz)
    # branch a=b=c=0, e=1
    A = [X2[x] for x in range(1, q)]
    grid_prefix(A, 0, 0, 0, 1, 1)
    # branch a=b=c=e=0, f=1: k = 3 for every g0
    hist[3] += q
    total[0] += q
    # branch only g0: F = Z^2, k = 0
    hist[0] += 1
    total[0] += 1
    return dict(hist=hist, hist6=hist6, total=total[0])


# ---------------- JSON ----------------

def hist6_json(hist6):
    return [{"k": k, "type": TYPENAME[t], "count": hist6[k][t]}
            for k in range(KHIST) for t in range(NTYP) if hist6[k][t]]


def fam_json(fam):
    out = {}
    for case in "ABCDE":
        d = fam[case]
        e = dict(hist=d["hist"], hist6=hist6_json(d["hist6"]),
                 max_k=d["max_k"], n_ge8=d["n_ge8"],
                 sol_overflow=d["sol_overflow"],
                 n_sols=len(d["sols"]))
        if case != "E":
            e["n_slices"] = len(d["slices"])
            e["slice_weights"] = [s.get("weight", 1) for s in d["slices"]]
        out[case] = e
    return out


# ---------------- sections ----------------

def load_gfs():
    mods = {h: find_primitive_moduli(h, want=1)[0] for h in (3, 4, 5, 6, 7)}
    Fs = {h: gf_from_modulus(h, mods[h]) for h in (3, 4, 5, 6, 7)}
    return mods, Fs


def identity_check(full, fam):
    tot = fam_total_khist(fam)
    ident = [full["hist"][k] - tot[k] for k in range(KHIST)]
    ok_k = all(v == 0 for v in ident)
    ok_t = True
    for k in range(6, KHIST):
        for t in range(NTYP):
            s = sum(fam[c]["hist6"][k][t] for c in "ABCDE")
            if s != full["hist6"][k][t]:
                ok_t = False
    return ident, ok_k, ok_t


def sec_S1(mods, Fs):
    res = {}
    for h, q in ((3, 8), (4, 16), (5, 32)):
        F = Fs[h]
        full = full_census(F)
        fam = family_census(F)
        ident, ok_k, ok_t = identity_check(full, fam)
        assert full["total"] == q ** 5 + q ** 4 + q ** 3 + q ** 2 + q + 1, \
            ("total", q, full["total"])
        assert ok_k, ("identity per k", q, ident)
        assert ok_t, ("identity per type", q)
        conic6 = {str(k): full["hist6"][k][0] for k in range(6, KHIST)
                  if full["hist6"][k][0]}
        res[str(q)] = dict(total_quadrics=full["total"],
                           full_khist=full["hist"],
                           full_kge6_typed=hist6_json(full["hist6"]),
                           family=fam_json(fam),
                           identity_per_k=ident, identity_ok=True,
                           identity_type6_ok=True,
                           conic_kge6=conic6)
        res[str(q)]["_fam"] = fam
        res[str(q)]["_full"] = full
    assert res["8"]["conic_kge6"] == {"9": 1}, res["8"]["conic_kge6"]
    assert res["32"]["conic_kge6"] == {"6": 16368, "7": 1023, "8": 930}, \
        res["32"]["conic_kge6"]
    return res


def sec_S2(mods, Fs):
    F = Fs[6]
    full = full_census(F)
    assert full["total"] == 64 ** 5 + 64 ** 4 + 64 ** 3 + 64 ** 2 + 64 + 1
    return full


def sec_S3(mods, Fs, full64):
    F = Fs[6]
    fam = family_census(F)
    ident, ok_k, ok_t = identity_check(full64, fam)
    assert ok_k, ("q64 identity per k", ident)
    assert ok_t, "q64 identity per type failed"
    return fam


def frob_orbits(F, coords):
    """Frobenius orbit stats over a list of coordinate tuples."""
    SQ = F["SQ"]
    seen = set()
    n_orb = 0
    sizes = {}
    n_total = 0
    for s in coords:
        if s in seen:
            continue
        orb = []
        cur = s
        while cur not in seen:
            seen.add(cur)
            orb.append(cur)
            cur = tuple(SQ[v] for v in cur)
        n_orb += 1
        n_total += len(orb)
        sizes[len(orb)] = sizes.get(len(orb), 0) + 1
    return dict(n_orbits=n_orb, n_solutions=n_total,
                sizes={str(k): v for k, v in sorted(sizes.items())})


def ipw(F, a, k):
    if a == 0:
        return 0
    return F["EXP"][(F["LOG"][a] * k) % (F["q"] - 1)]


def sec_S5(mods, Fs, fams):
    """fams: {q: fam} for q in 8,16,32,64,128 (with solutions)."""
    mirr_d = {8: 6, 32: 26, 128: 106}
    orbits = {}
    examples = []
    for h, q in ((3, 8), (4, 16), (5, 32), (6, 64), (7, 128)):
        F = Fs[h]
        fam = fams[q]
        oq = {}
        for case in "ABCD":
            for si, sl in enumerate(fam[case]["slices"]):
                key = sl["slice_key"]
                if case == "A" and key not in (0, 1):
                    continue  # b-reps beyond 1 are not Frobenius-closed
                if case == "B" and key not in (0, 1):
                    continue
                coords = [s[0:4] if case == "A" else s[0:3]
                          for s in sl["sols"]]
                if not coords:
                    continue
                if not sl["sol_overflow"]:
                    o = frob_orbits(F, coords)
                    assert o["n_solutions"] == sl["n_ge8"], \
                        ("orbit expansion != weighted n_ge8", q, case, key,
                         o["n_solutions"], sl["n_ge8"])
                else:
                    o = dict(n_orbits=None, n_solutions=None, sizes=None)
                oq["%s_slice%s" % (case, key)] = o
        orbits[str(q)] = oq
        for case in "ABCD":
            for s in fam[case]["sols"][:6]:
                if case == "A":
                    b, c, e, f, g0, k = s
                    key = (1, b, c, e, f, g0)
                    lamcase = "AB"
                elif case == "B":
                    c, e, f, g0, k = s
                    key = (1, 0, c, e, f, g0)
                elif case == "C":
                    c, e, f, g0, k = s
                    key = (0, 1, c, e, f, g0)
                else:
                    c, e, f, g0, k = s
                    key = (0, 0, c, e, f, g0)
                roots = poly6_roots(F, key)
                a, bb, cc, e2, f2, g02 = key
                assert len(roots) == k - (1 if a == 0 else 0) - (1 if e2 == 0 else 0), \
                    ("roots", q, case, key, len(roots), k)
                assert k_on_Md(F, key) == k, ("k_on_Md", q, key)
                t = quad_type(F, key)
                closed, dim = xor_closed(roots)
                ex = dict(q=q, case=case, key=list(key), k=k,
                          type=TYPENAME[t], n_roots=len(roots),
                          roots=roots,
                          xor_closed_after_shift=closed,
                          xor_dim=dim if closed else None)
                if q in mirr_d:
                    mk = (key[3], key[1], key[4], key[0], key[2], key[5])
                    mk_k = k_on_Md(F, mk, mirr_d[q])
                    assert mk_k == k, ("mirror", q, key, mk, mk_k, k)
                    ex["mirror_d"] = mirr_d[q]
                    ex["mirror_k"] = mk_k
                lam = F["EXP"][1]
                if case in ("A", "B"):
                    nk = (1, F["MUL"][key[1]][ipw(F, lam, -5)],
                          F["MUL"][key[2]][ipw(F, lam, -6)],
                          F["MUL"][key[3]][ipw(F, lam, -10)],
                          F["MUL"][key[4]][ipw(F, lam, -11)],
                          F["MUL"][key[5]][ipw(F, lam, -12)])
                elif case == "C":
                    nk = (0, 1, F["MUL"][key[2]][ipw(F, lam, -1)],
                          F["MUL"][key[3]][ipw(F, lam, -5)],
                          F["MUL"][key[4]][ipw(F, lam, -6)],
                          F["MUL"][key[5]][ipw(F, lam, -7)])
                else:
                    nk = (0, 0, 1, F["MUL"][key[3]][ipw(F, lam, -4)],
                          F["MUL"][key[4]][ipw(F, lam, -5)],
                          F["MUL"][key[5]][ipw(F, lam, -6)])
                nk_k = k_on_Md(F, nk)
                assert nk_k == k, ("lambda", q, key, nk, nk_k, k)
                ex["lambda_key"] = list(nk)
                ex["lambda_k"] = nk_k
                examples.append(ex)
    return orbits, examples


def main():
    sec = sys.argv[1] if len(sys.argv) > 1 else "ALL"
    mods, Fs = load_gfs()
    moduli_json = {str(h): hex(mods[h]) for h in sorted(mods)}
    if sec in ("S1", "ALL"):
        res = sec_S1(mods, Fs)
        out = {q: {k: v for k, v in d.items() if not k.startswith("_")}
               for q, d in res.items()}
        with open("out/s1.json", "w") as fh:
            json.dump(dict(moduli=moduli_json, **out), fh,
                      sort_keys=True, indent=1)
        print("S1 OK")
    if sec in ("S2", "ALL"):
        full64 = sec_S2(mods, Fs)
        with open("out/s2.json", "w") as fh:
            json.dump(dict(moduli=moduli_json,
                           total_quadrics=full64["total"],
                           full_khist=full64["hist"],
                           full_kge6_typed=hist6_json(full64["hist6"])),
                      fh, sort_keys=True, indent=1)
        print("S2 OK")
    if sec in ("S3", "ALL"):
        with open("out/s2.json") as fh:
            s2 = json.load(fh)
        full64 = dict(hist=s2["full_khist"],
                      hist6=json_to_arr(s2["full_kge6_typed"]))
        fam64 = sec_S3(mods, Fs, full64)
        with open("out/s3.json", "w") as fh:
            json.dump(dict(moduli=moduli_json, family=fam_json(fam64)),
                      fh, sort_keys=True, indent=1)
        print("S3 OK")
    if sec in ("S4", "ALL"):
        fam128 = family_census(Fs[7])
        tot = sum(fam_total_khist(fam128))
        assert tot == 128 ** 5 + 128 ** 4 + 128 ** 3 + 128 ** 2 + 128 + 1, \
            ("q128 family total", tot)
        with open("out/s4.json", "w") as fh:
            json.dump(dict(moduli=moduli_json, family=fam_json(fam128)),
                      fh, sort_keys=True, indent=1)
        print("S4 OK")
    if sec in ("S5", "ALL"):
        with open("out/s1.json") as fh:
            s1 = json.load(fh)
        with open("out/s3.json") as fh:
            s3 = json.load(fh)
        with open("out/s4.json") as fh:
            s4 = json.load(fh)
        with open("out/s2.json") as fh:
            s2 = json.load(fh)
        # deterministic recompute of family censuses (with solutions)
        fams = {}
        for h, q in ((3, 8), (4, 16), (5, 32), (6, 64), (7, 128)):
            fams[q] = family_census(Fs[h])
        # cross-check recomputed hists against section files
        for q in (8, 16, 32):
            assert fam_json(fams[q]) == s1[str(q)]["family"], \
                ("recompute mismatch", q)
        assert fam_json(fams[64]) == s3["family"], "recompute mismatch 64"
        assert fam_json(fams[128]) == s4["family"], "recompute mismatch 128"
        orbits, examples = sec_S5(mods, Fs, fams)
        final = dict(
            kit="ag2q-segre-d6-conic-census-monomial-20261130",
            id="K1475-probe",
            moduli=moduli_json,
            q8=s1["8"], q16=s1["16"], q32=s1["32"],
            q64=dict(family=s3["family"],
                     total_quadrics=s2["total_quadrics"],
                     full_khist=s2["full_khist"],
                     full_kge6_typed=s2["full_kge6_typed"]),
            q128=s4["family"],
            orbits=orbits,
            examples=examples,
        )
        with open("out/probe_k1475.json", "w") as fh:
            json.dump(final, fh, sort_keys=True, indent=1)
        print("S5 OK")


def json_to_arr(h6):
    arr = [[0] * NTYP for _ in range(KHIST)]
    for e in h6:
        arr[e["k"]][TYPENAME.index(e["type"])] = e["count"]
    return arr


def json_to_hist(h):
    return h


if __name__ == "__main__":
    main()
