#!/usr/bin/env python3
"""Independent verifier for the chord-tuple even-parity theorem.

Different enumeration route from the JS main system: instead of enumerating
sequences (d0..d3) mod M, enumerate parabola parameters (u, v) mod M and use
explicit square-residue sets. A length-w solution of
    d_y^2 = u + v*y - y^2   (y = 0..w-1)
is equivalent to w squares with constant second difference -2.

Also re-verifies: the mod-4 alternation lemma, the even-chord-tuple reduction,
all-oddness of the 15 published w=4 types, a bounded integer brute force,
and the local solubility of the odd w=5 case (2-adic and odd primes).
"""
import json
import itertools

def squares_mod(M):
    return { (x * x) % M for x in range(M) }

def even_squares_mod8():
    return {0, 4}

def odd_squares_mod8():
    return {1}

def cert_params(w, M):
    """Enumerate (u, v) mod M; count those with all w values squares mod M.
    For w >= 4 we additionally require the alternating parity patterns
    (which the mod-4 lemma forces for integer solutions), but we ALSO run
    the unconstrained version: the unconstrained count for w>=4 mod 8/16
    is the certificate (it must be 0 for a complete obstruction)."""
    sq = squares_mod(M)
    cnt_unconstrained = 0
    cnt_alt = 0  # E,O,E,O,... pattern
    cnt_alt2 = 0  # O,E,O,E,... pattern
    sample = []
    for u in range(M):
        for v in range(M):
            vals = [(u + v * y - y * y) % M for y in range(w)]
            if all(t in sq for t in vals):
                cnt_unconstrained += 1
                if len(sample) < 5:
                    sample.append([u, v])
                # parity patterns: even squares mod 8 are {0,4}, odd are {1}
                # (only meaningful when M is a multiple of 8)
                if M % 8 == 0:
                    ev = { (x*x) % M for x in range(0, M, 2) }
                    od = { (x*x) % M for x in range(1, M, 2) }
                    if all(vals[y] in (ev if y % 2 == 0 else od) for y in range(w)):
                        cnt_alt += 1
                    if all(vals[y] in (od if y % 2 == 0 else ev) for y in range(w)):
                        cnt_alt2 += 1
    return {
        "w": w, "M": M, "unconstrained": cnt_unconstrained,
        "pattern_EOEO": cnt_alt, "pattern_OEOE": cnt_alt2, "sample": sample,
    }

def lemma_alternation_mod4():
    """Every (d0..d4) mod 4 satisfying the three -2 congruences alternates."""
    sq4 = squares_mod(4)
    total, alt, bad = 0, 0, []
    for t in itertools.product(range(4), repeat=5):
        ok = all(
            (t[y]*t[y] - 2*t[y+1]*t[y+1] + t[y+2]*t[y+2] + 8) % 4 == (-2) % 4
            for y in range(3)
        )
        if not ok:
            continue
        total += 1
        par = [x % 2 for x in t]
        if par in [[0,1,0,1,0],[1,0,1,0,1]]:
            alt += 1
        elif len(bad) < 5:
            bad.append(list(t))
    return {"total": total, "alternating": alt, "non_alternating": bad}

