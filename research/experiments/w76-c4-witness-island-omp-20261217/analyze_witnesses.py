"""Structural comparison of the 7 p=2207 candidate-B SAT witnesses.

Universe: Q_p = {(t, t^2 mod p)}, pairs {i, p-i}, i=1..h, h=(p-1)/2.
Witness class: (x,c,e)=(1,1,3), size h-1: contains 0, one complete pair
B_d={d,p-d} (d=h-k), three empty pairs, one side chosen from every other pair.
Output: JSON + human-readable table.  No solver, no new experiments.
"""
from __future__ import annotations
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EXP = ROOT / "research/experiments"
OUT = Path(__file__).resolve().parent / "output"
P = 2207
H = (P - 1) // 2

SOURCES = {
    7: (EXP / "w74-c4-k44-sat-repro-omp-20261216/output/final-k7-d1096-cadical195-b1000000/witness_points.txt", "W74"),
    8: (EXP / "w74-c4-k44-sat-repro-omp-20261216/output/w74fresh-k8-d1095-cadical195-b1000000/witness_points.txt", "W74"),
    9: (EXP / "w65-c4-unknown-1m-complete-20261215/scratch/witness_d1094.txt", "W65"),
    41: (EXP / "w74-c4-k44-sat-repro-omp-20261216/output/w74fresh-k41-d1062-cadical195-b1000000/witness_points.txt", "W74"),
    42: (EXP / "w65-c4-unknown-1m-complete-20261215/scratch/witness_d1061.txt", "W65"),
    43: (EXP / "w74-c4-k44-sat-repro-omp-20261216/output/w74fresh-k43-d1060-cadical195-b1000000/witness_points.txt", "W74"),
    44: (EXP / "w74-c4-k44-sat-repro-omp-20261216/output/final-k44-d1059-cadical195-b1000000/witness_points.txt", "W74"),
}


def classify(points: set[int]):
    kinds = {}
    for i in range(1, H + 1):
        lo = i in points
        hi = (P - i) in points
        kinds[i] = "B" if lo and hi else "N" if not lo and not hi else "L" if lo else "H"
    return kinds


