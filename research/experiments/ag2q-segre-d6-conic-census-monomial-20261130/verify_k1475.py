#!/usr/bin/env python3
# K1475 independent verification kit.
#
# Independence from probe_k1475.py:
#  * second primitive modulus per degree (find_primitive_moduli[1]),
#    carryless multiplication built by direct clmul reduction;
#  * grid census with transposed cell layout (g0 rows, c columns) and
#    single-pass Python histograms instead of list.count;
#  * tally census with (f outer, e inner) loop order and reversed x loop;
#  * quadric classification cross-validated by projective point counting
#    (conic q+1, line pair 2q+1, double line q+1 with polar rank 0) on a
#    large sample; the census itself uses the closed form Q(nu).
#  * all aggregates (hists, typed counts, orbit stats) are
#    representation-independent and are compared field-by-field against
#    the probe outputs out/s1.json .. out/s4.json.
#
# Sections: V1 (q=8/16/32 full+family+identity+K1469), V2 (full64),
# V3 (fam64+identity), V4 (fam128), V5 (cross-compare + examples/orbits).

import json
import sys
import random

KHIST = 16
NTYP = 3
TYPENAME = ["conic", "line_pair", "double_line"]
CAP_SOL = 500000


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def clmod(a, modulus, h):
    while a.bit_length() > h:
        a ^= modulus << (a.bit_length() - (h + 1))
    return a


def clmul(a, b, modulus, h):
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
            p = clmul(p, 2, modulus, h)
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
    LOG = [0] * q
    EXP = [0] * q
    p = 1
    i = 0
    while True:
        EXP[i] = p
        LOG[p] = i
        i += 1
        p = clmul(p, 2, modulus, h)
        if p == 1:
            break
    assert i == q - 1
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
    SQ = [clmul(x, x, modulus, h) for x in range(q)]
    return dict(h=h, q=q, modulus=modulus, MUL=MUL, LOG=LOG, EXP=EXP,
                SQ=SQ)


def pwf(F, a, k):
    if a == 0:
        return 0
    return F["EXP"][(F["LOG"][a] * k) % (F["q"] - 1)]


def powvec(F, k):
    return [pwf(F, x, k) for x in range(F["q"])]


def canon_orbit_size(F, vals):
    """canonical under simultaneous squaring of the tuple vals."""
    SQ = F["SQ"]
    seen = []
    cur = tuple(vals)
    while cur not in seen:
        seen.append(cur)
        cur = tuple(SQ[v] for v in cur)
    return (min(seen) == tuple(vals)), len(seen)


def quad_type_closed(F, key):
    a, b, c, e, f, g0 = key
    if b == 0 and c == 0 and f == 0:
        return 2
    MUL = F["MUL"]
    t = (MUL[a][MUL[f][f]] ^ MUL[e][MUL[c][c]] ^ MUL[g0][MUL[b][b]])
    if b and c and f:
        t ^= MUL[MUL[b][c]][f]
    return 0 if t != 0 else 1


def quad_type_points(F, key):
    """independent classification by counting projective points.
    double line iff polar rank 0 (b=c=f=0); else
    #zeros on PG(2,q) = q+1 (conic) or 2q+1 (line pair)."""
    q = F["q"]
    MUL = F["MUL"]
    a, b, c, e, f, g0 = key
    if b == 0 and c == 0 and f == 0:
        return 2
    n = 0
    for X in range(q):
        aX2 = MUL[a][MUL[X][X]]
        bX = MUL[b][X]
        cX = MUL[c][X]
        for Y in range(q):
            if (aX2 ^ MUL[bX][Y] ^ cX ^ MUL[e][MUL[Y][Y]]
                    ^ MUL[f][Y] ^ g0) == 0:
                n += 1
    # infinity: (X:1:0) with aX^2 + bX + e = 0, plus (1:0:0) iff a==0
    for X in range(q):
        if (MUL[a][MUL[X][X]] ^ MUL[b][X] ^ e) == 0:
            n += 1
    if a == 0:
        n += 1
    # geometric classification (char 2): conic has q+1 zeros;
    # degenerate rank-2 quadric has 1 zero (anisotropic transverse
    # binary form) or 2q+1 (line pair); double line has q+1 zeros and
    # polar rank 0 (handled above).
    if n == q + 1:
        return 0
    if n == 2 * q + 1 or n == 1:
        return 1
    raise AssertionError(("point-count classification failed", key, n))


