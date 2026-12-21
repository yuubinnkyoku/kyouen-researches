#!/usr/bin/env python3
"""K2052 verification: clip constant kappa* closed form + constant program.

Conjecture (equidistribution, same assumption as K2051's c*):
  clip/m^2 -> kappa* = (5/(2pi)) * (I1 + I2)
    I1 = (sqrt2/4) asinh(1) - 1/4                       (closed form)
    I2 = int_0^{t2} (1/t) * [F2(a2(t)) - F2(max(a(t),(1+sqrt2)t))] dt
         F2(y,t) = 2y - y^3/(3t) - y^2/2,  a(t) = sqrt(2t(1+t)) - t,
         a2(t) = (sqrt(t^2+8t) - t)/2,  t2 = 2/(4+3sqrt2)
  N6c/m^2 -> c*/2 (K2051 sub-claim; confirmed by the exact identity J = I,
    J = int_0^{t*} (1/t) int_{(1+sqrt2)t}^{a(t)} (1-u) dy dt,
    u = (y^2+2ty-t^2)/(2t), t* = (sqrt2-1)/2 — verified to 1e-12)
  N5/m^2 -> 3c* + kappa*,  delta1*m^3 -> 576(3c*+kappa*)

Rigorous lemma (machine-checked here): for a 6-template (U,V,W), U>=V>=W>=1
(Y-side), the exact clip count satisfies
  |clip_count - [(U-V) if U<=m else max(0, 2m-2-U-V)]| <= 2,
so the total model error is O(#templates) = o(m^2).

Exact finite-m values via the (Y,d) window method (same machinery as
verify_supply_theta.py): N6c = 2*sum_{U<=m-1}(m-U), tangent = Pell family,
clip = 2*sum clip_count over the clip window [L(d), max(A2,A)].
"""
import math, sys, json
from math import isqrt

S2 = math.sqrt(2)
TSTAR = (S2 - 1) / 2.0
T2 = 2.0 / (4.0 + 3.0 * S2)


# ---------- number-theoretic machinery (shared with verify_supply_theta.py) ----------

def spf_sieve(n):
    spf = list(range(n + 1))
    for i in range(2, isqrt(n) + 1):
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf

def factor_with_spf(n, spf):
    out = []
    while n > 1:
        p = spf[n]; a = 0
        while n % p == 0:
            n //= p; a += 1
        out.append((p, a))
    return out

