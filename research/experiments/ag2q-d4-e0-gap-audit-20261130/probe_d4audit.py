#!/usr/bin/env python3
# K1478 probe: complete census of quadrics meeting the Segre-type monomial
# curve M_6 = {(t^6, t, 1)} + INF + N in >= 8 points, at q = 32 (h=5) and
# q = 128 (h=7) -- both odd h, where M_6 is a hyperoval.  Additionally an
# audit of the d=4 kit K1474: e=0 grid rows can hide 7-root cells that also
# give k = 8 quadrics (k = roots + [e=0] + [a=0]); K1474 counted only
# 8-hit cells, so any 7-hit cell in an e=0 row is a potential gap.
#
# Math chain (PROOF.md):
#  * quadric F = aX^2+bXY+cXZ+eY^2+fYZ+g0Z^2 on P(t) = (t^6,t,1):
#    g(t) = a t^12 + b t^7 + c t^6 + e t^2 + f t + g0.
#  * k = |F=0 cap M_6| = #{roots of g} + [a=0] + [e=0].
#  * M_6 is a hyperoval for odd h (verified exhaustively here by the line
#    census S0), so every line meets M_6 in <= 2 points, hence any line-pair
#    quadric has k <= 2+2+1 <= 5 and every k>=8 quadric is a nondegenerate
#    conic.
#  * sectors (projective normalization, disjoint and exhaustive):
#      A: a=1, b=1   (census at b=1; total = (q-1) * count via the free
#                    sigma_lambda action, lambda^5 = 1 has no solution)
#      B: a=1, b=0   (census covers all; no multiplier)
#      C: a=0, b=1   (census covers all; no multiplier)
#      D: a=b=0, c=1 -> F = Z(X+fY+g0Z): line pair, k <= 4: excluded
#         (proven; direct check at q=32).
#  * grid census: for fixed (b,e,f), each root t != 0 gives a line
#    c * t^6 + g0 = KK(t) in the (c,g0) plane; s = t^6 is a bijection of
#    GF(q)* because gcd(6, q-1) = 1 for q = 32, 128.  Cell (c,g0) value =
#    number of roots among t != 0, plus 1 in the g0 = 0 column (t = 0).
#    thresholds: sector A: e!=0 -> 8, e=0 -> 7;
#                sector C: e!=0 -> 7, e=0 -> 6.
#  * q=32 calibration: K1469 published exactly 930 conics with
#    |C cap M_6| = 8 (and none with >= 9) for (32,6).  Our census must
#    reproduce 930 with k-histogram {8: 930}.
#  * d=4 audit (S3): the same generic grid with d=4 exponent tables;
#    hist[8] must reproduce K1474's published counts and hist_e0[7] is the
#    candidate gap (k=8 quadrics with a=1, b!=0, e=0, exactly 7 roots).

import json

# ---------------- GF(2^h) from a primitive modulus (as in K1474) --------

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
    return dict(h=h, q=q, modulus=modulus, MUL=MUL, LOG=LOG, EXP=EXP,
                INV=INV, pw=pw)

# ---------------- line tables (identical semantics to K1474) ------------

def make_flat_table(F):
    """FLAT[psi][inv][g0] = cell index c*q + g0 with c = (g0 ^ psi) * inv."""
    q = F["q"]
    MUL = F["MUL"]
    FLAT = [None] * q
    for psi in range(q):
        rows = [None] * q
        for inv in range(1, q):
            row = [0] * q
            for g0 in range(q):
                row[g0] = MUL[g0 ^ psi][inv] * q + g0
            rows[inv] = row
        FLAT[psi] = rows
    return FLAT

def exponent_tables(F, e1, e2, e5):
    """lists over s in 0..q-1: T1[s]=s^e1 (t), T2[s]=s^e2 (t^2),
    T5[s]=s^e5 (t^{d+1}), A2[s]=s^2 (t^{2d}), where s = t^d."""
    q = F["q"]
    pw = F["pw"]
    T1 = [0] * q
    T2 = [0] * q
    T5 = [0] * q
    A2 = [0] * q
    for s in range(1, q):
        T1[s] = pw(s, e1)
        T2[s] = pw(s, e2)
        T5[s] = pw(s, e5)
        A2[s] = pw(s, 2)
    return dict(T1=T1, T2=T2, T5=T5, A2=A2)

