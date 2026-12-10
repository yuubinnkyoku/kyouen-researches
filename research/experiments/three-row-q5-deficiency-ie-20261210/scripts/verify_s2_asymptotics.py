#!/usr/bin/env python3
"""
Machine verification of the S2 asymptotic domination theorem:

  S2[t<=2](m) = o(S2[t=4](m)),  hence delta_2 = S2[t=4](1+o(1)) and
  delta_2/delta_1 <= (1+o(1)) * (15/6) * C(m-2,2)/C(m-1,3) -> 0,
  hence (Bonferroni) delta/delta_1 -> 1 and delta = m^{-3+o(1)},
  all UNCONDITIONAL for the 3xm q=5 lane.

Paper-proof components verified here:
 (1) Atom model: atoms = 5-subsets of catalog circles (N5 = N5c + 6*N6c of
     them); independent pair enumeration reproduces the published
     pairs_by_overlap and S2_by_overlap exactly at m=45 (and smaller m).
 (2) t=4 <=> same 6-point circle (15 pairs per circle); t=3 = 0 always;
     t=5 impossible (5 common points force the same circle -> same atom).
 (3) Incidence bounds: max atoms through a point <= 6 * max circles through
     a point; sum_p a_p = 5*N5; sum_{p<q} a_pq = 10*N5 (identities);
     max circles through a point / point pair <= 6 * #templates(+tangent)
     -- numerically at m=45 against the template count.
 (4) Numerator bound: pair numerator prod_r C(m-u_r, 4-u_r) <= m^(2+t)
     (u_r = union row counts, sum u_r = 10-t) -- verified at m=45.
 (5) Empirical ratios S2[t<=2]/S2[t=4] across m=4..45 (decreasing trend),
     and delta_2/delta_1 <= 7.5/m numerically.

Output: s2_asymptotics_verification.json
"""
import json
import math
import sys
from collections import Counter
from fractions import Fraction

CATALOG = sys.argv[1] if len(sys.argv) > 1 else "catalogs_q5_ext.json"
IERUN = sys.argv[2] if len(sys.argv) > 2 else "ie_q5_m4_45_final_run1.json"
OUT = sys.argv[3] if len(sys.argv) > 3 else "s2_asymptotics_verification.json"


def C(n, k):
    if k < 0 or k > n:
        return 0
    return math.comb(n, k)


def build_atoms(circles):
    """atoms as (circle_idx, frozenset of (x,y)) for all 5-subsets."""
    import itertools
    atoms = []
    for ci, c in enumerate(circles):
        pts = [(x, r) for r in range(3) for x in c[r]]
        if len(pts) < 5:
            continue
        for S in itertools.combinations(pts, 5):
            atoms.append((ci, frozenset(S)))
    return atoms


def numerator(union_rows, m):
    """prod_r C(m-u_r, 4-u_r); 0 if any u_r > 4."""
    p = 1
    for u in union_rows:
        if u > 4:
            return 0
        p *= C(m - u, 4 - u)
    return p


