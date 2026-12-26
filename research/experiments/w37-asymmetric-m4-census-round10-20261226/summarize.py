"""Build final machine-readable outputs from ir_scan_fixed.jsonl.

Outputs in results/:
  asymmetric_164_masks.jsonl.gz : full records (hex, lines, true profile class,
                                  overlaps, exhaustive Aut counts) for all 164
                                  masks certified trivial
  asymmetric_164_hex.txt        : 164 mask hex, one per line
  classification_all1670.tsv    : complete census table (both members, true class)
  summary.json                  : aggregate statistics
Also prints a compact markdown summary for REPORT.md.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
sys.path.insert(0, str(HERE))
import common  # noqa: E402


def main():
    rows = [json.loads(l) for l in open(RES / "ir_scan_fixed.jsonl")]
    assert len(rows) == 1670
    assert len({r["mask_hex"] for r in rows}) == 1670
    assert all(r["line_aut"]["complete"] and r["bip_aut"]["complete"] for r in rows)
    assert all(r["line_exact_order"] == r["bip_exact_order"] for r in rows)
    assert all(r["line_aut"]["count"] == r["line_exact_order"] for r in rows)
    # sanity: line vs bip trivial agreeing
    for r in rows:
        assert r["line_trivial_certified"] == r["bip_trivial_certified"]
        assert r["line_trivial_certified"] == (r["bip_exact_order"] == 1)
    asym = [r for r in rows if r["bip_exact_order"] == 1]
    assert len(asym) == 164
    asym.sort(key=lambda r: (r["pair_id"], r["member"] == "complement"))
    # complementary pairs both trivial
    pairs = sorted({r["pair_id"] for r in asym})
    assert len(pairs) == 82
    for pid in pairs:
        ms = [r for r in asym if r["pair_id"] == pid]
        assert {r["member"] for r in ms} == {"canonical", "complement"}
        a, b = ms
        assert int(a["mask_hex"], 16) ^ int(b["mask_hex"], 16) == common.FULL
    # full records
    with gzip.open(RES / "asymmetric_164_masks.jsonl.gz", "wt", encoding="utf-8", compresslevel=9) as f:
        for r in asym:
            m = int(r["mask_hex"], 16)
            rec = {
                "pair_id": r["pair_id"], "member": r["member"], "mask_hex": r["mask_hex"],
                "mask_sha256_little_endian": r["mask_sha256_little_endian"],
                "lines": common.mask_lines(m), "line_count": 200,
                "point_load_hist": {"4": 400}, "m": 4,
                "hist_profile_class_id": r["hist_profile_class_id"],
                "skew_profile_class_id": r["skew_profile_class_id"],
                "overlap_Y0": r["overlap_Y0"],
                "overlap_Y0_complement": next(x["overlap_Y0"] for x in rows if x["pair_id"] == r["pair_id"] and x["member"] != r["member"]),
                "round9_source_trade": None,
                "aut_line_graph": r["line_aut"],
                "aut_colored_bipartite_incidence_graph": r["bip_aut"],
                "line_aut_order": r["line_exact_order"],
                "bip_aut_order": r["bip_exact_order"],
                "complete_exhaustive": True,
                "trivial_stabilizer_certified": True,
            }
            f.write(json.dumps(rec, separators=(",", ":")) + "\n")
    (RES / "asymmetric_164_hex.txt").write_text("\n".join(r["mask_hex"] for r in asym) + "\n")
    # full census tsv
    with open(RES / "classification_all1670.tsv", "w", encoding="utf-8") as f:
        f.write("order\tpair_id\tmember\tmask_hex\ttrue_profile_class\tcanonical_profile_class\toverlap_Y0\tline_aut_order\tbip_aut_order\tline_nodes\tbip_nodes\tline_elapsed\tbip_elapsed\tclass_aut_order\n")
        for r in rows:
            f.write("\t".join(str(x) for x in [
                r["order"], r["pair_id"], r["member"], r["mask_hex"], r["hist_profile_class_id"],
                r["pair_canonical_profile_class_id"], r["overlap_Y0"], r["line_exact_order"],
                r["bip_exact_order"], r["line_aut"]["nodes"], r["bip_aut"]["nodes"],
                r["line_aut"]["elapsed"], r["bip_aut"]["elapsed"],
                {1: "TRIVIAL", 2: "order2", 4: "order4"}[r["bip_exact_order"]],
            ]) + "\n")
    # aggregates
    order_counts = Counter(r["bip_exact_order"] for r in rows)
    member_order = Counter((r["member"], r["bip_exact_order"]) for r in rows)
    pair_order = Counter()
    for pid in range(835):
        ms = [r for r in rows if r["pair_id"] == pid]
        assert len(ms) == 2 and ms[0]["bip_exact_order"] == ms[1]["bip_exact_order"]
        pair_order[ms[0]["bip_exact_order"]] += 1
    per = defaultdict(lambda: {"total": 0, "canonical": 0, "complement": 0, "orders": Counter(), "overlaps": []})
    for r in rows:
        d = per[r["hist_profile_class_id"]]
        d["total"] += 1
        d[r["member"]] += 1
        d["orders"][r["bip_exact_order"]] += 1
        d["overlaps"].append(r["overlap_Y0"])
    assert all(len(d["orders"]) == 1 for d in per.values()), "class not homogeneous"
    classes_by_order = defaultdict(list)
    for k, d in sorted(per.items()):
        classes_by_order[next(iter(d["orders"]))].append(k)
        assert len(d["overlaps"]) == d["total"]
    trivial_classes = classes_by_order[1]
    # class pairs under complement
    comp_map = {}
    for pid in range(835):
        ms = {r["member"]: r for r in rows if r["pair_id"] == pid}
        comp_map[ms["canonical"]["hist_profile_class_id"]] = ms["complement"]["hist_profile_class_id"]
    assert all(len(set(v for k, v in comp_map.items() if k == kk)) == 1 for kk in comp_map)
    # overlap stats
    def ov_stats(rs):
        c = Counter(r["overlap_Y0"] for r in rs)
        return {"min": min(c), "max": max(c), "distinct_values": sorted(c), "hist": {str(k): v for k, v in sorted(c.items())}}
    # trivial-by-pair overlap both members
    trivial_pairs_detail = []
    for pid in pairs:
        ms = {r["member"]: r for r in rows if r["pair_id"] == pid}
        c = ms["canonical"]; d = ms["complement"]
        trivial_pairs_detail.append({
            "pair_id": pid, "canonical_hex": c["mask_hex"], "complement_hex": d["mask_hex"],
            "canonical_true_class": c["hist_profile_class_id"], "complement_true_class": d["hist_profile_class_id"],
            "canonical_overlap_Y0": c["overlap_Y0"], "complement_overlap_Y0": d["overlap_Y0"],
            "line_aut_order": c["line_exact_order"], "bip_aut_order": c["bip_exact_order"],
        })
    # class-pair mapping summary
    class_pairs = []
    seen = set()
    for k in sorted(comp_map):
        if k in seen:
            continue
        j = comp_map[k]
        seen.add(k); seen.add(j)
        class_pairs.append({"classes": [k, j], "order": next(iter(per[k]["orders"])),
                            "total_masks": per[k]["total"] + (per[j]["total"] if j != k else 0),
                            "canonical_counts": [per[k]["canonical"], per[j]["canonical"] if j != k else None],
                            "complement_counts": [per[k]["complement"], per[j]["complement"] if j != k else None],
                            "overlap_range": [min(per[k]["overlaps"] + per[j]["overlaps"]), max(per[k]["overlaps"] + per[j]["overlaps"])]})
    # representatives: one canonical trivial mask per trivial class, smallest pair_id
    reps = []
    for k in sorted(trivial_classes):
        cands = [r for r in asym if r["member"] == "canonical" and r["hist_profile_class_id"] == k]
        cands.sort(key=lambda r: r["pair_id"])
        r = cands[0]
        reps.append({"class": k, "pair_id": r["pair_id"], "canonical_record_index": r["pair_id"],
                     "mask_hex": r["mask_hex"], "overlap_Y0": r["overlap_Y0"], "class_total_masks": per[k]["total"]})
    summary = {
        "total_masks_classified": 1670,
        "distinct_masks": 1670,
        "complement_pairs": 835,
        "all_exhaustive_complete": True,
        "line_graph_vs_colored_bipartite_order_agreement": "1670/1670",
        "pair_order_counts": {str(k): v for k, v in sorted(pair_order.items())},
        "mask_order_counts": {str(k): v for k, v in sorted(order_counts.items())},
        "member_order_counts": {f"{m}_order{o}": v for (m, o), v in sorted(member_order.items())},
        "trivial_stabilizer_masks": len(asym),
        "trivial_stabilizer_complement_pairs": len(pairs),
        "trivial_profile_classes": trivial_classes,
        "trivial_classes_total_masks": sum(per[k]["total"] for k in trivial_classes),
        "trivial_overlap_Y0": ov_stats(asym),
        "trivial_overlap_Y0_canonical_members": ov_stats([r for r in asym if r["member"] == "canonical"]),
        "trivial_overlap_Y0_complement_members": ov_stats([r for r in asym if r["member"] == "complement"]),
        "order2_classes": classes_by_order[2],
        "order2_mask_count": order_counts[2],
        "order4_classes": classes_by_order[4],
        "order4_mask_count": order_counts[4],
        "profile_class_homogeneity": "each of 76 true skew-profile classes has a single Aut order across all its masks",
        "class_pairs_under_complement": class_pairs,
        "per_class": {str(k): {"total": d["total"], "canonical": d["canonical"], "complement": d["complement"],
                               "aut_order": next(iter(d["orders"])), "overlap_min": min(d["overlaps"]), "overlap_max": max(d["overlaps"])}
                      for k, d in sorted(per.items())},
        "representatives_one_per_trivial_class": reps,
        "trivial_pairs": trivial_pairs_detail,
    }
    (RES / "summary.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps({k: v for k, v in summary.items() if k not in ("per_class", "trivial_pairs", "class_pairs_under_complement", "representatives_one_per_trivial_class", "trivial_overlap_Y0")}, indent=1))
    print("trivial overlaps canonical:", summary["trivial_overlap_Y0_canonical_members"]["min"], summary["trivial_overlap_Y0_canonical_members"]["max"])
    print("trivial overlaps both:", summary["trivial_overlap_Y0"]["min"], summary["trivial_overlap_Y0"]["max"])
    print("representatives:", [(x["class"], x["pair_id"], x["mask_hex"][:14], x["overlap_Y0"]) for x in reps])
    print("class pairs under complement:", [(x["classes"], x["order"], x["total_masks"], x["overlap_range"]) for x in class_pairs])


if __name__ == "__main__":
    main()
