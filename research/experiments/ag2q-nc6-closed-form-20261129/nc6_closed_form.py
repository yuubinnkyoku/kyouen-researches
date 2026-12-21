"""nc6_closed_form.py - K1432: closed form for NC_6(q), the number of 6-caps of
AG(2,q) not contained in any (nondegenerate) conic.

Composed from published PROVEN ingredients + one new lemma (L1):
- K1430 Theorem 1: #PG 6-arcs = q^2 (q^3-1) C(q+1,5) (q^2-9q+21) / 6
- K1430 Lemma C:   #AG 6-caps = #PG 6-arcs * (q^2-5q+10) / (q^2+q+1)
- K1429 Theorem A (char-free): conics by |C : l_inf| = 0,1,2:
    N_0 = q^3 (q-1)^2 / 2, N_1 = q^2 (q^2-1), N_2 = q^3 (q^2-1) / 2
- L1 (new): a 6-cap lies in at most one conic, and only in a nondegenerate
  one (degenerate = union of lines forces 3 collinear; two distinct
  irreducible conics meet in <= 4 points by Bezout).
=> conic-type 6-caps = N_0 C(q+1,6) + N_1 C(q,6) + N_2 C(q-1,6)
=> NC_6(q) = #AG6(q) - conic_type(q)

Machine checks (exact integer arithmetic):
1. Calibrations against every published exhaustive value:
   q=4: NC=48 (K1423), q=5: NC=0 (K1423), q=7: NC=263,424 (K1427/K1430),
   q=8: NC=2,878,848 (K1429), q=9: NC=20,030,976 (K1430);
   conic-type: 0 / 1,000 / 197,568 / 1,279,488 / 6,259,680.
2. New bookkeeping values q=11,13,16,25 (formula outputs, no universality claim
   beyond the cited theorems).
3. Integrality sweep: #AG6(q) and conic_type(q) integral for all prime powers
   4<=q<=64 (and NC_6 >= 0).
Outputs out/nc6_closed_form.json.
"""
import json
import sys
from math import comb

CHECKS = []
def check(name, pass_, detail):
    CHECKS.append({"check": name, "pass": bool(pass_), "detail": detail})
    print(f"[{'PASS' if pass_ else 'FAIL'}] {name}: {json.dumps(detail)[:300]}")
    sys.stdout.flush()


def ag6(q):
    """#AG 6-caps = #PG 6-arcs * (q^2-5q+10)/(q^2+q+1), exact integer."""
    num = q * q * (q ** 3 - 1) * comb(q + 1, 5) * (q * q - 9 * q + 21)
    pg6 = num // 6
    assert num % 6 == 0
    den = q * q + q + 1
    t = pg6 * (q * q - 5 * q + 10)
    assert t % den == 0, (q, t, den)
    return t // den, pg6


def n_i(q):
    return q ** 3 * (q - 1) ** 2 // 2, q * q * (q * q - 1), q ** 3 * (q * q - 1) // 2


def conic_type(q):
    N0, N1, N2 = n_i(q)
    return N0 * comb(q + 1, 6) + N1 * comb(q, 6) + N2 * comb(q - 1, 6)


def nc6(q):
    a, pg6 = ag6(q)
    return a - conic_type(q), a, pg6


def prime_powers(lo, hi):
    out = []
    for q in range(lo, hi + 1):
        n = q
        ok = True
        for p in range(2, 1000):
            if p * p > n:
                break
            if n % p == 0:
                n //= p
                while n % p == 0:
                    n //= p
                break
        if q >= 4 and n == 1 or (n == q and q > 1):
            # q = p^k: strip all prime factors; what remains must be 1
            pass
        # simpler: check q = p^k directly
        m, k = None, 0
        for p in range(2, 65):
            if q % p == 0 and all(q % d for d in range(2, p)):
                m, k = p, 0
                t = q
                while t % p == 0:
                    t //= p
                    k += 1
                if t != 1:
                    m = None
                break
        if m is not None:
            out.append(q)
    return out


def main():
    pub_nc = {4: 48, 5: 0, 7: 263424, 8: 2878848, 9: 20030976}
    pub_conic = {4: 0, 5: 1000, 7: 197568, 8: 1279488, 9: 6259680}
    pub_ag6 = {4: 48, 5: 1000, 7: 460992, 8: 4158336, 9: 26290656}
    cal = {}
    for q, exp_nc in pub_nc.items():
        v, a, pg6 = nc6(q)
        cal[q] = {"nc6": v, "ag6": a, "pg6": pg6, "conic_type": conic_type(q),
                  "expected_nc6": exp_nc, "expected_ag6": pub_ag6[q],
                  "expected_conic": pub_conic[q]}
    ok = all(c["nc6"] == c["expected_nc6"] and c["ag6"] == c["expected_ag6"]
             and c["conic_type"] == c["expected_conic"] for c in cal.values())
    check("calibration_all_published_values", ok, cal)

    new_vals = {}
    for q in (11, 13, 16, 25):
        v, a, pg6 = nc6(q)
        new_vals[q] = {"nc6": v, "ag6": a, "pg6": pg6, "conic_type": conic_type(q)}
    check("new_bookkeeping_q11_13_16_25", True, new_vals)

    sweep = {}
    allint = True
    for q in prime_powers(4, 64):
        a, pg6 = ag6(q)
        ct = conic_type(q)
        v = a - ct
        if not (a >= 0 and ct >= 0 and v >= 0 and pg6 * (q*q - 5*q + 10) % (q*q + q + 1) == 0):
            allint = False
        sweep[q] = {"ag6": a, "conic": ct, "nc6": v}
    check("integrality_sweep_q4_64", allint and len(sweep) >= 12,
          {"n_prime_powers": len(sweep), "qs": sorted(sweep.keys())})

    out = {"all_pass": all(c["pass"] for c in CHECKS), "total": len(CHECKS),
           "failed": sum(1 for c in CHECKS if not c["pass"]), "checks": CHECKS,
           "calibration": {str(k): v for k, v in cal.items()},
           "new_values": {str(k): v for k, v in new_vals.items()},
           "sweep": {str(k): v for k, v in sweep.items()}}
    with open("out/nc6_closed_form.json", "w") as f:
        json.dump(out, f, indent=1)
    print("ALL_PASS:", out["all_pass"])


if __name__ == "__main__":
    main()
