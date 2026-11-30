#!/usr/bin/env python3
# probe_k1478.py — M_{2^i} affine collinear-triple census with nonzero-t refinement.
#
# Main implementation (first primitive modulus per h, deterministic scan).
# For q = 2^h and the monomial point set A = {P(t) = (t^d, t, 1) : t in GF(q)}
# with d = 2^i (literal exponent; the Frobenius iterate depends only on i mod h),
# we bucket every unordered pair of distinct A-points by its projective line
# (cross product of homogeneous coordinates, normalized by the first nonzero
# coefficient). From the pair buckets we recover, for each line, the number
# k of A-points on it (C(k,2) pairs) and hence:
#   T_all     = sum over lines of C(k,3)                (collinear triples, all t)
#   T_nonzero = T_all - sum over lines containing P(0) of C(k-1,2)
#               (lines containing P(0) = (0,0,1) are exactly those with nu = 0)
# The pair-bucket route does NOT assume the coset structure of the 2^g-point
# lines; it only uses uniqueness of the line through two distinct points.
#
# Checked claims (universal formulas, asserted against the census):
#   (1) every bucketed line has k = 2^g exactly, g = gcd(i,h)  [Theorem M fiber-uniformity]
#   (2) L = q(q-1) / (2^g (2^g - 1)) bucketed lines          [= K1460 L_{2^g}]
#   (3) T_all = L * C(2^g,3) = q(q-1)(2^g-2)/6              [= K1459/K1460 Theorem T]
#   (4) lines through P(0): exactly (q-1)/(2^g-1), each k = 2^g
#   (5) T_nonzero = T_all - (q-1)/(2^g-1) * C(2^g-1,2)      [NEW: K1477-convention count]
#   (6) A is an arc (<-> no k>=3 line) iff g = 1
#   (7) literal exponent 2^i equals exponent (2^i mod q-1) on nonzero t
# Anchors: K1477 published map (d=2,4,8 columns, h=3..8) and K1460 examples.
# Extra: d=10 at q=32 (K1477 observation (5) singularity) — full A-triple count
# including t=0, hyperoval test of M_10 u {N, INF}.

import json, sys, time, math

def poly_mul_mod(a, b, m, h):
    # carryless multiply of polynomials a,b (bitmasks), reduce mod m (deg h).
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        if a >> h & 1:
            a ^= m
        b >>= 1
    return r

def poly_pow_mod(base, e, m, h):
    r = 1
    b = base
    while e:
        if e & 1:
            r = poly_mul_mod(r, b, m, h)
        b = poly_mul_mod(b, b, m, h)
        e >>= 1
    return r

def poly_gcd(a, b, m, h):
    def deg(x):
        return x.bit_length() - 1
    while b:
        db = deg(b)
        da = deg(a)
        if da < db:
            a, b = b, a
            da, db = db, da
        a ^= b << (da - db)
    return a