def classify_validate(F, n_samples, rng):
    """sample cross-check: closed form vs projective point counting."""
    q = F["q"]
    for _ in range(n_samples):
        key = tuple(rng.randrange(q) for _ in range(6))
        if key == (0,) * 6:
            continue
        tc = quad_type_closed(F, key)
        tp = quad_type_points(F, key)
        assert tc == tp, ("type mismatch", key, tc, tp)


def new_slice():
    return dict(hist=[0] * KHIST,
                hist6=[[0] * NTYP for _ in range(KHIST)],
                sols=[], sol_overflow=False, max_k=0, n_ge8=0)


# ---------------- transposed grid census (case A slices) ----------------

def vgrid(F, bval, frob_ok):
    q = F["q"]
    MUL = F["MUL"]
    X2 = powvec(F, 2)
    X6 = powvec(F, 6)
    X7 = powvec(F, 7)
    X12 = powvec(F, 12)
    B7 = MUL[bval]
    sl = new_slice()
    hist = sl["hist"]
    hist6 = sl["hist6"]
    sols = sl["sols"]
    for f in range(q):  # f outer (probe: e outer)
        F1 = MUL[f]
        for e in range(q):
            if frob_ok:
                ok, osz = canon_orbit_size(F, (e, f))
                if not ok:
                    continue
            else:
                osz = 1
            E2 = MUL[e]
            kf = 1 if e == 0 else 0
            thr = 5 - kf
            # transposed grid: idx = g0*q + c
            B = [0] * (q * q)
            for x in reversed(range(1, q)):  # reversed x
                Rx = X12[x] ^ B7[X7[x]] ^ E2[X2[x]] ^ F1[x]
                M6row = MUL[X6[x]]
                for cc in range(q):
                    idx = (Rx ^ M6row[cc]) * q + cc
                    B[idx] += 1
            cnts = [0] * 13
            for v in B:
                if v < 13:
                    cnts[v] += 1
            row0 = B[:q]  # g0 = 0 row
            rowcnts = [0] * 13
            for v in row0:
                if v < 13:
                    rowcnts[v] += 1
            for v in range(13):
                hist[v + kf] += osz * (cnts[v] - rowcnts[v])
                hist[v + kf + 1] += osz * rowcnts[v]
            if any(cnts[v] for v in range(thr, 13)):
                for v in range(thr, 13):
                    if not cnts[v]:
                        continue
                    pos = 0
                    for _ in range(cnts[v]):
                        idx = B.index(v, pos)
                        pos = idx + 1
                        g0 = idx // q
                        cc = idx % q
                        k = v + (1 if g0 == 0 else 0) + kf
                        if k >= 6:
                            if k > sl["max_k"]:
                                sl["max_k"] = k
                            t = quad_type_closed(F, (1, bval, cc, e, f, g0))
                            hist6[k][t] += osz
                            if k >= 8:
                                sl["n_ge8"] += osz
                                if len(sols) < CAP_SOL:
                                    sols.append((cc, e, f, g0, k))
                                else:
                                    sl["sol_overflow"] = True
    return sl


# ---------------- transposed tally (fixed (a,b,c) slices) ----------------

