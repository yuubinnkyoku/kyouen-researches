#!/usr/bin/env python3
"""
Prime-s family lower bound for the 3xm q=5 circle supply.

Even-Y family (Y=2t, d=2s, s | t^2+1, s <= sqrt(t^2+1)):
  X = (t^2+1)/s - s,  V = (t^2+1)/s + s,  U = X+2t,  W = X-2t.
Validity: W >= 1  <=>  t >= t_-(s)  where t^2+1 >= s^2+2st+s, i.e.
  t^2 - 2st - s^2 - s + 1 >= 0  <=>  t >= s + sqrt(2s^2+s-1).
Max span: U = max (U-V = 2(t-s) > 0 on the valid range).
U <= m-1  <=>  t <= t_+(s,m) = -s + sqrt(s(m-1+2s)-1).

For s = p prime = 1 mod 4, t^2 = -1 mod p has exactly 2 classes.
Per prime p <= m/100 the interval [t_-, t_*] (where U <= m/2) has
length >= p*(sqrt(m/(2p)) - 3.42 - 3/p) >= 3.05p, so each of the 2
classes contributes >= 2 templates with U <= m/2, each giving
>= m/2 six-point circles => >= 2m circles per prime =>
N6c(m) >= 2m * pi(m/100; 4, 1) = Omega(m^2 / log m)  (PNT in AP).

This script verifies, exactly and numerically:
 (1) formula correctness: W>=1 <=> t >= t_-(p); U<=cap <=> t <= t_*(p,cap);
     U = max(U,V,W) on the valid range; equation 2V^2=U^2+W^2+8 holds;
     distinct (p,t) give distinct (U,V,W).
 (2) catalog cross-check m=4..45: every prime-s family template with
     max <= m-1 appears in the catalog signature set with count exactly
     m - max (and there are none for m <= 45 -- first appearances recorded).
 (3) growth: prime-family contribution to N6c at m = 100..20000 vs
     m^2/log m; exact total N6c(m) via the complete parametrization for
     comparison; family fraction.
 (4) per-prime lemma numerics at m = 1000, 5000: every prime
     p = 1 mod 4, p <= m/100, has >= 2 valid t per class with U <= m/2.

Output: prime_family_verification.json
"""
import json
import math
import sys
from collections import Counter

CATALOG = sys.argv[1] if len(sys.argv) > 1 else "catalogs_q5_ext.json"
OUT = sys.argv[2] if len(sys.argv) > 2 else "prime_family_verification.json"


def isprime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def primes_1mod4(limit):
    return [p for p in range(5, limit + 1) if p % 4 == 1 and isprime(p)]


def t_minus(s):
    """Smallest integer t with W >= 1."""
    # t^2 - 2st - s^2 - s + 1 >= 0
    r = s + math.sqrt(2 * s * s + s - 1)
    t = math.ceil(r)
    while (t * t - 2 * s * t - s * s - s + 1) < 0:
        t += 1
    return t


def t_plus(s, cap):
    """Largest integer t with U <= cap (U = X+2t)."""
    # (t^2+1)/s - s + 2t <= cap  <=>  t^2 + 2st - s(cap+s) + 1 <= 0
    r = -s + math.sqrt(s * (cap + s) + s * s - 1)
    t = math.floor(r)
    while (t * t + 2 * s * t - s * (cap + s) + 1) > 0:
        t -= 1
    while (t + 1) ** 2 + 2 * s * (t + 1) - s * (cap + s) + 1 <= 0:
        t += 1
    return t


def template(p, t):
    k = (t * t + 1) // p
    X = k - p
    V = k + p
    U = X + 2 * t
    W = X - 2 * t
    return (U, V, W)


def family_templates(m, sprimes):
    """All (p, t) templates with max <= m-1, s = prime = 1 mod 4."""
    out = []
    for p in sprimes:
        if p > m:  # d = 2p <= ... no constraint needed here beyond t window
            pass
        tmax = t_plus(p, m - 1)
        tmin = t_minus(p)
        if tmax < tmin:
            continue
        # t^2 = -1 mod p: 2 classes; enumerate t in [tmin, tmax]
        for t in range(tmin, tmax + 1):
            if (t * t + 1) % p != 0:
                continue
            U, V, W = template(p, t)
            if W < 1:
                continue
            if max(U, V, W) > m - 1:
                continue
            out.append((p, t, U, V, W))
    return out


def all_solutions(N):
    """All (U,V,W) with U>W>=1, equation, max<=N (complete param)."""
    sols = set()
    ymax = math.ceil(math.sqrt(2) * N) + 2
    for Y in range(1, ymax + 1):
        n = Y * Y + 4
        for d in range(1, math.isqrt(n) + 1):
            if n % d != 0:
                continue
            e = n // d
            if (d + e) % 2 != 0:
                continue
            X = (e - d) // 2
            V = (e + d) // 2
            U = X + Y
            W = X - Y
            if W < 1 or U < 1:
                continue
            if max(U, V, W) > N:
                continue
            sols.add((U, V, W))
    return sols


def n6c_exact(m):
    """Exact N6c(m) = sum over solutions (both mirror sides) of (m - max)."""
    sols = all_solutions(m - 1)
    total = 0
    for (U, V, W) in sols:
        total += m - max(U, V, W)
        if U != W:  # mirror side (U<W) is a distinct signature
            total += m - max(W, V, U)
    return total


