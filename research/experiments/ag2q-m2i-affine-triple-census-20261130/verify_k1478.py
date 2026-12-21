#!/usr/bin/env python3
# verify_k1478.py — INDEPENDENT verification of the K1478 census.
#
# Differences from probe_k1478.py (main implementation):
#   * second primitive modulus per h (probe uses the first of the same scan;
#     this file asserts primitivity of its own modulus in its own engine),
#   * GF arithmetic via carryless multiplication + polynomial reduction
#     (no log/exp tables),
#   * line key normalized by mu first (probe normalizes by lambda first),
#   * per-line direct reconstruction: for every bucketed line the A-points on
#     it are recounted by evaluating the line equation over all t,
#   * FULL (q+2)-point triple enumeration (including N and INF) for every
#     census exponent at q in {8,16,32,64,128} and for sampled non-members,
#   * N-triple witnesses for non-coprime d (injectivity filter check).
# All numbers are compared against out/probe_k1478.json.

import json, math, sys, time

def clmul_mod(a, b, m, h):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        if (a >> h) & 1:
            a ^= m
        b >>= 1
    return r

def is_primitive(m, h):
    q = 1 << h
    x = 2
    # x^(q-1) == 1 and no smaller power via prime factors
    n = q - 1
    def ppow(e):
        r = 1
        b = x
        while e:
            if e & 1:
                r = clmul_mod(r, b, m, h)
            b = clmul_mod(b, b, m, h)
            e >>= 1
        return r
    if ppow(q) != x:  # x^q == x
        return False
    for p in range(2, h + 1):
        if h % p or any(p % j == 0 for j in range(2, int(p ** .5) + 1)):
            continue
        # irreducibility: gcd(m, x^(2^(h/p)) - x) == 1
        t = ppow(1 << (h // p)) ^ x
        # polynomial gcd
        A, B = m, t
        while B:
            while A.bit_length() >= B.bit_length() and A:
                A ^= B << (A.bit_length() - B.bit_length())
            A, B = B, A
        if A != 1:
            return False
    for r in range(2, n + 1):
        if n % r or any(r % j == 0 for j in range(2, int(r ** .5) + 1)):
            continue
        if ppow(n // r) == 1:
            return False
    return True

def find_primitive_moduli(h, count=2):
    out = []
    for m in range((1 << h) | 1, 1 << (h + 1)):
        if is_primitive(m, h):
            out.append(m)
            if len(out) == count:
                return out
    raise RuntimeError("h=%d" % h)

def build_gf(h, m):
    q = 1 << h
    mul = [[clmul_mod(a, b, m, h) for b in range(q)] for a in range(q)]
    inv = [0] * q
    for a in range(1, q):
        for b in range(1, q):
            if mul[a][b] == 1:
                inv[a] = b
                break
    for a in range(1, q):
        assert mul[a][inv[a]] == 1
    return mul, inv

def gf_pow(mul, t, e):
    r = 1
    b = t
    while e:
        if e & 1:
            r = mul[r][b]
        b = mul[b][b]
        e >>= 1
    return r

def frob_pow(h, i, mul):
    q = 1 << h
    pw = list(range(q))
    for _ in range(i):
        pw = [mul[v][v] for v in pw]
    return pw

def comb2(n):
    return n * (n - 1) // 2

def comb3(n):
    return n * (n - 1) * (n - 2) // 6

def line_key(lam, mu, nu, mul, inv):
    # verify style: normalize by mu first
    if mu:
        return (mul[lam][inv[mu]], 1, mul[nu][inv[mu]])
    if lam:
        return (1, 0, mul[nu][inv[lam]])
    return (0, 0, 1)

def census_buckets(h, pw, mul, inv, per_line_reconstruction=False):
    """Bucket all A-pairs by line; optionally recount each line directly."""
    q = 1 << h
    lines = {}
    for t1 in range(q):
        x1, y1 = pw[t1], t1
        for t2 in range(t1 + 1, q):
            x2, y2 = pw[t2], t2
            lam = y1 ^ y2
            mu = x1 ^ x2
            nu = mul[x1][y2] ^ mul[y1][x2]
            key = line_key(lam, mu, nu, mul, inv)
            ent = lines.get(key)
            if ent is None:
                lines[key] = ent = [0, nu == 0, None]
            ent[0] += 1
    dist = {}
    L = T_all = L0 = corr = 0
    for key, (pc, nu0, _) in lines.items():
        k = 1
        while comb2(k) < pc:
            k += 1
        assert comb2(k) == pc
        if per_line_reconstruction:
            # direct recount: number of t with lam*X+mu*Y+nu*Z = 0 on (pw[t],t,1)
            lam, mu, nu = key[0], key[1], key[2]
            kk = 0
            for t in range(q):
                if mul[lam][pw[t]] ^ mul[mu][t] ^ nu == 0:
                    kk += 1
            assert kk == k, ("reconstruction mismatch", key, k, kk)
        dist[k] = dist.get(k, 0) + 1
        if k >= 3:
            L += 1
            T_all += comb3(k)
            if nu0:
                L0 += 1
                corr += comb2(k - 1)
    return {"kdist": dist, "L": L, "T_all": T_all, "T_nonzero": T_all - corr,
            "L0": L0}

def full_hyperoval_count(h, d, mul):
    """Full triple enumeration over A u {N, INF}; returns # collinear triples."""
    q = 1 << h
    pw = [gf_pow(mul, t, d) for t in range(q)]
    pts = [(pw[t], t, 1) for t in range(q)] + [(0, 1, 0), (1, 0, 0)]
    n = len(pts)
    bad = 0
    for i in range(n):
        x1, y1, z1 = pts[i]
        for j in range(i + 1, n):
            x2, y2, z2 = pts[j]
            for k in range(j + 1, n):
                x3, y3, z3 = pts[k]
                det = (mul[x1][mul[y2][z3] ^ mul[z2][y3]]
                       ^ mul[y1][mul[z2][x3] ^ mul[x2][z3]]
                       ^ mul[z1][mul[x2][y3] ^ mul[y2][x3]])
                if det == 0:
                    bad += 1
    return bad

def main():
    t0 = time.time()
    probe = json.load(open("out/probe_k1478.json"))
    out = {"moduli": {}, "checks": [], "note": "independent: 2nd modulus, "
           "carryless GF, mu-first line key, per-line reconstruction, full "
           "triple enumeration of every census exponent."}
    def check(name, ok, detail=""):
        out["checks"].append({"name": name, "ok": bool(ok), "detail": detail})
        if not ok:
            print("FAIL:", name, detail)

    mods = {str(h): find_primitive_moduli(h, 2) for h in range(3, 9)}
    out["moduli"] = mods
    for h in range(3, 9):
        check("moduli_scan_matches_probe_h%d" % h,
              mods[str(h)] == probe["moduli"][str(h)],
              "%s vs %s" % (mods[str(h)], probe["moduli"][str(h)]))

    gfs = {}
    for h in range(3, 9):
        m = mods[str(h)][1]  # SECOND modulus
        gfs[h] = build_gf(h, m)
        # engine sanity in the second modulus
        mul, inv = gfs[h]
        q = 1 << h
        x = 2
        order = 1
        v = x
        while v != 1:
            v = mul[v][x]
            order += 1
        check("engine2_primitive_h%d" % h, order == q - 1, "order=%d" % order)

    # 2^i census recomputation + probe comparison + per-line reconstruction
    for h in range(3, 9):
        mul, inv = gfs[h]
        for i in range(1, 6):
            pw = frob_pow(h, i, mul)
            c = census_buckets(h, pw, mul, inv, per_line_reconstruction=True)
            p = probe["census"]["i%d_h%d" % (i, h)]
            ok = (c["kdist"] == {int(k): v for k, v in p["k_distribution"].items()}
                  and c["L"] == p["lines_k_ge3"] and c["T_all"] == p["T_all"]
                  and c["T_nonzero"] == p["T_nonzero"] and c["L0"] == p["lines_through_P0"])
            check("census_match_i%d_h%d" % (i, h), ok,
                  "verify=%s probe_kdist=%s" % (c, p["k_distribution"]))
            check("census_formulas_i%d_h%d" % (i, h),
                  c["T_all"] == p["formula_T_all"] and
                  c["T_nonzero"] == p["formula_T_nonzero"])

    # K1477 anchors (recomputed from scratch on the second modulus)
    k1477 = {
        2: {3: 0, 4: 0, 5: 0, 6: 0, 7: 0, 8: 0},
        4: {3: 0, 4: 65, 5: 0, 6: 1281, 7: 0, 8: 21505},
        8: {3: 35, 4: 0, 5: 0, 6: 3843, 7: 0, 8: 0},
    }
    for d, row in k1477.items():
        i = d.bit_length() - 1
        for h, val in row.items():
            c = census_buckets(h, frob_pow(h, i, gfs[h][0]), gfs[h][0], gfs[h][1])
            check("k1477_anchor_d%d_h%d" % (d, h), c["T_nonzero"] == val,
                  "got %d expect %d" % (c["T_nonzero"], val))

    # exponent census recomputation on second modulus
    exp_census = {}
    for h in range(3, 8):
        mul, inv = gfs[h]
        q = 1 << h
        valid = []
        for d in range(2, q):
            if math.gcd(d, q - 1) != 1:
                continue
            pw = [gf_pow(mul, t, d) for t in range(q)]
            ok = True
            seen = set()
            for t1 in range(q):
                x1, y1 = pw[t1], t1
                for t2 in range(t1 + 1, q):
                    x2, y2 = pw[t2], t2
                    lam = y1 ^ y2
                    mu = x1 ^ x2
                    nu = mul[x1][y2] ^ mul[y1][x2]
                    key = line_key(lam, mu, nu, mul, inv)
                    if key in seen:
                        ok = False
                        break
                    seen.add(key)
                if not ok:
                    break
            if ok:
                valid.append(d)
        exp_census[str(q)] = valid
        check("exp_census_match_q%d" % q,
              valid == probe["exponent_census"][str(q)],
              "%s vs %s" % (valid, probe["exponent_census"][str(q)]))

    # FULL triple enumeration of every census exponent + membership samples
    for h in range(3, 8):
        mul, inv = gfs[h]
        q = 1 << h
        cset = set(exp_census[str(q)])
        for d in sorted(cset):
            bad = full_hyperoval_count(h, d, mul)
            check("full_enum_member_q%d_d%d" % (q, d), bad == 0, "bad=%d" % bad)
        # non-members: sample + full enumeration expecting failure
        nonmem = [d for d in range(2, q) if d not in cset]
        sample = [nonmem[j] for j in
                  range(0, len(nonmem), max(1, len(nonmem) // 6))][:6]
        for d in sample:
            bad = full_hyperoval_count(h, d, mul)
            check("full_enum_nonmember_q%d_d%d" % (q, d), bad > 0,
                  "bad=%d" % bad)
    # N-triple witness for a non-coprime exponent (q=64, d=6)
    mul, inv = gfs[6]
    wit = None
    for t in range(1, 64):
        if gf_pow(mul, t, 6) == gf_pow(mul, 1, 6) and t != 1:
            wit = t
            break
    check("n_triple_witness_q64_d6", wit is not None, "witness t=%s" % wit)

    # d=10 at q=32 on the second modulus: full 34-point enumeration
    mul32, inv32 = gfs[5]
    bad10 = full_hyperoval_count(5, 10, mul32)
    check("d10_q32_full_enum_second_modulus", bad10 == 0, "bad=%d" % bad10)
    check("d10_q32_probe_consistent",
          probe["d10_q32"]["hyperoval_M10_u_N_INF"] is True)

    out["exp_census"] = exp_census
    out["all_ok"] = all(c["ok"] for c in out["checks"])
    with open("out/verify_k1478.json", "w") as f:
        json.dump(out, f, sort_keys=True, indent=1)
    print("verify_k1478:", "ALL_OK" if out["all_ok"] else "HAS_FAILURES",
          "checks:", len(out["checks"]), "elapsed_s", round(time.time() - t0, 2))
    return 0 if out["all_ok"] else 1

if __name__ == "__main__":
    sys.exit(main())