def census(F, FLAT, ET, sector, b, capture_limit=0):
    """grid census of cells (c,g0) per (e,f) for fixed (a-normalized, b).

    sector 'a1': g = t^{2d} + b t^{d+1} + c t^d + e t^2 + f t + g0
                 thresholds: e!=0 -> value>=8, e==0 -> value>=7
    sector 'a0': g =         b t^{d+1} + c t^d + e t^2 + f t + g0
                 thresholds: e!=0 -> value>=7, e==0 -> value>=6
    returns counts, value histograms (all rows / e=0 rows) and captured
    solutions (e, f, c, g0, hits) up to capture_limit (0 = none)."""
    q = F["q"]
    MUL = F["MUL"]
    INV = F["INV"]
    a1 = sector == "a1"
    MB = MUL[b]
    T1 = ET["T1"]
    T2 = ET["T2"]
    T5 = ET["T5"]
    A2 = ET["A2"]
    COL0 = [1 if (i % q == 0) else 0 for i in range(q * q)]
    n_total = 0
    n_e0 = 0
    max_cell = 0
    hist = {}
    hist_e0 = {}
    solutions = []
    for e in range(q):
        ME = MUL[e]
        th = (8 if e else 7) if a1 else (7 if e else 6)
        for f in range(q):
            MF = MUL[f]
            KK = [0] * q
            for s in range(1, q):
                kk = A2[s] if a1 else 0
                kk ^= MB[T5[s]] ^ ME[T2[s]] ^ MF[T1[s]]
                KK[s] = kk
            B = COL0[:]
            for s in range(1, q):
                row = FLAT[KK[s]][INV[s]]
                for idx in row:
                    B[idx] += 1
            mx = max(B)
            if mx > max_cell:
                max_cell = mx
            if mx < 6:
                continue
            npass = 0
            for v in range(6, mx + 1):
                nv = B.count(v)
                if nv:
                    hist[v] = hist.get(v, 0) + nv
                    if e == 0:
                        hist_e0[v] = hist_e0.get(v, 0) + nv
                    if v >= th:
                        npass += nv
            if npass:
                n_total += npass
                if e == 0:
                    n_e0 += npass
                if capture_limit and len(solutions) < capture_limit:
                    for idx, v in enumerate(B):
                        if v >= th:
                            solutions.append((e, f, idx // q, idx % q, v))
                            if len(solutions) >= capture_limit:
                                break
    return dict(sector=sector, b=b, n_total=n_total, n_e0=n_e0,
                max_cell=max_cell,
                hist={str(k): v for k, v in sorted(hist.items())},
                hist_e0={str(k): v for k, v in sorted(hist_e0.items())},
                solutions=solutions)

# ---------------- quadric utilities (as in K1474) -----------------------

def polar_radical_value(F, key):
    a, b, c, e, f, g0 = key
    MUL = F["MUL"]
    if b == 0 and c == 0 and f == 0:
        return None
    t = MUL[a][MUL[f][f]] ^ MUL[e][MUL[c][c]] ^ MUL[g0][MUL[b][b]]
    if b and c and f:
        t ^= MUL[MUL[b][c]][f]
    return t

def quadric_type(F, key):
    v = polar_radical_value(F, key)
    if v is None:
        return "double_line"
    return "conic" if v != 0 else "line_pair"

def conic_points(F, key):
    q = F["q"]
    MUL = F["MUL"]
    a, b, c, e, f, g0 = key
    cnt = 0
    for x in range(q):
        x2 = MUL[x][x]
        t1 = MUL[a][x2]
        for y in range(q):
            v = (t1 ^ MUL[b][MUL[x][y]] ^ MUL[c][x] ^ MUL[e][MUL[y][y]]
                 ^ MUL[f][y] ^ g0)
            if v == 0:
                cnt += 1
    for x in range(q):
        v = MUL[a][MUL[x][x]] ^ MUL[b][x] ^ e
        if v == 0:
            cnt += 1
    if a == 0:
        cnt += 1
    return cnt

def k_on_Md(F, key, d):
    q = F["q"]
    MUL = F["MUL"]
    a, b, c, e, f, g0 = key
    cnt = 0
    for t in range(q):
        td = F["pw"](t, d)
        v = (MUL[a][MUL[td][td]] ^ MUL[b][MUL[td][t]] ^ MUL[c][td]
             ^ MUL[e][MUL[t][t]] ^ MUL[f][t] ^ g0)
        if v == 0:
            cnt += 1
    if a == 0:
        cnt += 1
    if e == 0:
        cnt += 1
    return cnt

def sparse_g_roots(F, a1, b, c, e, f, g0, d):
    """roots in GF(q) of the sector polynomial."""
    q = F["q"]
    MUL = F["MUL"]
    pw = F["pw"]
    roots = []
    for x in range(q):
        s = 0
        if a1:
            s = pw(x, 2 * d)
        if b:
            s ^= MUL[b][pw(x, d + 1)]
        if c:
            s ^= MUL[c][pw(x, d)]
        if e:
            s ^= MUL[e][MUL[x][x]]
        if f:
            s ^= MUL[f][x]
        if (s ^ g0) == 0:
            roots.append(x)
    return roots

def tau_mirror_key(key):
    a, b, c, e, f, g0 = key
    return (e, b, f, a, c, g0)

# ---------------- line census (hyperoval check) ------------------------

def line_census(F, d):
    """max over canonical lines of |l cap M_d| and full histogram."""
    q = F["q"]
    MUL = F["MUL"]
    pw = F["pw"]
    hist = {}
    nlines = 0
    for al in (0, 1):
        betas = (0, 1) if al == 0 else range(q)
        for be in betas:
            if al == 0 and be == 0:
                gas = (1,)
            else:
                gas = range(q)
            for ga in gas:
                nlines += 1
                cnt = 0
                for t in range(q):
                    if (MUL[al][pw(t, d)] ^ MUL[be][t] ^ ga) == 0:
                        cnt += 1
                if al == 0:
                    cnt += 1
                if be == 0:
                    cnt += 1
                hist[cnt] = hist.get(cnt, 0) + 1
    assert nlines == q * q + q + 1, nlines
    return {str(k): v for k, v in sorted(hist.items())}

# ---------------- main --------------------------------------------------

CAPTURE_MAX = 500000

def main():
    out = {"kit": "ag2q-d4-e0-gap-audit-20261130",
           "id": "K1478-probe"}
    mods = {}
    for h in (5, 6, 7):
        mods[h] = find_primitive_moduli(h, want=1)[0]
    out["probe_moduli"] = {str(h): hex(mods[h]) for h in sorted(mods)}
    F = {h: gf_from_modulus(h, mods[h]) for h in (5, 6, 7)}

    # ===== S0: hyperoval line census of M_6 =====
    lc = {}
    for h in (5, 7):
        hist = line_census(F[h], 6)
        mx = max(int(k) for k in hist)
        assert mx <= 2, ("M_6 not a hyperoval", h, hist)
        lc[str(h)] = {"max_line_intersection": mx, "line_hist": hist}
    out["s0_hyperoval"] = lc

    FLAT = {5: make_flat_table(F[5]), 7: make_flat_table(F[7])}
    # d = 6 exponent tables: s = t^6, t = s^m, m = 6^{-1} mod (q-1)
    ET = {}
    for h in (5, 7):
        q = 1 << h
        m = pow(6, -1, q - 1)
        assert 6 * m % (q - 1) == 1
        ET[h] = exponent_tables(F[h], m, 2 * m % (q - 1), m + 1)
        out.setdefault("inv6", {})[str(h)] = m

    # ===== S1: q = 32 census (calibration vs K1469: 930 conics k=8) =====
    Fq = F[5]
    q = 32
    # sector D direct check (line pair F = Z(X+fY+g0Z): k <= 4)
    dmax = 0
    for f in range(q):
        for g0 in range(q):
            cnt = 0
            for t in range(q):
                if (Fq["pw"](t, 6) ^ Fq["MUL"][f][t] ^ g0) == 0:
                    cnt += 1
            if cnt > dmax:
                dmax = cnt
    assert dmax <= 2, ("sector D root count", dmax)
    out["s1_sectorD_maxroots"] = dmax

    capA = census(Fq, FLAT[5], ET[5], "a1", 1, capture_limit=10 ** 9)
    capB = census(Fq, FLAT[5], ET[5], "a1", 0, capture_limit=10 ** 9)
    capC = census(Fq, FLAT[5], ET[5], "a0", 1, capture_limit=10 ** 9)
    assert capA["max_cell"] <= 12 and capB["max_cell"] <= 12
    assert capC["max_cell"] <= 7
    assert capA["n_total"] == len(capA["solutions"])
    assert capB["n_total"] == len(capB["solutions"])
    assert capC["n_total"] == len(capC["solutions"])

    # classify + verify every q32 solution
    def verify_solutions(Fq, res, sector, d, mult_inf_n):
        sols = []
        klass = {"conic": 0, "line_pair": 0, "double_line": 0}
        for (e, f, c, g0, hits) in res["solutions"]:
            key = (1, res["b"], c, e, f, g0) if sector == "a1" \
                else (0, res["b"], c, e, f, g0)
            k = k_on_Md(Fq, key, d)
            assert k == hits + mult_inf_n(e), (key, k, hits)
            ty = quadric_type(Fq, key)
            klass[ty] += 1
            assert ty == "conic", ("q32 non-conic with k>=8", key, ty)
            roots = sparse_g_roots(Fq, sector == "a1", res["b"], c, e, f,
                                   g0, d)
            assert len(roots) == hits, (key, roots, hits)
            sols.append({"e": e, "f": f, "c": c, "g0": g0, "hits": hits,
                         "k": k, "key": list(key), "polar_type": ty,
                         "roots": roots})
        return sols, klass

    solsA, klassA = verify_solutions(Fq, capA, "a1", 6, lambda e: 1 if e == 0 else 0)
    solsB, klassB = verify_solutions(Fq, capB, "a1", 6, lambda e: 1 if e == 0 else 0)
    solsC, klassC = verify_solutions(Fq, capC, "a0", 6, lambda e: 2 if e == 0 else 1)

    # k-histogram of the full census (weighted)
    def khist_weighted(res, sector, mult):
        hk = {}
        for (e, f, c, g0, hits) in res["solutions"]:
            k = hits + (1 if sector == "a0" else 0) + (1 if e == 0 else 0)
            hk[k] = hk.get(k, 0) + mult
        return hk
    hkA = khist_weighted(capA, "a1", q - 1)
    hkB = khist_weighted(capB, "a1", 1)
    hkC = khist_weighted(capC, "a0", 1)
    k_hist = {}
    for src in (hkA, hkB, hkC):
        for k, v in src.items():
            k_hist[k] = k_hist.get(k, 0) + v
    total32 = sum(k_hist.values())
    assert total32 == 930, ("q32 total != K1469 930", total32, k_hist)
    assert set(k_hist) == {8}, ("q32 k-histogram", k_hist)

    # lambda-orbit freeness spot check on the first sector-A solution
    if capA["solutions"]:
        e0, f0, c0, g00, hits0 = capA["solutions"][0]
        k0 = hits0 + (1 if e0 == 0 else 0)
        M = Fq["MUL"]
        seen = set()
        for lam in range(1, q):
            # sigma_lam image: coefficients (lam^12, lam^7, lam^6*c, lam^2*e, lam*f, g0)
            # renormalized by 1/lam^12 to a = 1
            ib = Fq["pw"](lam, 12)
            inv_ib = Fq["INV"][ib]
            b_ = M[Fq["pw"](lam, 7)][inv_ib]
            c_ = M[M[Fq["pw"](lam, 6)][c0]][inv_ib]
            e_ = M[M[Fq["pw"](lam, 2)][e0]][inv_ib]
            f_ = M[M[lam][f0]][inv_ib]
            g0_ = M[g00][inv_ib]
            key = (1, b_, c_, e_, f_, g0_)
            seen.add(key[1])
            assert k_on_Md(Fq, key, 6) == k0, ("lambda image k", lam, key)
        assert len(seen) == q - 1, "lambda orbit must be free"
        out["s1_lambda_free"] = True

    # Frobenius orbits on the normalized solution sets
    def frobenius_orbits(Fq, tuples):
        M = Fq["MUL"]
        visited = set()
        orbits = 0
        sizes = {}
        for s in sorted(set(tuples)):
            if s in visited:
                continue
            orbits += 1
            sz = 0
            cur = s
            while cur not in visited:
                visited.add(cur)
                sz += 1
                cur = tuple(M[x][x] for x in cur)
            sizes[sz] = sizes.get(sz, 0) + 1
        return orbits, sizes
    orbA = frobenius_orbits(Fq, [(e, f, c, g0) for (e, f, c, g0, _) in capA["solutions"]])
    orbB = frobenius_orbits(Fq, [(e, f, c, g0) for (e, f, c, g0, _) in capB["solutions"]])
    orbC = frobenius_orbits(Fq, [(e, f, c, g0) for (e, f, c, g0, _) in capC["solutions"]])

    # tau-mirror: M_6 -> M_{26} at q=32
    dmir = pow(6, -1, q - 1)
    for sols in (solsA[:4], solsB[:4], solsC[:4]):
        for s in sols:
            mk = tau_mirror_key(tuple(s["key"]))
            assert k_on_Md(Fq, mk, dmir) == s["k"], ("tau mirror", s, mk)

    out["q32"] = {
        "q": 32,
        "sectorA_b1": {k: v for k, v in capA.items() if k != "solutions"},
        "sectorB_b0": {k: v for k, v in capB.items() if k != "solutions"},
        "sectorC_a0b1": {k: v for k, v in capC.items() if k != "solutions"},
        "sectorA_total": (q - 1) * capA["n_total"],
        "sectorB_total": capB["n_total"],
        "sectorC_total": capC["n_total"],
        "kge8_total": total32,
        "k_hist": {str(k): v for k, v in sorted(k_hist.items())},
        "classification": {"A": klassA, "B": klassB, "C": klassC},
        "frobenius_A": [orbA[0], {str(k): v for k, v in sorted(orbA[1].items())}],
        "frobenius_B": [orbB[0], {str(k): v for k, v in sorted(orbB[1].items())}],
        "frobenius_C": [orbC[0], {str(k): v for k, v in sorted(orbC[1].items())}],
        "solutions_A": solsA,
        "solutions_B": solsB,
        "solutions_C": solsC,
    }

    # ===== S2: q = 128 census =====
    Fq = F[7]
    q = 128
    capA = census(Fq, FLAT[7], ET[7], "a1", 1, capture_limit=0)
    capB = census(Fq, FLAT[7], ET[7], "a1", 0, capture_limit=0)
    capC = census(Fq, FLAT[7], ET[7], "a0", 1, capture_limit=0)
    assert capA["max_cell"] <= 12 and capB["max_cell"] <= 12
    assert capC["max_cell"] <= 7

    # capture (deterministic: full if small, else first 100000)
    limA = CAPTURE_MAX if capA["n_total"] <= CAPTURE_MAX else 100000
    limB = CAPTURE_MAX if capB["n_total"] <= CAPTURE_MAX else 100000
    limC = CAPTURE_MAX if capC["n_total"] <= CAPTURE_MAX else 100000
    solA = census(Fq, FLAT[7], ET[7], "a1", 1, capture_limit=limA)
    solB = census(Fq, FLAT[7], ET[7], "a1", 0, capture_limit=limB)
    solC = census(Fq, FLAT[7], ET[7], "a0", 1, capture_limit=limC)
    assert solA["n_total"] == capA["n_total"]
    assert solB["n_total"] == capB["n_total"]
    assert solC["n_total"] == capC["n_total"]

    def k_hist_from(res, sector):
        hk = {}
        for (e, f, c, g0, hits) in res["solutions"]:
            k = hits + (1 if sector == "a0" else 0) + (1 if e == 0 else 0)
            hk[k] = hk.get(k, 0) + 1
        return hk
    hkA = k_hist_from(solA, "a1")
    hkB = k_hist_from(solB, "a1")
    hkC = k_hist_from(solC, "a0")
    k_hist = {}
    for src, mult in ((hkA, q - 1), (hkB, 1), (hkC, 1)):
        for k, v in src.items():
            k_hist[k] = k_hist.get(k, 0) + mult * v
    total128 = sum(k_hist.values())
    assert all(8 <= k <= 13 for k in k_hist), k_hist

    # classification of all captured solutions + direct checks on a prefix
    def classify(res, sector, n_direct):
        klass = {"conic": 0, "line_pair": 0, "double_line": 0}
        examples = []
        for i, (e, f, c, g0, hits) in enumerate(res["solutions"]):
            key = (1, res["b"], c, e, f, g0) if sector == "a1" \
                else (0, res["b"], c, e, f, g0)
            ty = quadric_type(Fq, key)
            klass[ty] += 1
            if i < n_direct:
                k = k_on_Md(Fq, key, 6)
                assert k == hits + (1 if sector == "a0" else 0) + (1 if e == 0 else 0)
                roots = sparse_g_roots(Fq, sector == "a1", res["b"], c, e, f, g0, 6)
                assert len(roots) == hits
                ex = {"e": e, "f": f, "c": c, "g0": g0, "hits": hits, "k": k,
                      "key": list(key), "polar_type": ty,
                      "roots": roots}
                if i < 8:
                    assert ty == "conic"
                    ex["pg_points"] = conic_points(Fq, key)
                    assert ex["pg_points"] == q + 1
                    mk = tau_mirror_key(key)
                    ex["mirror_key"] = list(mk)
                    dmir = pow(6, -1, q - 1)
                    assert k_on_Md(Fq, mk, dmir) == k
                examples.append(ex)
        return klass, examples
    klassA, exA = classify(solA, "a1", 64)
    klassB, exB = classify(solB, "a1", 64)
    klassC, exC = classify(solC, "a0", 64)
    assert klassA["line_pair"] == 0 and klassA["double_line"] == 0
    assert klassB["line_pair"] == 0 and klassB["double_line"] == 0
    assert klassC["line_pair"] == 0 and klassC["double_line"] == 0

    orbA = frobenius_orbits(Fq, [(e, f, c, g0) for (e, f, c, g0, _) in solA["solutions"]])
    orbB = frobenius_orbits(Fq, [(e, f, c, g0) for (e, f, c, g0, _) in solB["solutions"]])
    orbC = frobenius_orbits(Fq, [(e, f, c, g0) for (e, f, c, g0, _) in solC["solutions"]])

    out["q128"] = {
        "q": 128,
        "sectorA_b1": {k: v for k, v in capA.items() if k != "solutions"},
        "sectorB_b0": {k: v for k, v in capB.items() if k != "solutions"},
        "sectorC_a0b1": {k: v for k, v in capC.items() if k != "solutions"},
        "sectorA_total": (q - 1) * capA["n_total"],
        "sectorB_total": capB["n_total"],
        "sectorC_total": capC["n_total"],
        "kge8_total": total128,
        "k_hist": {str(k): v for k, v in sorted(k_hist.items())},
        "classification": {"A": klassA, "B": klassB, "C": klassC},
        "full_capture_A": capA["n_total"] <= CAPTURE_MAX,
        "full_capture_B": capB["n_total"] <= CAPTURE_MAX,
        "full_capture_C": capC["n_total"] <= CAPTURE_MAX,
        "frobenius_A": [orbA[0], {str(k): v for k, v in sorted(orbA[1].items())}],
        "frobenius_B": [orbB[0], {str(k): v for k, v in sorted(orbB[1].items())}],
        "frobenius_C": [orbC[0], {str(k): v for k, v in sorted(orbC[1].items())}],
        "examples_A": exA,
        "examples_B": exB,
        "examples_C": exC,
    }

    # ===== S3: d=4 audit of K1474 (e=0 rows with exactly 7 hits) =====
    audit = {}
    FLT = dict(FLAT)
    FLT[6] = make_flat_table(F[6])
    # d=4 exponent tables: s = t^4, t = s^{inv4}
    for h, bs in ((5, [1]), (6, [1, 2, 4]), (7, [1])):
        q_ = 1 << h
        m4 = pow(4, -1, q_ - 1)
        ET4 = exponent_tables(F[h], m4, 2 * m4 % (q_ - 1), m4 + 1)
        rows = []
        r0 = census(F[h], FLT[h], ET4, "a1", 0, capture_limit=0)
        for b in bs:
            r1 = census(F[h], FLT[h], ET4, "a1", b, capture_limit=0)
            rows.append({
                "b": b,
                "hist8": r1["hist"].get("8", 0),
                "hist_e0_8": r1["hist_e0"].get("8", 0),
                "hist_e0_7": r1["hist_e0"].get("7", 0),
                "b0_hist8": r0["hist"].get("8", 0),
                "b0_hist_e0_7": r0["hist_e0"].get("7", 0),
                "b0_hist_e0_8": r0["hist_e0"].get("8", 0),
                "max_cell": r1["max_cell"],
            })
        audit[str(h)] = rows
    # calibrations vs K1474 published values
    assert audit["5"][0]["hist8"] == 0, audit["5"]
    assert audit["5"][0]["b0_hist8"] == 155 * 4
    assert audit["6"][0]["hist8"] == 768 and audit["6"][0]["hist_e0_8"] == 0
    assert audit["6"][1]["hist8"] == 576 and audit["6"][2]["hist8"] == 576
    assert audit["6"][0]["b0_hist8"] == 1395 * 8
    assert audit["7"][0]["hist8"] == 4608, audit["7"]
    assert audit["7"][0]["hist_e0_8"] == 128, audit["7"]
    assert audit["7"][0]["b0_hist8"] == 11811 * 16
    assert audit["7"][0]["b0_hist_e0_8"] == 127 * 16
    for h in ("5", "6", "7"):
        for row in audit[h]:
            assert row["b0_hist_e0_7"] == 0, ("b=0 e0 7-root impossible", h, row)
    out["d4_audit"] = audit
    # corrected d=4 totals if any gap
    gap32 = 31 * audit["5"][0]["hist_e0_7"]
    gap64 = 21 * sum(r["hist_e0_7"] for r in audit["6"])
    gap128 = 127 * audit["7"][0]["hist_e0_7"]
    out["d4_audit_gap_k8"] = {"q32": gap32, "q64": gap64, "q128": gap128}

    with open("out/probe_d4audit.json", "w") as fh:
        json.dump(out, fh, sort_keys=True, indent=1)
    print("probe_d4audit OK")
    print("q32: total", out["q32"]["kge8_total"],
          "sectors", out["q32"]["sectorA_total"], out["q32"]["sectorB_total"],
          out["q32"]["sectorC_total"])
    print("q32 k_hist", out["q32"]["k_hist"])
    print("q128: A", out["q128"]["sectorA_total"], "B", out["q128"]["sectorB_total"],
          "C", out["q128"]["sectorC_total"], "total", total128,
          "k_hist", out["q128"]["k_hist"])
    print("d4 audit gap k8:", out["d4_audit_gap_k8"])

if __name__ == "__main__":
    main()
