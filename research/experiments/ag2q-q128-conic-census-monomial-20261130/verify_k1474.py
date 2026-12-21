#!/usr/bin/env python3
# K1474 verify: fully independent verification of the q32/q64/q128 census of
# k>=8 quadrics on M_4 (GF(2^h), d=4 monomial curve).
#
# Independence from probe_k1474.py:
#  * second primitive modulus for every h (ascending (popcount,value) scan,
#    index 1; probe uses index 0),
#  * carryless (shift-XOR) arithmetic everywhere; the q x q MUL table is
#    built from carryless products (probe: log/exp tables),
#  * census grid with transposed cell layout g0*q + c (probe: c*q + g0) and
#    f-outer/e-inner loop order (probe: e-outer/f-inner),
#  * 3-dim subspaces enumerated by greedy canonical bases with per-subspace
#    checks (probe: triple enumeration with frozenset dedupe),
#  * quadric type via explicit Gaussian elimination on the 3x3 polar system
#    (probe: closed-form radical value af^2+ec^2+g0b^2+bcf),
#  * q64 lines normalized by inverting the first nonzero coefficient
#    (probe: first-nonzero-equals-1 case split),
#  * examples re-verified inside the probe's own fields with the carryless
#    engine (roots, closure, type, point counts, k on M_4/M_32 mirror).

import json
import sys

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
        if a.bit_length() > h:
            a = clmod(a, modulus, h)
    return r

def find_primitive_moduli(h, want):
    q = 1 << h
    found = []
    for low in sorted(range(1, q), key=lambda v: (bin(v).count("1"), v)):
        modulus = (1 << h) | low
        p = 1
        order = 0
        for _ in range(q):
            p = clmul(p, 2, modulus, h)
            order += 1
            if p == 1:
                break
        if order == q - 1:
            found.append(modulus)
            if len(found) >= want:
                break
    return found

def gf(h, modulus):
    q = 1 << h
    MUL = [[clmul(a, b, modulus, h) for b in range(q)] for a in range(q)]
    INV = [0] * q
    for a in range(1, q):
        INV[a] = MUL[a].index(1)
    def pw(a, k):
        if a == 0:
            return 0
        r = 1
        for _ in range(k):
            r = MUL[r][a]
        return r
    return dict(h=h, q=q, modulus=modulus, MUL=MUL, INV=INV, pw=pw)

# ---- 3-dim subspaces via greedy canonical bases ----

def subspaces_dim3_canon(F):
    """Enumerate 3-dim subspaces by their unique greedy basis
    (min nonzero, min outside span(e1), min outside span(e1,e2))."""
    q = F["q"]
    out = []
    for e1 in range(1, q):
        for e2 in range(e1 + 1, q):
            if e2 == e1:
                continue
            a12 = e1 ^ e2
            s2 = (0, e1, e2, a12)
            for e3 in range(e2 + 1, q):
                if e3 == e1 or e3 == e2 or e3 == a12:
                    continue
                el = [0, e1, e2, a12, e3, e3 ^ e1, e3 ^ e2, e3 ^ a12]
                el.sort()
                if el[1] != e1:
                    continue
                # min element outside span(e1) must be e2
                found2 = False
                for u in el:
                    if u != 0 and u != e1:
                        if u == e2:
                            found2 = True
                        break
                if not found2:
                    continue
                # min element outside span(e1,e2) must be e3
                for u in el:
                    if u not in (0, e1, e2, a12):
                        if u != e3:
                            break
                        out.append(el)
                        break
                if out and out[-1] is el:
                    continue
    return out

def poly_mul_cl(F, A, B):
    MUL = F["MUL"]
    r = [0] * (len(A) + len(B) - 1)
    for i, a in enumerate(A):
        if a == 0:
            continue
        row = MUL[a]
        for j, b in enumerate(B):
            if b:
                r[i + j] ^= row[b]
    return r

def subspace_poly(F, el):
    p = [1]
    for u in el:
        p = poly_mul_cl(F, p, [u, 1])
    return p

def eval_poly(F, P, v):
    MUL = F["MUL"]
    s = 0
    acc = 1
    for co in P:
        if co:
            s ^= MUL[co][acc]
        acc = MUL[acc][v]
    return s

# ---- quadric type by explicit elimination on the polar system ----

