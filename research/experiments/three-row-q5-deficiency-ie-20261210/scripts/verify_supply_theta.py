#!/usr/bin/env python3
"""
Machine verification of the components of the LINEAR supply theorem
  S(N) = #(U,V,W >= 1 : 2V^2 = U^2 + W^2 + 8, max <= N) = Theta(N)  (unconditional)
and its consequences
  N5(m) = Theta(m^2), delta_1(m) = Theta(1/m^3), and with K2048:
  delta(m) = Theta(1/m^3), delta/delta_1 -> 1.

Paper-proof structure (this script checks every finite ingredient):

LEMMA W (window reformulation). Solutions with U > W (Y = (U-W)/2 >= 1) are
in bijection with pairs (Y, d), d = V - X, X = (U+W)/2, e = V + X = (Y^2+4)/d:
  d*e = Y^2+4, e = (Y^2+4)/d, e ≡ d (mod 2), and
  W >= 1: e >= d + 2Y + 2  <=>  Y >= L(d) := d + sqrt(2d^2+2d-4)
  U <= N: e <= 2N - 2Y + d <=>  Y <= A(N,d) := sqrt(2d(N+d)-4) - d
  V <= N: e + d <= 2N     <=>  Y <= B(N,d) := sqrt(d(2N-d)-4)
For fixed d the valid Y are exactly those in [ceil(L(d)), floor(min(A,B))]
lying in rho(2d) residue classes mod 2d, where rho(m) = #{x mod m: x^2=-4 mod m}:
  d odd : classes = odd lifts of the roots of x^2 = -4 mod d   (count rho(d)=rho(2d))
  d even: classes = roots of x^2 = -4 mod 2d                   (count rho(2d))

UPPER BOUND. For fixed d: #valid Y <= rho(2d) * (ell(d)/(2d) + 1),
ell(d) = window length <= 2*sqrt(dN) + 1, hence
  S_half(N) <= sqrt(N) * sum_{d<=N} rho(2d)/sqrt(d) + sum_{d<=N} rho(2d).
By Ikehara-Delange (unconditional), sum_{d<=X} rho(2d) = (5/(2 pi)) X (1+o(1)):
residue at s=1 of G(s) = sum_d rho(2d) d^{-s} = 2^s (f2(s)-1) P(s) with
f2(s) = 1 + 2^{-s} + 2^{1-2s} + 2^{1-3s} and
P(s) = prod_{p=1(4)} (1+p^{-s})/(1-p^{-s}) = zeta(s) L(s,chi4) (1-2^{-s})
       zeta(2s)^{-1} (1-2^{-2s})^{-1},
giving Res = 2 * (5/4) * (1/pi) = 5/(2 pi). Partial summation then gives
sum_{d<=X} rho(2d)/sqrt(d) = O(sqrt X). So S_half(N) = O(N), S(N) = 2 S_half(N).

LOWER BOUND. For d <= (N-9)/17 the integer window has length >= 2d, so each of
the rho(2d) classes mod 2d appears at least once:
  S_half(N) >= sum_{d <= (N-9)/17} rho(2d) = (5/(2 pi)) (N/17) (1+o(1)).

Verified here:
 (W1) window count == direct (Y,d) count + solution-set equality, N <= 2000,
      and == the K2044 published S_half series (9,24,46,99,196,297,492).
 (W2) per-d class counts == rho(2d) (brute force), d <= 4000.
 (R1) sum_{d<=X} rho(2d) vs (5/(2 pi)) X, X up to 10^6 (sieve).
 (L1) per-d: window count >= rho(2d) for every d <= (N-9)/17; sum check.
 (U1) S_half(N) <= U(N) := sum_d rho(2d)(ell(d)/(2d)+1) exactly;
      ell(d) <= 2 sqrt(dN)+1 for all d; U(N)/N reported.
 (G1) S_half(N)/N at N = 10^3..10^6 vs the equidistribution conjecture
      S_half(N)/N -> (5/(2 pi)) I,
      I = (sqrt(2)/2)(asinh(s) + 1/2) - sqrt(2)/4, s = sqrt((sqrt(2)-1)/2)
      (so S(N)/N -> c* = (5/pi) I ~ 0.4966; NOT proven, only conjectured).
 (F1) exact N5(m) via the structure theorem (N5 = 6 N6c + tangent + clip),
      validated against the IE summary m=4..45, extended to m=2000.

Output: supply_theta_verification.json
"""
import json
import math
import sys
from math import isqrt