def vtally(F, A, acoef, bcoef, cval, inf_flag, frob_ok):
    q = F["q"]
    MUL = F["MUL"]
    X2 = powvec(F, 2)
    sl = new_slice()
    hist = sl["hist"]
    hist6 = sl["hist6"]
    sols = sl["sols"]
    thr = 4 - inf_flag
    for f in range(q):  # f outer (probe: e outer)
        F1 = MUL[f]
        for e in range(q):
            if frob_ok:
                ok, osz = canon_orbit_size(F, (e, f))
                if not ok:
                    continue
            else:
                osz = 1
            E2 = MUL[e]
            kf = 1 if e == 0 else 0
            C = [0] * q
            for x in reversed(range(1, q)):
                C[A[x - 1] ^ E2[X2[x]] ^ F1[x]] += 1
            for g0 in range(q):
                k = C[g0] + (1 if g0 == 0 else 0) + kf + inf_flag
                hist[k] += osz
            if max(C) >= thr:
                for g0 in range(q):
                    if C[g0] >= thr:
                        k = (C[g0] + (1 if g0 == 0 else 0) + kf
                             + inf_flag)
                        if k >= 6:
                            if k > sl["max_k"]:
                                sl["max_k"] = k
                            t = quad_type_closed(
                                F, (acoef, bcoef, cval, e, f, g0))
                            hist6[k][t] += osz
                            if k >= 8:
                                sl["n_ge8"] += osz
                                if len(sols) < CAP_SOL:
                                    sols.append((e, f, g0, k))
                                else:
                                    sl["sol_overflow"] = True
    return sl


def vcaseE(F):
    q = F["q"]
    MUL = F["MUL"]
    hist = [0] * KHIST
    for f in range(q):
        F1 = MUL[f]
        C = [0] * q
        for x in range(1, q):
            C[MUL[x][x] ^ F1[x]] += 1
        for g0 in range(q):
            hist[C[g0] + (1 if g0 == 0 else 0) + 1] += 1
    for g0 in range(q):
        hist[3] += 1
    hist[0] += 1
    return dict(hist=hist, hist6=[[0] * NTYP for _ in range(KHIST)],
                sols=[], sol_overflow=False,
                max_k=max(k for k in range(KHIST) if hist[k]), n_ge8=0)


def vfamily(F):
    q = F["q"]
    EXP = F["EXP"]
    MUL = F["MUL"]
    gb = gcd(5, q - 1)
    gc6 = gcd(6, q - 1)
    sb = (q - 1) // gb
    sc = (q - 1) // gc6
    fam = {}
    caseA = dict(slices=[], hist=[0] * KHIST,
                 hist6=[[0] * NTYP for _ in range(KHIST)],
                 sols=[], sol_overflow=False, max_k=0, n_ge8=0)
    for j in range(gb):
        b = EXP[j]
        sl = vgrid(F, b, b in (0, 1))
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
    caseB = dict(slices=[], hist=[0] * KHIST,
                 hist6=[[0] * NTYP for _ in range(KHIST)],
                 sols=[], sol_overflow=False, max_k=0, n_ge8=0)
    for cval in [0] + [EXP[j] for j in range(gc6)]:
        w = 1 if cval == 0 else sc
        A = [pwf(F, x, 12) ^ MUL[cval][pwf(F, x, 6)] for x in range(1, q)]
        sl = vtally(F, A, 1, 0, cval, 0, cval in (0, 1))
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
    caseC = dict(slices=[], hist=[0] * KHIST,
                 hist6=[[0] * NTYP for _ in range(KHIST)],
                 sols=[], sol_overflow=False, max_k=0, n_ge8=0)
    for cval, w in [(0, 1), (1, q - 1)]:
        A = [pwf(F, x, 7) ^ MUL[cval][pwf(F, x, 6)] for x in range(1, q)]
        sl = vtally(F, A, 0, 1, cval, 1, True)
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
    A = [pwf(F, x, 6) for x in range(1, q)]
    sl = vtally(F, A, 0, 0, 1, 1, True)
    sl["slice_key"] = 1
    sl["weight"] = 1
    caseD = dict(slices=[sl], hist=sl["hist"], hist6=sl["hist6"],
                 sols=[(1, s[0], s[1], s[2], s[3]) for s in sl["sols"]],
                 sol_overflow=sl["sol_overflow"], max_k=sl["max_k"],
                 n_ge8=sl["n_ge8"])
    fam["D"] = caseD
    fam["E"] = vcaseE(F)
    fam["E"]["slices"] = []
    return fam