def reduction_check():
    c = [8, 18, 24]
    d = [x // 2 for x in c]
    rec_c = c[0]**2 - 2*c[1]**2 + c[2]**2
    rec_d = d[0]**2 - 2*d[1]**2 + d[2]**2
    s = 24
    kx, ky = s/2, (4 - c[0]**2 + c[1]**2)/8
    pts = [[(s - c[y])/2, y] for y in range(3)] + [[(s + c[y])/2, y] for y in range(3)]
    r2 = (pts[0][0]-kx)**2 + (pts[0][1]-ky)**2
    all_on = all((p[0]-kx)**2 + (p[1]-ky)**2 == r2 for p in pts)
    in_board = all(0 <= p[0] <= 24 and 0 <= p[1] <= 2 for p in pts)
    # exact-rational re-derivation of the circle through the 6 points
    from fractions import Fraction
    F = Fraction
    # circle through 3 of the 6 points: (8,0),(3,1),(0,2): x^2+y^2+ax+by+c=0
    pts3 = [(F(8),F(0)), (F(3),F(1)), (F(0),F(2))]
    # solve the 3x3 linear system by Gaussian elimination
    (x1,y1),(x2,y2),(x3,y3) = pts3
    # rows: a*x + b*y + c = -(x^2+y^2)
    m = [[x1,y1,1,-(x1*x1+y1*y1)],[x2,y2,1,-(x2*x2+y2*y2)],[x3,y3,1,-(x3*x3+y3*y3)]]
    # gaussian elimination
    for i in range(3):
        piv = next(r for r in range(i,3) if m[r][i] != 0)
        m[i], m[piv] = m[piv], m[i]
        for r in range(3):
            if r != i and m[r][i] != 0:
                f = m[r][i]/m[i][i]
                m[r] = [a - f*b for a,b in zip(m[r], m[i])]
    a_, b_, c_ = m[0][3]/m[0][0], m[1][3]/m[1][1], m[2][3]/m[2][2]
    # center = (-a/2, -b/2), radius^2 = (a^2+b^2)/4 - c
    ctr = (-a_/2, -b_/2)
    rad2 = (a_*a_ + b_*b_)/4 - c_
    on_circle = all((px-ctr[0])**2 + (py-ctr[1])**2 == rad2 for px,py in pts)
    return {
        "chord": c, "halved": d, "rec_c": rec_c, "rec_d": rec_d,
        "center_float": [kx, ky], "center_exact": [str(ctr[0]), str(ctr[1])],
        "radius2_exact": str(rad2),
        "six_points_on_exact_circle": on_circle,
        "all_on_naive": all_on, "in_board": in_board,
    }

def w4_types_all_odd():
    types = [
        [1,3,3,1],[35,51,63,73],[73,63,51,35],[1331,1935,2391,2773],
        [2773,2391,1935,1331],[50543,73479,90795,105301],[105301,90795,73479,50543],
        [98119,1096275,1547259,1893727],[1893727,1547259,1096275,98119],
        [445465,715719,908883,1067653],[1067653,908883,715719,445465],
        [1919303,2790267,3447819,3998665],[3998665,3447819,2790267,1919303],
        [5371183,43796547,61704339,75476575],[75476575,61704339,43796547,5371183],
    ]
    rec_ok = all(
        t[y]**2 - 2*t[y+1]**2 + t[y+2]**2 == -8 for t in types for y in range(2)
    )
    all_odd = all(x % 2 == 1 for t in types for x in t)
    return {"n_types": len(types), "recurrence_ok": rec_ok, "all_odd": all_odd}

def brute_integer(bound):
    """Direct bounded search: length-3 solutions exist ((4,9,12)); length-4 none."""
    def is_sq(n):
        if n < 0: return False
        r = int(n**0.5)
        while r*r < n: r += 1
        return r*r == n
    len3 = []
    len4 = 0
    for d0 in range(1, bound+1):
        for d1 in range(1, bound+1):
            v2 = 2*d1*d1 - d0*d0 - 2
            if not is_sq(v2): continue
            r2 = int(v2**0.5)
            if r2 == 0: continue
            if (d0, d1, r2, ) and r2 <= bound:
                len3.append([d0, d1, r2])
            for d3 in range(1, bound+1):
                if 2*r2*r2 - d1*d1 - 2 == d3*d3:
                    len4 += 1
    return {"bound": bound, "len3_found": len(len3), "len3_sample": len3[:8], "len4_found": len4}

def two_adic(kmax):
    res = []
    for k in range(3, kmax+1):
        M = 1 << k
        osq = { (x*x) % M for x in range(1, M, 2) }
        iff = all(((r % 8 == 1) == (r in osq)) for r in range(M))
        cnt = 0
        for s0 in range(M):
            for v4 in range(M//4):
                d = 4*v4
                if all(((s0 + d*y - 4*y*y) % M) in osq for y in range(5)):
                    cnt += 1
        res.append({"k": k, "odd_square_iff_1mod8": iff, "solutions": cnt})
    return res

def odd_primes(limit):
    def isprime(p):
        return p >= 2 and all(p % q for q in range(2, int(p**0.5)+1))
    res = []
    for p in range(3, limit+1, 2):
        if not isprime(p): continue
        qr = { (x*x) % p for x in range(p) }
        cnt = 0
        for s0 in range(p):
            for d in range(p):
                if all(((s0 + d*y - 4*y*y) % p) in qr for y in range(5)):
                    cnt += 1
        res.append({"p": p, "solutions": cnt})
    return res

def main():
    out = {}
    out["cert_len4"] = [cert_params(4, 8), cert_params(4, 16)]
    out["cert_len5"] = [cert_params(5, 8), cert_params(5, 16)]
    out["cert_len3_control"] = [cert_params(3, 8)]
    out["lemma_mod4"] = lemma_alternation_mod4()
    out["reduction"] = reduction_check()
    out["w4_types"] = w4_types_all_odd()
    out["brute"] = brute_integer(60)
    out["two_adic"] = two_adic(12)
    out["primes"] = odd_primes(100)
    v = {
        "len4_mod8_zero": out["cert_len4"][0]["unconstrained"] == 0,
        "len4_mod16_zero": out["cert_len4"][1]["unconstrained"] == 0,
        "len5_mod8_zero": out["cert_len5"][0]["unconstrained"] == 0,
        "len5_mod16_zero": out["cert_len5"][1]["unconstrained"] == 0,
        "len3_mod8_nonzero": out["cert_len3_control"][0]["unconstrained"] > 0,
        "lemma_holds": len(out["lemma_mod4"]["non_alternating"]) == 0,
        "reduction_ok": out["reduction"]["rec_c"] == -8 and out["reduction"]["rec_d"] == -2
                        and out["reduction"]["six_points_on_exact_circle"] and out["reduction"]["in_board"],
        "w4_all_odd": out["w4_types"]["all_odd"] and out["w4_types"]["recurrence_ok"],
        "brute_len4_zero": out["brute"]["len4_found"] == 0,
        "brute_len3_nonzero": out["brute"]["len3_found"] > 0,
        "two_adic_soluble": all(r["solutions"] > 0 for r in out["two_adic"]),
        "primes_soluble": all(r["solutions"] > 0 for r in out["primes"]),
    }
    out["verdict"] = v
    with open("output/py_verify.json", "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(v, indent=1))
    print("len3 sample:", out["brute"]["len3_sample"][:6])
    print("prime with min solutions:", min(out["primes"], key=lambda r: r["solutions"]))

if __name__ == "__main__":
    main()
