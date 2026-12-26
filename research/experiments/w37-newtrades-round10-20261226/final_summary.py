"""Assemble scratch/newtrades-round10/final_summary.json from stage outputs."""
from __future__ import annotations
import gzip, json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def J(name):
    return json.load(open(HERE / name))


def main():
    hs = J("hist_scan.json")
    cb = J("catalog_build_summary.json")
    dec = J("decompose_summary.json")
    low = J("lower_decomp_summary.json")
    sw = J("trade_switch_summary.json")
    cl = J("closure_summary.json")
    prof = J("new162_profiles.json")["summary"]
    const = J("constant_load_results.json")
    out_ver = J("trade_switch_outside_verified.json")["summary"]
    ext_ver = J("closure_extra_verified.json")["summary"]
    summary = {
        "experiment": "w37-newtrades-round10 / task-42",
        "scope": "new1670 m4 covers (round9) vs known maximal27480 m4 catalog, plus derived trade-switching closure",
        "status": "COMPLETE; positives verified; no tracked edits",
        "catalog_reconstruction": {
            "known_maximal": cb["known_count"], "new1670": cb["new_count"],
            "known_groups": cb["known_groups"], "new_overlap_known": cb["new_overlap_known"],
            "all_known_verified_loads4": cb["known_verify_bad"] == 0,
            "all_new_verified_loads4": cb["new_verify_bad"] == 0,
            "augmented_catalog_size": cb["known_count"] + cb["new_count"],
        },
        "intersections": {
            "new_vs_new_unordered_distinct_pairs": hs["new_new_pairs"],
            "new_vs_known_ordered_cross_pairs": hs["new_known_pairs"],
            "max_new_new": max(int(k) for k in hs["hist_new_new"]),
            "max_new_known": max(int(k) for k in hs["hist_new_known"]),
            "counts_gt176_new_new": hs["gt176_count_new_new"],
            "counts_gt176_new_known": hs["gt176_count_new_known"],
            "counts_at_176_new_new": hs["hist_new_new"]["176"],
            "counts_at_176_new_known": hs["hist_new_known"]["176"],
            "counts_at_150_new_new": hs["hist_new_new"]["150"],
            "counts_at_150_new_known": hs["hist_new_known"]["150"],
            "counts_at_100_new_new": hs["hist_new_new"]["100"],
            "counts_at_100_new_known": hs["hist_new_known"]["100"],
            "counts_at_50_new_new": hs["hist_new_new"]["50"],
            "counts_at_50_new_known": hs["hist_new_known"]["50"],
            "counts_at_0_new_new_complement_pairs": hs["hist_new_new"]["0"],
            "counts_at_0_new_known": hs["hist_new_known"].get("0", 0),
            "full_histograms_file": "hist_scan.json",
            "high_pair_witnesses_files": ["high_pairs_nn.jsonl.gz", "high_pairs_nk.jsonl.gz"],
        },
        "trade_decomposition": {
            "main_threshold_s_ge_150": {
                "pairs_decomposed": dec["records"],
                "all_differences_single_connected_component": True,
                "components_sizes_counts": dec["partitions"],
                "distinct_component_trades": dec["distinct_component_trades"],
                "trade_size_histogram_distinct": dec["trade_size_histogram_distinct"],
                "min_component_size": 24,
                "components_below24": dec["low_components_below24"],
                "outside_catalog_intermediates": dec["outside_catalog_intermediate_covers"],
                "note": "s=176 corresponds to side a=24; s=150..175 to a=25..50",
            },
            "sensitivity_s_140_to_149": low,
            "combined_s_ge_140_pairs": dec["records"] + low["pairs_decomposed"],
            "combined_all_connected": True,
        },
        "trade_switching_on_augmented_catalog": {
            "trades_applied": sw["trades"], "applicable_events": sw["events"],
            "events_from_known_sources": sw["events_known_source"], "events_from_new1670_sources": sw["events_new_source"],
            "targets_in_known27480": sw["events_target_in_known"], "targets_in_new1670": sw["events_target_in_new"],
            "events_to_outside_catalog": sw["events_target_outside"],
            "distinct_outside_catalog_covers": sw["outside_distinct_masks"],
            "per_size": sw["per_size"],
            "outside_covers_verification": out_ver,
            "outside_profiles_and_Y0": prof,
            "root_reported_additional_verification": {
                "direct_CaDiCaL_splits": "162/162 UNSAT (0 split witnesses)",
                "overlapY0": "35..65, none100",
                "unseen_profile_breakdown": "100 covers in 29 skew-profile classes new vs known383 U round9new76; 40 covers in 12 round9-profile classes; 22 covers in 12 known-profile classes",
            },
        },
        "second_generation_closure": {
            "method": "apply same 2,955 trades to the 162-cover frontier, then to newly found covers, iterate to saturation",
            "waves": cl["waves"], "extra_distinct_covers": cl["extra_beyond_base162"],
            "extra_verification": ext_ver,
            "total_outside_original_29150_catalog": cl["total_outside_original29150"],
            "note": "12 extras are complement-closed 6 pairs, all from a24 trades; not independently profiled/split-tested in this task",
        },
        "constant_point_load_scan": {
            "hits_constant_intersection_r1_r2_r3": len(const["hits"]),
            "new_2covers_derived": const["new_2cover_count"],
            "outside_catalog_m4_derived": const["outside_catalog_m4_count"],
            "candidate_counts_at_s50_s100_s150": const["stats"],
            "method": "all pairs at s in {50,100,150}; s=50*r necessary for constant intersection load r; r=2 intersection would be a 2cover, r=3 xor a 2cover, r=1 complement(xor) a 2cover",
            "trivial_s0_new_new_complement_pairs": 835,
            "new_vs_Y0": const["new-Y0"], "known_vs_Y0": const["known-Y0"],
            "Y0_mask_hex": const["Y0"]["mask_hex"], "Y0_size": const["Y0"]["size"], "Y0_loads_all": const["Y0"]["loads_all"],
        },
        "auxiliary_exploratory": {
            "new162_vs_known_new_new162_intersection_scan": "max176, no s>176; high s>=150 counts ext-known474, ext-new322, ext-ext42; NOT decomposed or used for trade claims",
            "files": ["extra_scan_quick.json"],
        },
        "key_artifact_files": {
            "all_174_outside_original_catalog_masks_gz": "outside174_masks.txt.gz",
            "new_outside_catalog_base162_masks_gz": "trade_switch_outside_masks.txt.gz",
            "new_outside_catalog_base162_witnesses": "trade_switch_outside.json",
            "new_outside_catalog_base162_verification": "trade_switch_outside_verified.json",
            "new162_profiles": "new162_profiles.json",
            "second_wave_extra_covers": "closure_extra_covers.json",
            "second_wave_extra_verification": "closure_extra_verified.json",
            "all_distinct_trades": "distinct_trades.jsonl.gz",
            "constant_load_results": "constant_load_results.json",
            "catalog_known_masks_gz": "known27480_masks.txt.gz",
            "catalog_new_masks_gz": "new1670_masks.txt.gz",
        },
    }
    json.dump(summary, open(HERE / "final_summary.json", "w"), indent=1)
    print("wrote final_summary.json", len(json.dumps(summary)), "bytes")


if __name__ == "__main__":
    main()