def fam_total_khist(fam):
    tot = [0] * KHIST
    for case in "ABCDE":
        for k in range(KHIST):
            tot[k] += fam[case]["hist"][k]
    return tot


# ---------------- full census (transposed grid) ----------------

def vfull(F):
    q = F["q"]
    MUL = F["MUL"]
    X2 = powvec(F, 2)
    X6 = powvec(F, 6)
    X7 = powvec(F, 7)
    X12 = powvec(F, 12)
    hist = [0] * KHIST
    hist6 = [[0] * NTYP for _ in range(KHIST)]
    total = [0]

    def grid_prefix(A, a, b, c, e, weight):
        kf = (1 if a == 0 else 0) + (1 if e == 0 else 0)
        thr = 5 - kf
        B = [0] * (q * q)  # idx = g0*q + f
        for x in range(1, q):
            Ax = A[x - 1]
            Mrow = MUL[x]
            for fv in range(q):
                idx = (Ax ^ Mrow[fv]) * q + fv
                B[idx] += 1
        cnts = [0] * 13
        for v in B:
            if v < 13:
                cnts[v] += 1
        row0 = B[:q]
        rowcnts = [0] * 13
        for v in row0:
            if v < 13:
                rowcnts[v] += 1
        for v in range(13):
            hist[v + kf] += weight * (cnts[v] - rowcnts[v])
            hist[v + kf + 1] += weight * rowcnts[v]
        total[0] += weight * q * q
        if any(cnts[v] for v in range(thr, 13)):
            for v in range(thr, 13):
                if not cnts[v]:
                    continue
                pos = 0
                for _ in range(cnts[v]):
                    idx = B.index(v, pos)
                    pos = idx + 1
                    g0 = idx // q
                    fv = idx % q
                    k = v + (1 if g0 == 0 else 0) + kf
                    if k >= 6:
                        t = quad_type_closed(F, (a, b, c, e, fv, g0))
                        hist6[k][t] += weight

    for b in range(q):
        B7 = MUL[b]
        for c in range(q):
            C6 = MUL[c]
            base = [X12[x] ^ B7[X7[x]] ^ C6[X6[x]] for x in range(1, q)]
            for e in range(q):
                ok, osz = canon_orbit_size(F, (b, c, e))
                if not ok:
                    continue
                E2 = MUL[e]
                A = [base[x - 1] ^ E2[X2[x]] for x in range(1, q)]
                grid_prefix(A, 1, b, c, e, osz)
    for c in range(q):
        C6 = MUL[c]
        base = [X7[x] ^ C6[X6[x]] for x in range(1, q)]
        for e in range(q):
            ok, osz = canon_orbit_size(F, (c, e))
            if not ok:
                continue
            E2 = MUL[e]
            A = [base[x - 1] ^ E2[X2[x]] for x in range(1, q)]
            grid_prefix(A, 0, 1, c, e, osz)
    for e in range(q):
        ok, osz = canon_orbit_size(F, (e,))
        if not ok:
            continue
        E2 = MUL[e]
        A = [X6[x] ^ E2[X2[x]] for x in range(1, q)]
        grid_prefix(A, 0, 0, 1, e, osz)
    A = [X2[x] for x in range(1, q)]
    grid_prefix(A, 0, 0, 0, 1, 1)
    hist[3] += q
    total[0] += q
    hist[0] += 1
    total[0] += 1
    return dict(hist=hist, hist6=hist6, total=total[0])


# ---------------- JSON helpers ----------------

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


