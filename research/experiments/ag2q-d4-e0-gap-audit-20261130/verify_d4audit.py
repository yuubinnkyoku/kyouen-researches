#!/usr/bin/env python3
# K1478 independent verifier.  Everything here is re-derived from scratch:
#   * second primitive modulus per field (different from the probe's),
#   * carryless GF arithmetic with log/exp multiplication (no MUL table),
#   * a TRANSPOSED grid (cell index g0*q + c, g0-major) with its own table,
#   * per-row DIRECT cross checks (independent (t,c) -> g0 construction),
#   * fully direct sector enumeration at q=32 (per-(e,f,c) root histogram),
#   * Gaussian-elimination quadric typing, independent conic point counts,
#   * Frobenius orbit census on 4-tuples (e,f,c,g0),
#   * V5: the probe's own examples re-checked in the probe's fields but with
#     this verifier's carryless implementation.
# Reads out/probe_d4audit.json, writes out/verify_d4audit.json, prints ALL_OK.

import json

# ---------------- carryless GF(2^h) --------------------------------------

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

def gf_v(h, modulus):
    q = 1 << h
    M = q - 1
    p = 2
    order = 1
    while p != 1:
        p = clmul_mod(p, 2, modulus, h)
        order += 1
    assert order == M, ("modulus not primitive", hex(modulus))
    EXP = [0] * q
    LOG = [0] * q
    p = 1
    for i in range(M):
        EXP[i] = p
        LOG[p] = i
        p = clmul_mod(p, 2, modulus, h)
    assert p == 1
    INV = [0] * q
    for a in range(1, q):
        INV[a] = EXP[(M - LOG[a]) % M]
    for a in range(1, q):
        assert clmul_mod(a, INV[a], modulus, h) == 1
    def pw(a, k):
        if a == 0:
            return 0
        return EXP[(LOG[a] * k) % M]
    return dict(h=h, q=q, M=M, modulus=modulus, EXP=EXP, LOG=LOG, INV=INV,
                pw=pw)

def mul(F, a, b):
    if a == 0 or b == 0:
        return 0
    E = F["EXP"]
    L = F["LOG"]
    return E[(L[a] + L[b]) % F["M"]]

def sq(F, a):
    if a == 0:
        return 0
    return F["EXP"][(2 * F["LOG"][a]) % F["M"]]

# ---------------- transposed grid ----------------------------------------

def make_tflat(F):
    """TF[inv][kk] = row over g0 of cell indices g0*q + c, c = (kk^g0)*inv."""
    q = F["q"]
    E = F["EXP"]
    L = F["LOG"]
    M = F["M"]
    TF = [None] * q
    for inv in range(1, q):
        li = L[inv]
        tab = [None] * q
        for kk in range(q):
            row = [0] * q
            for g0 in range(q):
                x = kk ^ g0
                c = 0 if x == 0 else E[(L[x] + li) % M]
                row[g0] = g0 * q + c
            tab[kk] = row
        TF[inv] = tab
    return TF

def d_tables(F, d):
    """tables over t in 0..q-1: T2d=t^{2d}, Td1=t^{d+1}, Td=t^d, T2=t^2, T1=t
    and over s=t^d: S1=t, S2=t^2, S5=t^{d+1}, SA2=t^{2d}, plus CT[c][t]=c*t^d."""
    q = F["q"]
    pw = F["pw"]
    T2d = [0] * q
    Td1 = [0] * q
    Td = [0] * q
    T2 = [0] * q
    T1 = [0] * q
    for t in range(1, q):
        T2d[t] = pw(t, 2 * d)
        Td1[t] = pw(t, d + 1)
        Td[t] = pw(t, d)
        T2[t] = pw(t, 2)
        T1[t] = t
    S1 = [0] * q
    S2 = [0] * q
    S5 = [0] * q
    SA2 = [0] * q
    for s in range(1, q):
        S1[s] = pw(s, pow(d, -1, q - 1))
        S2[s] = pw(s, 2 * pow(d, -1, q - 1) % (q - 1))
        S5[s] = pw(s, pow(d, -1, q - 1) + 1)
        SA2[s] = pw(s, 2)
    CT = [[0] * q for _ in range(q)]
    for c in range(1, q):
        for t in range(1, q):
            CT[c][t] = mul(F, c, Td[t])
    return dict(T2d=T2d, Td1=Td1, Td=Td, T2=T2, T1=T1,
                S1=S1, S2=S2, S5=S5, SA2=SA2, CT=CT)

