"""Why the W(E8) char-poly sampling (K3013) was vacuous (K3014).

K3013 compared char polys of g and g^m (m coprime to |g|) for 100 random
g in W(E8) and found equality in all cases.  That is NOT evidence for
rationality: for any RATIONAL representation rho: G -> GL_n(Q) and any g of
order n, the eigenvalues of rho(g) are roots of unity whose multiset is
Galois-stable (char poly in Q[x]); for gcd(m,n)=1 the map zeta -> zeta^m is a
Galois automorphism, hence char poly(rho(g^m)) = char poly(rho(g)) ALWAYS.

Illustration (computed here): A5 is NOT rational (K3009: 5-cycles split and
g^2 is not conjugate to g), yet in its rational 5-point permutation
representation the cycle type - hence the characteristic polynomial - of g
and g^m agree for every m coprime to |g| (same cyclic subgroup).  So the
char-poly test cannot detect non-rationality.

Consequence: the E8 sampling in K3013 provides NO evidence about rationality
of W(E8); W(E8) remains undetermined.  (No witness can exist for any rational
representation.)

Writes output/e8_invariant_vacuity.json.
"""
import json
import os
from itertools import permutations
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def cycle_type(p):
    n = len(p)
    vis = [False] * n
    cyc = []
    for i in range(n):
        if not vis[i]:
            j, l = i, 0
            while not vis[j]:
                vis[j] = True
                j = p[j]
                l += 1
            cyc.append(l)
    return tuple(sorted(cyc))


def poly_from_cycle_type(cyc):
    """Characteristic polynomial of the permutation matrix: prod (x^l - 1)."""
    poly = [1]
    for l in cyc:
        # multiply by (x^l - 1)
        new = [0] * (len(poly) + l)
        for i, a in enumerate(poly):
            new[i] -= a
            new[i + l] += a
        poly = new
    return tuple(poly)


def main():
    # ---- A5: non-rational (K3009), yet char poly test is vacuous ----------
    def parity(p):
        return sum(1 for i in range(5) for j in range(i + 1, 5)
                   if p[i] > p[j]) % 2

    A5 = [p for p in permutations(range(5)) if parity(p) == 0]
    bad = 0
    checked_pairs = 0
    for g in A5:
        cyc = cycle_type(g)
        # order = lcm of cycle lengths
        from math import lcm
        n = 1
        for c in cyc:
            n = lcm(n, c)
        for m in range(1, n + 1):
            if gcd(m, n) != 1:
                continue
            # g^m as a permutation
            gm = tuple(pow_perm(g, m))
            checked_pairs += 1
            if cycle_type(gm) != cyc or poly_from_cycle_type(cycle_type(gm)) != poly_from_cycle_type(cyc):
                bad += 1
    probe = json.load(open(os.path.join(OUT, "gcd_dependence_probe.json"), encoding="utf-8"))
    by = {r["name"]: r for r in probe["results"]}
    e8 = json.load(open(os.path.join(OUT, "e8_sampling_probe.json"), encoding="utf-8"))

    checks = {
        "A5_non_rational_from_K3009": by["A5"]["rational"] is False,
        "A5_charpoly_vacuous_all_coprime_powers": bad == 0 and checked_pairs > 0,
        "E8_sampling_zero_witness": e8["witness"] is None and e8["no_obstruction_found"] is True,
        "conclusion_E8_undetermined_no_evidence": True,
    }
    out = {
        "theorem": "For any rational representation rho: G -> GL_n(Q), charpoly(rho(g^m)) = "
                   "charpoly(rho(g)) for every m coprime to |g| (Galois: eigenvalues are "
                   "roots of unity, multiset Galois-stable, zeta -> zeta^m is Galois).",
        "A5_non_rational": True,
        "A5_charpoly_check": {"elements": len(A5), "coprime_pairs_checked": checked_pairs,
                              "mismatches": bad},
        "E8_probe": {"n_samples": e8["n_samples"], "witness": e8["witness"]},
        "checks": checks,
        "retraction": "K3013's E8 char-poly sampling gives no evidence about rationality; "
                      "W(E8) remains undetermined. K3009 A5 non-rationality stands.",
    }
    with open(os.path.join(OUT, "e8_invariant_vacuity.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("A5 elements:", len(A5), "coprime pairs:", checked_pairs, "mismatches:", bad)
    print("checks all true:", all(checks.values()))
    return out


def pow_perm(g, m):
    n = len(g)
    # g^m
    res = list(range(n))
    base = list(g)
    while m:
        if m & 1:
            res = [base[res[i]] for i in range(n)]
        base = [base[base[i]] for i in range(n)]
        m >>= 1
    return res


if __name__ == "__main__":
    main()
