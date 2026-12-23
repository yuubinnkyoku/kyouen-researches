"""gcd-type signature statistics for the small groups of K3009 (K3018).

K3009: "class(g^d) depends only on gcd(d, |g|)" <=> G rational.
K3017: for the non-rational W(H4) (exp 60) the class-map signature over
d=1..120 gives 18 types (tau(60)=12) and fails gcd(d,60)-dependence for 48 d.

Here we compute, for every small group of the K3009 probe (and W(H3)),
the class-map signature for d=1..exp(G):
    signature(d) = tuple over class representatives of class(g^d)
and record:
    n_classes, exp, tau(exp), n_distinct_signatures,
    n_failing_d (signature(d) != signature(gcd(d,exp))),
    gcd_type_holds (failure count == 0).
Rational groups (K3009: S_n, D_3,D_4,D_6, W(B2..4), W(D4)) should have
gcd_type_holds = True and n_distinct_signatures = tau(exp); non-rational
groups (A_n, D_5, D_7..D_12, W(H3)) should fail.

Writes output/gcd_signature_statistics.json.
"""
import json
import os
from itertools import permutations, product
from math import gcd, lcm

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def group_data(elems, mul, ident):
    """orders, conjugacy classes (brute force), exponent."""
    orders = {}
    for a in elems:
        cur, k = ident, 0
        while True:
            k += 1
            cur = mul(cur, a)
            if cur == ident:
                orders[a] = k
                break
    inv = {}
    for a in elems:
        cur = ident
        for _ in range(orders[a] - 1):
            cur = mul(cur, a)
        inv[a] = cur
    cl = {}
    ncls = 0
    for a in elems:
        if a in cl:
            continue
        for g in elems:
            cl[mul(mul(g, a), inv[g])] = ncls
        ncls += 1
    exp = 1
    for o in set(orders.values()):
        exp = lcm(exp, o)
    reps = []
    seen_cls = set()
    for a in elems:
        if cl[a] not in seen_cls:
            seen_cls.add(cl[a])
            reps.append(a)
    return orders, cl, reps, exp


def signature_stats(name, elems, mul, ident):
    orders, cl, reps, exp = group_data(elems, mul, ident)
    class_of = cl

    def gpow(a, k):
        res, base = ident, a
        while k:
            if k & 1:
                res = mul(res, base)
            base = mul(base, base)
            k >>= 1
        return res

    sigs = {}
    for d in range(1, exp + 1):
        sigs[d] = tuple(class_of[gpow(g, d)] for g in reps)
    distinct = len(set(sigs.values()))
    fail = [d for d in range(1, exp + 1)
            if sigs[d] != sigs[gcd(d, exp)]]
    tau = sum(1 for d in range(1, exp + 1) if exp % d == 0)
    return {
        "name": name, "order": len(elems), "n_classes": len(reps),
        "exp": exp, "tau_exp": tau, "n_distinct_signatures": distinct,
        "n_failing_d": len(fail), "failing_d_first": fail[:12],
        "gcd_type_holds": len(fail) == 0,
    }


# --- group constructors (as in gcd_dependence_probe.py) ---------------------

def perm_group(n):
    elems = list(permutations(range(n)))
    ident = tuple(range(n))

    def mul(a, b):
        return tuple(a[i] for i in b)

    return elems, mul, ident


def alt_group(n):
    def parity(p):
        return sum(1 for i in range(n) for j in range(i + 1, n)
                   if p[i] > p[j]) % 2

    elems = [p for p in permutations(range(n)) if parity(p) == 0]
    ident = tuple(range(n))

    def mul(a, b):
        return tuple(a[i] for i in b)

    return elems, mul, ident


def dihedral_perm(n):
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
        return (tuple(p[q[i]] for i in range(n)),
                tuple(t[i] * s[q[i]] for i in range(n)))

    return elems, mul, ident


def h3_group():
    # W(H3) = A5 x C2; represent as A5 permutations + a sign bit.
    def parity(p):
        return sum(1 for i in range(5) for j in range(i + 1, 5)
                   if p[i] > p[j]) % 2

    A5 = [p for p in permutations(range(5)) if parity(p) == 0]
    elems = [(p, e) for p in A5 for e in (0, 1)]
    ident = (tuple(range(5)), 0)

    def mul(a, b):
        p, ea = a
        q, eb = b
        return (tuple(p[q[i]] for i in range(5)), ea ^ eb)

    return elems, mul, ident


def main():
    out = {}
    for n in (2, 3, 4, 5, 6):
        e, m, i = perm_group(n)
        out["S%d" % n] = signature_stats("S%d" % n, e, m, i)
    for n in (3, 4, 5, 6):
        e, m, i = alt_group(n)
        out["A%d" % n] = signature_stats("A%d" % n, e, m, i)
    for n in range(3, 13):
        e, m, i = dihedral_perm(n)
        out["D%d" % n] = signature_stats("D%d" % n, e, m, i)
    for n in (2, 3, 4):
        e, m, i = signed_perm_group(n, even=False)
        out["W(B%d)" % n] = signature_stats("W(B%d)" % n, e, m, i)
    e, m, i = signed_perm_group(4, even=True)
    out["W(D4)"] = signature_stats("W(D4)", e, m, i)
    e, m, i = h3_group()
    out["W(H3)"] = signature_stats("W(H3)", e, m, i)

    rational_names = ["S%d" % n for n in range(2, 7)] + ["D3", "D4", "D6"] + \
                     ["W(B%d)" % n for n in (2, 3, 4)] + ["W(D4)"]
    nonrational_names = ["A%d" % n for n in (3, 4, 5, 6)] + \
                        ["D%d" % n for n in (5, 7, 8, 9, 10, 11, 12)] + ["W(H3)"]
    checks = {
        "rational_groups_gcd_type_holds": all(out[k]["gcd_type_holds"]
                                              for k in rational_names),
        "nonrational_groups_gcd_type_fails": all(not out[k]["gcd_type_holds"]
                                                 for k in nonrational_names),
        "rational_signature_count_equals_tau_exp": all(
            out[k]["n_distinct_signatures"] == out[k]["tau_exp"]
            for k in rational_names),
        "rational_failure_count_zero": all(out[k]["n_failing_d"] == 0
                                           for k in rational_names),
    }
    with open(os.path.join(OUT, "gcd_signature_statistics.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump({"groups": out, "checks": checks}, fh, indent=1, sort_keys=True)
        fh.write("\n")

    for k, v in out.items():
        print("%-7s ord=%-5d cls=%-2d exp=%-3d tau=%-2d sigs=%-2d fail=%-2d holds=%s" % (
            k, v["order"], v["n_classes"], v["exp"], v["tau_exp"],
            v["n_distinct_signatures"], v["n_failing_d"], v["gcd_type_holds"]))
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