def census_v(F, TF, DT, sector, b, direct_rows=None, capture=True):
    """transposed-grid census; sector 'a1' (a=1) or 'a0' (a=0), fixed b.

    direct_rows: optional set of (e,f) rows checked cell-by-cell against a
    fully independent direct construction (for each t and c, g0 is forced)."""
    q = F["q"]
    E = F["EXP"]
    L = F["LOG"]
    M = F["M"]
    a1 = sector == "a1"
    SA2 = DT["SA2"]
    S5 = DT["S5"]
    S2 = DT["S2"]
    S1 = DT["S1"]
    T2d = DT["T2d"]
    Td1 = DT["Td1"]
    T2 = DT["T2"]
    T1 = DT["T1"]
    CT = DT["CT"]
    # per-coefficient scaled tables over s
    BT5 = [mul(F, b, S5[s]) for s in range(q)]
    E2S = [[0] * q for _ in range(q)]
    F1S = [[0] * q for _ in range(q)]
    for coef in range(1, q):
        lc = L[coef]
        rowE = E2S[coef]
        rowF = F1S[coef]
        for s in range(1, q):
            rowE[s] = E[(lc + L[S2[s]]) % M]
            rowF[s] = E[(lc + L[S1[s]]) % M]
    # per-coefficient scaled tables over t (for the direct row construction)
    E2T = [[0] * q for _ in range(q)]
    F1T = [[0] * q for _ in range(q)]
    BT1 = [mul(F, b, Td1[t]) for t in range(q)]
    for coef in range(1, q):
        lc = L[coef]
        rowE = E2T[coef]
        rowF = F1T[coef]
        for t in range(1, q):
            rowE[t] = E[(lc + L[T2[t]]) % M]
            rowF[t] = E[(lc + L[T1[t]]) % M]
    A2S = SA2 if a1 else [0] * q
    COL0 = [1 if i < q else 0 for i in range(q * q)]
    INV = F["INV"]
    n_total = 0
    n_e0 = 0
    max_cell = 0
    hist = {}
    hist_e0 = {}
    solutions = []
    ndirect = 0
    for e in range(q):
        for f in range(q):
            rowE = E2S[e]
            rowF = F1S[f]
            th = (8 if e else 7) if a1 else (7 if e else 6)
            B = COL0[:]
            for s in range(1, q):
                kk = A2S[s] ^ BT5[s] ^ rowE[s] ^ rowF[s]
                row = TF[INV[s]][kk]
                for idx in row:
                    B[idx] += 1
            if direct_rows is not None and (e, f) in direct_rows:
                # independent direct construction: for each t and c, g0 is
                # forced by the root condition; every incidence is counted
                # from (t,c) instead of from (s,g0).
                D = [0] * (q * q)
                base_t = T2d if a1 else [0] * q
                for t in range(q):
                    bt = base_t[t] ^ BT1[t] ^ E2T[e][t] ^ F1T[f][t]
                    ct = CT
                    for c in range(q):
                        D[(bt ^ ct[c][t]) * q + c] += 1
                assert D == B, ("direct row mismatch", sector, b, e, f)
                ndirect += 1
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
                if capture:
                    for idx, v in enumerate(B):
                        if v >= th:
                            solutions.append(
                                (e, f, idx % q, idx // q, v))
    return dict(sector=sector, b=b, n_total=n_total, n_e0=n_e0,
                max_cell=max_cell,
                hist={str(k): v for k, v in sorted(hist.items())},
                hist_e0={str(k): v for k, v in sorted(hist_e0.items())},
                solutions=solutions, n_direct_rows=ndirect)

# ---------------- independent quadric / point utilities -------------------

def quadric_type_v(F, key):
    """classification by Gaussian elimination on the alternating polar."""
    a, b, c, e, f, g0 = key
    if b == 0 and c == 0 and f == 0:
        return "double_line"
    Mt = [[0, b, c], [b, 0, f], [c, f, 0]]
    # eliminate to find the radical (kernel); rank is 2 for alternating 3x3
    # in char 2 whenever the matrix is nonzero.
    piv = []
    rowused = [False] * 3
    for col in range(3):
        r = None
        for i in range(3):
            if not rowused[i] and Mt[i][col] != 0:
                r = i
                break
        if r is None:
            continue
        rowused[r] = True
        piv.append((r, col))
        inv_r = F["INV"][Mt[r][col]]
        for i in range(3):
            if i != r and Mt[i][col] != 0:
                factor = mul(F, Mt[i][col], inv_r)
                for j in range(3):
                    Mt[i][j] ^= mul(F, factor, Mt[r][j])
    # free columns = kernel generators
    freecols = [col for col in range(3) if col not in [c2 for _, c2 in piv]]
    assert len(freecols) == 1, ("unexpected polar rank", key, freecols)
    col = freecols[0]
    n = [0, 0, 0]
    n[col] = 1
    for r, c2 in piv:
        # Mt[r][col] * 1 = sum ... solve n[c2]
        val = Mt[r][col]
        for c3 in range(3):
            if c3 != col:
                val ^= mul(F, Mt[r][c3], n[c3])
        n[c2] = mul(F, val, F["INV"][Mt[r][c2]])
    # check kernel
    for i in range(3):
        s = 0
        for j in range(3):
            s ^= mul(F, Mt[i][j], n[j])
        assert s == 0, ("radical check", key, n)
    qn = (mul(F, a, sq(F, n[0])) ^ mul(F, b, mul(F, n[0], n[1]))
          ^ mul(F, c, mul(F, n[0], n[2])) ^ mul(F, e, sq(F, n[1]))
          ^ mul(F, f, mul(F, n[1], n[2])) ^ mul(F, g0, sq(F, n[2])))
    return "conic" if qn != 0 else "line_pair"

def pg_points_v(F, key):
    """number of projective points on the quadric (independent count)."""
    a, b, c, e, f, g0 = key
    q = F["q"]
    cnt = 0
    for x in range(q):
        x2 = mul(F, x, x)
        t1 = mul(F, a, x2)
        cx = mul(F, c, x)
        bx = mul(F, b, x)
        for y in range(q):
            v = (t1 ^ mul(F, bx, y) ^ cx ^ mul(F, e, mul(F, y, y))
                 ^ mul(F, f, y) ^ g0)
            if v == 0:
                cnt += 1
    for x in range(q):
        if (mul(F, a, mul(F, x, x)) ^ bx_of(b, x, F) ^ e) == 0:
            cnt += 1
    if a == 0:
        cnt += 1
    return cnt

def bx_of(b, x, F):
    return mul(F, b, x)

def k_on_Md_v(F, key, d):
    a, b, c, e, f, g0 = key
    q = F["q"]
    pw = F["pw"]
    cnt = 0
    for t in range(q):
        td = pw(t, d)
        v = (mul(F, a, mul(F, td, td)) ^ mul(F, b, mul(F, td, t))
             ^ mul(F, c, td) ^ mul(F, e, mul(F, t, t))
             ^ mul(F, f, t) ^ g0)
        if v == 0:
            cnt += 1
    if a == 0:
        cnt += 1
    if e == 0:
        cnt += 1
    return cnt

def roots_v(F, key, d):
    a, b, c, e, f, g0 = key
    q = F["q"]
    pw = F["pw"]
    out = []
    for t in range(q):
        td = pw(t, d)
        v = (mul(F, a, mul(F, td, td)) ^ mul(F, b, mul(F, td, t))
             ^ mul(F, c, td) ^ mul(F, e, mul(F, t, t))
             ^ mul(F, f, t) ^ g0)
        if v == 0:
            out.append(t)
    return out

def frobenius_orbits_v(F, tuples):
    visited = set()
    sizes = {}
    orbits = 0
    for s in sorted(set(tuples)):
        if s in visited:
            continue
        orbits += 1
        sz = 0
        cur = s
        while cur not in visited:
            visited.add(cur)
            sz += 1
            cur = tuple(sq(F, x) for x in cur)
        sizes[sz] = sizes.get(sz, 0) + 1
    return orbits, sizes

def direct_sector_v(F, DT, sector, b):
    """fully direct enumeration at q=32: for each (e,f,c) build the root
    histogram of pre(t) ^ c*t^d over ALL t (including t=0) and read off
    the number of roots for every g0.  No grid, no incidence table."""
    q = F["q"]
    a1 = sector == "a1"
    T2d = DT["T2d"] if a1 else [0] * q
    Td1 = DT["Td1"]
    Td = DT["Td"]
    T2 = DT["T2"]
    T1 = DT["T1"]
    CT = DT["CT"]
    sols = []
    for e in range(q):
        for f in range(q):
            pre = [0] * q
            for t in range(q):
                pre[t] = T2d[t] ^ mul(F, b, Td1[t]) ^ mul(F, e, T2[t]) \
                    ^ mul(F, f, T1[t])
            for c in range(q):
                cnt = [0] * q
                ct = CT[c]
                for t in range(q):
                    cnt[pre[t] ^ ct[t]] += 1
                for g0 in range(q):
                    v = cnt[g0]
                    k = v + (0 if a1 else 1) + (1 if e == 0 else 0)
                    if k >= 8:
                        sols.append((e, f, c, g0, v))
    return sols

def line_census_v(F, d):
    q = F["q"]
    pw = F["pw"]
    hist = {}
    nlines = 0
    for al in (0, 1):
        betas = (0, 1) if al == 0 else range(q)
        for be in betas:
            gas = (1,) if (al == 0 and be == 0) else range(q)
            for ga in gas:
                nlines += 1
                cnt = 0
                for t in range(q):
                    if (mul(F, al, pw(t, d)) ^ mul(F, be, t) ^ ga) == 0:
                        cnt += 1
                if al == 0:
                    cnt += 1
                if be == 0:
                    cnt += 1
                hist[cnt] = hist.get(cnt, 0) + 1
    assert nlines == q * q + q + 1
    return {str(k): v for k, v in sorted(hist.items())}

def tau_mirror_key(key):
    a, b, c, e, f, g0 = key
    return (e, b, f, a, c, g0)

# ---------------- main ---------------------------------------------------

def main():
    with open("out/probe_d4audit.json") as fh:
        probe = json.load(fh)
    checks = []

    def chk(name, ok, extra=None):
        checks.append({"name": name, "ok": bool(ok),
                       **({"info": extra} if extra else {})})
        if not ok:
            print("FAIL:", name, extra if extra else "")

    # ===== V1: moduli =====
    vmods = {}
    for h in (5, 6, 7):
        vmods[h] = find_primitive_moduli(h, 2)[1]
    for h in (5, 6, 7):
        chk("V1_probe_modulus_primitive_%d" % h,
            int(probe["probe_moduli"][str(h)], 16) in find_primitive_moduli(h, 4))
        chk("V1_moduli_differ_%d" % h,
            vmods[h] != int(probe["probe_moduli"][str(h)], 16))
    F = {h: gf_v(h, vmods[h]) for h in (5, 6, 7)}
    pF = {h: gf_v(h, int(probe["probe_moduli"][str(h)], 16))
          for h in (5, 6, 7)}

    # ===== V2: hyperoval =====
    for h in (5, 7):
        hist = line_census_v(F[h], 6)
        mx = max(int(k) for k in hist)
        chk("V2_hyperoval_h%d" % h, mx <= 2,
            {"max": mx, "hist": hist, "sum": sum(hist.values())})
        # also in the probe's modulus with this implementation
        hist2 = line_census_v(pF[h], 6)
        chk("V2_hyperoval_probe_field_h%d" % h,
            max(int(k) for k in hist2) <= 2, {"hist": hist2})

    # ===== V3: q=32 fully direct sector enumeration =====
    q = 32
    DT5 = d_tables(F[5], 6)
    dA = direct_sector_v(F[5], DT5, "a1", 1)
    dB = direct_sector_v(F[5], DT5, "a1", 0)
    dC = direct_sector_v(F[5], DT5, "a0", 1)
    chk("V3_q32_direct_counts", (len(dA), len(dB), len(dC)) == (25, 0, 155),
        {"A": len(dA), "B": len(dB), "C": len(dC)})
    kh = {}
    for sols, a0, mult in ((dA, False, q - 1), (dB, False, 1), (dC, True, 1)):
        for (e, f, c, g0, v) in sols:
            k = v + (1 if a0 else 0) + (1 if e == 0 else 0)
            kh[k] = kh.get(k, 0) + mult
    chk("V3_q32_total_930", sum(kh.values()) == 930, kh)
    chk("V3_q32_khist", {str(k): v for k, v in kh.items()} ==
        probe["q32"]["k_hist"], kh)
    # classify + k + roots + point count for every direct solution
    allc = {"conic": 0, "line_pair": 0, "double_line": 0}
    for sols, bval in ((dA, 1), (dB, 0), (dC, None)):
        for (e, f, c, g0, v) in sols:
            key = ((0 if bval is None else 1),
                   (1 if bval is None else bval), c, e, f, g0)
            kk = k_on_Md_v(F[5], key, 6)
            assert kk == v + (1 if bval is None else 0) + (1 if e == 0 else 0)
            ty = quadric_type_v(F[5], key)
            allc[ty] += 1
            assert ty == "conic"
            assert pg_points_v(F[5], key) == 33
            assert len(roots_v(F[5], key, 6)) == v
    chk("V3_q32_all_conic", allc["conic"] == 180 and
        allc["line_pair"] == 0 and allc["double_line"] == 0, allc)
    oA = frobenius_orbits_v(F[5], [(e, f, c, g0) for (e, f, c, g0, _) in dA])
    oC = frobenius_orbits_v(F[5], [(e, f, c, g0) for (e, f, c, g0, _) in dC])
    chk("V3_q32_frobA", oA == (5, {5: 5}), oA)
    chk("V3_q32_frobC", oC == (31, {5: 31}), oC)

    # ===== V4: q=128 transposed-grid census in the verifier's field =====
    q = 128
    TF7 = make_tflat(F[7])
    DT7 = d_tables(F[7], 6)
    dr = set((e, f) for e in range(8) for f in range(16))
    gA = census_v(F[7], TF7, DT7, "a1", 1, direct_rows=dr)
    gB = census_v(F[7], TF7, DT7, "a1", 0, direct_rows=dr)
    gC = census_v(F[7], TF7, DT7, "a0", 1, direct_rows=dr)
    chk("V4_q128_direct_rows", gA["n_direct_rows"] == 128 and
        gB["n_direct_rows"] == 128 and gC["n_direct_rows"] == 128)
    chk("V4_q128_normA", gA["n_total"] == 2828, gA["n_total"])
    chk("V4_q128_normB", gB["n_total"] == 1016, gB["n_total"])
    chk("V4_q128_normC", gC["n_total"] == 48260, gC["n_total"])
    kh = {}
    for res, a0, mult in ((gA, False, q - 1), (gB, False, 1), (gC, True, 1)):
        for (e, f, c, g0, v) in res["solutions"]:
            k = v + (1 if a0 else 0) + (1 if e == 0 else 0)
            kh[k] = kh.get(k, 0) + mult
    total128 = sum(kh.values())
    chk("V4_q128_total", total128 == 408432, total128)
    chk("V4_q128_khist", {str(k): v for k, v in sorted(kh.items())} ==
        probe["q128"]["k_hist"], kh)
    chk("V4_q128_histA", gA["hist"] == probe["q128"]["sectorA_b1"]["hist"])
    chk("V4_q128_histB", gB["hist"] == probe["q128"]["sectorB_b0"]["hist"])
    chk("V4_q128_histC", gC["hist"] == probe["q128"]["sectorC_a0b1"]["hist"])
    chk("V4_q128_e0_A", gA["hist_e0"] ==
        probe["q128"]["sectorA_b1"]["hist_e0"])
    chk("V4_q128_e0_C", gC["hist_e0"] ==
        probe["q128"]["sectorC_a0b1"]["hist_e0"])
    # classification of every normalized solution
    allc = {"conic": 0, "line_pair": 0, "double_line": 0}
    nsol = 0
    for res, a0 in ((gA, False), (gB, False), (gC, True)):
        for (e, f, c, g0, v) in res["solutions"]:
            key = ((0 if a0 else 1), res["b"], c, e, f, g0)
            ty = quadric_type_v(F[7], key)
            allc[ty] += 1
            nsol += 1
    chk("V4_q128_all_conic", allc == {"conic": 52104, "line_pair": 0,
                                      "double_line": 0},
        {"class": allc, "n": nsol})
    oA = frobenius_orbits_v(F[7], [(e, f, c, g0)
                                   for (e, f, c, g0, _) in gA["solutions"]])
    oB = frobenius_orbits_v(F[7], [(e, f, c, g0)
                                   for (e, f, c, g0, _) in gB["solutions"]])
    oC = frobenius_orbits_v(F[7], [(e, f, c, g0)
                                   for (e, f, c, g0, _) in gC["solutions"]])
    chk("V4_q128_frobA", oA == (404, {7: 404}), oA)
    chk("V4_q128_frobB", oB == (146, {1: 1, 7: 145}), oB)
    chk("V4_q128_frobC", oC == (6896, {1: 2, 7: 6894}), oC)

    # ===== V5: probe examples in the probe's fields (carryless impl) =====
    q = 32
    n5 = 0
    for secname, a0 in (("solutions_A", False), ("solutions_B", False),
                        ("solutions_C", True)):
        for s in probe["q32"][secname]:
            key = tuple(s["key"])
            assert k_on_Md_v(pF[5], key, 6) == s["k"]
            assert roots_v(pF[5], key, 6) == s["roots"]
            assert quadric_type_v(pF[5], key) == "conic"
            assert pg_points_v(pF[5], key) == 33
            mk = tau_mirror_key(key)
            assert k_on_Md_v(pF[5], mk, pow(6, -1, 31)) == s["k"]
            n5 += 1
    chk("V5_q32_probe_solutions", n5 == 180, {"n": n5})
    q = 128
    dmir = pow(6, -1, 127)
    n5 = 0
    for secname in ("examples_A", "examples_B", "examples_C"):
        for s in probe["q128"][secname][:8]:
            key = tuple(s["key"])
            assert k_on_Md_v(pF[7], key, 6) == s["k"]
            assert quadric_type_v(pF[7], key) == "conic"
            assert pg_points_v(pF[7], key) == 129
            mk = tau_mirror_key(key)
            assert k_on_Md_v(pF[7], mk, dmir) == s["k"]
            n5 += 1
    chk("V5_q128_probe_examples", n5 == 24, {"n": n5})

    # ===== V6: d=4 audit reproduction (verifier field, transposed grid) =====
    # hard K1474 published constants
    K1474 = {
        ("5", 1): {"hist8": 0},
        ("5", 0): {"hist8": 620},
        ("6", 1): {"hist8": 768},
        ("6", 2): {"hist8": 576},
        ("6", 4): {"hist8": 576},
        ("6", 0): {"hist8": 11160, "e0_8": 72},
        ("7", 1): {"hist8": 4608, "e0_8": 128},
        ("7", 0): {"hist8": 188976, "e0_8": 2032},
    }
    audit = {}
    for h, bs in ((5, [1]), (6, [1, 2, 4]), (7, [1])):
        Fh = F[h]
        DT4 = d_tables(Fh, 4)
        TF = make_tflat(Fh)
        rows = []
        r0 = census_v(Fh, TF, DT4, "a1", 0, capture=False)
        for b in bs:
            r1 = census_v(Fh, TF, DT4, "a1", b, capture=False)
            rows.append({
                "b": b,
                "hist8": r1["hist"].get("8", 0),
                "hist_e0_7": r1["hist_e0"].get("7", 0),
                "hist_e0_8": r1["hist_e0"].get("8", 0),
                "b0_hist8": r0["hist"].get("8", 0),
                "b0_hist_e0_7": r0["hist_e0"].get("7", 0),
                "b0_hist_e0_8": r0["hist_e0"].get("8", 0),
            })
        audit[str(h)] = rows
    # compare with probe audit
    ok = True
    for h in ("5", "6", "7"):
        prows = probe["d4_audit"][h]
        vrows = audit[h]
        for i in range(len(prows)):
            p = prows[i]
            v = vrows[i]
            if p["b"] != v["b"] or p["hist8"] != v["hist8"] or \
               p["hist_e0_7"] != v["hist_e0_7"] or \
               p["b0_hist8"] != v["b0_hist8"] or \
               p["b0_hist_e0_7"] != v["b0_hist_e0_7"]:
                ok = False
        # hard constants
        for row in vrows:
            kc = K1474[(h, row["b"])]
            if row["hist8"] != kc["hist8"]:
                ok = False
            if "e0_8" in kc and row["hist_e0_8"] != kc["e0_8"]:
                ok = False
            if row["b"] == 0 and "e0_8" in kc and \
               row["b0_hist_e0_8"] != kc["e0_8"]:
                ok = False
        # the audit's central claim: no 7-root cell in any e=0 row
        for row in vrows:
            if row["hist_e0_7"] != 0 or row["b0_hist_e0_7"] != 0:
                ok = False
    chk("V6_d4_audit", ok, audit)
    chk("V6_d4_gap_zero", probe["d4_audit_gap_k8"] ==
        {"q32": 0, "q64": 0, "q128": 0}, probe["d4_audit_gap_k8"])

    nok = sum(1 for c in checks if c["ok"])
    out = {"kit": "ag2q-d4-e0-gap-audit-20261130",
           "id": "K1478-verify",
           "verifier_moduli": {str(h): hex(vmods[h]) for h in sorted(vmods)},
           "n_checks": len(checks), "n_ok": nok,
           "ALL_OK": nok == len(checks), "checks": checks,
           "d4_audit": audit}
    with open("out/verify_d4audit.json", "w") as fh:
        json.dump(out, fh, sort_keys=True, indent=1)
    print("verify_d4audit:", "ALL_OK" if out["ALL_OK"] else "FAILED",
          "(%d/%d checks)" % (nok, len(checks)))
    assert out["ALL_OK"]

if __name__ == "__main__":
    main()