def quadric_type_v(F, key):
    """Solve the polar system B(x)=0 with B alternating
    [[0,b,c],[b,0,f],[c,f,0]] by Gaussian elimination; classify by
    Q(radical) (conic) vs Q(radical)=0 (line pair) / no radical basis
    (double line when b=c=f=0)."""
    a, b, c, e, f, g0 = key
    MUL = F["MUL"]
    if b == 0 and c == 0 and f == 0:
        return "double_line"
    rows = [[0, b, c], [b, 0, f], [c, f, 0]]
    piv = []
    r = 0
    for col in range(3):
        p = None
        for i in range(r, 3):
            if rows[i][col] != 0:
                p = i
                break
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        inv = F["INV"][rows[r][col]]
        rowr = [MUL[x][inv] for x in rows[r]]
        rows[r] = rowr
        for i in range(3):
            if i != r and rows[i][col] != 0:
                fac = rows[i][col]
                rows[i] = [rows[i][j] ^ MUL[fac][rowr[j]] for j in range(3)]
        piv.append(col)
        r += 1
    free = [c0 for c0 in range(3) if c0 not in piv][0]
    x = [0, 0, 0]
    x[free] = 1
    for i, col in enumerate(piv):
        val = 0
        for j in range(3):
            if j != col and rows[i][j] != 0:
                val ^= MUL[rows[i][j]][x[j]]
        x[col] = val
    Qn = (MUL[a][MUL[x[0]][x[0]]] ^ MUL[b][MUL[x[0]][x[1]]]
          ^ MUL[c][MUL[x[0]][x[2]]] ^ MUL[e][MUL[x[1]][x[1]]]
          ^ MUL[f][MUL[x[1]][x[2]]] ^ MUL[g0][MUL[x[2]][x[2]]])
    return "conic" if Qn != 0 else "line_pair"

def pg_points(F, key):
    q = F["q"]
    MUL = F["MUL"]
    a, b, c, e, f, g0 = key
    cnt = 0
    for x in range(q):
        x2 = MUL[x][x]
        t1 = MUL[a][x2]
        bx = MUL[b][x]
        cx = MUL[c][x]
        for y in range(q):
            if (t1 ^ MUL[bx][y] ^ cx ^ MUL[e][MUL[y][y]]
                    ^ MUL[f][y] ^ g0) == 0:
                cnt += 1
    for x in range(q):
        if (MUL[a][MUL[x][x]] ^ MUL[b][x] ^ e) == 0:
            cnt += 1
    if a == 0:
        cnt += 1
    return cnt

def k_on_Md(F, key, d):
    q = F["q"]
    MUL = F["MUL"]
    pw = F["pw"]
    a, b, c, e, f, g0 = key
    cnt = 0
    for t in range(q):
        td = pw(t, d)
        if (MUL[a][MUL[td][td]] ^ MUL[b][MUL[td][t]] ^ MUL[c][td]
                ^ MUL[e][MUL[t][t]] ^ MUL[f][t] ^ g0) == 0:
            cnt += 1
    if a == 0:
        cnt += 1
    if e == 0:
        cnt += 1
    return cnt

def sparse_roots(F, b, c, e, f, g0):
    q = F["q"]
    MUL = F["MUL"]
    roots = []
    for x in range(q):
        x2 = MUL[x][x]
        x4 = MUL[x2][x2]
        s = MUL[x4][x4]
        if b:
            s ^= MUL[b][MUL[x4][x]]
        if c:
            s ^= MUL[c][x4]
        if e:
            s ^= MUL[e][x2]
        if f:
            s ^= MUL[f][x]
        if (s ^ g0) == 0:
            roots.append(x)
    return roots

# ---- census: transposed grid g0*q + c, f-outer loop ----

def make_tflat(F):
    """TFLAT[psi][inv][g0] = g0*q + c with c = (g0 ^ psi) * inv."""
    q = F["q"]
    MUL = F["MUL"]
    TFLAT = [None] * q
    for psi in range(q):
        mrow = MUL
        rows = [None] * q
        for inv in range(1, q):
            mi = mrow[inv]
            row = [0] * q
            for g0 in range(q):
                row[g0] = g0 * q + mi[g0 ^ psi]
            rows[inv] = row
        TFLAT[psi] = rows
    return TFLAT

