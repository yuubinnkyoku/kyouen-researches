#!/usr/bin/env python3
# K1474 probe: complete census of quadrics/conics meeting M_4 in >= 8 points,
# for q = 32 (calibration vs K1469/K1472), q = 64 (M_4 not a hyperoval there:
# conic / line-pair classification) and q = 128 (the main open row of K1469).
#
# Math chain (PROOF.md):
#  * any quadric Q with |Q cap M_4| >= 8 has a != 0 (a = 0 forces deg g <= 5,
#    so k <= 7; g == 0 identically forces F = X(bY + cZ), meeting M_4 in <= 4).
#  * with a != 0, g(t) = F(t^4,t,1)/a is monic of degree 8; >= 7 roots in
#    GF(q) force 8 roots (degree arithmetic), so g = prod_{t in T}(x + t),
#    T the 8 affine roots, and the support {0,1,2,4,5,8} is exactly
#    K1472's Vieta condition set.  k = 8 + [e = 0] (INF excluded: a = 1).
#  * 8-subsets <-> monic sparse g = x^8 + b x^5 + c x^4 + e x^2 + f x + g0
#    with 8 distinct roots, bijectively; b = 0 <=> affine 3-flat.
#  * lambda-scaling: count(b) = count(lambda^3 b); q-1 in {31,127} prime =>
#    cube map bijective => non-flat count = (q-1) * N_norm(b=1);
#    q = 64: 3 cube-coset reps {1, g, g^2}, non-flat count = 21 * sum.
#  * fiber census for fixed (b, e, f): root condition g0 = KK[s] + c*s with
#    s = r^4 (bijection), so cells (c, g0) with exactly 8 preimages are read
#    off a q x q incidence grid per (e, f); fiber > 8 is impossible (deg 8).
#  * strong internal check: the same grid run at b = 0 must reproduce the
#    flat count from subspace enumeration (155*4 / 1395*8 / 11811*16) and
#    the k = 9 flat count from the a2 = 0 subspace survey (0 / 72 / 2032).

import json

# ---------------- GF(2^h) from a primitive modulus ----------------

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
    """ascending scan of x^h + low (fewest terms first): primitive moduli."""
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

# ---------------- 3-dim subspaces and subspace polynomials ----------------

def subspaces_dim3(F):
    """all 3-dim GF(2)-subspaces of GF(2^h) as sorted tuples,
    by enumerating bases (v1 < v2 < v3) and deduplicating spans."""
    q = F["q"]
    seen = set()
    for v1 in range(1, q):
        for v2 in range(v1 + 1, q):
            s12 = v1 ^ v2
            for v3 in range(v2 + 1, q):
                if v3 == s12:
                    continue  # v3 in span(v1, v2): 2-dim span
                el = frozenset((0, v1, v2, v3, s12, v1 ^ v3, v2 ^ v3, v1 ^ v2 ^ v3))
                seen.add(el)
    return [sorted(el) for el in seen]

def poly_mul(F, A, B):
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
        p = poly_mul(F, p, [u, 1])
    return p

def eval_poly(F, P, v):
    """little-endian evaluation."""
    MUL = F["MUL"]
    s = 0
    acc = 1
    for co in P:
        if co:
            s ^= MUL[co][acc]
        acc = MUL[acc][v]
    return s

# ---------------- conic utilities ----------------
# key order everywhere: (a, b, c, e, f, g0) for
# F = aX^2 + bXY + cXZ + eY^2 + fYZ + g0Z^2.

def polar_radical_value(F, key):
    """char-2 quadric type test.  With Q = aX^2+bXY+cXZ+eY^2+fYZ+g0Z^2 the
    polar form B has matrix [[0,b,c],[b,0,f],[c,f,0]]; for (b,c,f) != 0 its
    radical is the point nu = (f, c, b).  Q is a nondegenerate conic iff
    Q(nu) != 0; Q(nu) = 0 makes the quadric a line pair (double line iff
    b = c = f = 0)."""
    a, b, c, e, f, g0 = key
    MUL = F["MUL"]
    if b == 0 and c == 0 and f == 0:
        return None  # polar rank 0: double line (impossible with 8 arc pts)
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
    """count PG(2,q) points on the quadric (brute force)."""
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
    """|C cap M_d| for M_d = {(t^d,t,1)} + INF + N."""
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

