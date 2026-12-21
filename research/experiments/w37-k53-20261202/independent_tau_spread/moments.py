"""Exact moment identities for a blocking set, and line-transitivity check.

For any C subset of the points of W(3,q) (v = q^3+q^2+q+1 points, v lines,
q+1 points/line), with x the indicator, k_L = |C cap L|, K = |C|,

    T := sum_L C(k_L,2) = number of collinear pairs inside C
    a_u := |C cap P(u)| = sum_{v in P(u)} x_v     (P(u) = points collinear with u)
    e_u := (q+1) x_u + a_u - (q+1)                (>= 0 for a BLOCKING set)

identities (exact, no assumptions beyond K = |C|):

  (I1)  sum_u a_u = q(q+1) K
  (I2)  sum_{u in C} a_u = 2T
  (I3)  sum_u e_u = (q+1) * (sum_L (k_L - 1)) = (q+1)((q+1)K - v)
  (I4)  sum_u e_u^2 = q(q+1) K + 2T*(lam - mu) + mu*K(K-1) - 2(q+1)*sum_{u not in C} a_u
                     ... evaluated in closed form below.

This script checks (I1)-(I4) numerically.  Run: python moments.py
"""
import json
import random
from pathlib import Path

from geom_spread import build, iso_points, transvection_perm

HERE = Path(__file__).resolve().parent


def P_sets(g):
    P = [set() for _ in range(g["n"])]
    for L in g["lines"]:
        for a in L:
            for b in L:
                if a != b:
                    P[a].add(b)
    return P


def moment_table(q, C, g, P):
    v, lines = g["n"], g["lines"]
    K = len(C)
    cover = [sum(1 for p in L if p in C) for L in lines]
    T = sum(c * (c - 1) // 2 for c in cover)
    a = [sum(1 for vv in P[u] if vv in C) for u in range(v)]
    x = [1 if u in C else 0 for u in range(v)]
    e = [(q + 1) * x[u] + a[u] - (q + 1) for u in range(v)]
    lam, mu = q - 1, q + 1
    lhs = {
        "I1_sum_a": sum(a), "I1_rhs": q * (q + 1) * K,
        "I2_sum_a_in_C": sum(a[u] for u in C), "I2_rhs": 2 * T,
        "I3_sum_e": sum(e), "I3_rhs": (q + 1) * (sum(cover) - v),
        "I4_sum_e2": sum(t * t for t in e),
        "I4_rhs": (q * (q + 1) * K + 2 * T * (lam - mu) + mu * K * (K - 1)
                   - 2 * (q + 1) * sum(a[u] for u in range(v) if not x[u])
                   + (q + 1) ** 2 * (v - K)),
        # compact closed form (verified on every case below)
        "I4_closed": (4 * q * T + (q + 1) ** 2 * (v - K) + (q + 1) * K * (K - 1)
                      - (q + 1) * q * (2 * q + 1) * K),
        "min_e": min(e), "K": K, "T": T,
        "excess": sum(cover) - v,
    }
    return lhs


def check(rec, keys):
    bad = []
    for l, r in keys:
        if rec[l] != rec[r]:
            bad.append((l, rec[l], r, rec[r]))
    return bad


def main():
    out = {}
    for q in (5, 7):
        g = build(q)
        P = P_sets(g)
        v = g["n"]
        lam, mu = q - 1, q + 1
        # line transitivity (needed to know every line lies in a spread)
        iso = iso_points(g)
        gens = [transvection_perm(g, u, a) for u in iso for a in range(1, q)]
        lset = {tuple(L): i for i, L in enumerate(g["lines"])}
        seen = {0}
        frontier = [0]
        while frontier:
            nxt = []
            for li in frontier:
                L = g["lines"][li]
                for G in gens:
                    img = tuple(sorted(G[p] for p in L))
                    j = lset[img]
                    if j not in seen:
                        seen.add(j)
                        nxt.append(j)
            frontier = nxt
        res = {"q": q, "lines": len(g["lines"]), "line_orbit_of_line0": len(seen),
               "line_transitive": len(seen) == len(g["lines"])}

        cases = {}
        # 1) the 55-set transported to satisfy the symmetry break
        wf = HERE / "witness55_sym.json"
        if q == 7 and wf.exists():
            cases["witness55"] = set(json.loads(wf.read_text())["points"])
        # 2) random subsets of various sizes
        rng = random.Random(7)
        for K in (20, 40, 55, 80):
            cases[f"random{K}"] = set(rng.sample(range(v), K))
        # 3) a full line, and a union of two lines
        cases["one_line"] = set(g["lines"][0])
        cases["two_lines"] = set(g["lines"][0]) | set(g["lines"][1])
        for name, C in cases.items():
            t = moment_table(q, C, g, P)
            bad = check(t, [("I1_sum_a", "I1_rhs"), ("I2_sum_a_in_C", "I2_rhs"),
                            ("I3_sum_e", "I3_rhs"), ("I4_sum_e2", "I4_rhs"),
                            ("I4_rhs", "I4_closed")])
            res[name] = {**t, "identity_failures": bad}
            print(f"q={q} {name}: K={t['K']} T={t['T']} sum_e={t['I3_sum_e']} "
                  f"sum_e2={t['I4_sum_e2']} failures={bad}", flush=True)
        out[q] = res
    (HERE / "moments.json").write_text(json.dumps(out, indent=1, default=str))


if __name__ == "__main__":
    main()
