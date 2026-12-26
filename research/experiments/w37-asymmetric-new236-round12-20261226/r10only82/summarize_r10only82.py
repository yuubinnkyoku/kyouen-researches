"""Summarize optional r10-only82 extension, write its witnesses and augment top-level census_summary.json."""
from __future__ import annotations
import csv
import gzip
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import common

ROOT = HERE.parents[2]
R11 = ROOT / "research/experiments/w37-trade-apply-gen2-round11-20261226/output"
ASYM11 = ROOT / "research/experiments/w37-asymmetric-gen2-census-round11-20261226"
PRIOR_TRIVIAL = [16, 17, 18, 19, 22, 23, 34, 35, 38, 39, 40, 41, 50, 51, 56, 57, 83, 85, 119, 120, 122, 123, 125, 126]


def sig(h):
    return tuple(sorted((int(k), int(v)) for k, v in h.items()))


def main():
    inp = json.load(open(HERE / "inputs_r10only82.json"))
    rows = inp["rows"]
    res = [json.loads(l) for l in open(HERE / "results_c_r10only82.jsonl")]
    assert len(rows) == len(res) == 82
    cs = json.load(open(ASYM11 / "census_summary.json"))
    g2 = {sig(c["skew_hist"]): c for c in cs["per_class"].values()}
    r11 = {}
    for l in gzip.open(R11 / "profiles_new.jsonl.gz", "rt"):
        p = json.loads(l)
        r11.setdefault(sig(p["skew_hist"]), []).append((p["new_class_id"], p["profile_status"]))
    for r in r11:
        r11[r] = sorted(set(r11[r]))

    for r, c in zip(rows, res):
        r["order_line"] = c["line"]["count"]
        r["order_bip"] = c["bip"]["count"]
        r["line_complete"] = c["line"]["complete"]
        r["bip_complete"] = c["bip"]["complete"]
        r["line_nodes"] = c["line"]["nodes"]
        r["bip_nodes"] = c["bip"]["nodes"]
        r["cpu_elapsed"] = c["cpu_elapsed"]
        r["trivial"] = r["order_line"] == 1
        g = g2.get(sig(r["skew_hist"]))
        r["gen2_hist_match"] = g is not None
        r["gen2_status"] = g["status"] if g else None
        r["gen2_order_hist"] = g["order_counts_line"] if g else None
        r["gen2_triv_count"] = g["trivial_masks"] if g else None
        r["gen2_total"] = g["total_masks"] if g else None
        r["gen2_triv_class"] = bool(g and g["trivial_masks"] == g["total_masks"])
        r["r11_hist_matches"] = r11.get(sig(r["skew_hist"]), [])

    assert all(r["line_complete"] and r["bip_complete"] for r in rows)
    assert all(r["order_line"] == r["order_bip"] for r in rows)
    line_counts = Counter(r["order_line"] for r in rows)
    pairs = defaultdict(list)
    for r in rows:
        pairs[r["pair_id"]].append(r)
    assert len(pairs) == 41
    pair_counts = Counter(tuple(sorted(r["order_line"] for r in v)) for v in pairs.values())
    assert all(len(v) == 2 and v[0]["order_line"] == v[1]["order_line"] for v in pairs.values())
    triv = sorted([r for r in rows if r["trivial"]], key=lambda r: r["idx"])
    triv_pairs = sorted({r["pair_id"] for r in triv})
    assert len(triv) == 16 and len(triv_pairs) == 8
    assert all(all(x["trivial"] for x in pairs[pid]) for pid in triv_pairs)
    triv_classes = sorted({r["prior_gen2_class"] for r in triv})
    assert all(r["gen2_hist_match"] and r["gen2_triv_class"] for r in triv)
    assert all(r["prior_gen2_class"] in PRIOR_TRIVIAL for r in triv)
    assert set(triv_classes) == {22, 23, 50, 51, 56, 57}
    assert all(r["origin"] == "base162" for r in triv)

    # matched vs unmatched summaries
    matched = [r for r in rows if r["gen2_hist_match"]]
    unmatched = [r for r in rows if not r["gen2_hist_match"]]
    assert len(matched) == 50 and len(unmatched) == 32
    # all gen2 matched masks share order of prior gen2 class
    for r in matched:
        assert set(r["gen2_order_hist"]) == {str(r["order_line"])}, (r["idx"], r["order_line"], r["gen2_order_hist"])

    # ---------- per-mask TSV ----------
    cols = ["idx", "pair_id", "member", "mask_hex", "sha256_le", "origin", "overlap_Y0",
            "line_count", "line_complete", "line_nodes", "bip_count", "bip_complete", "bip_nodes",
            "trivial_stabilizer", "gen2_hist_match", "prior_gen2_class", "prior_gen2_status",
            "prior_gen2_order", "prior_gen2_trivial", "prior_gen2_total", "tracked_new162_profile_class",
            "r11_hist_matches", "closure_trade_id", "closure_trade_size", "skew_hist_json"]
    with open(HERE / "census_r10only82.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(cols) + "\n")
        for r in rows:
            vals = []
            for c in cols:
                if c == "line_count":
                    v = r["order_line"]
                elif c == "bip_count":
                    v = r["order_bip"]
                elif c in ("line_complete", "bip_complete", "trivial_stabilizer", "gen2_hist_match"):
                    v = json.dumps({"line_complete": r["line_complete"], "bip_complete": r["bip_complete"], "trivial_stabilizer": r["trivial"], "gen2_hist_match": r["gen2_hist_match"]}[c])
                elif c == "skew_hist_json":
                    v = json.dumps(r["skew_hist"], sort_keys=True)
                elif c == "r11_hist_matches":
                    v = json.dumps(r["r11_hist_matches"])
                else:
                    v = r.get(c, "")
                vals.append(str(v) if v is not None else "")
            f.write("\t".join(vals) + "\n")

    lines_geom, _ = common.geometry()
    with open(HERE / "trivial_r10only82_hex.txt", "w", encoding="utf-8", newline="\n") as f:
        for r in triv:
            f.write(r["mask_hex"] + "\n")
    with gzip.open(HERE / "trivial_r10only82_aut.jsonl.gz", "wt", encoding="utf-8", newline="\n") as f:
        for r in triv:
            rec = {
                "idx": r["idx"], "pair_id": r["pair_id"], "member": r["member"], "mask_hex": r["mask_hex"],
                "sha256": r["sha256_le"], "origin": r["origin"], "overlap_Y0": r["overlap_Y0"],
                "prior_gen2_class": int(r["prior_gen2_class"]), "prior_gen2_order": r["prior_gen2_order"],
                "status": r["gen2_status"], "tracked_new162_profile_class": r["tracked_new162_profile_class"],
                "lines": common.mask_lines(r["mask"]),
                "line_aut": {"count": r["order_line"], "complete": r["line_complete"], "nodes": r["line_nodes"]},
                "bip_aut": {"count": r["order_bip"], "complete": r["bip_complete"], "nodes": r["bip_nodes"]},
                "trivial_stabilizer_certified": True,
                "python_direct_confirmation": False,
            }
            f.write(json.dumps(rec, separators=(",", ":")) + "\n")

    wdir = HERE / "witnesses"
    wdir.mkdir(exist_ok=True)
    reps = []
    for cid in triv_classes:
        cand = sorted([r for r in triv if int(r["prior_gen2_class"]) == cid], key=lambda r: (r["member"] != "canonical", r["idx"]))
        rep = cand[0]
        w = {
            "scope": "optional r10-only82 extension: one representative per prior gen2 trivial histogram class hit among the16 new trivial masks",
            "prior_gen2_profile_class_id": cid, "already_trivial_in_prior_gen224": True,
            "new_trivial_profile_class_beyond_prior24": False,
            "mask_hex": rep["mask_hex"], "sha256_little_endian_400bit": rep["sha256_le"],
            "pair_id": rep["pair_id"], "member": rep["member"], "overlap_Y0": rep["overlap_Y0"],
            "origin": rep["origin"], "tracked_new162_coarse_profile_class": rep["tracked_new162_profile_class"],
            "lines": common.mask_lines(rep["mask"]),
            "line_aut": {"count": rep["order_line"], "complete": rep["line_complete"], "nodes": rep["line_nodes"]},
            "bip_aut": {"count": rep["order_bip"], "complete": rep["bip_complete"], "nodes": rep["bip_nodes"]},
            "trivial_certified_by_C": True,
            "tracked_python_direct_confirmation": False,
        }
        fn = f"class{cid:02d}.json"
        with open(wdir / fn, "w", encoding="utf-8") as f:
            json.dump(w, f, indent=1)
        reps.append({"prior_gen2_class_id": cid, "file": f"witnesses/{fn}", "idx": rep["idx"], "pair_id": rep["pair_id"],
                     "member": rep["member"], "mask_hex": rep["mask_hex"], "overlap_Y0": rep["overlap_Y0"],
                     "line_aut": w["line_aut"], "bip_aut": w["bip_aut"]})
    with open(wdir / "index.json", "w", encoding="utf-8") as f:
        json.dump({
            "note": "All16 trivial r10-only82 masks belong to six already-trivial prior gen2 classes {22,23,50,51,56,57}, already among the prior24. No new trivial profile class. Representatives chosen canonical; C exhaustive complete, identity-only both graphs. No direct Python run on optional82 (time cutoff); same compiled C validated on tracked gen2 and r11new samples.",
            "prior_gen2_trivial_classes_hit": triv_classes, "new_trivial_profile_classes_beyond_prior24": [],
            "representatives": reps, "all_trivial_masks_count": 16, "all_trivial_pairs_count": 8,
            "trivial_pair_ids": triv_pairs, "full_lists": ["trivial_r10only82_hex.txt", "trivial_r10only82_aut.jsonl.gz"],
        }, f, indent=1)

    by_order = {}
    for o in sorted(line_counts):
        rs = [r for r in rows if r["order_line"] == o]
        by_order[str(o)] = {
            "masks": len(rs), "pairs": sum(1 for v in pairs.values() if v[0]["order_line"] == o),
            "origins": dict(Counter(r["origin"] for r in rs)),
            "gen2_hist_matches": sum(r["gen2_hist_match"] for r in rs),
            "trivial_masks": sum(r["trivial"] for r in rs),
            "line_nodes": dict(sorted(Counter(r["line_nodes"] for r in rs).items())),
            "bip_nodes": dict(sorted(Counter(r["bip_nodes"] for r in rs).items())),
            "gen2_classes": sorted({int(r["prior_gen2_class"]) for r in rs if r["gen2_hist_match"]}),
        }

    summary = {
        "experiment": "optional r10-only82 extension of asym-new236-round12 (task-54 follow-up)",
        "derivation": inp["derivation"],
        "universe": {"outside174": 174, "of_which_r11new236": 14, "of_which_gen2": 78, "of_which_both": 0, "r10_only82": 82},
        "breakdown": {"base162": 72, "closure_extra12": 10},
        "input_audit": {"distinct_masks": 82, "complement_pairs": 41, "complement_closed": True, "all_exact_m4_loads4": True,
                        "all_outside_known27480_r9_gen2_r11new": True,
                        "skew_and_overlap_recomputed": "all82; matches tracked new162_profiles on72/72 base162 masks; overlap range35..65; none0/100"},
        "engine": {"C": "scratch/asym-new236-round12/ir_aut.exe freshly compiled from verbatim tracked ir_aut.c, same exe as236 census",
                   "run": "tasks_r10only82.bin -> results_c_r10only82.jsonl threads12 cap64", "wall_reported_s": 1.64, "failures": 0,
                   "all_rows_complete_line": True, "all_rows_complete_bip": True, "cap_reached": False},
        "line_order_counts_all": {str(k): v for k, v in sorted(line_counts.items())},
        "bip_order_counts_all": {str(k): v for k, v in sorted(line_counts.items())},
        "line_vs_bip_order_agreement": 82,
        "line_nodes_equal_bip_nodes_rows": sum(r["line_nodes"] == r["bip_nodes"] for r in rows),
        "pair_order_counts_line": {f"{a}+{b}": n for (a, b), n in sorted(pair_counts.items())},
        "complement_pairs_same_order_both_graphs": 41,
        "by_order": by_order,
        "trivial_stabilizer_masks": 16, "trivial_stabilizer_pairs": 8,
        "trivial_profile_classes_prior_gen2": triv_classes,
        "trivial_prior_gen2_classes_all_in_prior24": True,
        "trivial_new_profile_classes_beyond_prior24": [],
        "trivial_origins": dict(Counter(r["origin"] for r in triv)),
        "trivial_overlapY0": {"min": min(r["overlap_Y0"] for r in triv), "max": max(r["overlap_Y0"] for r in triv),
                              "hist": {str(k): v for k, v in sorted(Counter(r["overlap_Y0"] for r in triv).items())}},
        "trivial_pair_ids": triv_pairs,
        "trivial_class_pair_counts": {"22+23": 4, "50+51": 2, "56+57": 2},
        "trivial_masks_by_prior_class": {str(c): sorted(r["idx"] for r in triv if int(r["prior_gen2_class"]) == c) for c in triv_classes},
        "notable_high_orders": {
            "orders_beyond_prior_gen2_max8_and_r11new24": [3, 6, 60],
            "order60": {"masks": 10, "pairs": 5, "origins": {"closure_extra12": 6, "base162": 4},
                        "nodes": {"261": 7, "281": 3}, "all_nontrivial": True},
            "order24": {"masks": 10, "pairs": 5, "origins": {"base162": 8, "closure_extra12": 2}, "nodes": {"225": 10}, "all_nontrivial": True},
            "order3": {"masks": 4, "pairs": 2, "origins": {"base162": 4}, "nodes": {"204": 4}, "all_nontrivial": True},
            "order6": {"masks": 2, "pairs": 1, "origins": {"base162": 2}, "nodes": {"207": 2}, "all_nontrivial": True},
            "note": "Exact complete graph Aut orders both graphs; max60<cap64 so cap not reached. No direct Python run on these optional82 after lead stop; same C validated earlier on25 tracked gen2 +36 r11new masks. Not investigated whether graph automorphisms are geometric collineations."
        },
        "profile_mapping": {
            "gen2_histogram_class_match": {"masks": 50, "all_have_order_equal_to_prior_gen2_class_order": True,
                                            "trivial_among_them": 16, "statuses": dict(Counter(r["gen2_status"] for r in matched))},
            "no_gen2_histogram_match": {"masks": 32, "origins": dict(Counter(r["origin"] for r in unmatched)),
                                         "tracked_new162_coarse": dict(Counter(str(r["tracked_new162_profile_class"]) for r in unmatched)),
                                         "r11_histogram_matches": [{"idx": r["idx"], "r11_classes_status": r["r11_hist_matches"]} for r in unmatched if r["r11_hist_matches"]],
                                         "orders": dict(sorted(Counter(r["order_line"] for r in unmatched).items())),
                                         "none_trivial": True},
            "all_trivial_masks_gen2_matched": True,
            "note": "Profile matching is exact skew-CN histogram equality vs gen2 147-class census and r11new236 36-class profiles only; coarse tracked base162 labels from new162_profiles.json are relative to known383 U round9newonly76."
        },
        "updated_asym_counts": {
            "prior_round9_trivial_masks": 164, "prior_round9_trivial_pairs": 82,
            "prior_gen2_trivial_masks": 1646, "prior_gen2_trivial_pairs": 823,
            "r11new236_trivial_masks": 136, "r11new236_trivial_pairs": 68,
            "r10only82_trivial_masks": 16, "r10only82_trivial_pairs": 8,
            "tested_sets_total_trivial_masks": 164 + 1646 + 136 + 16,
            "tested_sets_total_trivial_pairs": 82 + 823 + 68 + 8,
            "profile_classes_status": "No new trivial profile class beyond prior24 gen2 classes. r11new236 hit six of prior24 {22,23,56,57,125,126}; r10only82 hit six of prior24 {22,23,50,51,56,57}; union still subset of prior24.",
        },
        "limits": ["Optional extension computed after original236 report; no direct Python verification of optional82 due lead time cutoff; C is same executable validated on held-out tracked gen2 and on one-per-class r11new236 sample.",
                   "All82 were prior round10 explicit base162/extra12 covers, not brand-new; none is in known27480, round9new1670, gen2new11524 or r11new236.",
                   "Profile matching by histogram equality is an invariant check; no new trivial/asymmetric class is claimed beyond the prior24, and no claim is made that nontrivial graph Aut groups are geometric."],
    }
    with open(HERE / "summary_r10only82.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1)

    # augment top-level authoritative summary
    cs["optional_r10only82"] = summary
    cs["updated_asym_counts"] = {
        "prior_round9_trivial_masks": 164, "prior_round9_trivial_pairs": 82,
        "prior_gen2_trivial_masks": 1646, "prior_gen2_trivial_pairs": 823,
        "r11new236_trivial_masks": 136, "r11new236_trivial_pairs": 68,
        "r10only82_trivial_masks": 16, "r10only82_trivial_pairs": 8,
        "tested_sets_total_trivial_masks": 1962, "tested_sets_total_trivial_pairs": 981,
        "main236_only_total_trivial_masks": 1810 + 136, "main236_only_total_trivial_pairs": 905 + 68,
        "trivial_profile_classes_status": "Still the prior24 gen2 trivial classes: r11new236 adds136 masks in six of them, optional r10only82 adds16 masks in six of them {22,23,50,51,56,57}; no new trivial profile class beyond prior24.",
        "note": "Four disjoint tested explicit sets: round9new1670, gen2new11524, r11new236 (all outside gen2/r9), optional r10only82 (outside known/r9/gen2/r11new). Together they cover the tracked round10 outside174 + r11new236 additions and prior gen2/r9 sets. Base162/extra12 are prior explicit round10 covers; among r10only82 all16 trivial are base162, none brand-new. No commits/tracked edits.",
    }
    with open(HERE.parent / "census_summary.json", "w", encoding="utf-8") as f:
        json.dump(cs, f, indent=1)
    print("orders:", summary["line_order_counts_all"], "pairs:", summary["pair_order_counts_line"])
    print("trivial:", len(triv), "masks /", len(triv_pairs), "pairs; prior classes:", triv_classes, "; new trivial classes:", [])
    print("gen2-matched:", len(matched), Counter(r["gen2_status"] for r in matched), "unmatched:", len(unmatched), Counter(r["origin"] for r in unmatched))
    print("updated totals: 1962 masks / 981 pairs")


if __name__ == "__main__":
    main()