def census_v(F, TFLAT, b, capture_all=True):
    q = F["q"]
    h = F["h"]
    MUL = F["MUL"]
    INV = F["INV"]
    pw = F["pw"]
    shift = 2 ** (h - 2)
    R1 = [0] * q
    R2 = [0] * q
    R5 = [0] * q
    for s in range(1, q):
        r = pw(s, shift)
        R1[s] = r
        R2[s] = MUL[r][r]
        R5[s] = MUL[s][r]
    R8 = [MUL[s][s] for s in range(q)]
    MB = MUL[b]
    COL0 = [1 if (i // q == 0) else 0 for i in range(q * q)]
    solutions = []
    n_total = 0
    n_e0 = 0
    max_cell = 0
    for f in range(q):
        MF = MUL[f]
        for e in range(q):
            ME = MUL[e]
            KK = [0] * q
            for s in range(1, q):
                KK[s] = R8[s] ^ MB[R5[s]] ^ ME[R2[s]] ^ MF[R1[s]]
            B = COL0[:]
            for s in range(1, q):
                row = TFLAT[KK[s]][INV[s]]
                for idx in row:
                    B[idx] += 1
            c8 = B.count(8)
            mx = max(B)
            if mx > max_cell:
                max_cell = mx
            if c8:
                n_total += c8
                if e == 0:
                    n_e0 += c8
                if capture_all:
                    for idx, v in enumerate(B):
                        if v == 8:
                            solutions.append((e, f, idx % q, idx // q))
    return dict(b=b, n_total=n_total, n_e0=n_e0, max_cell=max_cell,
                solutions=solutions)

def frobenius_orbits(F, sols):
    MUL = F["MUL"]
    visited = set()
    orbits = 0
    sizes = {}
    for s in sorted(set(sols)):
        if s in visited:
            continue
        orbits += 1
        sz = 0
        cur = s
        while cur not in visited:
            visited.add(cur)
            sz += 1
            e, f, c, g0 = cur
            cur = (MUL[e][e], MUL[f][f], MUL[c][c], MUL[g0][g0])
        sizes[sz] = sizes.get(sz, 0) + 1
    return orbits, sizes

def main():
    results = {}
    probe = json.load(open("out/probe_k1474.json"))
    ok = True
    def chk(name, cond, extra=""):
        nonlocal ok
        results[name] = "OK" if cond else "FAIL"
        if not cond:
            ok = False
            print("FAIL", name, extra)
        return cond

    # V1: second primitive moduli, distinct from the probe's
    firsts = {h: find_primitive_moduli(h, want=2) for h in (4, 5, 6, 7)}
    mods = {h: firsts[h][1] for h in (4, 5, 6, 7)}
    results["verify_moduli"] = {str(h): hex(mods[h]) for h in mods}
    for h in (4, 5, 6, 7):
        chk("V1_primitive_%d" % h,
            mods[h] != int(probe["probe_moduli"][str(h)], 16),
            (hex(mods[h]), probe["probe_moduli"][str(h)]))
    F = {h: gf(h, mods[h]) for h in (4, 5, 6, 7)}
    TF = {h: make_tflat(F[h]) for h in (4, 5, 6, 7)}

    # V2: subspace survey by canonical bases, carryless subspace polys
    gexp = {4: 15, 5: 155, 6: 1395, 7: 11811}
    a2exp = {4: 0, 5: 0, 6: 9, 7: 127}
    for h in (4, 5, 6, 7):
        subs = subspaces_dim3_canon(F[h])
        a2 = 0
        for el in subs:
            if subspace_poly(F[h], el)[2] == 0:
                a2 += 1
        chk("V2_subspaces_%d" % h, len(subs) == gexp[h], (len(subs), gexp[h]))
        chk("V2_a2zero_%d" % h, a2 == a2exp[h], (a2, a2exp[h]))
        results["V2_counts_%d" % h] = [len(subs), a2]

    # V3: censuses in the verify fields (counts are field invariants)
    c0 = census_v(F[5], TF[5], 0, capture_all=False)
    c1 = census_v(F[5], TF[5], 1, capture_all=False)
    chk("V3_q32_b0", c0["n_total"] == 155 * 4 == probe["q32"]["flats"],
        (c0["n_total"], probe["q32"]["flats"]))
    chk("V3_q32_b0_e0", c0["n_e0"] == 0)
    chk("V3_q32_N_norm", c1["n_total"] == probe["q32"]["N_norm"] == 0,
        (c1["n_total"], probe["q32"]["N_norm"]))
    chk("V3_q32_maxcell", c0["max_cell"] <= 8 and c1["max_cell"] <= 8)

    # q64: cube-class representatives via the a^21 test (no primitivity)
    F6 = F[6]
    q = 64
    zeta = None
    for a in range(2, q):
        if F6["pw"](a, 21) != 1:
            zeta = a
            break
    chk("V3_q64_zeta", zeta is not None)
    reps_v = [1, zeta, F6["MUL"][zeta][zeta]]
    c0 = census_v(F6, TF[6], 0, capture_all=False)
    chk("V3_q64_b0", c0["n_total"] == 1395 * 8 == probe["q64"]["flats"])
    chk("V3_q64_b0_e0", c0["n_e0"] == 9 * 8 == probe["q64"]["k9_flats"],
        (c0["n_e0"], probe["q64"]["k9_flats"]))
    rep_counts = []
    rep_e0 = []
    rep_sols = []
    for b in reps_v:
        cb = census_v(F6, TF[6], b, capture_all=True)
        rep_counts.append(cb["n_total"])
        rep_e0.append(cb["n_e0"])
        rep_sols.append(cb["solutions"])
    chk("V3_q64_reps", sorted(rep_counts) == sorted(probe["q64"]["rep_counts"])
        and rep_counts[0] == probe["q64"]["rep_counts"][0],
        (rep_counts, probe["q64"]["rep_counts"]))
    chk("V3_q64_reps_e0", rep_e0 == probe["q64"]["rep_counts_e0"],
        (rep_e0, probe["q64"]["rep_counts_e0"]))
    nonflat64 = 21 * sum(rep_counts)
    chk("V3_q64_nonflat", nonflat64 == probe["q64"]["nonflat_total"] == 40320,
        (nonflat64, probe["q64"]["nonflat_total"]))

    c0 = census_v(F[7], TF[7], 0, capture_all=False)
    chk("V3_q128_b0", c0["n_total"] == 11811 * 16 == probe["q128"]["flats"])
    chk("V3_q128_b0_e0",
        c0["n_e0"] == 127 * 16 == probe["q128"]["k9_flats"])
    c1 = census_v(F[7], TF[7], 1, capture_all=True)
    chk("V3_q128_N_norm", c1["n_total"] == probe["q128"]["N_norm"] == 4608,
        (c1["n_total"], probe["q128"]["N_norm"]))
    chk("V3_q128_N_norm_e0", c1["n_e0"] == probe["q128"]["N_norm_e0"] == 128,
        (c1["n_e0"], probe["q128"]["N_norm_e0"]))
    chk("V3_q128_maxcell", c0["max_cell"] <= 8 and c1["max_cell"] <= 8)
    nonflat128 = 127 * c1["n_total"]
    chk("V3_q128_nonflat", nonflat128 == probe["q128"]["nonflat_total"],
        (nonflat128, probe["q128"]["nonflat_total"]))
    chk("V3_q128_total",
        probe["q128"]["flats"] + nonflat128
        == probe["q128"]["kge8_total"] == 774192)
    chk("V3_q128_k9",
        probe["q128"]["k9_flats"] + 127 * c1["n_e0"]
        == probe["q128"]["k9_total"] == 18288)
    orbs, sizes = frobenius_orbits(F[7], c1["solutions"])
    chk("V3_q128_frob_orbits",
        orbs == probe["q128"]["frobenius_orbits_normalized"] == 660,
        (orbs, probe["q128"].get("frobenius_orbits_normalized")))
    chk("V3_q128_frob_sizes",
        {str(k): v for k, v in sizes.items()}
        == probe["q128"]["frobenius_orbit_sizes"],
        (sizes, probe["q128"]["frobenius_orbit_sizes"]))

    # V4: q = 64 geometry and classification in the verify field
    MUL = F6["MUL"]
    pw = F6["pw"]
    seen = set()
    for al in range(q):
        for be in range(q):
            for ga in range(q):
                if al == 0 and be == 0 and ga == 0:
                    continue
                if al != 0:
                    inv = F6["INV"][al]
                    rep = (1, MUL[be][inv], MUL[ga][inv])
                elif be != 0:
                    inv = F6["INV"][be]
                    rep = (0, 1, MUL[ga][inv])
                else:
                    rep = (0, 0, 1)
                seen.add(rep)
    chk("V4_lines_total", len(seen) == 4161, len(seen))
    lines4 = []
    for (al, be, ga) in sorted(seen):
        cnt = 0
        for t in range(q):
            if (MUL[al][pw(t, 4)] ^ MUL[be][t] ^ ga) == 0:
                cnt += 1
        if al == 0:
            cnt += 1
        if be == 0:
            cnt += 1
        if cnt == 4:
            lines4.append((al, be, ga))
    chk("V4_lines4", len(lines4) == probe["q64"]["four_point_lines"] == 336,
        (len(lines4), probe["q64"]["four_point_lines"]))
    def meet(l, m):
        a1, b1, c1 = l
        a2, b2, c2 = m
        return (MUL[b1][c2] ^ MUL[c1][b2],
                MUL[c1][a2] ^ MUL[a1][c2],
                MUL[a1][b2] ^ MUL[b1][a2])
    def inM4(x, y, z):
        if z != 0:
            zi = F6["INV"][z]
            xn = MUL[x][zi]
            yn = MUL[y][zi]
            return xn == pw(yn, 4)
        return (x, y) in ((1, 0), (0, 1))
    pairs = 0
    for i in range(len(lines4)):
        for j in range(i + 1, len(lines4)):
            if not inM4(*meet(lines4[i], lines4[j])):
                pairs += 1
    chk("V4_linepairs", pairs == probe["q64"]["linepair_cross_count"] == 42840,
        (pairs, probe["q64"]["linepair_cross_count"]))
    # flat classification (RREF radical; point-count spot checks)
    subs6 = subspaces_dim3_canon(F6)
    flat_lp = 0
    flat_conic = 0
    flat_e0 = {"conic": 0, "line_pair": 0, "double_line": 0}
    uniform_conic = 0
    uniform_lp = 0
    mixed = 0
    lp_checked = 0
    conic_checked = 0
    for el in subs6:
        PU = subspace_poly(F6, el)
        Uset = set(el)
        used = set()
        tset = set()
        for v in range(q):
            if v in used:
                continue
            used |= {v ^ u for u in Uset}
            key = (1, 0, PU[4], PU[2], PU[1], eval_poly(F6, PU, v))
            ty = quadric_type_v(F6, key)
            tset.add(ty)
            if ty == "line_pair":
                flat_lp += 1
                if PU[2] == 0:
                    flat_e0["line_pair"] += 1
                if lp_checked < 5:
                    lp_checked += 1
                    chk("V4_lp_points_%d" % lp_checked,
                        pg_points(F6, key) == 2 * (q + 1) - 1)
            elif ty == "conic":
                flat_conic += 1
                if PU[2] == 0:
                    flat_e0["conic"] += 1
                if conic_checked < 5:
                    conic_checked += 1
                    chk("V4_conic_points_%d" % conic_checked,
                        pg_points(F6, key) == q + 1)
        if tset == {"conic"}:
            uniform_conic += 1
        elif "conic" in tset:
            mixed += 1
        else:
            uniform_lp += 1
    chk("V4_flat_lp",
        flat_lp == probe["q64"]["flat_classification"]["line_pair"] == 2520,
        (flat_lp, probe["q64"]["flat_classification"]))
    chk("V4_flat_conic", flat_conic == 8640, flat_conic)
    chk("V4_flat_e0",
        {k: flat_e0[k] for k in probe["q64"]["flat_e0_classification"]}
        == probe["q64"]["flat_e0_classification"],
        (flat_e0, probe["q64"]["flat_e0_classification"]))
    chk("V4_flat_uniform",
        uniform_conic == 1080 and uniform_lp == 315 and mixed == 0,
        (uniform_conic, uniform_lp, mixed))
    # non-flat classification over the three reps
    nonflat_lp = 0
    nonflat_conic = 0
    for b, sols in zip(reps_v, rep_sols):
        for (e, f, c, g0) in sols:
            ty = quadric_type_v(F6, (1, b, c, e, f, g0))
            if ty == "line_pair":
                nonflat_lp += 1
            else:
                nonflat_conic += 1
    chk("V4_nonflat_all_linepairs", nonflat_lp == 1920 and nonflat_conic == 0,
        (nonflat_lp, nonflat_conic))
    chk("V4_linepair_total", flat_lp + 21 * nonflat_lp == pairs == 42840,
        (flat_lp, nonflat_lp, pairs))

    # V5: example re-verification inside the probe fields (carryless engine)
    Fp = {h: gf(h, int(probe["probe_moduli"][str(h)], 16)) for h in (5, 6, 7)}
    for ex in probe["q128_examples"]:
        key = tuple(ex["key"])
        roots = sparse_roots(Fp[7], ex["b"], ex["c"], ex["e"], ex["f"], ex["g0"])
        cv = []
        cv.append(sorted(roots) == sorted(ex["roots"]) and len(roots) == 8)
        t0 = roots[0]
        S = set(t ^ t0 for t in roots)
        cv.append(not all((x ^ y) in S for x in S for y in S))
        cv.append(quadric_type_v(Fp[7], key) == "conic")
        cv.append(pg_points(Fp[7], key) == 129)
        k = k_on_Md(Fp[7], key, 4)
        cv.append(k == ex["k_on_M4"] == 8 + (1 if ex["e"] == 0 else 0))
        mk = (key[3], key[1], key[4], key[0], key[2], key[5])
        cv.append(k_on_Md(Fp[7], mk, 32) == k)
        chk("V5_ex_%d_%d_%d_%d" % (ex["c"], ex["e"], ex["f"], ex["g0"]),
            all(cv), cv)
    for fc in probe["q128_flat_checks"]:
        el = fc["elements"]
        PU = subspace_poly(Fp[7], el)
        v = fc["v"]
        key = (1, 0, PU[4], PU[2], PU[1], eval_poly(Fp[7], PU, v))
        k = k_on_Md(Fp[7], key, 4)
        good = list(key) == fc["key"] and k == fc["k"] \
            == 8 + (1 if PU[2] == 0 else 0)
        good = good and quadric_type_v(Fp[7], key) == "conic" \
            and pg_points(Fp[7], key) == 129
        chk("V5_flat_%d_%d" % (el[1], v), good, (key, k, fc["key"], fc["k"]))
    # q64 line-pair examples: the quadric is l*m for two 4-point lines
    Fq = Fp[6]
    Mq = Fq["MUL"]
    for ex in probe["q64"]["flat_linepair_examples"] + \
            probe["q64"]["nonflat_examples"]["line_pair"]:
        key = tuple(ex["key"])
        pts = [(Fq["pw"](t, 4), t) for t in ex["roots"]]
        cand = set()
        for i in range(8):
            x1, y1 = pts[i]
            for j in range(i + 1, 8):
                x2, y2 = pts[j]
                dx = x1 ^ x2
                if dx == 0:
                    cand.add((1, 0, x1))
                    continue
                inv = Fq["INV"][dx]
                al = Mq[y1 ^ y2][inv] if (y1 ^ y2) else 0
                cand.add((al, 1, Mq[al][x1] ^ y1))
        hits = []
        for (al, be, ga) in cand:
            cnt = sum(1 for (x, y) in pts
                      if (Mq[al][x] ^ Mq[be][y] ^ ga) == 0)
            if cnt >= 4:
                hits.append(cnt)
        good = sorted(hits, reverse=True)[:2] == [4, 4] \
            and pg_points(Fq, key) == 129 \
            and k_on_Md(Fq, key, 4) == ex["k"] == 8
        chk("V5_q64_lp_%d_%d_%d" % (key[2], key[3], key[5]), good,
            (hits, ex["k"]))

    results["all_ok"] = ok
    with open("out/verify_k1474.json", "w") as fh:
        json.dump(results, fh, sort_keys=True, indent=1)
    if ok:
        print("verify_k1474: ALL_OK (%d checks)" % len(
            [k for k in results if k.startswith("V")]))
    else:
        print("verify_k1474: FAILURES PRESENT")
        sys.exit(1)

if __name__ == "__main__":
    main()