def load_gfs():
    mods = {h: find_primitive_moduli(h, want=2)[1]
            for h in (3, 4, 5, 6, 7)}
    Fs = {h: gf_from_modulus(h, mods[h]) for h in (3, 4, 5, 6, 7)}
    return mods, Fs


def identity_check(full, fam):
    tot = fam_total_khist(fam)
    ok_k = all(full["hist"][k] == tot[k] for k in range(KHIST))
    ok_t = True
    for k in range(6, KHIST):
        for t in range(NTYP):
            s = sum(fam[c]["hist6"][k][t] for c in "ABCDE")
            if s != full["hist6"][k][t]:
                ok_t = False
    return ok_k, ok_t


def k_on_Md(F, key, d=6):
    q = F["q"]
    MUL = F["MUL"]
    a, b, c, e, f, g0 = key
    cnt = 0
    for t in range(q):
        td = pwf(F, t, d)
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
    a, b, c, e, f, g0 = key
    roots = []
    for x in range(q):
        x6 = pwf(F, x, 6)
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


def frob_orbits(F, coords):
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


MIRR_D = {8: 6, 32: 26, 128: 106}


def vexamples_orbits(F, fam):
    orbits = {}
    examples = []
    q = F["q"]
    for case in "ABCD":
        for sl in fam[case]["slices"]:
            key = sl["slice_key"]
            if case in ("A", "B") and key not in (0, 1):
                continue
            coords = [s[0:4] if case == "A" else s[0:3]
                      for s in sl["sols"]]
            if not coords:
                continue
            if not sl["sol_overflow"]:
                o = frob_orbits(F, coords)
                assert o["n_solutions"] == sl["n_ge8"], \
                    ("orbit mismatch", q, case, key)
            else:
                o = dict(n_orbits=None, n_solutions=None, sizes=None)
            orbits["%s_slice%s" % (case, key)] = o
    for case in "ABCD":
        for s in fam[case]["sols"][:6]:
            if case == "A":
                b, c, e, f, g0, k = s
                key = (1, b, c, e, f, g0)
            elif case == "B":
                c, e, f, g0, k = s
                key = (1, 0, c, e, f, g0)
            elif case == "C":
                c, e, f, g0, k = s
                key = (0, 1, c, e, f, g0)
            else:
                c, e, f, g0, k = s
                key = (0, 0, c, e, f, g0)
            assert k_on_Md(F, key) == k, ("k", q, key)
            roots = poly6_roots(F, key)
            a, bb, cc, e2, f2, g02 = key
            assert len(roots) == k - (1 if a == 0 else 0) - (1 if e2 == 0 else 0)
            tc = quad_type_closed(F, key)
            tp = quad_type_points(F, key)
            assert tc == tp, ("example type", key)
            closed, dim = xor_closed(roots)
            ex = dict(q=q, case=case, key=list(key), k=k,
                      type=TYPENAME[tc], n_roots=len(roots),
                      xor_closed_after_shift=closed,
                      xor_dim=dim if closed else None)
            if q in MIRR_D:
                mk = (key[3], key[1], key[4], key[0], key[2], key[5])
                assert k_on_Md(F, mk, MIRR_D[q]) == k, ("mirror", q, key)
                ex["mirror_d"] = MIRR_D[q]
            lam = F["EXP"][1]
            if case in ("A", "B"):
                nk = (1, MUL_(F, key[1], ipw(F, lam, -5)),
                      MUL_(F, key[2], ipw(F, lam, -6)),
                      MUL_(F, key[3], ipw(F, lam, -10)),
                      MUL_(F, key[4], ipw(F, lam, -11)),
                      MUL_(F, key[5], ipw(F, lam, -12)))
            elif case == "C":
                nk = (0, 1, MUL_(F, key[2], ipw(F, lam, -1)),
                      MUL_(F, key[3], ipw(F, lam, -5)),
                      MUL_(F, key[4], ipw(F, lam, -6)),
                      MUL_(F, key[5], ipw(F, lam, -7)))
            else:
                nk = (0, 0, 1, MUL_(F, key[3], ipw(F, lam, -4)),
                      MUL_(F, key[4], ipw(F, lam, -5)),
                      MUL_(F, key[5], ipw(F, lam, -6)))
            assert k_on_Md(F, nk) == k, ("lambda", q, key, nk)
            ex["lambda_ok"] = True
            examples.append(ex)
    return orbits, examples


