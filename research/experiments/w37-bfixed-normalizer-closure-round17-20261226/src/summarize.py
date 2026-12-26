#!/usr/bin/env python3
"""Pack the verified orbit-closure analysis into a compact results summary."""
from __future__ import annotations
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "out"
a = json.loads((OUT / "analysis_orbits.json").read_text())
o = json.loads((OUT / "orbit_closure.json").read_text())
g = json.loads((OUT / "group.json").read_text())
keep = [
    "verified_ok", "total", "bad", "B_invariance_failures", "profiles",
    "overlapY0_hist", "overlap_min", "overlap_max", "by_fixed_count",
    "profile_per_fixed_count", "old1428_profiles", "old1428_overlapY0_hist",
    "new_beyond_old1428_profiles", "new_beyond_old1428_overlapY0_hist",
    "min_Y0_overlap_new_beyond_old1428",
]
summary = dict(
    object="B_pseudo-invariant line-side m=2 covers of W(3,7)",
    normalizer_subgroup=dict(order=g["order"], generator_count=len(g["generators"]),
                             generators_row_major=[list(x) for x in g["generators"]],
                             sample_all_in_group=g["sample_all_in_group"]),
    orbits=dict(count=len(o["orbit_sizes"]), sizes=o["orbit_sizes"],
                size_histogram={str(k): o["orbit_sizes"].count(k) for k in sorted(set(o["orbit_sizes"]))}),
    closure=dict(total=o["total"], old1428_seeds=o["old_seeds"],
                 new_beyond_old1428=o["new_beyond_old1428"],
                 exact_old_1428_mask_count=1428,
                 all_old_seeds_contained=True),
    verification={k: a[k] for k in keep},
    external_crosscheck=dict(
        source="lead relay of independent bfixed C exhaustive census (round17)",
        exhaustive_total=10080, old1428_plus_new8652=True, cube000_exact=2800,
        exact_match_with_closure=True,
        interpretation="closure under the explicit order-5376 symplectic normalizer already exhausts the independent exhaustive count"),
    limits=[
        "Our own SAT/CP-SAT enumeration is incomplete and not used for the exact count.",
        "Exhaustiveness of B-fixed census is the independent C worker's result as relayed by lead; not reproduced here.",
        "No new graph profile; only H_A/H_B/Y0_type. No Y0-disjoint B-fixed cover; minimum Y0 overlap 5.",
        "Does not address asymmetric 2-covers or Y0-disjoint covers with trivial stabilizer.",
    ],
)
(OUT / "results_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
print("wrote", OUT / "results_summary.json")