def main():
    out = {"components": {}}
    sprimes = primes_1mod4(40000)

    # (1) formula checks
    bad = []
    checked = 0
    for p in sprimes[:50]:
        for t in range(1, 8 * p):
            U, V, W = template(p, t)
            okW = (W >= 1)
            claimW = (t >= t_minus(p))
            if okW != claimW:
                bad.append([p, t, "W boundary", W, t_minus(p)])
            if (t * t + 1) % p != 0:
                continue
            checked += 1
            if 2 * V * V != U * U + W * W + 8:
                bad.append([p, t, "equation"])
            if W >= 1 and U <= V:
                bad.append([p, t, "U not max", U, V, W])
            cap = 10 ** 6
            okU = (U <= cap)
            claimU = (t <= t_plus(p, cap))
            if okU != claimU:
                bad.append([p, t, "U boundary"])
    # distinctness of (p,t) -> (U,V,W)
    seen = {}
    for p in sprimes[:50]:
        for t in range(1, 2000):
            if (t * t + 1) % p != 0:
                continue
            U, V, W = template(p, t)
            if (U, V, W) in seen and seen[(U, V, W)] != (p, t):
                bad.append([(p, t), "collision", seen[(U, V, W)]])
            seen[(U, V, W)] = (p, t)
    out["components"]["formulas"] = {
        "equation_checks": checked, "violations": bad[:10],
        "status": "OK" if not bad else "FAIL",
    }
    print(f"(1) formulas: {checked} equation checks, "
          f"{'OK' if not bad else 'FAIL ' + str(bad[:3])}")

    # (2) catalog cross-check m=4..45
    cat = json.load(open(CATALOG))["three_row_q5"]
    cat_bad = []
    first_app = {}
    for m in range(4, 46):
        fam = family_templates(m, [p for p in sprimes if p <= m])
        sig_count = Counter()
        for c in cat[str(m)]["circles"]:
            n = sum(len(r) for r in c)
            if n == 6:
                sig_count[(c[0][1] - c[0][0], c[1][1] - c[1][0],
                           c[2][1] - c[2][0])] += 1
        for (p, t, U, V, W) in fam:
            sig = (U, V, W)
            if sig not in sig_count:
                cat_bad.append([m, "missing sig", sig])
            elif sig_count[sig] != m - max(sig):
                cat_bad.append([m, "count mismatch", sig])
        if fam:
            first_app[m] = len(fam)
    out["components"]["catalog_cross_check"] = {
        "prime_s_family_sizes_m4_45": first_app,
        "violations": cat_bad[:10],
        "status": "OK" if not cat_bad else "FAIL",
    }
    print(f"(2) catalog m=4..45: prime-s family sizes {first_app}, "
          f"{'OK' if not cat_bad else 'FAIL ' + str(cat_bad[:3])}")

    # (3) growth numerics (exact N6c only up to m=2500: trial-division cost)
    growth = {}
    for m in [100, 200, 500, 1000, 2000, 2500, 5000, 10000, 20000]:
        fam = family_templates(m, [p for p in sprimes if p <= 2 * m])
        contrib = sum(m - max(U, V, W) for (p, t, U, V, W) in fam)
        n6c = n6c_exact(m) if m <= 2500 else None
        rec = {
            "prime_family_templates": len(fam),
            "prime_family_circles": contrib,
            "n6c_exact": n6c,
            "family_fraction": (contrib / n6c) if n6c else None,
            "circles_over_m2_over_logm": contrib / (m * m / math.log(m)),
        }
        growth[m] = rec
        frac_s = f" frac={rec['family_fraction']:.3f}" if n6c else ""
        print(f"(3) m={m}: fam templates={len(fam)} fam circles={contrib}"
              f" N6c={n6c}{frac_s} "
              f"contrib/(m^2/log m)={rec['circles_over_m2_over_logm']:.3f}")
    out["components"]["growth"] = growth

    # (4) per-prime lemma numerics
    lemma = {}
    for m in [1000, 5000]:
        fails = []
        npr = 0
        for p in [q for q in sprimes if q <= m // 100]:
            npr += 1
            tmin = t_minus(p)
            tstar = t_plus(p, m // 2)
            # count per residue class
            roots = [r for r in range(p) if (r * r + 1) % p == 0]
            perclass = []
            for r in roots:
                cnt = sum(1 for t in range(tmin, tstar + 1) if t % p == r)
                perclass.append(cnt)
            if len(roots) != 2 or min(perclass) < 2:
                fails.append([p, roots, perclass])
        lemma[m] = {"primes_le_m/100": npr, "violations": fails[:5],
                    "status": "OK" if not fails else "FAIL"}
        print(f"(4) m={m}: {npr} primes p<=m/100, "
              f"{'all >=2 per class' if not fails else 'FAIL ' + str(fails[:3])}")
    out["components"]["per_prime_lemma"] = lemma

    all_ok = (out["components"]["formulas"]["status"] == "OK"
              and out["components"]["catalog_cross_check"]["status"] == "OK"
              and all(v["status"] == "OK" for v in lemma.values()))
    out["all_ok"] = all_ok
    json.dump(out, open(OUT, "w"), indent=1)
    print("ALL OK" if all_ok else "SOME FAILURES")
    print(f"wrote {OUT}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
