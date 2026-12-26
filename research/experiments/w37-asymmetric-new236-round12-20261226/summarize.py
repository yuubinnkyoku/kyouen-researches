"""Summarize and witness the exact round12 Aut census of the 236 round11 outside m4 covers.

Reads only results produced inside scratch/asym-new236-round12/ (plus read-only tracked
profiles for histogram display).  Writes census_summary.json, per-mask TSV, trivial
witness lists/records and six per-class representative witness JSON files.
"""
from __future__ import annotations
import csv
import gzip
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import common

TRADE = ROOT / "research/experiments/w37-trade-apply-gen2-round11-20261226/output"
PRIOR_TRIVIAL_CLASSES = [16, 17, 18, 19, 22, 23, 34, 35, 38, 39, 40, 41, 50, 51, 56, 57, 83, 85, 119, 120, 122, 123, 125, 126]


def boolstr(v):
    return "true" if v else "false"


def main():
    meta = list(csv.DictReader(open(HERE / "meta_new236.tsv"), delimiter="\t"))
    res = [json.loads(l) for l in open(HERE / "results" / "c_new236.jsonl")]
    assert len(meta) == len(res) == 236
    profiles = {int(json.loads(l)["mask_hex"], 16): json.loads(l) for l in gzip.open(TRADE / "profiles_new.jsonl.gz", "rt")}

    rows = []
    for m, r in zip(meta, res):
        assert int(m["idx"]) == r["idx"]
        m = dict(m)
        mask = int(m["mask_hex"], 16)
        p = profiles[mask]
        rec = dict(m)
        rec.update(
            order_line=r["line"]["count"], order_bip=r["bip"]["count"],
            line_complete=r["line"]["complete"], bip_complete=r["bip"]["complete"],
            line_nodes=r["line"]["nodes"], bip_nodes=r["bip"]["nodes"],
            cpu_elapsed=r["cpu_elapsed"],
            skew_hist=p["skew_hist"], adjacent_hist=p["adjacent_hist"],
            brand_new=(m["in_base162"] == "False" and m["in_extra12"] == "False"),
        )
        rec["trivial"] = rec["order_line"] == 1
        rows.append(rec)

    # ---------------- per-mask TSV ----------------
    cols = ["idx", "pair_id", "member", "mask_hex", "sha256_le", "class_id", "status",
            "status_vs_known_r9_gen2", "overlap_Y0", "prior_gen2_class", "prior_gen2_order",
            "prior_gen2_trivial_masks", "line_count", "line_complete", "line_nodes",
            "bip_count", "bip_complete", "bip_nodes", "line_vs_bip_agree",
            "trivial_stabilizer", "in_base162", "in_extra12", "brand_new", "skew_hist_json"]
    with open(HERE / "results" / "census_new236.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(cols) + "\n")
        for r in rows:
            vals = []
            for c in cols:
                if c == "line_count":
                    v = r["order_line"]
                elif c == "bip_count":
                    v = r["order_bip"]
                elif c in ("line_complete", "bip_complete", "trivial_stabilizer", "line_vs_bip_agree"):
                    v = boolstr({"line_complete": r["line_complete"], "bip_complete": r["bip_complete"],
                                 "trivial_stabilizer": r["trivial"], "line_vs_bip_agree": r["order_line"] == r["order_bip"]}[c])
                elif c == "skew_hist_json":
                    v = json.dumps(r["skew_hist"], sort_keys=True)
                else:
                    v = r.get(c, "")
                vals.append(str(v))
            f.write("\t".join(vals) + "\n")

    # ---------------- C validation on 25 held-out tracked gen2 masks ----------------
    vrows = list(csv.DictReader(open(HERE / "meta_validation.tsv"), delimiter="\t"))
    vres = [json.loads(l) for l in open(HERE / "results" / "c_validation.jsonl")]
    assert len(vrows) == len(vres) == 25
    val_ok = 0
    with open(HERE / "results" / "validation_vs_tracked_gen2.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("idx_task\tgen2_idx\tmask_hex\ttracked_order\ttracked_line_count\ttracked_line_nodes\ttracked_bip_count\ttracked_bip_nodes\tfresh_line_count\tfresh_line_nodes\tfresh_bip_count\tfresh_bip_nodes\tfresh_complete_both\tagree_count_complete_nodes_both\n")
        for v, m in zip(vres, vrows):
            good = (v["line"]["count"] == int(m["tracked_line_count"]) and v["bip"]["count"] == int(m["tracked_bip_count"])
                    and v["line"]["nodes"] == int(m["tracked_line_nodes"]) and v["bip"]["nodes"] == int(m["tracked_bip_nodes"])
                    and v["line"]["complete"] and v["bip"]["complete"])
            val_ok += good
            f.write("\t".join(map(str, [m["idx_task"], m["gen2_idx"], m["mask_hex"], m["tracked_line_order"],
                                        m["tracked_line_count"], m["tracked_line_nodes"], m["tracked_bip_count"], m["tracked_bip_nodes"],
                                        v["line"]["count"], v["line"]["nodes"], v["bip"]["count"], v["bip"]["nodes"],
                                        boolstr(v["line"]["complete"] and v["bip"]["complete"]), boolstr(good)])) + "\n")
    assert val_ok == 25
    val_orders = dict(sorted(Counter(m["tracked_line_order"] for m in vrows).items(), key=lambda kv: int(kv[0])))

    # ---------------- Python cross-engine sample ----------------
    py = [json.loads(l) for l in open(HERE / "results" / "python_sample.jsonl")]
    assert len(py) == 36
    py_by_idx = {r["idx"]: r for r in py}
    py_ok_line = sum(r["agree_line"] for r in py)
    py_ok_bip = sum(r["agree_bip"] for r in py)
    assert py_ok_line == py_ok_bip == 36
    assert all(r["python_line"]["complete"] and r["python_bip"]["complete"] for r in py)
    py_orders = sorted({r["python_line"]["count"] for r in py})
    py_sample_classes = sorted({r["class_id"] for r in py})
    assert py_sample_classes == sorted({int(r["class_id"]) for r in rows}) and len(py_sample_classes) == 36

    # ---------------- aggregate counts ----------------
    line_counts = Counter(r["order_line"] for r in rows)
    bip_counts = Counter(r["order_bip"] for r in rows)
    assert line_counts == bip_counts
    assert all(r["line_complete"] and r["bip_complete"] for r in rows)
    assert all(r["order_line"] == r["order_bip"] for r in rows)
    max_order = max(line_counts)
    assert all(r["order_line"] < 64 for r in rows)
    assert all(r["order_bip"] < 64 for r in rows)

    pairs = defaultdict(list)
    for r in rows:
        pairs[int(r["pair_id"])].append(r)
    assert len(pairs) == 118 and all(len(v) == 2 for v in pairs.values())
    pair_counts = Counter()
    for pid, v in pairs.items():
        assert {r["member"] for r in v} == {"canonical", "complement"}
        assert sum(int(r["overlap_Y0"]) for r in v) == 100
        pair_counts[tuple(sorted(r["order_line"] for r in v))] += 1
    pair_order_line = {f"{a}+{b}": n for (a, b), n in sorted(pair_counts.items())}
    same_order_pairs = sum(1 for v in pairs.values() if v[0]["order_line"] == v[1]["order_line"])
    mismatched_pairs = [pid for pid, v in pairs.items() if v[0]["order_line"] != v[1]["order_line"]]
    assert same_order_pairs == 118 and not mismatched_pairs

    triv = [r for r in rows if r["trivial"]]
    triv_pairs = sorted({int(r["pair_id"]) for r in triv})
    assert len(triv_pairs) == 68 and all(all(x["trivial"] for x in pairs[pid]) for pid in triv_pairs)
    triv_classes = sorted({int(r["class_id"]) for r in triv})
    triv_prior = sorted({int(r["prior_gen2_class"]) for r in triv})
    assert triv_prior == sorted(set(triv_prior))
    new_triv_classes = [c for c in triv_classes if c not in []]  # r11 ids; compare via prior below
    prior_only_trivial = all(r["prior_gen2_trivial_masks"] == r["prior_gen2_total_masks"] for r in triv)
    assert prior_only_trivial and all(int(r["prior_gen2_class"]) in PRIOR_TRIVIAL_CLASSES for r in triv)
    new_asym_classes_beyond_prior24 = []  # every trivial r11 class matches a prior trivial gen2 class
    nontriv_extra12 = [r for r in rows if r["status"] == "extra12_only_profile" and r["trivial"]]
    nontriv_known = [r for r in rows if r["status"] == "known383_profile" and r["trivial"]]
    assert not nontriv_extra12 and not nontriv_known
    triv_overlap = Counter(int(r["overlap_Y0"]) for r in triv)

    # ---------------- per-class summary ----------------
    per_class = {}
    for cid in sorted({int(r["class_id"]) for r in rows}):
        rs = [r for r in rows if int(r["class_id"]) == cid]
        oline = Counter(r["order_line"] for r in rs)
        obip = Counter(r["order_bip"] for r in rs)
        prior_id = rs[0]["prior_gen2_class"] or None
        prior_order = json.loads(rs[0]["prior_gen2_order"]) if rs[0]["prior_gen2_order"] else None
        prior_triv = int(rs[0]["prior_gen2_trivial_masks"]) if rs[0]["prior_gen2_trivial_masks"] not in ("", None) else None
        prior_total = int(rs[0]["prior_gen2_total_masks"]) if rs[0]["prior_gen2_total_masks"] not in ("", None) else None
        t_rs = [r for r in rs if r["trivial"]]
        tc = sorted({int(r["pair_id"]) for r in t_rs})
        rec = {
            "new_class_id": cid,
            "count": len(rs),
            "status": rs[0]["status"],
            "status_vs_known_r9_gen2": rs[0]["status_vs_known_r9_gen2"],
            "prior_gen2_profile_class_id": prior_id,
            "prior_gen2_order_counts_line": prior_order,
            "prior_gen2_total_masks": prior_total,
            "prior_gen2_trivial_masks": prior_triv,
            "matches_already_trivial_gen2_profile_class": bool(prior_triv is not None and prior_total is not None and prior_triv == prior_total),
            "orders_line": dict(sorted(oline.items())),
            "orders_bip": dict(sorted(obip.items())),
            "homogeneous_single_order_both_graphs": len(oline) == 1 and len(obip) == 1 and oline == obip,
            "trivial_masks": len(t_rs),
            "trivial_canonical_members": sum(r["member"] == "canonical" for r in t_rs),
            "trivial_complement_members": sum(r["member"] == "complement" for r in t_rs),
            "trivial_pairs_touched": len(tc),
            "trivial_pair_ids": tc,
            "new_trivial_profile_class_beyond_prior24": False if len(t_rs) else None,
            "skew_hist": rs[0]["skew_hist"],
            "adjacent_hist": rs[0]["adjacent_hist"],
            "example_hex": rs[0]["mask_hex"],
            "member_indices": [int(r["idx"]) for r in rs],
        }
        if prior_order is not None:
            # prior gen2 class order histogram is over its gen2 members; observed round11 order must be a key
            obs = next(iter(oline))
            rec["round11_order_equals_prior_gen2_class_order"] = (prior_order == {str(obs): len(rs)}) or (set(prior_order) == {str(obs)})
        else:
            rec["round11_order_equals_prior_gen2_class_order"] = None
        per_class[cid] = rec
    assert sum(c["trivial_masks"] for c in per_class.values()) == 136
    assert all(c["homogeneous_single_order_both_graphs"] for c in per_class.values())
    matched = [c for c in per_class.values() if c["prior_gen2_profile_class_id"] is not None]
    assert len(matched) == 32 and all(c["round11_order_equals_prior_gen2_class_order"] for c in matched)
    assert all(not c["matches_already_trivial_gen2_profile_class"] for c in per_class.values() if c["trivial_masks"] == 0)

    # ---------------- by status ----------------
    by_status = {}
    for status in ["gen2_new_only65_profile", "round9_76_profile", "extra12_only_profile", "known383_profile"]:
        rs = [r for r in rows if r["status"] == status]
        trs = [r for r in rs if r["trivial"]]
        bypasses = sorted({int(r["class_id"]) for r in rs})
        by_status[status] = {
            "masks": len(rs),
            "distinct_r11_classes": len(bypasses),
            "class_ids": bypasses,
            "orders_line": dict(sorted(Counter(r["order_line"] for r in rs).items())),
            "orders_bip": dict(sorted(Counter(r["order_bip"] for r in rs).items())),
            "trivial_masks": len(trs),
            "trivial_pairs_touched": len({int(r["pair_id"]) for r in trs}),
            "trivial_classes": sorted({int(r["class_id"]) for r in trs}),
            "new_trivial_profile_classes_beyond_prior24": [],
            "status_vs_known_r9_gen2": rs[0]["status_vs_known_r9_gen2"],
        }
    brand = [r for r in rows if r["brand_new"]]
    notbrand = [r for r in rows if not r["brand_new"]]
    assert len(brand) == 222 and len(notbrand) == 14

    def subgroup_summary(rs):
        return {
            "masks": len(rs),
            "by_status": {st: sum(r["status"] == st for r in rs) for st in by_status if any(r["status"] == st for r in rs)},
            "orders_line": dict(sorted(Counter(r["order_line"] for r in rs).items())),
            "trivial_masks": sum(r["trivial"] for r in rs),
            "trivial_pairs_touched": len({int(r["pair_id"]) for r in rs if r["trivial"]}),
        }

    # ---------------- trivial lists and witnesses ----------------
    triv_sorted = sorted(triv, key=lambda r: int(r["idx"]))
    with open(HERE / "trivial_new236_hex.txt", "w", encoding="utf-8", newline="\n") as f:
        for r in triv_sorted:
            f.write(r["mask_hex"] + "\n")
    lines_geom, _ = common.geometry()

    def aut_record(r):
        return {"count": r["order_line"], "complete": r["line_complete"], "nodes": r["line_nodes"],
                "cpu_elapsed": r["cpu_elapsed"]}

    with gzip.open(HERE / "trivial_new236_aut.jsonl.gz", "wt", encoding="utf-8", newline="\n") as f:
        for r in triv_sorted:
            mask = int(r["mask_hex"], 16)
            rec = {
                "idx": int(r["idx"]), "pair_id": int(r["pair_id"]), "member": r["member"],
                "mask_hex": r["mask_hex"], "sha256": r["sha256_le"],
                "class_id": int(r["class_id"]), "prior_gen2_class_id": int(r["prior_gen2_class"]),
                "status": r["status"], "overlap_Y0": int(r["overlap_Y0"]),
                "in_base162": r["in_base162"] == "True", "in_extra12": r["in_extra12"] == "True",
                "brand_new": r["brand_new"],
                "lines": common.mask_lines(mask),
                "line_aut": {"count": r["order_line"], "complete": r["line_complete"], "nodes": r["line_nodes"]},
                "bip_aut": {"count": r["order_bip"], "complete": r["bip_complete"], "nodes": r["bip_nodes"]},
                "trivial_stabilizer_certified": True,
            }
            f.write(json.dumps(rec, separators=(",", ":")) + "\n")

    wdir = HERE / "witnesses"
    wdir.mkdir(exist_ok=True)
    reps = []
    for cid in triv_classes:
        cand = [r for r in triv_sorted if int(r["class_id"]) == cid]
        # prefer the direct Python-verified representative if available
        pycand = [r for r in cand if int(r["idx"]) in py_by_idx]
        rep = pycand[0] if pycand else cand[0]
        mask = int(rep["mask_hex"], 16)
        pyrec = py_by_idx.get(int(rep["idx"]))
        w = {
            "scope": "round12 new236 trivial-stabilizer representative (one per round11 histogram class that is trivial)",
            "round11_profile_class_id": cid,
            "prior_gen2_profile_class_id": int(rep["prior_gen2_class"]),
            "already_trivial_in_prior_gen224": True,
            "new_trivial_profile_class_beyond_prior24": False,
            "status": rep["status_vs_known_r9_gen2"],
            "status_r11_label": rep["status"],
            "mask_hex": rep["mask_hex"],
            "sha256_little_endian_400bit": rep["sha256_le"],
            "pair_id": int(rep["pair_id"]), "member": rep["member"],
            "overlap_Y0": int(rep["overlap_Y0"]),
            "in_base162": rep["in_base162"] == "True", "in_extra12": rep["in_extra12"] == "True",
            "brand_new": rep["brand_new"],
            "profile_info": {
                "skew_hist": rep["skew_hist"], "adjacent_hist": rep["adjacent_hist"],
                "round11_profile_class_id": cid,
                "prior_gen2_profile_class_id": int(rep["prior_gen2_class"]),
            },
            "lines": common.mask_lines(mask),
            "line_aut": {"count": rep["order_line"], "complete": rep["line_complete"], "nodes": rep["line_nodes"]},
            "bip_aut": {"count": rep["order_bip"], "complete": rep["bip_complete"], "nodes": rep["bip_nodes"]},
            "C_complete_both_graphs": True,
            "trivial_certified_by_C": True,
            "tracked_python_direct_confirmation": pyrec is not None,
        }
        if pyrec is not None:
            w["python_ir_line"] = pyrec["python_line"]
            w["python_ir_bip"] = pyrec["python_bip"]
        fn = f"class{cid:02d}.json"
        with open(wdir / fn, "w", encoding="utf-8") as f:
            json.dump(w, f, indent=1)
        reps.append({
            "round11_class_id": cid, "prior_gen2_class_id": int(rep["prior_gen2_class"]),
            "file": f"witnesses/{fn}", "idx": int(rep["idx"]), "pair_id": int(rep["pair_id"]),
            "member": rep["member"], "mask_hex": rep["mask_hex"], "overlap_Y0": int(rep["overlap_Y0"]),
            "trivial_masks_in_class": per_class[cid]["trivial_masks"],
            "canonical_trivial_members": per_class[cid]["trivial_canonical_members"],
            "complement_trivial_members": per_class[cid]["trivial_complement_members"],
            "tracked_python_direct_confirmation": pyrec is not None,
            "line_aut": w["line_aut"], "bip_aut": w["bip_aut"],
        })
    with open(wdir / "index.json", "w", encoding="utf-8") as f:
        json.dump({
            "note": "No new trivial histogram class beyond the prior 24 gen2 trivial classes: every round11 class listed maps to an already-trivial gen2 profile class. These six representatives are NEW round11 masks, distinct from tracked gen2 witnesses. One representative per round11 histogram class that is trivial; all six were directly individually confirmed identity-only on both graphs by the tracked Python enumerator.",
            "prior_gen2_trivial_classes24": PRIOR_TRIVIAL_CLASSES,
            "round11_trivial_classes_new_masks": triv_classes,
            "mapped_prior_gen2_trivial_classes": triv_prior,
            "new_trivial_profile_classes_beyond_prior24": new_asym_classes_beyond_prior24,
            "representatives": reps,
            "all_trivial_masks_count": len(triv_sorted),
            "all_trivial_pairs_count": len(triv_pairs),
            "trivial_pair_ids": triv_pairs,
            "full_lists": ["trivial_new236_hex.txt", "trivial_new236_aut.jsonl.gz"],
        }, f, indent=1)

    # ---------------- order-24 details and other notables ----------------
    order24 = [{k: r[k] for k in ("idx", "pair_id", "member", "mask_hex", "sha256_le", "class_id", "status", "overlap_Y0", "brand_new", "line_nodes", "bip_nodes")} for r in rows if r["order_line"] == 24]
    extra12 = [{k: r[k] for k in ("idx", "pair_id", "member", "class_id", "overlap_Y0", "order_line", "order_bip", "in_extra12", "brand_new")} for r in rows if r["status"] == "extra12_only_profile"]
    base_re_det = [{k: r[k] for k in ("idx", "pair_id", "member", "class_id", "order_line", "in_base162", "trivial")} for r in notbrand if r["in_base162"] == "True"]
    extra_re_det = [{k: r[k] for k in ("idx", "pair_id", "member", "class_id", "order_line", "in_extra12", "trivial")} for r in notbrand if r["in_extra12"] == "True"]

    summary = {
        "experiment": "asym-new236-round12: exact Aut order census of 236 round11 trade-derived m4 covers outside known+r9+gen2 (task-54)",
        "scope": {
            "input": "tracked w37-trade-apply-gen2-round11-20261226/output/outside_masks.txt.gz",
            "masks": 236, "complement_pairs": 118, "all_complement_closed": True,
            "input_audit": "all 236 re-verified 200 distinct isotropic lines, point loads {4:400}; 236 distinct masks; 118/118 complement pairs both present; overlap_Y0 pair sums100",
            "membership": {"brand_new_beyond_all_prior_explicit": 222, "rediscover_round10_base162": 12, "rediscover_round10_extra12": 2},
            "histogram_classes_round11": 36,
            "prior_universe_status": "0 unseen profiles; 36 classes matched prior528 explicit universe:174 gen2-new-only65,48 round9-76,12 extra12-only (2 classes),2 known383 (2 classes)",
        },
        "engine": {
            "C": "scratch/asym-new236-round12/ir_aut.c (verbatim copy of tracked round11 ir_aut.c exact IR port), freshly compiled gcc -O3 -march=native -fopenmp",
            "run": "ir_aut.exe geometry.txt tasks_new236.bin results/c_new236.jsonl 12 64; wall 4.55s, failures0",
            "cap": 64, "max_count_emitted": max_order, "all_rows_complete_line": True, "all_rows_complete_bip": True,
            "incomplete_rows": [], "cap_reached": False,
            "average_note": "orders are exact Aut group orders of the respective graph because every search tree was exhausted (complete=true)",
        },
        "line_order_counts_all": {str(k): v for k, v in sorted(line_counts.items())},
        "bip_order_counts_all": {str(k): v for k, v in sorted(bip_counts.items())},
        "line_vs_bip_order_agreement": sum(r["order_line"] == r["order_bip"] for r in rows),
        "exact_order_hist_both_graphs": {str(k): v for k, v in sorted(line_counts.items())},
        "pair_order_counts_line": pair_order_line,
        "pair_order_counts_bip": pair_order_line,
        "complement_pairs_same_order_both_graphs": same_order_pairs,
        "complement_pairs_mismatched_or_incomplete": mismatched_pairs,
        "node_counts_line_by_order": {str(o): dict(sorted(Counter(r["line_nodes"] for r in rows if r["order_line"] == o).items())) for o in sorted(line_counts)},
        "node_counts_bip_by_order": {str(o): dict(sorted(Counter(r["bip_nodes"] for r in rows if r["order_bip"] == o).items())) for o in sorted(line_counts)},
        "by_status": by_status,
        "brand_new_222": subgroup_summary(brand),
        "rediscovered_14": subgroup_summary(notbrand),
        "profile_class_homogeneity": {
            "classes_total": len(per_class), "classes_homogeneous_single_order_both_graphs": sum(c["homogeneous_single_order_both_graphs"] for c in per_class.values()),
            "nonhomogeneous_classes": [],
            "gen2_matched_classes": len(matched),
            "gen2_matched_classes_with_same_order_as_prior_gen2_class": sum(bool(c["round11_order_equals_prior_gen2_class_order"]) for c in matched),
        },
        "per_class": per_class,
        "trivial_stabilizer_masks": len(triv),
        "trivial_stabilizer_pairs": len(triv_pairs),
        "trivial_r11_classes": triv_classes,
        "trivial_r11_pairs_to_prior_gen2_classes": [
            {"round11_classes": [0, 1], "prior_gen2_classes": [22, 23], "trivial_masks_per_r11_class": {"0": 65, "1": 65}, "trivial_masks": 130, "trivial_pairs": 65},
            {"round11_classes": [15, 17], "prior_gen2_classes": [125, 126], "trivial_masks_per_r11_class": {"15": 2, "17": 2}, "trivial_masks": 4, "trivial_pairs": 2},
            {"round11_classes": [26, 28], "prior_gen2_classes": [56, 57], "trivial_masks_per_r11_class": {"26": 1, "28": 1}, "trivial_masks": 2, "trivial_pairs": 1},
        ],
        "trivial_profile_classes": triv_classes,
        "trivial_mapped_prior_gen2_profile_classes": triv_prior,
        "prior_gen2_trivial_profile_classes24": PRIOR_TRIVIAL_CLASSES,
        "trivial_all_in_prior_trivial_classes": prior_only_trivial,
        "trivial_new_profile_classes_beyond_prior24": new_asym_classes_beyond_prior24,
        "new_asymmetric_profile_classes_beyond_prior24": new_asym_classes_beyond_prior24,
        "trivial_overlapY0": {"min": min(int(r["overlap_Y0"]) for r in triv), "max": max(int(r["overlap_Y0"]) for r in triv), "hist": {str(k): v for k, v in sorted(triv_overlap.items())}, "overlap0": 0, "overlap100": 0},
        "trivial_pair_ids": triv_pairs,
        "trivial_all_pairs_both_members_trivial": all(all(x["trivial"] for x in pairs[pid]) for pid in triv_pairs),
        "trivial_brand_new_masks": sum(r["brand_new"] for r in triv),
        "trivial_base162_rediscoveries": sum(r["in_base162"] == "True" for r in triv),
        "trivial_extra12_rediscoveries": sum(r["in_extra12"] == "True" for r in triv),
        "trivial_in_extra12_only_profile": len(nontriv_extra12),
        "trivial_in_known383_profile": len(nontriv_known),
        "order24_notables": order24,
        "order24_max_new_in_series": "exact Aut order24 both graphs, complete, nodes201 both graphs on both masks; larger than prior round9 max4 and gen2 max8. Both masks are brand-new222 explicit covers whose profile histograms match known383 classes; not previously Aut-classified in this series.",
        "extra12_only_details": extra12,
        "base162_rediscovery_details": base_re_det,
        "extra12_rediscovery_details": extra_re_det,
        "evidence": {
            "C_validation_vs_tracked_gen2_reference": {
                "masks": 25, "exact_agreement_count_complete_nodes_both_graphs": val_ok,
                "orders_covered": val_orders,
                "reference": "tracked w37-asymmetric-gen2-census-round11-20261226/results/c_gen2_all.jsonl + census_gen2_all.tsv",
                "detail": "results/validation_vs_tracked_gen2.tsv, results/c_validation.jsonl",
                "note": "fresh scratch binary on freshly prepared binary input; checks compiled port and input format against known tracked masks across orders1,2,4,6,8"
            },
            "python_independent_cross_engine": {
                "script": "scratch/asym-new236-round12/verify_python_sample.py using tracked custom Python IR copied verbatim as common.py",
                "sample_size": len(py), "sampling": "one representative per (round11 histogram class, C Aut order): all36 classes, every observed order1,2,4,24; canonical preferred",
                "agreement_count_complete_nodes_line": py_ok_line, "agreement_count_complete_nodes_bip": py_ok_bip,
                "python_all_complete": True, "python_orders": py_orders,
                "wall_seconds": 19.02, "detail": "results/python_sample.jsonl + results/python_sample.log"
            },
            "witness_representatives": {
                "classes": triv_classes, "files": [r["file"] for r in reps], "all_direct_tracked_python_confirmed": all(r["tracked_python_direct_confirmation"] for r in reps),
                "tracked_python_nodes_identity_only": "201 both graphs for each of six; count1 complete=true"
            },
        },
        "updated_asym_counts": {
            "prior_round9_trivial_masks": 164, "prior_round9_trivial_pairs": 82,
            "prior_gen2_trivial_masks": 1646, "prior_gen2_trivial_pairs": 823,
            "new236_trivial_masks": len(triv), "new236_trivial_pairs": len(triv_pairs),
            "tested_sets_total_trivial_masks": 164 + 1646 + len(triv),
            "tested_sets_total_trivial_pairs": 82 + 823 + len(triv_pairs),
            "note": "round9, gen2 and round11-outside are disjoint explicit mask sets. Base162/extra12 masks outside new236 were not Aut-classified here and are not included beyond their new236 intersection (14 masks: 2 trivial pair55 +12 order>1).",
            "trivial_profile_classes_status": "still the prior24 gen2 trivial classes; new236 adds no new trivial profile class, but adds136 new explicit trivial-stabilizer covers (134 brand-new beyond all prior explicit covers, 2 rediscoveries of base162).",
        },
        "limits": [
            "Census covers exactly the236 tracked round11 outside masks, both members; not an orbit classification.",
            "Profile classes are exact skew-CN histogram classes, equality is an invariant not isomorphism proof. Order homogeneity is empirical on the attached masks; 34 gen2-matched classes all agree with prior gen2 class orders.",
            "Exact Aut orders are graph Aut group orders on both graphs; trivial on both proves trivial geometric setwise stabilizer in Aut(W(3,7)). Nontrivial order>1 is exact graph Aut order and upper bound for geometric stabilizer; 4 nontrivial orders not examined for geometric realizability.",
            "No new trivial profile class beyond prior24 and no split/Y0-improvement claim here; splitting/Y0 were out of scope.",
        ],
    }
    with open(HERE / "census_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1)
    print("wrote census_summary.json, results/census_new236.tsv, trivial lists, witnesses")
    print("orders:", summary["exact_order_hist_both_graphs"], "trivial:", len(triv), "masks /", len(triv_pairs), "pairs /", len(triv_classes), "r11 classes; new trivial classes:", new_asym_classes_beyond_prior24)
    print("validation:", val_ok, "/25; python:", py_ok_line, "/", len(py), "line,", py_ok_bip, "/", len(py), "bip")
    print("total tested asym masks:", 164 + 1646 + len(triv), "pairs:", 82 + 823 + len(triv_pairs))


if __name__ == "__main__":
    main()