def tau_mirror_key(key):
    a, b, c, e, f, g0 = key
    # F' = F(Y,X,Z): a'X^2 + b'XY + c'XZ + e'Y^2 + f'YZ + g0'Z^2
    return (e, b, f, a, c, g0)

def sparse_g_roots(F, b, c, e, f, g0):
    """roots in GF(q) of x^8 + b x^5 + c x^4 + e x^2 + f x + g0."""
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

# ---------------- fiber census ----------------

def make_flat_table(F):
    """FLAT[psi][inv] = list over g0 of cell index c*q + g0 with
    c = (g0 ^ psi) * inv."""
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

def census(F, FLAT, b, capture_all=False, capture_first=0):
    """count (c,e,f,g0) with g = x^8 + b x^5 + c x^4 + e x^2 + f x + g0
    having exactly 8 distinct roots in GF(q)."""
    q = F["q"]
    h = F["h"]
    MUL = F["MUL"]
    INV = F["INV"]
    pw = F["pw"]
    shift = 2 ** (h - 2)     # r = s^(2^(h-2)), since s = r^4
    R1 = [0] * q
    R2 = [0] * q
    R5 = [0] * q
    for s in range(1, q):
        r = pw(s, shift)
        R1[s] = r
        R2[s] = MUL[r][r]
        R5[s] = MUL[s][r]          # r^4 * r = r^5
    R8 = [MUL[s][s] for s in range(q)]   # r^8 = s^2
    MB = MUL[b]
    COL0 = [1 if (i % q == 0) else 0 for i in range(q * q)]
    solutions = []
    n_total = 0
    n_e0 = 0
    n_rows = 0
    max_cell = 0
    for e in range(q):
        ME = MUL[e]
        for f in range(q):
            MF = MUL[f]
            KK = [0] * q
            for s in range(1, q):
                KK[s] = R8[s] ^ MB[R5[s]] ^ ME[R2[s]] ^ MF[R1[s]]
            B = COL0[:]
            for s in range(1, q):
                row = FLAT[KK[s]][INV[s]]
                for idx in row:
                    B[idx] += 1
            c8 = B.count(8)
            mx = max(B)
            if mx > max_cell:
                max_cell = mx
            if c8:
                n_rows += 1
                n_total += c8
                if e == 0:
                    n_e0 += c8
                if capture_all or len(solutions) < capture_first:
                    for idx, v in enumerate(B):
                        if v == 8:
                            solutions.append((e, f, idx // q, idx % q))
                            if not capture_all and len(solutions) >= capture_first:
                                break
    return dict(b=b, n_total=n_total, n_e0=n_e0, n_rows=n_rows,
                max_cell=max_cell, solutions=solutions)

# ---------------- flat (Theorem F) machinery ----------------

def flat_survey(F):
    """enumerate 3-dim subspaces; return elements, P_U, a2 = P_U[2] stats."""
    dim3 = subspaces_dim3(F)
    a2zero = 0
    a2sub = []
    for el in dim3:
        PU = subspace_poly(F, el)
        if PU[2] == 0:
            a2zero += 1
            a2sub.append(el)
    return dim3, a2zero, a2sub

def flat_keys(F, el):
    """all coset keys (v, key) of the flat family of one subspace."""
    q = F["q"]
    PU = subspace_poly(F, el)
    Uset = set(el)
    used = set()
    out = []
    for v in range(q):
        if v in used:
            continue
        used |= {v ^ u for u in Uset}
        key = (1, 0, PU[4], PU[2], PU[1], eval_poly(F, PU, v))
        out.append((v, key))
    return out, PU

# ---------------- main ----------------

def main():
    out = {"kit": "ag2q-q128-conic-census-monomial-20261130", "id": "K1474-probe"}
    mods = {}
    for h in (4, 5, 6, 7):
        mods[h] = find_primitive_moduli(h, want=1)[0]
    out["probe_moduli"] = {str(h): hex(mods[h]) for h in sorted(mods)}
    F = {h: gf_from_modulus(h, mods[h]) for h in (4, 5, 6, 7)}

    # ===== S1: subspace survey h = 4..7 (reproduces K1472 S7) =====
    survey = {}
    gexp = {4: 15, 5: 155, 6: 1395, 7: 11811}
    a2exp = {4: 0, 5: 0, 6: 9, 7: 127}
    dim3_by_h = {}
    a2_by_h = {}
    for h in (4, 5, 6, 7):
        dim3, a2zero, a2sub = flat_survey(F[h])
        assert len(dim3) == gexp[h], ("dim3 count", h, len(dim3))
        assert a2zero == a2exp[h], ("a2 count", h, a2zero)
        dim3_by_h[h] = dim3
        a2_by_h[h] = a2sub
        survey[str(h)] = {
            "dim3_count": len(dim3),
            "a2_zero": a2zero,
            "a2_examples": a2sub[:2],
        }
    out["subspace_survey"] = survey

    FLAT = {5: make_flat_table(F[5]), 6: make_flat_table(F[6]),
            7: make_flat_table(F[7])}

    # ===== S2: q = 32 calibration =====
    Fq = F[5]
    q = 32
    cosets = q // 8
    flats32 = 155 * cosets
    cen0 = census(Fq, FLAT[5], b=0)
    assert cen0["n_total"] == flats32, ("grid b=0 != subspace flats", cen0["n_total"], flats32)
    assert cen0["n_e0"] == 0
    assert cen0["max_cell"] <= 8
    cen1 = census(Fq, FLAT[5], b=1, capture_first=8)
    q32 = {
        "q": 32, "flats": flats32, "k9_flats": 0,
        "N_norm": cen1["n_total"], "N_norm_e0": cen1["n_e0"],
        "nonflat_total": 31 * cen1["n_total"],
        "k9_nonflat": 31 * cen1["n_e0"],
        "max_cell": cen1["max_cell"],
        "captured": cen1["solutions"],
    }
    q32["kge8_total"] = q32["flats"] + q32["nonflat_total"]
    assert q32["N_norm"] == 0, "q=32 must have no non-flat Vieta subsets"
    assert q32["kge8_total"] == 620, q32["kge8_total"]
    out["q32"] = q32

    # ===== S3: q = 128 main census =====
    Fq = F[7]
    q = 128
    cosets = q // 8
    flats128 = 11811 * cosets
    k9flats128 = 127 * cosets
    cen0 = census(Fq, FLAT[7], b=0)
    assert cen0["n_total"] == flats128, ("grid b=0 != flats", cen0["n_total"], flats128)
    assert cen0["n_e0"] == k9flats128, ("grid b=0 e0", cen0["n_e0"], k9flats128)
    assert cen0["max_cell"] <= 8
    cen1 = census(Fq, FLAT[7], b=1, capture_first=8)
    N = cen1["n_total"]
    full = None
    if 0 < N <= 60000:
        full = census(Fq, FLAT[7], b=1, capture_all=True)
        assert full["n_total"] == N
        assert full["n_e0"] == cen1["n_e0"]
    q128 = {
        "q": 128, "flats": flats128, "k9_flats": k9flats128,
        "N_norm": N, "N_norm_e0": cen1["n_e0"],
        "nonflat_total": 127 * N,
        "k9_nonflat": 127 * cen1["n_e0"],
        "max_cell": cen1["max_cell"], "n_rows_hit": cen1["n_rows"],
    }
    q128["kge8_total"] = flats128 + q128["nonflat_total"]
    q128["k9_total"] = q128["k9_flats"] + q128["k9_nonflat"]
    q128["k8_total"] = q128["kge8_total"] - q128["k9_total"]
    out["q128"] = q128

    if full is not None:
        MUL = Fq["MUL"]
        sols = set(full["solutions"])
        visited = set()
        forb_orbits = 0
        forb_sizes = {}
        for s in sorted(sols):
            if s in visited:
                continue
            forb_orbits += 1
            sz = 0
            cur = s
            while cur not in visited:
                visited.add(cur)
                sz += 1
                e, f, c, g0 = cur
                cur = (MUL[e][e], MUL[f][f], MUL[c][c], MUL[g0][g0])
            forb_sizes[sz] = forb_sizes.get(sz, 0) + 1
        q128["frobenius_orbits_normalized"] = forb_orbits
        q128["frobenius_orbit_sizes"] = {str(k): v for k, v in sorted(forb_sizes.items())}
    q128["full_capture"] = full is not None

    # examples with full independent checks
    examples = []
    for (e, f, c, g0) in cen1["solutions"][:8]:
        roots = sparse_g_roots(Fq, 1, c, e, f, g0)
        assert len(roots) == 8
        key = (1, 1, c, e, f, g0)
        t0 = roots[0]
        S = set(t ^ t0 for t in roots)
        closed = all((x ^ y) in S for x in S for y in S) and 0 in S
        assert quadric_type(Fq, key) == "conic", ("q128 non-flat must be a conic", key)
        assert conic_points(Fq, key) == q + 1
        assert k_on_Md(Fq, key, 4) == 8 + (1 if e == 0 else 0)
        assert k_on_Md(Fq, tau_mirror_key(key), 32) == k_on_Md(Fq, key, 4)
        examples.append({
            "b": 1, "c": c, "e": e, "f": f, "g0": g0,
            "roots": roots,
            "xor_closed_after_shift": closed,
            "key": list(key),
            "polar_type": quadric_type(Fq, key),
            "pg_points": conic_points(Fq, key),
            "k_on_M4": k_on_Md(Fq, key, 4),
            "mirror_key": list(tau_mirror_key(key)),
            "mirror_k_on_M32": k_on_Md(Fq, tau_mirror_key(key), 32),
        })
    out["q128_examples"] = examples

    # flat sample checks at q = 128 (incl. a2 = 0 subspaces: k = 9)
    flat_checks = []
    for el in dim3_by_h[7][:3] + a2_by_h[7][:2]:
        keys, PU = flat_keys(Fq, el)
        for v, key in keys[:2]:
            flat_checks.append({
                "elements": el, "v": v, "P_U": PU,
                "key": list(key),
                "polar_type": quadric_type(Fq, key),
                "pg_points": conic_points(Fq, key),
                "k": k_on_Md(Fq, key, 4),
            })
    out["q128_flat_checks"] = flat_checks

    # ===== S4: q = 64 secondary census =====
    Fq = F[6]
    q = 64
    cosets = q // 8
    flats64 = 1395 * cosets
    k9flats64 = 9 * cosets
    cen0 = census(Fq, FLAT[6], b=0)
    assert cen0["n_total"] == flats64, ("grid b=0 != flats", cen0["n_total"], flats64)
    assert cen0["n_e0"] == k9flats64, ("grid b=0 e0", cen0["n_e0"], k9flats64)
    reps = [Fq["EXP"][k] for k in (0, 1, 2)]   # 1, g, g^2
    rep_results = []
    all_sols = []
    for b in reps:
        cb = census(Fq, FLAT[6], b, capture_all=True)
        rep_results.append(cb)
        all_sols.extend((b,) + s for s in cb["solutions"])
    nonflat64 = 21 * sum(r["n_total"] for r in rep_results)
    nonflat64_e0 = 21 * sum(r["n_e0"] for r in rep_results)
    assert sum(r["n_total"] for r in rep_results) == len(all_sols)

    # classify every Vieta quadric by polar type (flats and non-flats)
    flat_class = {"conic": 0, "line_pair": 0, "double_line": 0}
    flat_e0_class = {"conic": 0, "line_pair": 0, "double_line": 0}
    # per-subspace uniformity of the flat type (recorded, not assumed)
    subs_type = {"uniform_conic": 0, "uniform_line_pair": 0, "mixed": 0}
    flat_linepair_examples = []
    for el in dim3_by_h[6]:
        keys, PU = flat_keys(Fq, el)
        tset = set()
        for v, key in keys:
            qtype = quadric_type(Fq, key)
            flat_class[qtype] += 1
            if key[3] == 0:
                flat_e0_class[qtype] += 1
            tset.add(qtype)
            if qtype != "conic" and len(flat_linepair_examples) < 4:
                roots = sparse_g_roots(Fq, 0, key[2], key[3], key[4], key[5])
                flat_linepair_examples.append({
                    "elements": el, "v": v, "key": list(key),
                    "roots": roots,
                    "pg_points": conic_points(Fq, key),
                    "k": k_on_Md(Fq, key, 4),
                })
        if len(tset) == 1:
            subs_type["uniform_conic" if tset == {"conic"} else "uniform_line_pair"] += 1
        else:
            subs_type["mixed"] += 1
    assert sum(flat_class.values()) == flats64
    nonflat_class = {"conic": 0, "line_pair": 0, "double_line": 0}
    nonflat_e0_class = {"conic": 0, "line_pair": 0, "double_line": 0}
    nonflat_examples = {"conic": [], "line_pair": [], "double_line": []}
    for (b, e, f, c, g0) in all_sols:
        key = (1, b, c, e, f, g0)
        qtype = quadric_type(Fq, key)
        nonflat_class[qtype] += 1
        if e == 0:
            nonflat_e0_class[qtype] += 1
        if len(nonflat_examples[qtype]) < 4:
            roots = sparse_g_roots(Fq, b, c, e, f, g0)
            nonflat_examples[qtype].append({
                "b": b, "c": c, "e": e, "f": f, "g0": g0,
                "roots": roots, "key": list(key), "polar_type": quadric_type(Fq, key),
                "pg_points": conic_points(Fq, key),
                "k": k_on_Md(Fq, key, 4),
            })

    # geometric cross-check: 4-point lines of M_4 and their pairs
    MUL = Fq["MUL"]
    INV = Fq["INV"]
    lines4 = []
    nlines = 0
    # canonical lines (alpha, beta, gamma): first nonzero = 1
    for al in (0, 1):
        if al == 0:
            betas = (0, 1)
        else:
            betas = range(q)
        for be in betas:
            if al == 0 and be == 0:
                gas = (1,)
            elif al == 0 and be == 1:
                gas = range(q)
            else:
                gas = range(q)
            for ga in gas:
                nlines += 1
                cnt = 0
                for t in range(q):
                    t2 = MUL[t][t]
                    t4 = MUL[t2][t2]
                    if (MUL[al][t4] ^ MUL[be][t] ^ ga) == 0:
                        cnt += 1
                if al == 0:
                    cnt += 1
                if be == 0:
                    cnt += 1
                if cnt == 4:
                    lines4.append((al, be, ga))
    assert nlines == 4161, nlines

    def pt_in_M4(x, y, z):
        if z != 0:
            zi = INV[z]
            xn = MUL[x][zi]
            yn = MUL[y][zi]
            yn2 = MUL[yn][yn]
            return xn == MUL[yn2][yn2]
        return (x, y) in ((1, 0), (0, 1))

    def line_meet(l, m):
        a1, b1, c1 = l
        a2, b2, c2 = m
        return (MUL[b1][c2] ^ MUL[c1][b2],
                MUL[c1][a2] ^ MUL[a1][c2],
                MUL[a1][b2] ^ MUL[b1][a2])

    pair_ok = 0
    n4 = len(lines4)
    for i in range(n4):
        for j in range(i + 1, n4):
            p = line_meet(lines4[i], lines4[j])
            if not pt_in_M4(*p):
                pair_ok += 1
    q64 = {
        "q": 64, "flats": flats64, "k9_flats": k9flats64,
        "flat_classification": flat_class,
        "rep_b": reps,
        "rep_counts": [r["n_total"] for r in rep_results],
        "rep_counts_e0": [r["n_e0"] for r in rep_results],
        "nonflat_total": nonflat64,
        "nonflat_e0_total": nonflat64_e0,
        "nonflat_classification": nonflat_class,
        "nonflat_e0_classification": nonflat_e0_class,
        "nonflat_examples": nonflat_examples,
        "flat_linepair_examples": flat_linepair_examples,
        "four_point_lines": n4,
        "linepair_cross_count": pair_ok,
    }
    q64["kge8_total"] = flats64 + nonflat64
    q64["k9_total"] = k9flats64 + nonflat64_e0
    out["q64"] = q64
    # sigma_lambda is a collineation, so the line-pair / conic type is
    # constant along each lambda-orbit: full non-flat counts are 21 x rep.
    assert q64["linepair_cross_count"] == flat_class["line_pair"] + 21 * nonflat_class["line_pair"], \
        ("line pair cross-check", q64["linepair_cross_count"],
         flat_class["line_pair"], nonflat_class["line_pair"])
    q64["nonflat_type_totals"] = {k: 21 * v for k, v in nonflat_class.items()}
    q64["flat_subspace_types"] = subs_type
    q64["flat_e0_classification"] = flat_e0_class
    assert flat_e0_class["conic"] + flat_e0_class["line_pair"] == k9flats64
    assert flat_class["double_line"] == 0 and nonflat_class["double_line"] == 0

    with open("out/probe_k1474.json", "w") as fh:
        json.dump(out, fh, sort_keys=True, indent=1)
    print("probe_k1474 OK")
    print("q32: N_norm", q32["N_norm"], "k>=8 total", q32["kge8_total"])
    print("q128: N_norm", N, "nonflat", q128["nonflat_total"],
          "k>=8 total", q128["kge8_total"], "k9", q128["k9_total"])
    print("q64: nonflat", nonflat64, "flats", flats64,
          "flat_class", flat_class, "nonflat_class", nonflat_class,
          "4pt lines", n4, "pairs", pair_ok)

if __name__ == "__main__":
    main()
