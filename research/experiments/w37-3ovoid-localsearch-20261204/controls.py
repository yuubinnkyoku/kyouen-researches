"""CONTROL EXPERIMENTS for the local search (same code, cases with known witnesses).

The search of search.py is applied unchanged to

    (q,m) = (7,2)  size 100   2-ovoids exist (BLP 2009, Cor 5.2: W(3,7) splits
                              into four disjoint 2-ovoids)
    (q,m) = (7,4)  size 200   4-ovoids exist (= union of two disjoint 2-ovoids,
                              equivalently the complement of a 4-ovoid)
    (q,m) = (5,3)  size 78    3-ovoids exist (Cossidente-Penttila hemisystem,
                              605,800,000 of them)
    (q,m) = (3,2)  size 20    2-ovoids exist (432 of them)

If the identical code cannot reach defect 0 here, a failure at (7,3) proves
nothing about W(3,7) - it would only show that the search is broken.  So every
witness is re-checked exactly from the incidence structure (all 400 lines must
meet S in exactly m points); the search itself is never trusted.

Also checked here, independently of any theory
  * the union of two disjoint 2-ovoids is a 4-ovoid (cross-check of the two
    control instances against each other);
  * if four pairwise disjoint 2-ovoids occur among the found 2-ovoids, they
    partition the 400 points, which is the BLP Cor 5.2 statement for q=7;
  * the complement of a 4-ovoid is a 4-ovoid.
"""

from __future__ import annotations

import argparse
import itertools
import json
import os
import time

import numpy as np

from geometry import W, pg_census_check, sanity
from search import Problem, campaign, collinear_pairs, identity_report

CASES = [
    # q, m, iters, stall, restarts, note
    (7, 2, 200_000, 40_000, 48, "2-ovoid, BLP Cor 5.2 (four disjoint 2-ovoids)"),
    (7, 4, 60_000, 12_000, 48, "4-ovoid = union of two disjoint 2-ovoids"),
    (5, 3, 20_000, 4_000, 48, "3-ovoid, Cossidente-Penttila hemisystem"),
    (3, 2, 5_000, 1_000, 48, "2-ovoid of W(3,3)"),
]


def identity_checks():
    """Numerical check of phi(S) = 2e(S) - m(m-1)#lines on random sets."""
    out = []
    for q, m in [(7, 2), (7, 3), (7, 4), (5, 3), (3, 2)]:
        prob = Problem(q, m)
        rng = np.random.default_rng(12345 + m)
        ok = True
        rows = []
        for _ in range(5):
            S = np.zeros(prob.n, dtype=bool)
            S[rng.choice(prob.n, size=prob.size, replace=False)] = True
            r = identity_report(prob, S)
            ok = ok and r["identity_general_ok"] and r["identity_specialised_ok"]
            rows.append(r)
        out.append({"q": q, "m": m, "all_ok": ok, "samples": rows})
        print(f"  identity (q,m)=({q},{m}): "
              f"phi = 2e - m(m-1)*#lines verified on 5 random sets -> {ok}")
    return out


def run_case(q, m, iters, stall, restarts, note, seed0=0):
    prob = Problem(q, m)
    res = campaign(q, m, restarts=restarts, iters=iters, stall=stall,
                   seed0=seed0, procs=min(restarts, os.cpu_count() or 1))
    zeros = [r for r in res["per_restart"] if r["best_defect"] == 0]
    sets = [tuple(sorted(r["best_set"])) for r in res["per_restart"]]
    zsets = [tuple(sorted(r["best_set"])) for r in zeros]
    # exact verification of every zero-defect incumbent
    checks = [prob.verify(list(s)) for s in zsets]
    all_ok = all(c["is_m_ovoid"] for c in checks) and len(checks) == len(zeros)
    res["note"] = note
    res["n_distinct_incumbents"] = len(set(sets))
    res["n_zero_distinct_witnesses"] = len(set(zsets))
    res["zero_all_verified"] = bool(all_ok)
    res["zero_checks"] = checks[:5]
    res["witness_sets"] = [list(s) for s in sorted(set(zsets))]
    print(f"    -> {len(zeros)}/{restarts} restarts reached defect 0 "
          f"({len(set(zsets))} distinct witnesses); exact verification "
          f"{'PASS' if all_ok else 'FAIL'}")
    return res