def is_primitive(m, h):
    # irreducible: x^(2^h) == x mod m and gcd conditions for each prime divisor of h
    q = 1 << h
    x = 2
    if poly_pow_mod(x, q, m, h) != x:
        return False
    for p in range(2, h + 1):
        if h % p or any(p % j == 0 for j in range(2, int(p ** 0.5) + 1)):
            continue
        t = poly_pow_mod(x, 1 << (h // p), m, h) ^ x
        if poly_gcd(m, t, m, h) != 1:
            return False
    n = q - 1
    for r in range(2, n + 1):
        if n % r or any(r % j == 0 for j in range(2, int(r ** 0.5) + 1)):
            continue
        if poly_pow_mod(x, n // r, m, h) == 1:
            return False
    return True

def find_primitive_moduli(h, count=2):
    out = []
    for m in range((1 << h) | 1, 1 << (h + 1)):
        if is_primitive(m, h):
            out.append(m)
            if len(out) == count:
                return out
    raise RuntimeError("not enough primitive polys for h=%d" % h)

def build_gf(h, m):
    q = 1 << h
    mul = [[0] * q for _ in range(q)]
    # log/exp with generator x (=2)
    exp = [0] * (2 * q)
    log = [-1] * q
    x = 1
    for k in range(q - 1):
        exp[k] = x
        log[x] = k
        x = poly_mul_mod(x, 2, m, h)
    assert x == 1, "generator not primitive"
    for k in range(q - 1, 2 * q):
        exp[k] = exp[k - (q - 1)]
    for a in range(q):
        for b in range(q):
            if a == 0 or b == 0:
                mul[a][b] = 0
            else:
                mul[a][b] = exp[log[a] + log[b]]
    inv = [0] * q
    for a in range(1, q):
        inv[a] = exp[(q - 1) - log[a]]
    return mul, inv, exp, log

def frob_pow_table(h, i, mul):
    # pw[t] = t^(2^i) literal Frobenius iterate
    q = 1 << h
    pw = list(range(q))
    for _ in range(i):
        pw = [mul[v][v] for v in pw]
    return pw

def comb2(n):
    return n * (n - 1) // 2

def comb3(n):
    return n * (n - 1) * (n - 2) // 6

def census(h, i, mul, inv):
    """Return dict with the full line/triple census for d = 2^i over GF(2^h)."""
    q = 1 << h
    g = math.gcd(i, h)
    pw = frob_pow_table(h, i, mul)
    # exponent (2^i mod q-1) consistency on nonzero t
    e = pow(2, i, q - 1)
    # compute t^e by square-and-multiply in GF
    def gf_pow(t, e):
        r = 1
        b = t
        ee = e
        while ee:
            if ee & 1:
                r = mul[r][b]
            b = mul[b][b]
            ee >>= 1
        return r
    for t in range(1, q):
        assert pw[t] == gf_pow(t, e), ("literal vs mod exponent mismatch", h, i, t)
    # pair bucketing
    lines = {}  # key -> [pair_count, has_P0]
    for t1 in range(q):
        x1, y1 = pw[t1], t1
        for t2 in range(t1 + 1, q):
            x2, y2 = pw[t2], t2
            lam = y1 ^ y2          # coeff of X
            mu = x1 ^ x2           # coeff of Y
            nu = mul[x1][y2] ^ mul[y1][x2]  # coeff of Z
            if lam:
                key = (1, mul[mu][inv[lam]], mul[nu][inv[lam]])
            elif mu:
                key = (0, 1, mul[nu][inv[mu]])
            else:
                key = (0, 0, 1)
            ent = lines.get(key)
            if ent is None:
                lines[key] = ent = [0, False]
            ent[0] += 1
            if nu == 0:
                ent[1] = True
    # recover k per line
    dist = {}
    L = 0
    T_all = 0
    L0 = 0
    corr = 0
    for key, (pc, p0) in lines.items():
        # pc = C(k,2) -> k
        k = 1
        while comb2(k) < pc:
            k += 1
        assert comb2(k) == pc, ("pair count not a triangular number", key, pc)
        dist[k] = dist.get(k, 0) + 1
        if k >= 3:
            L += 1
            T_all += comb3(k)
            if p0:
                L0 += 1
                corr += comb2(k - 1)
    T_nonzero = T_all - corr
    return {
        "q": q, "h": h, "i": i, "d_literal": 1 << i, "g": g, "exp_mod_qm1": e,
        "k_distribution": {str(k): v for k, v in sorted(dist.items())},
        "lines_k_ge3": L, "lines_through_P0": L0,
        "T_all": T_all, "T_nonzero": T_nonzero, "correction": corr,
        "formula_L": q * (q - 1) // ((1 << g) * ((1 << g) - 1)),
        "formula_T_all": q * (q - 1) * ((1 << g) - 2) // 6,
        "formula_L0": (q - 1) // ((1 << g) - 1) if (1 << g) > 1 else None,
        "formula_T_nonzero": q * (q - 1) * ((1 << g) - 2) // 6
            - ((q - 1) // ((1 << g) - 1)) * comb2((1 << g) - 1),
    }

def main():
    t0 = time.time()
    out = {"moduli": {}, "census": {}, "anchors": {}, "d10_q32": {}, "checks": []}
    def check(name, ok, detail=""):
        out["checks"].append({"name": name, "ok": bool(ok), "detail": detail})
        if not ok:
            print("FAIL:", name, detail)

    for h in range(3, 9):
        mods = find_primitive_moduli(h, 2)
        out["moduli"][str(h)] = mods

    # main census: i in 1..5 (d = 2,4,8,16,32), h in 3..8
    for h in range(3, 9):
        m = out["moduli"][str(h)][0]
        mul, inv, exp, log = build_gf(h, m)
        for i in range(1, 6):
            c = census(h, i, mul, inv)
            out["census"]["i%d_h%d" % (i, h)] = c
            tag = "i=%d h=%d (d=2^%d=%d, g=%d)" % (i, h, i, 1 << i, c["g"])
            # (1) uniform k = 2^g on bucketed lines
            kd = c["k_distribution"]
            check("uniform_k_i%d_h%d" % (i, h),
                  list(kd.keys()) == [str(1 << c["g"])],
                  tag + " kdist=" + json.dumps(kd))
            # (2) L formula (lines with k>=3; for g=1 there are none since 2^g=2)
            exp_L = c["formula_L"] if (1 << c["g"]) >= 3 else 0
            check("L_formula_i%d_h%d" % (i, h),
                  c["lines_k_ge3"] == exp_L, tag)
            # (3) T_all formula (two routes)
            check("T_all_formula_i%d_h%d" % (i, h),
                  c["T_all"] == c["formula_T_all"] and
                  c["T_all"] == exp_L * comb3(1 << c["g"]), tag)
            # (4) L0 formula
            exp_L0 = c["formula_L0"] if (1 << c["g"]) >= 3 else 0
            check("L0_formula_i%d_h%d" % (i, h),
                  c["lines_through_P0"] == exp_L0, tag)
            # (5) T_nonzero formula
            check("T_nonzero_formula_i%d_h%d" % (i, h),
                  c["T_nonzero"] == c["formula_T_nonzero"], tag)
            # (6) arc iff g=1
            check("arc_iff_g1_i%d_h%d" % (i, h),
                  (c["T_all"] == 0) == (c["g"] == 1), tag)

    # K1477 published anchors (d=2,4,8 columns, h=3..8, nonzero-t convention)
    k1477 = {
        2: {3: 0, 4: 0, 5: 0, 6: 0, 7: 0, 8: 0},
        4: {3: 0, 4: 65, 5: 0, 6: 1281, 7: 0, 8: 21505},
        8: {3: 35, 4: 0, 5: 0, 6: 3843, 7: 0, 8: 0},
    }
    out["anchors"]["k1477_map"] = k1477
    for d, row in k1477.items():
        ilog = d.bit_length() - 1  # d = 2^ilog
        for h, val in row.items():
            c = out["census"]["i%d_h%d" % (ilog, h)]
            check("anchor_k1477_d%d_h%d" % (d, h),
                  c["T_nonzero"] == val,
                  "d=%d h=%d: got %d expect %d" % (d, h, c["T_nonzero"], val))
    # K1460 numerical examples
    check("anchor_k1460_16_4", out["census"]["i2_h4"]["lines_k_ge3"] == 20 and
          out["census"]["i2_h4"]["T_all"] == 80, "L=20 T=80")
    check("anchor_k1460_64_4", out["census"]["i2_h6"]["lines_k_ge3"] == 336 and
          out["census"]["i2_h6"]["T_all"] == 1344, "L=336 T=1344")
    check("anchor_k1460_64_8", out["census"]["i3_h6"]["lines_k_ge3"] == 72 and
          out["census"]["i3_h6"]["T_all"] == 4032, "L=72 T=4032")

    # d=10 at q=32: full A-triple count (including t=0) + hyperoval test
    h = 5
    m = out["moduli"]["5"][0]
    mul, inv, exp, log = build_gf(h, m)
    q = 32
    # t^10 via square-and-multiply
    def gf_pow10(t):
        r = 1
        b = t
        e = 10
        while e:
            if e & 1:
                r = mul[r][b]
            b = mul[b][b]
            e >>= 1
        return r
    pw10 = [gf_pow10(t) for t in range(q)]
    coll_all = 0
    coll_with0 = 0
    witness = None
    for t1 in range(q):
        for t2 in range(t1 + 1, q):
            for t3 in range(t2 + 1, q):
                det = (mul[pw10[t1]][t2 ^ t3] ^ mul[pw10[t2]][t3 ^ t1]
                       ^ mul[pw10[t3]][t1 ^ t2])
                if det == 0:
                    coll_all += 1
                    if 0 in (t1, t2, t3):
                        coll_with0 += 1
                        if witness is None:
                            witness = [t1, t2, t3]
    out["d10_q32"] = {
        "T_all_incl_t0": coll_all, "T_involving_t0": coll_with0,
        "witness_t0_triple": witness,
        "T_nonzero": coll_all - coll_with0,
        "hyperoval_M10_u_N_INF": (coll_all == 0),
        "note": "K1477 observed T_nonzero=0 at (d=10,h=5); hyperovality of "
                "M_10 u {N,INF} additionally requires no triple involving P(0).",
    }
    check("d10_q32_k1477_anchor", coll_all - coll_with0 == 0, "K1477 nonzero-t=0")

    # N10: complete monomial hyperoval exponent census for q in {8,16,32,64,128}.
    # M_d u {N, INF} is a hyperoval  <=>  (x->x^d injective on GF(q))
    #                                    and A = {(t^d,t,1)} is an arc.
    #   N-triple  <=> t1^d == t2^d (det = t1^d + t2^d), ruled out by injectivity;
    #   INF-triple impossible (det = t1 + t2 != 0);
    #   line z=0 meets M_d exactly in {N, INF}.
    # Arc test by pair bucketing: every secant line of A has exactly one
    # A-pair on it (all bucket sizes 1).
    exp_census = {}
    for h in range(3, 8):
        m = out["moduli"][str(h)][0]
        mul, inv, exp, log = build_gf(h, m)
        q = 1 << h
        valid = []
        for d in range(2, q):
            if math.gcd(d, q - 1) != 1:
                continue
            pw_d = [0] * q
            for t in range(1, q):
                r = 1
                b = t
                e = d
                while e:
                    if e & 1:
                        r = mul[r][b]
                    b = mul[b][b]
                    e >>= 1
                pw_d[t] = r
            ok = True
            seen = set()
            for t1 in range(q):
                x1, y1 = pw_d[t1], t1
                for t2 in range(t1 + 1, q):
                    x2, y2 = pw_d[t2], t2
                    lam = y1 ^ y2
                    mu = x1 ^ x2
                    nu = mul[x1][y2] ^ mul[y1][x2]
                    if lam:
                        key = (1, mul[mu][inv[lam]], mul[nu][inv[lam]])
                    elif mu:
                        key = (0, 1, mul[nu][inv[mu]])
                    else:
                        key = (0, 0, 1)
                    if key in seen:
                        ok = False
                        break
                    seen.add(key)
                if not ok:
                    break
            if ok:
                valid.append(d)
        exp_census[str(q)] = valid
    out["exponent_census"] = exp_census
    # structural expectations
    exp_sets = {}
    for h in range(3, 8):
        q = 1 << h
        s = [1 << i for i in range(1, h) if math.gcd(i, h) == 1]
        if h % 2 == 1:
            s.append(6)
        s.append(q - 2)
        exp_sets[str(q)] = sorted(set(s) & set(range(2, q)))
    out["exponent_census_expected_known"] = exp_sets
    for q in (8, 16, 32, 64, 128):
        known = exp_sets[str(q)]
        extra = sorted(set(exp_census[str(q)]) - set(known))
        out.setdefault("exponent_census_extra_beyond_known", {})[str(q)] = extra
        # closure under exponent inversion mod q-1 (coordinate-swap symmetry)
        invd = [pow(d, -1, q - 1) for d in exp_census[str(q)]]
        check("census_inversion_closed_q%d" % q,
              sorted(invd) == sorted(exp_census[str(q)]),
              "q=%d census=%s" % (q, exp_census[str(q)]))
        check("census_known_subset_q%d" % q, set(known) <= set(exp_census[str(q)]),
              "q=%d known=%s census=%s" % (q, known, exp_census[str(q)]))
    check("census_q32_contains_10", 10 in exp_census["32"], "M_10 hyperoval at q=32")
    check("census_q8_matches", exp_census["8"] == exp_sets["8"], str(exp_census["8"]))
    check("census_q16_matches", exp_census["16"] == exp_sets["16"], str(exp_census["16"]))
    check("census_q64_matches", exp_census["64"] == exp_sets["64"], str(exp_census["64"]))

    out["all_ok"] = all(c["ok"] for c in out["checks"])
    with open("out/probe_k1478.json", "w") as f:
        json.dump(out, f, sort_keys=True, indent=1)
    print("probe_k1478:", "ALL_OK" if out["all_ok"] else "HAS_FAILURES",
          "checks:", len(out["checks"]), "elapsed_s", round(time.time() - t0, 2))
    # summary print for the log
    for i in range(1, 6):
        row = []
        for h in range(3, 9):
            c = out["census"]["i%d_h%d" % (i, h)]
            row.append("h%d:g%d,L%d,Tnz%d" % (h, c["g"], c["lines_k_ge3"], c["T_nonzero"]))
        print("d=2^%d:" % i, " ".join(row))
    print("d10_q32:", json.dumps(out["d10_q32"], sort_keys=True))
    return 0 if out["all_ok"] else 1

if __name__ == "__main__":
    sys.exit(main())