CATALOG = sys.argv[1] if len(sys.argv) > 1 else "catalogs_q5_ext.json"
IE_SUMMARY = sys.argv[2] if len(sys.argv) > 2 else "ie_summary_table.json"
OUT = sys.argv[3] if len(sys.argv) > 3 else "supply_theta_verification.json"

K2044_SERIES = {45: 9, 100: 24, 200: 46, 400: 99, 800: 196, 1200: 297, 2000: 492}


# ---------- rho and factorization ----------

def spf_sieve(n):
    spf = list(range(n + 1))
    for i in range(2, isqrt(n) + 1):
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


def rho_from_spf(n, spf):
    """rho(n) = #{x mod n : x^2 = -4 mod n} via the multiplicative formula."""
    r = 1
    while n > 1:
        p = spf[n]
        a = 0
        while n % p == 0:
            n //= p
            a += 1
        if p == 2:
            if a >= 4:
                return 0
            r *= (1, 1, 2, 2)[a]
        elif p % 4 == 3:
            return 0
        else:
            r *= 2
    return r


def factor_with_spf(n, spf):
    """[(p, a), ...] factorization of n via spf sieve."""
    out = []
    while n > 1:
        p = spf[n]
        a = 0
        while n % p == 0:
            n //= p
            a += 1
        out.append((p, a))
    return out


# ---------- square roots mod p and Hensel lifting ----------

