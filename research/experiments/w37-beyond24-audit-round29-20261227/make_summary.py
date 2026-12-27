#!/usr/bin/env python3
"""Build compact machine-readable summary from audit_results.json."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
A = json.loads((HERE / "results/audit_results.json").read_text())
ISO = json.loads((HERE / "results/a25_graph_isomorphism.json").read_text())

def sha(rel):
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()

def slim(r):
    keys = [
        "source_path", "source_sha256", "source_original_keys", "original_non_side_fields",
        "alias_mapping", "P_len", "N_len", "P_distinct", "N_distinct", "P_range_ok",
        "N_range_ok", "disjoint", "sizes_equal", "hist_P", "hist_N",
        "signed_incidence_l1", "n_points_incidence_differs", "max_abs_point_load",
        "equal_incidence", "support_size_P", "support_size_N", "same_support",
        "sum_load_P", "sum_load_N", "partial_spread_P", "partial_spread_N",
        "P_internal_intersecting_pairs_count", "N_internal_intersecting_pairs_count",
        "P_internal_intersecting_pairs", "N_internal_intersecting_pairs",
        "P_internal_degree_hist", "N_internal_degree_hist",
        "partial_spread_violations",
        "cross_intersecting_pair_count", "cross_degree_P_hist", "cross_degree_N_hist",
        "bipartite_simple_no_duplicate_edge", "bipartite_edges_distinct_pairs",
        "bipartite_edges_with_multiplicity_points", "bipartite_degrees_P",
        "bipartite_degrees_N", "bipartite_components", "bipartite_component_sizes_total",
        "genuine_equal_incidence_trade", "indecomposable_as_bipartite_single_component",
        "P_sha256_json", "N_sha256_json", "P_mask_hex", "N_mask_hex",
        "P_contained_in_tracked_spreads", "N_contained_in_tracked_spreads",
        "P_contained_in_S0_index8", "N_contained_in_S0_index8",
        "P_completion_candidate_count", "N_completion_candidate_count",
        "P_completion_candidate_lines", "N_completion_candidate_lines",
        "P_completion_candidate_remaining_point_load_hist",
        "N_completion_candidate_remaining_point_load_hist",
        "P_remaining_points_with_zero_candidates", "N_remaining_points_with_zero_candidates",
        "P_remaining_points_covered_by_candidates", "N_remaining_points_covered_by_candidates",
        "P_remaining_points", "N_remaining_points",
    ]
    out = {k: r[k] for k in keys if k in r}
    out["common_verify_ok"] = r["common_verify"]["ok"]
    out["common_verify_partial_spread"] = r["common_verify"]["partial_spread"]
    out["common_verify_indecomposable_label"] = r["common_verify"]["indecomposable"]
    out["common_verify_gamma_A_degrees_sorted"] = r["common_verify"]["gamma_A_degrees_sorted"]
    out["common_verify_gamma_R_degrees_sorted"] = r["common_verify"]["gamma_R_degrees_sorted"]
    out["P_lines"] = r["raw"]["P"]
    out["N_lines"] = r["raw"]["N"]
    return out

a25 = slim(A["candidates"]["a25_normalized_hint"])
a28 = slim(A["candidates"]["a28_trade"])
a25["raw_sha256"] = sha("research/experiments/w37-trades25-20261226/output/a25_normalized_hint.json")
a28["raw_sha256"] = sha("research/experiments/w37-trades25-20261226/output/a28_trade.json")

summary = {
    "task": "task-137 beyond24-audit-round29",
    "verdict": {
        "a25_normalized_hint": {
            "valid_genuine_incidence_trade": True,
            "volume_a": 25,
            "type": "partial-spread / separable; both sides 25 skew lines, identical point-incidence {0:200,1:200}",
            "violations": [],
            "provenance": "normalized solver HINT only (arrays P,N, no status/objective); tracked K3390 and min_trade_cpsat.py identify it as round5 known a25 trade Sp-transported so line0 is in positive side; input hint for round7 seeded CP-SAT which found a=24; not a CP-SAT output, not a28 reduction",
            "new_object": False,
            "reason_not_new": "already-known K3315 round5 p5-difference a25 trade class; independent color-preserving bipartite graph isomorphism matches certificate trades T0 and T1 (not T2); Sp-image provenance documented in K3390, explicit Sp matrix not tracked and not reconstructed here",
            "containment": "not in any of 1176 tracked spreads and not in S0(pack index8); stronger: each side has ZERO candidate completion lines (0 lines skew to all 25 side lines), so it admits no full-spread completion at all; K3527 restriction not met (and 7 does not divide25)",
            "contradicts_known_min_a24": False,
            "already_tracked": "K3315 (explicit round5 a25); K3390 (normalized hint provenance)",
        },
        "a28_trade": {
            "valid_genuine_incidence_trade": True,
            "volume_a": 28,
            "type": "general non-partial / non-separable; each side 28 distinct lines, identical incidence {0:192,1:192,2:16}; 16 double points on each side",
            "violations": [
                "partial_spread predicate only: false on both A and R because each side has 16 points of point-load2 and 16 same-side intersecting pairs",
                "no violation of disjointness, distinctness, size equality, or signed incidence equality; signed L1=0",
            ],
            "provenance": "seedless min_trade_cpsat run FEASIBLE objective56 (a=28) at 180.66s, solver dual bound24.0; JSON carries status/objective/bound and A,R; independently recorded in tracked README and K3390 as first CP-SAT run, non-partial counterexample",
            "new_object": False,
            "reason_not_new": "already tracked in K3390 as non-partial a28 counterexample showing general trades need not be partial spreads; its byte-identical copy is in w37-trade-below24-round8",
            "containment": "not contained in any of 1176 tracked spreads; partial-spread completion candidate count not applicable because sides are non-partial; K3527 restricted partial-spread theorem not applicable",
            "contradicts_known_min_a24": False,
            "already_tracked": "K3390; w37-trades25 README Round7 and Round8 note",
        },
    },
    "geometry": A["geometry"],
    "tracked_spreads": A["tracked_spreads"],
    "a25_normalized_hint": a25,
    "a28_trade": a28,
    "a25_bipartite_graph_isomorphism": ISO,
    "a25_hint_vs_p5_certificate_trades": A["a25_hint_vs_p5_certificate_trades"],
    "other_tracked_beyond24_hints_search": {
        "method": "git ls-files under research/experiments/w37-* for a25..a30 trade/hint names; git grep a25/a28/a26/a27/a29/a30 trade/hint mentions in w37 experiments, round26+ K items and round28 reports",
        "explicit_beyond24_side_arrays_found_in_w37_trades25_outputs": ["a25_normalized_hint.json", "a28_trade.json"],
        "other_files": [
            {"path": "research/experiments/w37-trade-below24-round8-20261226/a28_trade.json", "sha256": sha("research/experiments/w37-trade-below24-round8-20261226/a28_trade.json"), "same_as_a28": True, "note": "read-only duplicate copy"},
            {"path": "research/experiments/w37-trade-below24-round8-20261226/a24_hint.json", "sha256": sha("research/experiments/w37-trade-below24-round8-20261226/a24_hint.json"), "note": "a24, not >24"},
        ],
        "conclusion": "No other explicit tracked incidence-trade certificate/hint with volume >24 (a=26,27,29,30,...) was found beyond the already-known a25 normalized hint and a28 nonpartial witness. Titles/notes about a25/a28 are not additional objects; output min_trade_cpsat_seeded*.json have a=24.",
    },
    "provenance_sources": {
        "w37_trades25_README": {"path": "research/experiments/w37-trades25-20261226/README.md", "sha256": sha("research/experiments/w37-trades25-20261226/README.md"), "lines": "8-38 p5 a25 derivation; 57-76 round7 seeded CP-SAT a28 then a25 hint -> a24; 84-95 round8 second a24"},
        "min_trade_cpsat": {"path": "research/experiments/w37-trades25-20261226/min_trade_cpsat.py", "sha256": sha("research/experiments/w37-trades25-20261226/min_trade_cpsat.py"), "lines": "4-7 docstring known a25 trade normalized by random symplectic transvections; 29 default --hint a25_normalized_hint.json"},
        "K3390": {"path": "research/knowledge/items/K3390-explicit-trade-a24-and-general-lower-bound14.md", "sha256": sha("research/knowledge/items/K3390-explicit-trade-a24-and-general-lower-bound14.md"), "lines": "45-66 provenance: a25 normalized by Sp line0; a28 CP-SAT first run; 111-118 hint ledger"},
        "K3315": {"path": "research/knowledge/items/K3315-explicit-indecomposable-trades-size25.md", "sha256": sha("research/knowledge/items/K3315-explicit-indecomposable-trades-size25.md")},
        "round28_extendable_moments_REPORT": {"path": "research/experiments/w37-extendable-moments-round28-20261227/REPORT.md", "sha256": sha("research/experiments/w37-extendable-moments-round28-20261227/REPORT.md"), "lines": "94-99 independent containment audit a25 partial both, containment[], a28 partial_spread false containment[]; scope limited"},
        "round28_extendable_moments_certificate": {"path": "research/experiments/w37-extendable-moments-round28-20261227/certificate.json", "sha256": sha("research/experiments/w37-extendable-moments-round28-20261227/certificate.json")},
        "w37_trade_below24_round8_REPORT": {"path": "research/experiments/w37-trade-below24-round8-20261226/REPORT.md", "sha256": sha("research/experiments/w37-trade-below24-round8-20261226/REPORT.md"), "lines": "65-68 a28 nonpartial example already known"},
        "w37_trades25_git_commit_adding_a25_hint": "856f769bc5 (2026-12-26 15:10:20 +0900 round7); a25 file first added there per git log -p",
    },
    "scripts": {
        "audit.py": sha("scratch/beyond24-audit-round29/audit.py"),
        "provenance.py": sha("scratch/beyond24-audit-round29/provenance.py"),
    },
}
(HERE / "results/summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False) + "\n")
print("wrote results/summary.json", (HERE / "results/summary.json").stat().st_size, "bytes")
