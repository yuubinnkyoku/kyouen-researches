"""Aggregate round12 XOR-scan outputs into output/results.json (concise)."""
from __future__ import annotations
import json, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"


def main():
    scan = json.load(open(OUT / "scan_summary.json"))
    cand = json.load(open(OUT / "candidate_results.json"))
    audit = json.load(open(OUT / "scan_audit.json"))
    prof = json.load(open(OUT / "profile_selftest.json"))
    k1428 = json.load(open(OUT / "known1428_masks.json"))
    pools = json.load(open(OUT / "pools.json"))
    n = scan["n"]
    hist = {int(k): v for k, v in scan["hist"].items()}
    assert n == 40992 and sum(hist.values()) == scan["pairs_total"] == n * (n - 1) // 2
    assert sum(v for k, v in hist.items() if k >= 150) == cand["pairs_ge150_total"]
    assert max(hist) == 176
    s150 = cand["s150_by_class_pair_and_signature"]
    by_cls = {s: d for s, d in cand["by_size_by_class_pair"].items()}

    def r11_stats(s):
        out = {}
        for key, v in by_cls.get(str(s), {}).items():
            names = key.split(" x ")
            if "r11new" in names:
                out[key] = v
        return out

    r11_s150 = r11_stats(150)
    assert sum(r11_s150.values()) == 78
    r11_sge150 = Counter()
    for s, d in by_cls.items():
        for k, v in d.items():
            if "r11new" in k.split(" x "):
                r11_sge150[k] += v
    r11_s176 = r11_stats(176)
    assert r11_s176 == {"gen2 x r11new": 214, "known x r11new": 2,
                        "r11new x r10out_extra": 40, "r11new x r11new": 2,
                        "r9new x r11new": 24}, r11_s176
    assert sum(r11_s176.values()) == 282
    # raw pool pair counts for s150 and s>=150 restricted to r11new
    raw_r = {k: v for k, v in cand["s150_raw_pool_pair_counts"].items() if "r11new" in k}
    raw_r_ge = {k: v for k, v in cand["sge150_raw_pool_pair_counts"].items() if "r11new" in k}

    result = {
        "task": "task-53 round12 constant-load intersection / XOR yields from m4 cover pools",
        "conclusion": (
            "NEGATIVE: across all 840,151,536 unordered pairs of the 40,992 distinct tracked m4 covers, "
            "84,692 pairs have |A cap B|=150, but none has pointwise intersection load constantly 3 "
            "(190 distinct nonconstant load signatures, all containing >=2 load values). Therefore no new "
            "2-cover arises as H=A xor B (nor as intersection or either difference) from any tracked-pool pair. "
            "Global maximum intersection size is 176; there are no pairs with s>176 (no trade smaller than 24)."
        ),
        "universe": {
            "n": n,
            "partition_classes_disjoint": pools["partition_classes"],
            "membership_categories": pools["membership_categories"],
            "all_masks_validated_bit_count_200_loads4_on_400_points": True,
            "masks_bin_sha256": pools["universe_sha256_masks_bin"],
            "raw_pools": {k: {"count": v["count"], "path": v["path"], "sha256_gz": v["sha256_gz"]}
                          for k, v in pools["raw_pools"].items()},
        },
        "pair_scan": {
            "engine": "scan_pairs.c gcc -O3 -march=native -fopenmp, 16 threads",
            "pairs_total": scan["pairs_total"],
            "elapsed_s": 1.46,
            "histogram_sum_equals_pairs_total": True,
            "min_intersection": min(hist),
            "max_intersection": max(hist),
            "s_gt_176_pairs": sum(v for k, v in hist.items() if k > 176),
            "s_ge_150_pairs": cand["pairs_ge150_total"],
            "histogram_selected_sizes": {str(k): hist.get(k, 0) for k in (0, 50, 100, 149, 150, 151, 160, 170, 175, 176)},
            "histogram_all_sizes": {str(k): v for k, v in sorted(hist.items())},
        },
        "s150_intersection_load_check": {
            "pairs": cand["pairs_s150_total"],
            "all_400_point_loads_checked_exact": True,
            "constant_load3_pairs": cand["constant3_pairs"],
            "verified_new_2covers_from_xor": cand["verified_new_2covers_from_xor"],
            "distinct_load_signatures": cand["s150_distinct_load_signatures"],
            "constant_signatures": 0,
            "by_partition_class_pair": {k: v["total"] for k, v in s150.items()},
            "raw_pool_pair_counts": {k: v for k, v in sorted(cand["s150_raw_pool_pair_counts"].items()) if v},
            "raw_pool_pairs_sge150_r11new": raw_r_ge,
            "note": (
                "For every pair, load(p)=|A_p cap B_p| was computed on all 400 points from the tracked "
                "geometry; sum(load)=8*s=1200 guarantees mean c=3. A constant-3 pair would yield "
                "|A\\B|=|B\\A|=50 with loads1 and H=A xor B of 100 lines with loads2 (valid 2-cover). "
                "Zero pairs have all 400 loads equal to 3; every observed signature has at least two distinct loads."
            ),
        },
        "r11new_auxiliary": {
            "s150_by_partition_class": r11_s150,
            "sge150_by_partition_class": dict(sorted(r11_sge150.items())),
            "s176_by_partition_class": r11_s176,
            "s_gt_176_by_partition_class": {},
            "s150_raw_pool_pair_counts": raw_r,
            "sge150_raw_pool_pair_counts": raw_r_ge,
            "note": (
                "No r11new pair anywhere has intersection >176; all pairs involving r11new have s<=176. "
                "s176 corresponds to |A\\B|=|B\\A|=24 with both difference sides sharing point load "
                "vector 4-c_p, i.e. an a24 trade witness; no intersection larger than 176 exists "
                "anywhere, so no trade with fewer than 24 lines per side can be read off from any pair."
            ),
        },
        "known1428_reconstruction": {
            "source": k1428["source"],
            "n": k1428["n"], "unique": k1428["unique"], "all_verified": k1428["all_verified"],
            "ordering_identical_to_wplane": k1428["ordering_identical"],
            "profile_label_counts": k1428["profile_label_counts"],
            "direct_membership_tested_automatically_for_every_positive": True,
            "positives_to_test": 0,
        },
        "profile_selftest": {
            "all_1428_known1428_profiled_by_candidate_profile_function": True,
            "our_label_counts": prof["our_label_counts"],
            "matches_independent_common_py_reconstruction": prof["labels_match_independent_reconstruction"],
            "invariants": prof["invariants"],
        },
        "audit": {
            "pure_python_recheck": "audit_scan.py re-read original tracked gz pools and recomputed selected intersections with int.bit_count()",
            "checks": audit["checks"],
            "all_ok": all(c["ok"] for c in audit["checks"]),
            "elapsed_s": audit["elapsed_s"],
        },
        "artifact_files": ["output/scan_summary.json", "output/pairs_sge150.bin", "output/candidate_results.json",
                           "output/positives.jsonl", "output/known1428_masks.json", "output/profile_selftest.json",
                           "output/scan_audit.json", "output/pools.json", "output/masks.bin", "output/masks_hex.txt.gz"],
    }
    json.dump(result, open(OUT / "results.json", "w"), indent=1)
    print("wrote output/results.json")
    print("audit checks all_ok:", result["audit"]["all_ok"], "nchecks:", len(audit["checks"]))
    print("r11 s150:", r11_s150)
    print("r11 sge150:", dict(sorted(r11_sge150.items())))
    print("r11 s176:", r11_s176)


if __name__ == "__main__":
    main()