def structural_checks(res2, res4):
    """Cross-checks that use only the found witnesses and the incidence data."""
    out = {}
    twos = [frozenset(s) for s in res2.get("witness_sets", [])]
    fours = [frozenset(s) for s in res4.get("witness_sets", [])]
    out["n_2ovoids_found"] = len(twos)
    out["n_4ovoids_found"] = len(fours)

    p2 = Problem(7, 2)
    p4 = Problem(7, 4)

    # disjoint pairs of 2-ovoids, and their union must be a 4-ovoid
    unions = 0
    union_ok = 0
    example = None
    if twos:
        for a, b in itertools.islice(
                ((a, b) for i, a in enumerate(twos) for b in twos[i + 1:]),
                400):
            if a.isdisjoint(b):
                unions += 1
                chk = p4.verify(sorted(a | b))
                if chk["is_m_ovoid"]:
                    union_ok += 1
                    if example is None:
                        example = sorted(a | b)
    out["disjoint_2ovoid_pairs_tested"] = unions
    out["their_union_is_4ovoid"] = union_ok
    out["union_example"] = example

    # BLP 4-partition: four pairwise disjoint 2-ovoids covering all 400 points
    four = None
    if len(twos) >= 4:
        for combo in itertools.combinations(range(min(len(twos), 24)), 4):
            un = twos[combo[0]] | twos[combo[1]] | twos[combo[2]] | twos[combo[3]]
            if len(un) == p2.n:
                four = [sorted(twos[i]) for i in combo]
                break
    out["blp_partition_found"] = four is not None
    if four:
        out["blp_partition_sizes"] = [len(x) for x in four]
        out["blp_partition_all_2ovoids"] = all(
            p2.verify(x)["is_m_ovoid"] for x in four)
        out["blp_partition_covers"] = len(set().union(*map(set, four))) == p2.n
        out["blp_partition"] = four

    # complement of a 4-ovoid is a 4-ovoid
    if fours:
        comp = sorted(set(range(p4.n)) - set(next(iter(fours))))
        chk = p4.verify(comp)
        out["complement_of_4ovoid_is_4ovoid"] = chk["is_m_ovoid"]

    for k, v in out.items():
        if isinstance(v, (bool, int)):
            print(f"  {k}: {v}")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="output/controls.json")
    ap.add_argument("--quick", action="store_true")
    args = ap.parse_args()

    t0 = time.time()
    report = {"cases": [], "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}

    print("geometry sanity (independent of the search)")
    checks = {f"q{q}": sanity(q) for q in (3, 5, 7)}
    report["geometry_sanity"] = checks
    report["pg_census_q7"] = pg_census_check(7)
    report["pg_census_note"] = (
        "brief said 50 lines per point; the correct value is q^2+q+1 = 57 "
        "(and 2850 = Gaussian [4 choose 2]_q lines in total, 8 isotropic per point)")

    print("defect identity checks")
    report["identity"] = identity_checks()

    print("controls")
    results = {}
    for q, m, iters, stall, restarts, note in CASES:
        r = min(restarts, 16) if args.quick else restarts
        it = max(2000, iters // 4) if args.quick else iters
        res = run_case(q, m, it, max(500, it // 5), r, note)
        results[f"q{q}m{m}"] = res
        report["cases"].append(res)

    report["structural"] = structural_checks(results["q7m2"], results["q7m4"])
    report["wall_seconds"] = round(time.time() - t0, 1)
    report["verdict"] = {
        "controls_all_reach_zero": all(c["n_zero"] > 0 for c in report["cases"]),
        "controls_zero_all_verified": all(c["zero_all_verified"] for c in report["cases"]),
    }
    print(json.dumps(report["verdict"], indent=1))

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=1, sort_keys=True)
    print("wrote", args.out, f"({report['wall_seconds']}s)")


if __name__ == "__main__":
    main()