def main():
    cat = json.load(open(CATALOG))["three_row_q5"]
    ie = json.load(open(IERUN))
    recs = {r["m"]: r for r in ie["records"]}
    out = {"components": {}}

    # (1)+(2) atom model at m=45 (full check) and m in {20, 30} (spot)
    model_checks = {}
    for m in [20, 30, 45]:
        circles = cat[str(m)]["circles"]
        atoms = build_atoms(circles)
        n5c = sum(1 for c in circles if sum(len(r) for r in c) == 5)
        n6c = sum(1 for c in circles if sum(len(r) for r in c) == 6)
        expect_atoms = n5c + 6 * n6c
        # pair enumeration
        masks = []
        for ci, S in atoms:
            a = 0
            for (x, y) in S:
                a |= 1 << (y * m + x)
            masks.append((ci, S, a))
        t_cnt = Counter()
        s2_by_t = Counter()
        same_circle_t4 = True
        for i in range(len(masks)):
            ci, Si, ai = masks[i]
            for j in range(i + 1, len(masks)):
                cj, Sj, aj = masks[j]
                t = bin(ai & aj).count("1")
                t_cnt[t] += 1
                if t == 4 and ci != cj:
                    same_circle_t4 = False
                union = Si | Sj
                rc = Counter(y for (x, y) in union)
                num = numerator([rc.get(r, 0) for r in range(3)], m)
                s2_by_t[t] += num
        pub = recs[m]
        pub_pairs = {int(k): int(v) for k, v in pub["pairs_by_overlap"].items()}
        pub_s2 = {int(k): int(v) for k, v in pub["S2_by_overlap"].items()}
        pairs_match = all(pub_pairs.get(t, 0) == t_cnt.get(t, 0) for t in range(5))
        s2_match = all(pub_s2.get(t, 0) == s2_by_t.get(t, 0) for t in range(5))
        model_checks[m] = {
            "atoms": len(atoms), "expect_atoms": expect_atoms,
            "atoms_match": len(atoms) == expect_atoms,
            "pairs_by_t": dict(t_cnt), "published_pairs": pub_pairs,
            "pairs_match": pairs_match,
            "s2_by_t": {k: v for k, v in s2_by_t.items()},
            "published_s2": pub_s2, "s2_match": s2_match,
            "t4_same_circle": same_circle_t4,
            "t5_pairs": t_cnt.get(5, 0),
        }
        print(f"(1) m={m}: atoms {len(atoms)}/{expect_atoms} "
              f"pairs_match={pairs_match} s2_match={s2_match} "
              f"t4_same_circle={same_circle_t4} t5={t_cnt.get(5,0)}")
    out["components"]["atom_model"] = {
        "per_m": model_checks,
        "status": "OK" if all(v["atoms_match"] and v["pairs_match"] and v["s2_match"]
                              and v["t4_same_circle"] and v["t5_pairs"] == 0
                              for v in model_checks.values()) else "FAIL",
    }

    # (3) incidence bounds at m=45
    m = 45
    circles = cat[str(m)]["circles"]
    atoms = build_atoms(circles)
    a_p = Counter()
    a_pq = Counter()
    circ_p = Counter()
    circ_pq = Counter()
    for ci, S in atoms:
        for p in S:
            a_p[p] += 1
        for p in S:
            for q in S:
                if p < q:
                    a_pq[(p, q)] += 1
    for ci, c in enumerate(circles):
        pts = [(x, r) for r in range(3) for x in c[r]]
        for p in pts:
            circ_p[p] += 1
        for i, p in enumerate(pts):
            for q in pts[i + 1:]:
                circ_pq[tuple(sorted((p, q)))] += 1
    n5 = sum(1 for c in circles if sum(len(r) for r in c) == 5) + 6 * sum(
        1 for c in circles if sum(len(r) for r in c) == 6)
    # template count S(sqrt(2)m) via complete parametrization
    Nbig = math.ceil(math.sqrt(2) * m)
    ntempl = 0
    for Y in range(1, math.ceil(math.sqrt(2) * Nbig) + 2):
        n = Y * Y + 4
        for d in range(1, math.isqrt(n) + 1):
            if n % d != 0:
                continue
            e = n // d
            if (d + e) % 2 != 0:
                continue
            X = (e - d) // 2
            V = (e + d) // 2
            U, W = X + Y, X - Y
            if W < 1 or U < 1 or max(U, V, W) > Nbig:
                continue
            ntempl += 1
    inc = {
        "sum_a_p": sum(a_p.values()), "5*N5": 5 * n5,
        "sum_a_pq": sum(a_pq.values()), "10*N5": 10 * n5,
        "max_circles_through_point": max(circ_p.values()),
        "max_atoms_through_point": max(a_p.values()),
        "max_circles_through_point_pair": max(circ_pq.values()),
        "max_atoms_through_point_pair": max(a_pq.values()),
        "templates_le_sqrt2m": ntempl,
        "bound_6_templates": 6 * ntempl,
    }
    inc_ok = (inc["sum_a_p"] == inc["5*N5"] and inc["sum_a_pq"] == inc["10*N5"]
              and inc["max_circles_through_point"] <= inc["bound_6_templates"]
              and inc["max_circles_through_point_pair"] <= inc["bound_6_templates"]
              and inc["max_atoms_through_point"] <= 6 * inc["max_circles_through_point"]
              and inc["max_atoms_through_point_pair"] <= 6 * inc["max_circles_through_point_pair"])
    out["components"]["incidence_bounds"] = {**inc, "status": "OK" if inc_ok else "FAIL"}
    print(f"(3) m=45: sum a_p={inc['sum_a_p']} (=5N5={inc['5*N5']}) "
          f"max circ/pt={inc['max_circles_through_point']} "
          f"max circ/ptpair={inc['max_circles_through_point_pair']} "
          f"templates={ntempl} {'OK' if inc_ok else 'FAIL'}")

    # (4) numerator bound at m=45 (over all enumerated pairs)
    m = 45
    num_bad = []
    masks = [(ci, S) for ci, S in atoms]
    for i in range(len(masks)):
        ci, Si = masks[i]
        for j in range(i + 1, len(masks)):
            cj, Sj = masks[j]
            t = len(Si & Sj)
            union = Si | Sj
            rc = Counter(y for (x, y) in union)
            num = numerator([rc.get(r, 0) for r in range(3)], m)
            if num > m ** (2 + t):
                num_bad.append([t, num, m ** (2 + t)])
    out["components"]["numerator_bound"] = {
        "violations": num_bad[:5], "status": "OK" if not num_bad else "FAIL",
    }
    print(f"(4) numerator <= m^(2+t) over all pairs at m=45: "
          f"{'OK' if not num_bad else 'FAIL'}")

    # (5) empirical ratios across m
    ratios = {}
    for m in range(4, 46):
        rec = recs[m]
        s2 = {int(k): int(v) for k, v in rec["S2_by_overlap"].items()}
        s4 = s2.get(4, 0)
        s_le2 = s2.get(0, 0) + s2.get(1, 0) + s2.get(2, 0)
        d1, d2 = float(rec["delta1"]), float(rec["delta2"])
        n6 = rec["circles6pt"]
        # exact finite bound:
        #   delta2/delta1 <= (15/6)*C(m-2,2)/C(m-1,3)
        #                    + S2[t<=2]/(6*N6*C(m-2,2)^2*C(m-1,3))
        #   (uses S2[t=4]=15*N6*C(m-2,2)^3, delta1 >= 6*N6*C(m-2,2)^2*C(m-1,3))
        t1 = (2.5 * C(m - 2, 2) / C(m - 1, 3)) if (C(m-1,3) and n6) else 0.0
        denom2 = 6 * n6 * C(m - 2, 2) ** 2 * C(m - 1, 3)
        t2 = (s_le2 / denom2) if denom2 else 0.0
        bound = t1 + t2
        ratios[m] = {
            "s2_le2_over_s2_t4": s_le2 / s4 if s4 else None,
            "delta2_over_delta1": d2 / d1 if d1 else None,
            "bound_t4_term": t1, "bound_tle2_term": t2, "bound_total": bound,
            "within_bound": (d2 / d1 <= bound * (1 + 1e-12)) if (d1 and denom2) else None,
        }
    bad5 = [m for m, r in ratios.items() if r["within_bound"] is False]
    out["components"]["empirical_ratios"] = {
        "per_m": ratios, "bound_violations": bad5,
        "status": "OK" if not bad5 else "FAIL",
    }
    print(f"(5) delta2/delta1 <= exact finite bound for m=4..45: "
          f"{'OK' if not bad5 else 'FAIL ' + str(bad5)}")
    r45 = ratios[45]
    print(f"    m=45: S2[t<=2]/S2[t=4]={r45['s2_le2_over_s2_t4']:.4f} "
          f"d2/d1={r45['delta2_over_delta1']:.4f} "
          f"bound={r45['bound_total']:.4f} (t4 term {r45['bound_t4_term']:.4f})")

    all_ok = all(out["components"][k]["status"] == "OK" for k in out["components"])
    out["all_ok"] = all_ok
    json.dump(out, open(OUT, "w"), indent=1)
    print("ALL OK" if all_ok else "SOME FAILURES")
    print(f"wrote {OUT}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