def main() -> int:
    witnesses = {}
    for k, (path, prov) in SOURCES.items():
        pts = sorted({int(x) for x in path.read_text().split()})
        pointset = set(pts)
        kinds = classify(pointset)
        B = [i for i, v in kinds.items() if v == "B"]
        N = sorted(i for i, v in kinds.items() if v == "N")
        Hpairs = sorted(i for i, v in kinds.items() if v == "H")
        Lpairs = sorted(i for i, v in kinds.items() if v == "L")
        cnt = Counter(kinds.values())
        d = H - k
        assert B == [d] and len(N) == 3 and len(pts) == H - 1 and 0 in pointset
        # Q_p \\ witness (difference from the whole parabola)
        complement = sorted(set(range(P)) - pointset)
        # selected points in each coordinate half
        lower = [t for t in pts if 1 <= t <= H]
        upper = [t for t in pts if H + 1 <= t <= P - 1]
        lower_reference = set(range(0, H + 1))       # {0,1,...,h}, size h+1=1104
        # symmetric difference from lower-half reference and from its subset without 3 top terms?
        ref_top_removed = lower_reference - {H, H - 1, H - 2}  # arbitrary size-h-1? no, just report
        # empty-pair positions expressed in several coordinates
        empty_rows = [{
            "pair": e,
            "k_coord_h_minus_e": H - e,
            "r_p_minus_2e": P - 2 * e,
            "e_minus_d": e - d,
            "e_over_h": round(e / H, 4),
            "points_omitted": [e, P - e],
        } for e in N]
        # decile counts of H vs L/N/B choices over pair index, excluding B/N for unbiased ratio
        deciles = []
        for j in range(10):
            lo = 1 + j * H // 10
            hi = (j + 1) * H // 10
            h_cnt = sum(1 for i in range(lo, hi + 1) if kinds[i] == "H")
            l_cnt = sum(1 for i in range(lo, hi + 1) if kinds[i] == "L")
            deciles.append({"pairs": [lo, hi], "H": h_cnt, "L": l_cnt,
                            "H_frac_of_LH": round(h_cnt / (h_cnt + l_cnt), 4) if h_cnt + l_cnt else None})
        witnesses[k] = {
            "k": k, "d": d, "source": str(path.relative_to(ROOT)), "provenance": prov,
            "size": len(pts), "contains_0": 0 in pointset,
            "complete_pair": B[0], "complete_pair_points": [d, P - d],
            "empty_pairs": N, "empty_pair_details": empty_rows,
            "n_complete": cnt["B"], "n_empty": cnt["N"], "n_H": cnt["H"], "n_L": cnt["L"],
            "runs_count": sum(1 for i in range(2, H + 1) if kinds[i] != kinds[i - 1]) + 1,
            "points_lower_half": len(lower), "points_upper_half": len(upper),
            "complement_size": len(complement),
            "complement_from_empty_pairs": 2 * len(N),
            "complement_from_singly_chosen_pairs": cnt["H"] + cnt["L"],
            "symmetric_difference_with_lower_half_reference": len(pointset ^ lower_reference),
            "moved_to_upper_vs_lower_half": len(Hpairs),
            "deciles": deciles,
            "points": pts,
        }

    # pairwise comparison of witnesses (all k pairs)
    pair_diff = {}
    for a in sorted(witnesses):
        for b in sorted(witnesses):
            if a >= b:
                continue
            A = set(witnesses[a]["points"]); B = set(witnesses[b]["points"])
            # common pair labels among B/N/L/H
            ka = classify(A); kb = classify(B)
            same_label = sum(1 for i in range(1, H + 1) if ka[i] == kb[i])
            pair_diff[f"{a}-{b}"] = {
                "intersection": len(A & B),
                "symdiff": len(A ^ B),
                "same_pair_label": same_label,
                "same_L_or_H_pair_choice": sum(1 for i in range(1, H + 1)
                                               if ka[i] in "LH" and ka[i] == kb[i]),
            }

    common_points = set.intersection(*[set(w["points"]) for w in witnesses.values()])
    all_points_union = set.union(*[set(w["points"]) for w in witnesses.values()])

    summary = {
        "p": P, "h": H, "class": [1, 1, 3], "size": H - 1,
        "witnesses": witnesses,
        "pairwise": pair_diff,
        "common_points_all_7": sorted(common_points),
        "union_size": len(all_points_union),
    }
    OUT.mkdir(exist_ok=True)
    (OUT / "witness_analysis.json").write_text(json.dumps(summary, indent=2) + "\n")

    # compact tables for log
    print("| k | d | H points | L points | empty pairs e | k-coords h-e | H used | L used | runs | diff vs lower half |")
    print("|---:|---:|---:|---:|---|---|---:|---:|---:|---:|")
    for k in sorted(witnesses):
        w = witnesses[k]
        print(f"| {k} | {w['d']} | {w['points_upper_half']} | {w['points_lower_half']} | "
              f"{','.join(map(str,w['empty_pairs']))} | "
              f"{','.join(str(H-e) for e in w['empty_pairs'])} | "
              f"{w['n_H']} | {w['n_L']} | {w['runs_count']} | "
              f"{w['symmetric_difference_with_lower_half_reference']} |")
    print("\nempty pair r=p-2e and e-d:")
    for k in sorted(witnesses):
        w = witnesses[k]
        print(k, [(x["pair"], x["r_p_minus_2e"], x["e_minus_d"]) for x in w["empty_pair_details"]])
    print("\npairwise symdiff / intersection / same-label:")
    for key, v in pair_diff.items():
        print(key, v)
    print("\ncommon points all 7:", sorted(common_points), "union size:", len(all_points_union))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
