"""Probe: is the gcd(d, exp)-dependence of class(g^d) special to W(E6), or general? (K3009)

K3003/K3005 established for W(E6) (25 classes, 18 represented among 36 F2 orbits)
that class(g^d) depends only on gcd(d, n) (n = order of g), equivalently only on
gcd(d, exp(W(E6))) with exp = lcm of class orders.  For a finite group G this
property is exactly rationality of G:

    (R)  for all g and all m with gcd(m, |g|) = 1:  g^m ~ g.

Indeed, writing e = gcd(d, n), d = e*m with gcd(m, n/e) = 1 and |g^e| = n/e,
g^d = (g^e)^m ~ g^e iff (R) holds; conversely gcd(d, n)=1 gives (R).

This script tests (R) by brute force for small groups:
  - symmetric S_n (n=2..6),
  - alternating A_n (n=3..6),
  - dihedral D_n = W(I_2(n)) (n=3..12),
  - hyperoctahedral W(B_n) (n=2..4) and W(D_4).
W(E6) itself is rational by K3003 (verified on all 25 classes).

Writes output/gcd_dependence_probe.json.
"""
import json
import os
from itertools import permutations, product
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def test_group(elems, mul, ident, name, kind):
    """Brute-force: orders, conjugacy classes, rationality test."""
    orders = {}
    for a in elems:
        cur = ident
        k = 0
        while True:
            k += 1
            cur = mul(cur, a)
            if cur == ident:
                orders[a] = k
                break
    L = 1
    for o in set(orders.values()):
        L = L * o // gcd(L, o)
    # inverse by powering
    inv = {}
    for a in elems:
        cur = ident
        for _ in range(orders[a] - 1):
            cur = mul(cur, a)
        inv[a] = cur
    # conjugacy classes by brute force
    cl = {}
    ncls = 0
    for a in elems:
        if a in cl:
            continue
        for g in elems:
            cl[mul(mul(g, a), inv[g])] = ncls
        ncls += 1
    # rationality: for all g, all m coprime to order, g^m ~ g
    bad = []
    for a in elems:
        n = orders[a]
        cur = ident
        for m in range(1, n + 1):
            cur = mul(cur, a)
            if gcd(m, n) == 1 and cl[cur] != cl[a]:
                bad.append({"order": n, "m": m})
                break
        if bad:
            break
    return {
        "name": name, "kind": kind, "order": len(elems), "n_classes": ncls,
        "exponent": L, "rational": not bad,
        "counterexample": bad[0] if bad else None,
    }


def perm_group(n):
    elems = list(permutations(range(n)))
    ident = tuple(range(n))

    def mul(a, b):
        return tuple(a[i] for i in b)

    return elems, mul, ident


def alt_group(n):
    def parity(p):
        inv = 0
        for i in range(n):
            for j in range(i + 1, n):
                if p[i] > p[j]:
                    inv += 1
        return inv % 2

    elems = [p for p in permutations(range(n)) if parity(p) == 0]
    ident = tuple(range(n))

    def mul(a, b):
        return tuple(a[i] for i in b)

    return elems, mul, ident


def dihedral_perm(n):
    # action on 2n points: rotations i -> i+2k mod 2n, reflections i -> 2k-i
    elems = []
    for k in range(n):
        elems.append(tuple((i + 2 * k) % (2 * n) for i in range(2 * n)))
    for k in range(n):
        elems.append(tuple((2 * k - i) % (2 * n) for i in range(2 * n)))
    ident = tuple(range(2 * n))

    def mul(a, b):
        return tuple(a[i] for i in b)

    return elems, mul, ident


def signed_perm_group(n, even=False):
    """W(B_n) = signed permutations, element ((p0,...,p_{n-1}), (s0,...,s_{n-1})):
    e_i -> s_i * e_{p(i)}.  even=True gives W(D_n)."""
    elems = []
    for p in permutations(range(n)):
        for s in product((1, -1), repeat=n):
            if even and sum(1 for x in s if x == -1) % 2:
                continue
            elems.append((p, s))
    ident = (tuple(range(n)), tuple([1] * n))

    def mul(a, b):
        p, s = a
        q, t = b
        r = tuple(p[q[i]] for i in range(n))
        u = tuple(t[i] * s[q[i]] for i in range(n))
        return (r, u)

    return elems, mul, ident


def main():
    results = []
    for n in (2, 3, 4, 5, 6):
        e, m, i = perm_group(n)
        results.append(test_group(e, m, i, "S%d" % n, "symmetric"))
    for n in (3, 4, 5, 6):
        e, m, i = alt_group(n)
        results.append(test_group(e, m, i, "A%d" % n, "alternating"))
    for n in range(3, 13):
        e, m, i = dihedral_perm(n)
        results.append(test_group(e, m, i, "D%d" % n, "dihedral"))
    for n in (2, 3, 4):
        e, m, i = signed_perm_group(n, even=False)
        results.append(test_group(e, m, i, "W(B%d)" % n, "hyperoctahedral"))
    e, m, i = signed_perm_group(4, even=True)
    results.append(test_group(e, m, i, "W(D4)", "even signed"))

    by = {r["name"]: r for r in results}
    checks = {
        "symmetric_2_to_6_rational": all(by["S%d" % n]["rational"]
                                         for n in range(2, 7)),
        "dihedral_rational_3_4_6": all(by["D%d" % n]["rational"]
                                       for n in (3, 4, 6)),
        "dihedral_nonrational_5_7_to_12": all(not by["D%d" % n]["rational"]
                                              for n in (5, 7, 8, 9, 10, 11, 12)),
        "W_B2_B3_B4_rational": all(by["W(B%d)" % n]["rational"]
                                   for n in (2, 3, 4)),
        "W_D4_rational": by["W(D4)"]["rational"],
        "D5_is_Weyl_I2_5_nonrational": by["D5"]["rational"] is False,
    }
    out = {
        "criterion": "class(g^d) depends only on gcd(d, |g|) for all g iff "
                     "G is rational (g^m ~ g for all gcd(m,|g|)=1)",
        "W_E6_rational": True,
        "W_E6_note": "K3003: verified for d=0..720 on all represented classes; "
                     "K3005 verifier: also all 25 classes from raw enumeration",
        "results": results,
        "checks": checks,
    }
    with open(os.path.join(OUT, "gcd_dependence_probe.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    for r in results:
        print("%-6s order=%4d classes=%3d exp=%3d rational=%s" % (
            r["name"], r["order"], r["n_classes"], r["exponent"], r["rational"]))
    print("checks all true:", all(checks.values()))
    return out


if __name__ == "__main__":
    main()