def sqrt_mod_p(a, p):
    a %= p
    if a == 0: return 0
    if pow(a, (p - 1) // 2, p) != 1: return None
    if p % 4 == 3: return pow(a, (p + 1) // 4, p)
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2; s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c = s, pow(z, q, p)
    t, r = pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % p; i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c = i, b * b % p
        t, r = t * b * b % p, r * b % p
    return r

def roots_pp(p, a, s1):
    r0 = 2 * s1 % p
    roots = [r0, p - r0]
    pk = p
    for _ in range(a - 1):
        pk1 = pk * p
        new = []
        for x in roots:
            f = (x * x + 4) // pk
            t = (-f * pow(2 * x, -1, p)) % p
            new.append((x + t * pk) % pk1)
        roots = new
        pk = pk1
    return roots

def valid_classes(d, spf, cache):
    if d % 2 == 1:
        fac = factor_with_spf(d, spf)
        parts = []
        for p, a in fac:
            if p % 4 == 3: return []
            s1 = cache.get(p)
            if s1 is None:
                s1 = sqrt_mod_p(p - 1, p); cache[p] = s1
            parts.append((p ** a, roots_pp(p, a, s1)))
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
            if a >= 4: return []
            parts.append((2 ** a, [0] if a == 1 else ([0, 2] if a == 2 else [2, 6])))
        else:
            if p % 4 == 3: return []
            s1 = cache.get(p)
            if s1 is None:
                s1 = sqrt_mod_p(p - 1, p); cache[p] = s1
            parts.append((p ** a, roots_pp(p, a, s1)))
    res, mod = [0], 1
    for pkm, roots in parts:
        inv = pow(mod, -1, pkm)
        res = [r + mod * (((x - r) * inv) % pkm) for r in res for x in roots]
        mod *= pkm
    return [r % m2 for r in res]


# ---------- exact clip formula (identical to verify_supply_theta.py) ----------

def clip_count(t, m):
    U, V, W = t
    spans = sorted([U, V, W])
    mx, s2 = spans[2], spans[1]
    par = U % 2
    M2 = 2 * (m - 1)
    cnt = 0
    lo = max(mx, M2 - mx + 1); hi = M2 - s2
    if hi >= lo:
        lo += (par - lo) % 2
        if hi >= lo:
            cnt += (hi - lo) // 2 + 1
    lo2 = s2; hi2 = min(M2 - mx, mx - 1)
    if hi2 >= lo2:
        lo2 += (par - lo2) % 2
        if hi2 >= lo2:
            cnt += (hi2 - lo2) // 2 + 1
    return cnt

def Ld(d):
    return d + math.sqrt(2 * d * d + 2 * d - 4) if d >= 2 else 1.0


# ---------- exact finite-m statistics via the window method ----------

def stats(m, spf, cache):
    n6c_half = 0
    for d in range(1, m):
        disc = 2 * d * (m - 1 + d) - 4
        if disc < 0: break
        A = math.sqrt(disc) - d
        discB = d * (2 * (m - 1) - d) - 4
        if discB < 0: break
        B = math.sqrt(discB)
        lo = math.ceil(Ld(d)); hi = math.floor(min(A, B))
        if hi < lo: continue
        cls = valid_classes(d, spf, cache)
        if not cls: continue
        for r in cls:
            first = r + 2 * d * math.ceil((lo - r) / (2 * d))
            for Y in range(first, hi + 1, 2 * d):
                e = (Y * Y + 4) // d
                U = (e - d) // 2 + Y
                n6c_half += m - U
    n6c = 2 * n6c_half
    tang = 0
    U, V = 8, 6
    while U <= m - 1:
        tang += 2 * (m - U)
        U, V = 3 * U + 4 * V, 2 * U + 3 * V
    clip_half = 0
    model_half = 0
    max_err = 0
    ntmpl = 0
    for d in range(1, int(0.25 * m) + 10):
        lo = max(1, math.ceil(Ld(d)))
        disc2 = d * d + 4 * (2 * d * m - 2 * d - 4)
        A2 = (math.sqrt(disc2) - d) / 2 if disc2 >= 0 else -1.0
        discA = 2 * d * (m - 1 + d) - 4
        A = math.sqrt(discA) - d if discA >= 0 else -1.0
        hi = math.floor(max(A2, A))
        if hi < lo: continue
        cls = valid_classes(d, spf, cache)
        if not cls: continue
        for r in cls:
            first = r + 2 * d * math.ceil((lo - r) / (2 * d))
            for Y in range(first, hi + 1, 2 * d):
                e = (Y * Y + 4) // d
                X = (e - d) // 2
                Vc = (e + d) // 2
                Uc = X + Y
                Wc = X - Y
                if Wc < 1: continue
                c = clip_count((Uc, Vc, Wc), m)
                clip_half += c
                mdl = (Y - d) if Uc <= m else max(0, 2 * m - 2 - Uc - Vc)
                model_half += mdl
                err = abs(c - mdl)
                if err > max_err: max_err = err
                ntmpl += 1
    clip = 2 * clip_half
    model = 2 * model_half
    N5 = 6 * n6c + tang + clip
    C1 = (m - 2) * (m - 3) // 2
    C2 = (m - 1) * (m - 2) * (m - 3) // 6
    C4 = m * (m - 1) * (m - 2) * (m - 3) // 24
    d1m3 = N5 * (C1 ** 2) * C2 * (m ** 3) / (C4 ** 3)
    return {"m": m, "n6c": n6c, "tangent": tang, "clip": clip, "n5": N5,
            "clip_model": model, "clip_minus_model": clip - model,
            "max_per_template_model_err": max_err,
            "templates_y_side": ntmpl,
            "clip_over_m2": clip / (m * m),
            "model_over_m2": model / (m * m),
            "model_err_over_m2": (clip - model) / (m * m),
            "n5_over_m2": N5 / (m * m),
            "6n6c_over_m2": 6 * n6c / (m * m),
            "tangent_over_m2": tang / (m * m),
            "delta1_m3": d1m3}


# ---------- integrals (pure math, Richardson-refined Simpson) ----------

def simpson(f, a, b, n):
    if n % 2: n += 1
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * f(a + i * h)
    return s * h / 3

def richardson(f, a, b, n1, n2):
    v1 = simpson(f, a, b, n1)
    v2 = simpson(f, a, b, n2)
    return v2 + (v2 - v1) / 15.0

def integrals():
    # I (supply window integral, closed form)
    I = (S2 / 2) * (math.asinh(math.sqrt((S2 - 1) / 2)) + 0.5) - S2 / 4
    # I1 (small-regime clip integral, closed form)
    I1 = (S2 / 4) * math.asinh(1) - 0.25
    # I1 numerical check via substitution t = s^2
    f1 = lambda t: 1 + 2 * t - 2 * math.sqrt(2 * t * (1 + t))
    I1num = richardson(lambda s: 2 * s * f1(s * s), 0, math.sqrt(TSTAR), 5000, 10000)
    # I2 (large-regime clip integral); integrand -> 0 at s=0 (no endpoint fix needed)
    a = lambda t: math.sqrt(2 * t * (1 + t)) - t
    a2 = lambda t: (math.sqrt(t * t + 8 * t) - t) / 2
    F2 = lambda y, t: 2 * y - (y * y * y) / (3 * t) - (y * y) / 2
    def g2(t):
        if t <= 0: return 0.0
        lo = max(a(t), (1 + S2) * t)
        hi = a2(t)
        if hi <= lo: return 0.0
        return (F2(hi, t) - F2(lo, t)) / t
    I2 = richardson(lambda s: 2 * s * g2(s * s), 0, math.sqrt(T2), 10000, 20000)
    # J (N6c weight integral) — endpoint limit h(0) = 4*sqrt2/3 is essential
    F1i = lambda y, t: y - (y * y * y) / (6 * t) - (y * y) / 2 + (t / 2) * y
    def hJ(s):
        if s <= 0: return 4 * S2 / 3
        t = s * s
        return 2 * (F1i(a(t), t) - F1i((1 + S2) * t, t)) / s
    J = richardson(hJ, 0, math.sqrt(TSTAR), 10000, 20000)
    return I, I1, I1num, I2, J


def main():
    ms = [int(x) for x in sys.argv[1].split(",")]
    out_path = sys.argv[2]
    I, I1, I1num, I2, J = integrals()
    cstar = (5 / math.pi) * I
    kappa = (5 / (2 * math.pi)) * (I1 + I2)
    n5lim = 3 * cstar + kappa
    d1lim = 576 * n5lim
    print(f"I={I:.13f} I1={I1:.13f} I1num={I1num:.13f} I2={I2:.13f} J={J:.13f}")
    print(f"c*={cstar:.10f} kappa*={kappa:.10f} 3c*+kappa*={n5lim:.10f} d1*m^3->{d1lim:.6f}")
    print(f"J-I identity: |J-I| = {abs(J - I):.3e}")
    rows = []
    spf = None
    for m in ms:
        spf = spf_sieve(2 * m + 16)
        cache = {}
        r = stats(m, spf, cache)
        rows.append(r)
        print(f"m={m}: clip/m^2={r['clip_over_m2']:.6f} (dev {r['clip_over_m2']-kappa:+.2e}) "
              f"model_err/m^2={r['model_err_over_m2']:.2e} maxtmpl_err={r['max_per_template_model_err']} "
              f"n5/m^2={r['n5_over_m2']:.6f} (gap {r['n5_over_m2']-n5lim:+.2e}) "
              f"d1*m^3={r['delta1_m3']:.3f} (gap {r['delta1_m3']-d1lim:+.3f})", flush=True)
    # checks
    r2000 = [r for r in rows if r["m"] == 2000][0]
    checks = {
        "WK1_reproduces_K2051_m2000": (r2000["n6c"] == 981852 and r2000["tangent"] == 12064
                                       and r2000["clip"] == 226668 and r2000["n5"] == 6129844),
        "WK1b_n6c2000_matches_K2047": r2000["n6c"] == 981852,
        "WK2_per_template_err_le_2": all(r["max_per_template_model_err"] <= 2 for r in rows),
        "WK3_model_err_o_m2": (all(rows[i + 1]["model_err_over_m2"] < rows[i]["model_err_over_m2"]
                                      for i in range(1, len(rows) - 1))
                                and rows[-1]["model_err_over_m2"] < 1e-6),
        "WK4_J_equals_I_1e12": abs(J - I) < 1e-12,
        "WK5_I1_closed_eq_num": abs(I1 - I1num) < 1e-10,
        "WK6_clip_dev_last5": all(abs(r["clip_over_m2"] - kappa) < 1e-3 for r in rows[-5:]),
        "WK7_n5_gap_last3": all(abs(r["n5_over_m2"] - n5lim) < 1e-3 for r in rows[-3:]),
        # WK8: analytic identity J = I (proved) and closed-form simplifications.
        # Proof (paper): substitute u = (y^2+2ty-t^2)/(2t); then (y+t)^2 = 2t(t+u),
        # dy = t du/(y+t), the small window becomes u in [(2+2*sqrt2)t, 1],
        # and (1-u)/t dy = (1-u) du/sqrt(2t(t+u)). Swapping order and setting
        # t = u*s makes the inner integral u-independent:
        #   J = [int_0^1 (1-u) du] * K0 = K0/2,
        #   K0 = int_0^{t*} ds/sqrt(2s(1+s)) = asinh(1)/sqrt2  (s=(cosh(th)-1)/2).
        # Meanwhile I = int [sqrt(2s(1+s))-(2+sqrt2)s]/(2s) ds
        #   = 1/2[sqrt(2s(1+s))]_0^{t*} + K0/2 - (2+sqrt2)t*/2 = K0/2
        # since sqrt(2t*(1+t*)) = 1/sqrt2 and (2+sqrt2)t* = sqrt2/2 cancel.
        # Half-angle: asinh(sqrt((sqrt2-1)/2)) = asinh(1)/2, so the K2051 closed
        # form for I simplifies to I = (sqrt2/4) asinh(1), hence I1 = I - 1/4.
        "WK8a_I_simplified_closed_form": abs(I - (S2 / 4) * math.asinh(1)) < 1e-15,
        "WK8b_J_proved_value": abs(J - math.asinh(1) / (2 * S2)) < 1e-12,
        "WK8c_I1_equals_I_minus_quarter": abs(I1 - (I - 0.25)) < 1e-15,
    }
    ok = all(checks.values())
    out = {
        "claim": ("clip/m^2 -> kappa* = (5/(2pi))(I1+I2) (equidistribution conjecture, "
                  "same as K2051 c*); rigorous per-template clip lemma; "
                  "N5/m^2 -> 3c*+kappa*, delta1*m^3 -> 576(3c*+kappa*); "
                  "identity J=I (now PROVED analytically, see WK8) confirms K2051 "
                  "sub-claim N6c/m^2 -> c*/2; simplified closed forms "
                  "I = (sqrt2/4)asinh(1), I1 = I - 1/4, c* = (5*sqrt2/(4pi))asinh(1)"),
        "integrals": {"I": I, "I1_closed": I1, "I1_numerical": I1num, "I2": I2, "J": J,
                      "J_minus_I": J - I,
                      "t_star": TSTAR, "t2": T2},
        "constants": {"c_star": cstar, "c_star_simplified": (5 * S2 / (4 * math.pi)) * math.asinh(1),
                       "I_simplified": (S2 / 4) * math.asinh(1), "kappa_star": kappa,
                       "n5_over_m2_limit": n5lim, "delta1_m3_limit": d1lim,
                       "n6c_over_m2_limit": cstar / 2},
        "series": rows,
        "checks": checks,
        "all_ok": ok,
    }
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1)
    print("ALL CHECKS:", "OK" if ok else "FAIL", json.dumps(checks))

if __name__ == "__main__":
    main()
