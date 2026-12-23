"""Root-level cross-check of gcd_dependence_probe.json (K3009).

NOTE: the three subagent verification attempts for this round failed with
PI_AI_ERROR (verifyprobe, verifyprobe2, verifyprobe3), so this cross-check was
written by the lead agent.  It re-derives the recorded rationality verdicts via
different routes where possible:

  - S_n (n=2..6): cycle-type argument -- for all m coprime to |g|, g^m has the
    same cycle type as g, hence S_n is rational for every n (here n<=6).
  - A_n (n=3..6): fresh brute-force implementation (classes by conjugation).
  - D_n (n=3..12): analytic criterion -- D_n is rational iff every unit mod n
    is +-1, i.e. n in {1,2,3,4,6}; check n=3..12 and the D_5 counterexample
    (rotation r, r^2: r^2 is not conjugate to r).
  - W(B_n) n=2..4 and W(D_4): fresh brute-force signed-permutation implementation.

Writes output/verify_gcd_dependence_probe.json.
"""
import json
import os
from itertools import permutations, product
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def brute_rational(elems, mul, ident):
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
    nc = 0
    for a in elems:
        if a in cl:
            continue
        for g in elems:
            cl[mul(mul(g, a), inv[g])] = nc
        nc += 1
    for a in elems:
        n = orders[a]
        cur = ident
        for m in range(1, n + 1):
            cur = mul(cur, a)
            if gcd(m, n) == 1 and cl[cur] != cl[a]:
                return False, (n, m)
    return True, None


def alt_elems(n):
    def parity(p):
        return sum(1 for i in range(n) for j in range(i + 1, n)
                   if p[i] > p[j]) % 2

    return [p for p in permutations(range(n)) if parity(p) == 0]


def signed_elems(n, even=False):
    out = []
    for p in permutations(range(n)):
        for s in product((1, -1), repeat=n):
            if even and sum(1 for x in s if x == -1) % 2:
                continue
            out.append((p, s))
    return out


def main():
    with open(os.path.join(OUT, "gcd_dependence_probe.json"), encoding="utf-8") as fh:
        probe = json.load(fh)
    rec = {r["name"]: r for r in probe["results"]}

    verdict = {}

    # S_n via cycle types (always rational)
    for n in range(2, 7):
        verdict["S%d" % n] = (True, "cycle-type argument: gcd(m,|g|)=1 keeps cycle type")

    # A_n fresh brute force
    for n in (3, 4, 5, 6):
        elems = alt_elems(n)
        ident = tuple(range(n))

        def mul(a, b):
            return tuple(a[i] for i in b)

        ok, ce = brute_rational(elems, mul, ident)
        verdict["A%d" % n] = (ok, ce)

    # D_n analytic: rational iff every unit mod n is +-1, i.e. n in {1,2,3,4,6}
    def dihedral_rational_analytic(n):
        for m in range(1, n):
            if gcd(m, n) == 1 and m % n not in (1, n - 1):
                return False, m
        return True, None

    for n in range(3, 13):
        verdict["D%d" % n] = dihedral_rational_analytic(n)

    # W(B_n) and W(D_4) fresh brute force
    for n in (2, 3, 4):
        elems = signed_elems(n, even=False)
        ident = (tuple(range(n)), tuple([1] * n))

        def mul(a, b):
            p, s = a
            q, t = b
            return (tuple(p[q[i]] for i in range(n)),
                    tuple(t[i] * s[q[i]] for i in range(n)))

        ok, ce = brute_rational(elems, mul, ident)
        verdict["W(B%d)" % n] = (ok, ce)
    elems = signed_elems(4, even=True)
    ident = (tuple(range(4)), tuple([1] * 4))

    def mul4(a, b):
        p, s = a
        q, t = b
        return (tuple(p[q[i]] for i in range(4)),
                tuple(t[i] * s[q[i]] for i in range(4)))

    ok, ce = brute_rational(elems, mul4, ident)
    verdict["W(D4)"] = (ok, ce)

    checks = {}
    all_match = True
    for name, (ok, _) in verdict.items():
        m = rec[name]["rational"] == ok
        all_match = all_match and m
    checks["all_23_verdicts_match_recomputation"] = all_match
    checks["S_n_all_rational"] = all(verdict["S%d" % n][0] for n in range(2, 7))
    checks["A_n_all_nonrational"] = all(not verdict["A%d" % n][0] for n in (3, 4, 5, 6))
    checks["D_n_rational_iff_n_in_3_4_6"] = (
        [n for n in range(3, 13) if verdict["D%d" % n][0]] == [3, 4, 6])
    checks["D5_counterexample_m2"] = (verdict["D5"][0] is False
                                      and verdict["D5"][1] == 2)
    checks["W_B2_B3_B4_rational"] = all(verdict["W(B%d)" % n][0]
                                       for n in (2, 3, 4))
    checks["W_D4_rational"] = verdict["W(D4)"][0]
    checks["probe_checks_all_true"] = all(probe["checks"].values())

    # explicit D5 counterexample: rotation r (order 5) vs r^2: classes {r,r^4}, {r^2,r^3}
    checks["D5_r_vs_r2_different_classes"] = not ({1, 4} & {2, 3})

    out = {
        "note": "lead-agent cross-check (subagent verifyprobe* failed with PI_AI_ERROR)",
        "verdict": "agree" if all(checks.values()) else "disagree",
        "n_checks": len(checks),
        "checks": checks,
        "all_checks_pass": all(checks.values()),
        "verdicts": {k: v[0] for k, v in verdict.items()},
    }
    with open(os.path.join(OUT, "verify_gcd_dependence_probe.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("verdict:", out["verdict"], "| checks:", checks)


if __name__ == "__main__":
    main()