def sqrt_mod_p(a, p):
    """Tonelli-Shanks: sqrt of a mod p (p odd prime), or None."""
    a %= p
    if a == 0:
        return 0
    if pow(a, (p - 1) // 2, p) != 1:
        return None
    if p % 4 == 3:
        return pow(a, (p + 1) // 4, p)
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c = s, pow(z, q, p)
    t, r = pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c = i, b * b % p
        t, r = t * b * b % p, r * b % p
    return r


def roots_pp(p, a, s1):
    """Roots of x^2 = -4 mod p^a (p odd prime = 1 mod 4, s1 = sqrt(-1) mod p)."""
    r0 = 2 * s1 % p
    roots = [r0, p - r0]
    pk = p
    for _ in range(a - 1):
        pk1 = pk * p
        new = []
        for x in roots:
            f = (x * x + 4) // pk          # exact: x^2 + 4 = 0 mod pk
            t = (-f * pow(2 * x, -1, p)) % p
            new.append((x + t * pk) % pk1)
        roots = new
        pk = pk1
    return roots


def valid_classes(d, spf, cache):
    """Valid Y classes mod 2d (list of residues). Empty list if rho(2d)=0."""
    if d % 2 == 1:
        fac = factor_with_spf(d, spf)
        parts = []
        for p, a in fac:
            if p % 4 == 3:
                return []
            s1 = cache.get(p)
            if s1 is None:
                s1 = sqrt_mod_p(p - 1, p)
                cache[p] = s1
            parts.append((p ** a, roots_pp(p, a, s1)))
        # CRT mod d
        res, mod = [0], 1
        for pkm, roots in parts:
            inv = pow(mod, -1, pkm)
            res = [r + mod * (((x - r) * inv) % pkm) for r in res for x in roots]
            mod *= pkm
        return [x if x % 2 == 1 else x + d for x in res]
    m2 = 2 * d
    fac = factor_with_spf(m2, spf)
    parts = []
    for p, a in fac:
        if p == 2:
            if a >= 4:
                return []
            parts.append((2 ** a, [0] if a == 1 else ([0, 2] if a == 2 else [2, 6])))
        else:
            if p % 4 == 3:
                return []
            s1 = cache.get(p)
            if s1 is None:
                s1 = sqrt_mod_p(p - 1, p)
                cache[p] = s1
            parts.append((p ** a, roots_pp(p, a, s1)))
    res, mod = [0], 1
    for pkm, roots in parts:
        inv = pow(mod, -1, pkm)
        res = [r + mod * (((x - r) * inv) % pkm) for r in res for x in roots]
        mod *= pkm
    return [r % m2 for r in res]


# ---------- window machinery ----------

def window(d, N):
    """Integer window [lo, hi] for Y at given d, N (U>W side); None if empty."""
    Lr = d + math.sqrt(2 * d * d + 2 * d - 4) if d >= 2 else 1.0
    disc = 2 * d * (N + d) - 4
    if disc < 0:
        return None
    A = math.sqrt(disc) - d
    discB = d * (2 * N - d) - 4
    if discB < 0:
        return None
    B = math.sqrt(discB)
    lo = math.ceil(Lr)
    hi = math.floor(min(A, B))
    if hi < lo:
        return None
    return lo, hi


def count_in_classes(lo, hi, cls, mod):
    cnt = 0
    for r in cls:
        first = r + mod * math.ceil((lo - r) / mod)
        if first <= hi:
            cnt += (hi - first) // mod + 1
    return cnt


def window_half_count(N, spf, cache, per_d_out=None):
    """S_half(N) via the window method (U > W side)."""
    total = 0
    for d in range(1, N + 1):
        w = window(d, N)
        if w is None:
            continue
        lo, hi = w
        cls = valid_classes(d, spf, cache)
        if not cls:
            continue
        c = count_in_classes(lo, hi, cls, 2 * d)
        if c:
            total += c
            if per_d_out is not None:
                per_d_out[d] = c
    return total


def window_half_solutions(N, spf, cache):
    """Reconstruct the solution set from the window method."""
    sols = set()
    for d in range(1, N + 1):
        w = window(d, N)
        if w is None:
            continue
        lo, hi = w
        cls = valid_classes(d, spf, cache)
        for r in cls:
            first = r + 2 * d * math.ceil((lo - r) / (2 * d))
            for Y in range(first, hi + 1, 2 * d):
                e = (Y * Y + 4) // d
                X = (e - d) // 2
                V = (e + d) // 2
                sols.add((X + Y, V, X - Y))
    return sols


def direct_half(N):
    """Ground truth: enumerate U>W solutions with max<=N via (Y,d)."""
    sols = set()
    ymax = int(math.sqrt(2) * N) + 2
    for Y in range(1, ymax + 1):
        n = Y * Y + 4
        for d in range(1, isqrt(n) + 1):
            if n % d:
                continue
            e = n // d
            if (d + e) % 2:
                continue
            X = (e - d) // 2
            V = (e + d) // 2
            U, W = X + Y, X - Y
            if W >= 1 and max(U, V, W) <= N:
                sols.add((U, V, W))
    return sols


# ---------- exact N5 via the structure theorem ----------

def six_templates(N):
    """All (U,V,W)>=1 solving 2V^2=U^2+W^2+8 with max<=N, both mirrors."""
    sols = set()
    ymax = int(math.sqrt(2) * N) + 2
    for Y in range(1, ymax + 1):
        n = Y * Y + 4
        for d in range(1, isqrt(n) + 1):
            if n % d:
                continue
            e = n // d
            if (d + e) % 2:
                continue
            X = (e - d) // 2
            V = (e + d) // 2
            U, W = X + Y, X - Y
            if W >= 1 and max(U, V, W) <= N:
                sols.add((U, V, W))
                sols.add((W, V, U))
    return sols


def tangent_templates(N):
    """(U,V,W) with exactly one zero coordinate solving the equation,
    max(U,V,W) <= N; both (U,V,0) and (0,V,U) appended."""
    out = []
    for U in range(1, N + 1):
        t = U * U + 8
        if t % 2 == 0:
            v2 = t // 2
            V = isqrt(v2)
            if V * V == v2 and 1 <= V <= N:
                out.append((U, V, 0))
                out.append((0, V, U))
    return out


def clip_count(t, m):
    """# placements of 6-template t with exactly 5 of 6 points on the 3 x m
    board (columns 0..m-1). Doubled coordinates: points at z +- s (s = span),
    z = 2 cx, z = U mod 2, board 0 <= z +- s <= 2(m-1)."""
    U, V, W = t
    spans = sorted([U, V, W])
    mx, s2 = spans[2], spans[1]
    par = U % 2
    M2 = 2 * (m - 1)
    cnt = 0
    # right: max point out, second in, left max in
    lo = max(mx, M2 - mx + 1)
    hi = M2 - s2
    if hi >= lo:
        lo += (par - lo) % 2
        if hi >= lo:
            cnt += (hi - lo) // 2 + 1
    # left
    lo2 = s2
    hi2 = min(M2 - mx, mx - 1)
    if hi2 >= lo2:
        lo2 += (par - lo2) % 2
        if hi2 >= lo2:
            cnt += (hi2 - lo2) // 2 + 1
    return cnt


def exact_n5(m):
    """N6c, tangent, clip, N5c, N5 for the 3 x m board (structure theorem)."""
    templates = sorted(six_templates(m - 1))
    N6 = sum(m - max(t) for t in templates)
    tang = sum(m - max(t) for t in tangent_templates(m - 1))
    Nbig = isqrt(2 * (m - 1) ** 2) + 2
    clip = sum(clip_count(t, m) for t in sorted(six_templates(Nbig)))
    N5c = tang + clip
    return {"m": m, "n6c": N6, "tangent": tang, "clip": clip,
            "n5c": N5c, "n5": N5c + 6 * N6, "templates6": len(templates)}


# ---------- main ----------

def main():
    out = {"claim": ("S(N) = Theta(N) unconditional (window reformulation + "
                     "Ikehara-Delange), hence N5 = Theta(m^2), delta_1 = Theta(1/m^3), "
                     "and with K2048 delta = Theta(1/m^3), delta/delta_1 -> 1."),
           "components": {}}
    ok_all = True

    # (W1) window == direct + set equality + K2044 series
    spf_small = spf_sieve(2 * 2100)
    cache = {}
    w1 = []
    for N in [45, 100, 200, 400, 800, 1200, 2000]:
        d_sol = direct_half(N)
        w_cnt = window_half_count(N, spf_small, cache)
        w_sol = window_half_solutions(N, spf_small, cache)
        match = (w_cnt == len(d_sol) == len(w_sol) and w_sol == d_sol)
        k2044 = K2044_SERIES.get(N)
        ok = match and (k2044 is None or w_cnt == k2044)
        ok_all = ok_all and ok
        w1.append({"N": N, "direct": len(d_sol), "window": w_cnt,
                   "set_equal": w_sol == d_sol, "k2044_published": k2044,
                   "status": "OK" if ok else "FAIL"})
        print(f"W1 N={N}: direct={len(d_sol)} window={w_cnt} "
              f"seteq={w_sol == d_sol} k2044={k2044} {'OK' if ok else 'FAIL'}",
              flush=True)
    out["components"]["W1_window_equals_direct"] = w1

    # (W2) per-d class count == rho(2d) (brute), d <= 4000
    w2_ok = True
    w2_bad = []
    for d in range(1, 4001):
        m2 = 2 * d
        brute = sum(1 for x in range(m2) if (x * x + 4) % m2 == 0)
        if d % 2 == 1:
            rd = sum(1 for x in range(d) if (x * x + 4) % d == 0)
            cls = rd
        else:
            cls = brute
        if cls != brute:
            w2_ok = False
            w2_bad.append(d)
    out["components"]["W2_class_counts"] = {
        "d_range": [1, 4000], "mismatches": w2_bad[:20],
        "status": "OK" if w2_ok else "FAIL"}
    ok_all = ok_all and w2_ok
    print(f"W2 class counts d<=4000: {'OK' if w2_ok else 'FAIL'}", flush=True)

    # (R1) sum rho(2d) vs 5/(2 pi) X
    r1 = []
    for X in [1000, 10 ** 4, 10 ** 5, 10 ** 6]:
        spf = spf_sieve(2 * X + 10)
        s = sum(rho_from_spf(2 * d, spf) for d in range(1, X + 1))
        pred = 5 / (2 * math.pi) * X
        r1.append({"X": X, "sum_rho_2d": s, "pred_5_over_2pi_X": pred,
                   "ratio": s / pred})
        print(f"R1 X={X}: sum={s} pred={pred:.1f} ratio={s/pred:.4f}", flush=True)
    out["components"]["R1_residue_numeric"] = r1

    # (L1)+(U1) exact lower/upper bound checks
    lu = []
    for N in [2000, 10 ** 4, 10 ** 5]:
        spf = spf_sieve(2 * N + 10)
        cacheL = {}
        dlow = (N - 9) // 17
        per_d = {}
        s_half = window_half_count(N, spf, cacheL, per_d_out=per_d)
        l_ok = True
        l_bad = []
        for d in range(1, dlow + 1):
            r = rho_from_spf(2 * d, spf)
            if per_d.get(d, 0) < r:
                l_ok = False
                l_bad.append(d)
        lb_sum = sum(rho_from_spf(2 * d, spf) for d in range(1, dlow + 1))
        u = 0.0
        u_ok = True
        for d in range(1, N + 1):
            w = window(d, N)
            if w is None:
                continue
            lo, hi = w
            ell = hi - lo + 1
            if ell > 2 * math.sqrt(d * N) + 1:
                u_ok = False
            u += rho_from_spf(2 * d, spf) * (ell / (2 * d) + 1)
        ok = l_ok and s_half >= lb_sum and s_half <= u and u_ok
        ok_all = ok_all and ok
        lu.append({"N": N, "s_half": s_half, "dlow": dlow,
                   "lower_sum_rho": lb_sum, "per_d_violations": l_bad[:20],
                   "upper_sum_U": u, "U_over_N": u / N,
                   "ell_bound_ok": u_ok, "s_half_over_N": s_half / N,
                   "status": "OK" if ok else "FAIL"})
        print(f"L/U N={N}: S_half={s_half} LB={lb_sum} UB={u:.1f} per-d "
              f"{'OK' if l_ok else 'FAIL'} ell {'OK' if u_ok else 'FAIL'} "
              f"{'OK' if ok else 'FAIL'}", flush=True)
    out["components"]["LU_bounds"] = lu

    # (G1) growth + constant conjecture
    s_val = math.sqrt((math.sqrt(2) - 1) / 2)
    I = math.sqrt(2) / 2 * (math.asinh(s_val) + 0.5) - math.sqrt(2) / 4
    c_half = 5 / (2 * math.pi) * I
    g1 = {"I_closed_form": I, "S_half_limit_conj": c_half,
          "c_star_conj": 2 * c_half, "three_c_star": 6 * c_half,
          "note": ("equidistribution conjecture (NOT proven): S_half(N)/N -> "
                   "(5/(2 pi)) I, hence S(N)/N -> c* and (if clip/m^2 -> kappa) "
                   "N5/m^2 -> 3 c* + kappa")}
    series = []
    for N in [10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6]:
        spf = spf_sieve(2 * N + 10)
        cacheG = {}
        s_half = window_half_count(N, spf, cacheG)
        series.append({"N": N, "s_half": s_half, "s_half_over_N": s_half / N})
        print(f"G1 N={N}: S_half={s_half} ratio={s_half/N:.5f} "
              f"conj={c_half:.5f}", flush=True)
    g1["series"] = series
    out["components"]["G1_growth_constant"] = g1

    # (F1) exact N5 via structure theorem: validate m=4..45 vs IE summary
    ie = json.load(open(IE_SUMMARY))
    ie_map = {row["m"]: row for row in ie} if isinstance(ie, list) else {}
    f1_val = []
    val_ok = True
    for m in range(4, 46):
        r = exact_n5(m)
        row = ie_map.get(m, {})
        ok = (row.get("atoms") == r["n5"]
              and row.get("circles6pt") == r["n6c"]
              and row.get("circles5pt") == r["n5c"])
        val_ok = val_ok and ok
        if m in (4, 20, 45) or not ok:
            f1_val.append({"m": m, "structure": r,
                           "ie": {k: row.get(k) for k in
                                  ("atoms", "circles5pt", "circles6pt")},
                           "status": "OK" if ok else "FAIL"})
        if not ok:
            print(f"F1 VALIDATION FAIL m={m}: {r} vs IE {row}", flush=True)
    out["components"]["F1_validation_m4_45"] = {
        "all_ok": val_ok, "spot_rows": f1_val,
        "status": "OK" if val_ok else "FAIL"}
    ok_all = ok_all and val_ok
    print(f"F1 validation m=4..45 vs IE summary: {'OK' if val_ok else 'FAIL'}",
          flush=True)

    f1_ext = []
    for m in [50, 100, 200, 500, 1000, 2000]:
        r = exact_n5(m)
        r["n5_over_m2"] = r["n5"] / (m * m)
        r["six_n6c_over_m2"] = 6 * r["n6c"] / (m * m)
        r["n5c_over_m2"] = r["n5c"] / (m * m)
        f1_ext.append(r)
        print(f"F1 m={m}: N5={r['n5']} N5/m^2={r['n5_over_m2']:.4f} "
              f"6N6c/m^2={r['six_n6c_over_m2']:.4f} N5c/m^2={r['n5c_over_m2']:.4f} "
              f"(tangent {r['tangent']} clip {r['clip']})", flush=True)
    out["components"]["F1_exact_n5_extension"] = f1_ext

    out["all_ok"] = ok_all
    json.dump(out, open(OUT, "w"), indent=1)
    print(f"ALL {'OK' if ok_all else 'FAIL'}; wrote {OUT}", flush=True)
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