def MUL_(F, a, b):
    return F["MUL"][a][b]


def main():
    sec = sys.argv[1] if len(sys.argv) > 1 else "ALL"
    rng = random.Random(12345)
    mods, Fs = load_gfs()
    moduli_json = {str(h): hex(mods[h]) for h in sorted(mods)}
    if sec in ("V1", "ALL"):
        for h, q in ((3, 8), (4, 16), (5, 32)):
            F = Fs[h]
            classify_validate(F, 400 if q <= 32 else 0, rng)
            full = vfull(F)
            fam = vfamily(F)
            assert full["total"] == q ** 5 + q ** 4 + q ** 3 + q ** 2 + q + 1
            ok_k, ok_t = identity_check(full, fam)
            assert ok_k, ("identity k", q)
            assert ok_t, ("identity type", q)
            with open("out/s1.json") as fh:
                ref = json.load(fh)[str(q)]
            assert full["hist"] == ref["full_khist"], ("full khist", q)
            assert hist6_json(full["hist6"]) == ref["full_kge6_typed"], \
                ("full typed", q)
            assert fam_json(fam) == ref["family"], ("family", q)
            print("V1 q=%d OK" % q)
    if sec in ("V2", "ALL"):
        F = Fs[6]
        classify_validate(F, 300, rng)
        full = vfull(F)
        assert full["total"] == 64 ** 5 + 64 ** 4 + 64 ** 3 + 64 ** 2 + 64 + 1
        with open("out/s2.json") as fh:
            ref = json.load(fh)
        assert full["hist"] == ref["full_khist"], "full64 khist"
        assert hist6_json(full["hist6"]) == ref["full_kge6_typed"], \
            "full64 typed"
        print("V2 OK")
    if sec in ("V3", "ALL"):
        F = Fs[6]
        fam = vfamily(F)
        with open("out/s3.json") as fh:
            ref = json.load(fh)["family"]
        assert fam_json(fam) == ref, "fam64"
        print("V3 OK")
    if sec in ("V4", "ALL"):
        F = Fs[7]
        fam = vfamily(F)
        tot = sum(fam_total_khist(fam))
        assert tot == 128 ** 5 + 128 ** 4 + 128 ** 3 + 128 ** 2 + 128 + 1
        with open("out/s4.json") as fh:
            ref = json.load(fh)["family"]
        assert fam_json(fam) == ref, "fam128"
        print("V4 OK")
    if sec in ("V5", "ALL"):
        # recompute families under verify representation; compare
        # representation-independent aggregates with the probe final JSON
        with open("out/probe_k1475.json") as fh:
            ref = json.load(fh)
        fams = {}
        for h, q in ((3, 8), (4, 16), (5, 32), (6, 64), (7, 128)):
            fams[q] = vfamily(Fs[h])
        hmap = {8: 3, 16: 4, 32: 5, 64: 6, 128: 7}
        for q in (8, 16, 32, 64, 128):
            ro = ref["orbits"][str(q)]
            F = Fs[hmap[q]]
            orbits, examples = vexamples_orbits(F, fams[q])
            for k2, v2 in orbits.items():
                assert ro[k2] == v2, ("orbit mismatch", q, k2, v2, ro[k2])
            assert set(orbits.keys()) == set(ro.keys()), \
                ("orbit keyset", q, set(ro) ^ set(orbits))
            print("V5 q=%d OK (%d orbits, %d examples)" %
                  (q, len(orbits), len(examples)))
    print("ALL_OK" if sec == "ALL" else sec + "_OK")


if __name__ == "__main__":
    main()
