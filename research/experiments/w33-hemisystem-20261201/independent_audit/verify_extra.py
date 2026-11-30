"""Extra checks requested by claims that appeared in the current K1469 revision:
per-point census, double-counting identity on random subsets, and the recorded
Grundy totals of the s=1 spectrum.

Writes verify_extra_output.json.
"""

import json
import os
import random

import verify_w33 as V
import verify_doily_q5 as D

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}


def main():
    random.seed(20261201)
    pts, lines, orth = V.build_board(3)
    n = len(pts)
    hemis, _ = V.enum_exact_t(lines, n, 2)
    hemis = [frozenset(H) for H in hemis]

    # per point census: how many hemisystems contain a given point
    per_point = [sum(1 for H in hemis if p in H) for p in range(n)]
    OUT["per_point_hemisystem_counts"] = {
        "distinct_values": sorted(set(per_point)),
        "arithmetic_432x20_over_40": 432 * 20 // 40,
        "counts_equal_216": set(per_point) == {216},
    }
    # per non-isotropic 2-space census
    seen = set()
    for i in range(n):
        for j in range(n):
            if i < j and not orth[i][j]:
                span = set()
                for a in range(3):
                    for b in range(3):
                        if a == 0 and b == 0:
                            continue
                        v = tuple((a * pts[i][k] + b * pts[j][k]) % 3 for k in range(4))
                        span.add(pts.index(V.norm(v, 3)))
                seen.add(frozenset(span))
    blocks = sorted(seen)
    per_block = [sum(1 for H in hemis if b <= H) for b in blocks]
    OUT["per_nonisotropic_block_counts"] = {
        "distinct_values": sorted(set(per_block)),
        "arithmetic_432x10_over_90": 432 * 10 // 90,
        "blocks": len(blocks),
    }
    # no 20-point safe set with a line carrying fewer than 2 points
    bad20 = 0
    for H in hemis:
        if min(sum(1 for q in L if q in H) for L in lines) != 2:
            bad20 += 1
    OUT["size_20_safe_sets_with_a_short_line"] = bad20
    # double counting identity on random subsets
    def identity_violations(points, plines, q, trials=300):
        bad = 0
        for _ in range(trials):
            S = {i for i in range(len(points)) if random.random() < 0.5}
            lhs = (q + 1) * len(S)
            rhs = sum(sum(1 for x in L if x in S) for L in plines)
            if lhs != rhs:
                bad += 1
        return bad

    OUT["double_count_identity"] = {
        "w33_violations_of_300": identity_violations(pts, lines, 3),
        "doily_violations_of_300": identity_violations(*_doily_board(), 2),
    }
    # recorded s=1 Grundy totals
    spec = json.load(open(os.path.join(
        os.path.dirname(os.path.dirname(HERE)), "w33-ovoid-20261201", "output",
        "w33_s1_spectrum.json"), encoding="utf-8"))
    mg = spec["M_by_size_grundy"]
    rec = {int(k): v for k, v in spec["grundy_totals"].items()}
    calc = {g: sum(mg[s].get(str(g), 0) for s in mg) for g in (0, 1, 2)}
    OUT["s1_grundy_totals"] = {
        "recorded": rec, "recomputed_from_M_by_size_grundy": calc, "match": rec == calc,
        "N_by_size_total": sum(spec["N_by_size"].values()),
        "recorded_n_positions": spec["n_positions"],
    }
    with open(os.path.join(HERE, "verify_extra_output.json"), "w", encoding="utf-8") as f:
        json.dump(OUT, f, indent=1, sort_keys=True)
    print(json.dumps(OUT, indent=1, sort_keys=True))


def _doily_board():
    dpts, dl = D.build_doily()
    pid = {x: i for i, x in enumerate(dpts)}
    return dpts, [sorted(pid[x] for x in L) for L in dl]


if __name__ == "__main__":
    main()
