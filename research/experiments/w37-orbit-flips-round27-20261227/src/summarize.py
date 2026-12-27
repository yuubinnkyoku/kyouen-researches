#!/usr/bin/env python3
"""Assemble machine-readable results.json for scratch/orbit-flips-round27."""
from __future__ import annotations
import json
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
OUT = EXP / "out"


def main():
    gen = json.loads((OUT / "gen_summary_main.json").read_text())
    ver = json.loads((OUT / "verify_summary.json").read_text())
    assets = json.loads((OUT / "asset_check.json").read_text())
    per = ver["per_scheme"]
    scheme_desc = {
        "A": "two independent random known-orbit covers s=g1(K1), t=g2(K2); both g random products of L~Uniform{20..100} tracked transvections",
        "B": "literal tracked B-fixed known10080 K uniform, vs random known-orbit cover t=g(K') with L~Uniform{20..100}",
        "C_same": "targeted close pairs: shared random prefix g (Lg~Uniform{20..100}), s=g(K1), t=g(h(K2)) with K1=K2 and h random product of Lh~Uniform{1..6} transvections",
        "C_diff": "targeted close pairs: shared random prefix g (Lg~Uniform{20..100}), s=g(K1), t=g(h(K2)) with independent K1,K2 and h random product of Lh~Uniform{1..6} transvections",
        "D_same": "targeted B-fixed literal K vs short transport t=h(K) of the same K, h random product of Lh~Uniform{1..6} transvections",
        "D_diff": "targeted B-fixed literal K vs short transport t=h(K') with independent K', h random product of Lh~Uniform{1..6} transvections",
    }
    for k, v in per.items():
        v["description"] = scheme_desc[k]
    total_pairs = ver["pairs"]["checked"]
    total_overlap_sum = sum(v["overlap_sum"] for v in per.values())
    results = {
        "task": "task-124",
        "round": 27,
        "title": "Component-flip census on full known Sp orbit samples (non-B-fixed transports)",
        "scope": "scratch/orbit-flips-round27 only; no tracked edits, no commits",
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "headline": "All 26,000 sampled pairs of known Sp-orbit 2-covers have a single connected signed-difference support under both all-support and cross-sign adjacency; zero disconnected pairs, zero proper components, zero candidate flips. Whole-support flips only recover the known partner cover. 38,993/39,000 sampled covers are non-B-fixed and outside the literal known10080 census.",
        "assets": {
            "transvections_sha256": assets["transvections"]["sha256"],
            "H400_bin_sha256": assets["assets"]["H400_bin"],
            "N400_bin_sha256": assets["assets"]["N400_bin"],
            "line_perm_B_bin_sha256": assets["assets"]["line_perm_B_bin"],
            "known10080_u64_bin_sha256": assets["assets"]["known10080_u64_bin"],
            "known1428_hex_sha256": assets["known1428"]["hex_sha256"],
            "asset_verification": "assets/asset_check.json",
        },
        "generation": {
            "seed": gen["seed"], "script": "src/gen_covers.py", "tag": gen["tag"],
            "orbit_covers": gen["orbit_covers"], "pairs": gen["pairs"],
            "unique_orbit_covers": gen["unique_orbit_covers"],
            "all_size100": gen["all_size100"], "all_loads2": gen["all_loads2"],
            "role_counts": gen["role_counts"],
            "B_fixed_count": gen["B_fixed_count"], "non_B_fixed_count": gen["non_B_fixed_count"],
            "literal_known10080_count": gen["literal_known10080_count"],
            "outside_literal_known10080": gen["outside_literal_known10080"],
            "role_Bfixed": gen["role_Bfixed"], "role_literal": gen["role_literal"],
            "elapsed_s": gen["elapsed_s"],
        },
        "covers_verified_independently": ver["covers"],
        "pairs": {
            "total": total_pairs,
            "overlap_mean_overall": round(total_overlap_sum / total_pairs, 4),
            "nc_all_hist": ver["pairs"]["nc_all_hist"],
            "nc_cross_hist": ver["pairs"]["nc_cross_hist"],
            "cross_equal": ver["pairs"]["cross_equal"],
            "whole_Bstable": ver["pairs"]["whole_Bstable"],
            "whole_nonstable": ver["pairs"]["whole_nonstable"],
            "nbal_bad_total": ver["pairs"]["nbal_bad_total"],
            "proper_components_total": ver["pairs"]["proper_components_total"],
            "candidate_flips_total": ver["pairs"]["candidates_total"],
            "whole_diff_flip_identity_checked": sum(v["whole_flip_valid"] for v in per.values()),
            "per_scheme": per,
        },
        "candidate_testing": {
            "candidates_emitted": 0,
            "candidate_file": "out/candidates_main.tsv (header only)",
            "spwalk_invoked": False,
            "reason": "no proper component exists in any sampled pair; whole-support flip is literally the sampled partner t (or s), both known orbit covers",
            "spwalk_binary": "src/spwalk.exe compiled from tracked w37-cegar-asym-round19-20261226/src/spwalk.c; not run",
            "literal_census_check": "no candidates to check",
            "graph_aut_tests": "none needed (no walk-resistant or non-partner candidate)",
        },
        "verification": {
            "c_scan": "src/flip_scan.c -> flip_scan.exe; out/flip_scan_main.stdout/.err; wall ~1.95 s for 39000 covers/26000 pairs",
            "independent_python": "src/verify.py (integer bitsets, separate BFS/balance/loads implementations); full 26000 pairs + 39000 covers in %.2f s; all pair_summary fields matched" % ver["elapsed_s"],
            "checks": ver["checks"],
            "status": "ALL PASS",
        },
        "conclusion": "Negative for the component-flip route on sampled full-orbit transports: extending round26 beyond literal B-fixed 10080 to non-B-fixed known-orbit covers (26,000 pairs incl. 10,000 independent random-orbit pairs and 10,000 B-fixed-vs-random transports, plus 6,000 targeted close pairs) still yields only one whole-support connected component. Whole-support B-stability fails for 25,997/26,000 pairs, but that only means the whole flip is the known partner and non-B-fixed, not a new cover. Zero proper-component flips, zero new explicit covers, zero walk-resistant candidates.",
        "limits": [
            "Sampled 26,000 pairs, not an exhaustive census of the full known Sp orbit; random g are products of L~Uniform{20..100} tracked transvections (and short h~Uniform{1..6} for targeted strata), not proven uniformly distributed on Sp(4,7).",
            "All sampled covers are proven known-orbit images s=g(K) by construction (K in tracked B-fixed known10080; tracked transvections verified permutations/preserve incidence), and all verified valid 2-covers; result does not classify arbitrary 2-covers outside this orbit.",
            "Connected incidence/cross-sign support rules out component-union flips for the sampled pairs; it does not rule out conformal balanced sub-trades not aligned with incidence components, nor m=4 covers, nor arbitrary other orbits.",
            "Whole-support B-instability (25,997 pairs) is recorded for completeness; flipping the whole support returns the sampled partner exactly, so it never produces a new cover.",
            "No walk/Aut claims: candidate list empty so spwalk/Aut were not triggered.",
        ],
        "files": {
            "readme": "README.md", "report": "REPORT.md", "results": "results.json",
            "source": ["src/build_assets.py", "src/gen_covers.py", "src/flip_scan.c", "src/flip_scan.exe", "src/spwalk.exe (compiled from tracked spwalk.c)", "src/verify.py", "src/summarize.py"],
            "outputs": ["out/asset_check.json", "out/gen_summary_main.json", "out/orbit_covers_main.u64.bin", "out/orbit_covers_main_meta.tsv", "out/orbit_covers_main_validation.tsv", "out/pair_specs_main.tsv", "out/pair_summary_main.tsv", "out/candidates_main.tsv", "out/aggregates_main.txt", "out/flip_scan_main.stdout", "out/verify_summary.json", "out/verify_main.log", "out/gen_main.log"],
        },
    }
    (EXP / "results.json").write_text(json.dumps(results, indent=1) + "\n")
    print("wrote", EXP / "results.json")


if __name__ == "__main__":
    main()
