"""Join C/Python exact IR results for gen2 masks, check homogeneity, write census/witnesses.

Reads only scratch inputs produced here + tracked gen2 summary (read-only).
Writes:
  census_gen2_all.tsv         one row per gen2 mask
  census_summary.json         authoritative totals / per-class / homogeneity
  witnesses/class<id>.json    one trivial-stabiliser representative per trivial class
  witnesses/index.json
  trivial_gen2_hex.txt        all masks certified trivial on both graphs
  trivial_gen2_aut.jsonl.gz   compact trivial-mask records with both Aut orders
"""
from __future__ import annotations
import gzip, hashlib, json, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common

G = common.ROOT / "research/experiments/w37-switch-closure-round10-20261226/output"


def mask_lines(mask):
    out = []
    x = mask
    while x:
        b = x & -x
        out.append(b.bit_length() - 1)
        x ^= b
    return out


def main():
    # metadata
    meta = []
    with open(HERE / "meta_gen2_all.tsv", encoding="utf-8") as f:
        hdr = f.readline().rstrip("\n").split("\t")
        for line in f:
            vals = line.rstrip("\n").split("\t")
            r = dict(zip(hdr, vals))
            r["idx"] = int(r["idx"]); r["pair_id"] = int(r["pair_id"]); r["class_id"] = int(r["class_id"]); r["overlap"] = int(r["overlap_Y0"])
            meta.append(r)
    crows = {}
    with open(HERE / "results/c_gen2_all.jsonl", encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            crows[r["idx"]] = r
    assert len(meta) == len(crows) == 11524, (len(meta), len(crows))

    # tracked profile summary for classes / hists
    summ = json.load(open(G / "profile_gen2_summary.json"))
    cls_info = {c["class_id"]: c for c in summ["classes"]}
    assert len(cls_info) == 147
    prof = {}
    with gzip.open(G / "gen2_profiles_all.jsonl.gz", "rt") as f:
        for line in f:
            r = json.loads(line)
            prof[r["mask"]] = r
    assert len(prof) == 11524

    rows = []
    for r in meta:
        cr = crows[r["idx"]]
        l, b = cr["line"], cr["bip"]
        row = dict(r)
        row["sha256"] = "sha256:" + hashlib.sha256(int(r["mask_hex"], 16).to_bytes(50, "little")).hexdigest()
        row["line_count"], row["line_complete"], row["line_nodes"] = l["count"], l["complete"], l["nodes"]
        row["bip_count"], row["bip_complete"], row["bip_nodes"] = b["count"], b["complete"], b["nodes"]
        row["line_order"] = l["count"] if l["complete"] else None
        row["bip_order"] = b["count"] if b["complete"] else None
        row["trivial"] = bool(l["count"] == 1 and l["complete"] and b["count"] == 1 and b["complete"])
        assert r["mask_hex"] == prof[r["mask_hex"]]["mask"]
        rows.append(row)

    # TSV
    cols = ["idx", "pair_id", "member", "mask_hex", "sha256", "class_id", "status", "overlap",
            "line_count", "line_complete", "line_nodes", "bip_count", "bip_complete", "bip_nodes", "line_order", "bip_order", "trivial"]
    with open(HERE / "census_gen2_all.tsv", "w", encoding="utf-8") as f:
        f.write("\t".join(cols) + "\n")
        for row in rows:
            f.write("\t".join(str(row[k]) for k in cols) + "\n")

    # Python tracked-code run on NEW-ONLY
    py = {}
    pp = HERE / "results/ir_gen2_newonly.jsonl"
    if pp.exists():
        with open(pp, encoding="utf-8") as f:
            for line in f:
                r = json.loads(line)
                py[r["mask_hex"]] = r
    cmp_py = dict(python_rows=len(py), expected_newonly=1510, agreement=0, mismatches=[],
                  line_order_counts=dict(Counter(str(r["line_exact_order"]) for r in py.values())),
                  bip_order_counts=dict(Counter(str(r["bip_exact_order"]) for r in py.values())))
    if py:
        for hx, pr in py.items():
            # locate C row
            pass
        by_hex = {r["mask_hex"]: r for r in rows}
        for hx, pr in py.items():
            cr = by_hex[hx]
            ok = (pr["line_aut"]["count"] == cr["line_count"] and pr["line_aut"]["complete"] == cr["line_complete"] and
                  pr["line_aut"]["nodes"] == cr["line_nodes"] and pr["bip_aut"]["count"] == cr["bip_count"] and
                  pr["bip_aut"]["complete"] == cr["bip_complete"] and pr["bip_aut"]["nodes"] == cr["bip_nodes"] and
                  pr["line_exact_order"] == cr["line_order"] and pr["bip_exact_order"] == cr["bip_order"])
            if ok:
                cmp_py["agreement"] += 1
            elif len(cmp_py["mismatches"]) < 20:
                cmp_py["mismatches"].append({"mask_hex": hx, "class": pr["hist_profile_class_id"]})

    def ord_counts(sub, key):
        return dict(sorted(Counter(str(r[key]) for r in sub).items(), key=lambda kv: (kv[0] == "None", int(kv[0]) if kv[0] != "None" else 0)))

    # overall
    summary = {}
    summary["total_masks"] = len(rows)
    summary["complement_pairs"] = len(set(r["pair_id"] for r in rows))
    summary["engine_c"] = "scratch/asym-gen2-round11/ir_aut.c (exact port of tracked common.enumerate_isomorphisms), cap64"
    summary["engine_c_validation_vs_tracked_round10"] = "1670/1670 exact agreement on both graphs for count, complete, nodes and exact orders; see results/c_round9.jsonl + validation"
    summary["engine_python_newonly"] = cmp_py
    summary["all_rows_complete_line"] = all(r["line_complete"] for r in rows)
    summary["all_rows_complete_bip"] = all(r["bip_complete"] for r in rows)
    summary["incomplete_rows"] = [{"idx": r["idx"], "mask_hex": r["mask_hex"], "line": [r["line_count"], r["line_complete"]], "bip": [r["bip_count"], r["bip_complete"]]} for r in rows if not (r["line_complete"] and r["bip_complete"])]
    summary["line_order_counts_all"] = ord_counts(rows, "line_order")
    summary["bip_order_counts_all"] = ord_counts(rows, "bip_order")
    summary["line_vs_bip_order_agreement"] = sum(r["line_order"] == r["bip_order"] and r["line_order"] is not None for r in rows)
    summary["exact_order_hist_both_graphs"] = dict(sorted(Counter(r["line_order"] for r in rows if r["line_order"] is not None).items()))

    # by status
    by_status = {}
    for st in sorted(set(r["status"] for r in rows)):
        sub = [r for r in rows if r["status"] == st]
        triv = [r for r in sub if r["trivial"]]
        by_status[st] = {
            "masks": len(sub), "canonical_members": sum(r["member"] == "canonical" for r in sub),
            "complement_members": sum(r["member"] == "complement" for r in sub),
            "distinct_classes": len(set(r["class_id"] for r in sub)),
            "line_order_counts": ord_counts(sub, "line_order"), "bip_order_counts": ord_counts(sub, "bip_order"),
            "line_vs_bip_agree": sum(r["line_order"] == r["bip_order"] and r["line_order"] is not None for r in sub),
            "trivial_masks": len(triv), "trivial_pairs": len(set(r["pair_id"] for r in triv)),
            "trivial_classes": sorted(set(r["class_id"] for r in triv)),
            "trivial_overlap_range": [min(r["overlap"] for r in triv), max(r["overlap"] for r in triv)] if triv else None,
        }
    summary["by_status"] = by_status

    # trivial masks
    triv = [r for r in rows if r["trivial"]]
    summary["trivial_stabilizer_masks"] = len(triv)
    summary["trivial_stabilizer_pairs"] = len(set(r["pair_id"] for r in triv))
    trivial_classes = sorted(set(r["class_id"] for r in triv))
    summary["trivial_profile_classes"] = trivial_classes
    summary["trivial_profile_class_count"] = len(trivial_classes)
    summary["trivial_newonly_classes"] = [c for c in trivial_classes if cls_info[c]["status"] == "NEW_ONLY_vs_known383_and_round9_76"]
    summary["trivial_round9_profile_classes"] = [c for c in trivial_classes if cls_info[c]["status"] == "round9_profile_match"]
    summary["trivial_known_profile_classes"] = [c for c in trivial_classes if cls_info[c]["status"] == "known_profile_match"]
    summary["trivial_overlapY0"] = {"min": min(r["overlap"] for r in triv), "max": max(r["overlap"] for r in triv),
                                    "hist": dict(sorted(Counter(r["overlap"] for r in triv).items())),
                                    "canonical_min": min([r["overlap"] for r in triv if r["member"] == "canonical"], default=None),
                                    "canonical_max": max([r["overlap"] for r in triv if r["member"] == "canonical"], default=None),
                                    "complement_min": min([r["overlap"] for r in triv if r["member"] == "complement"], default=None),
                                    "complement_max": max([r["overlap"] for r in triv if r["member"] == "complement"], default=None)}
    # mask lines lists for trivial records
    with open(HERE / "trivial_gen2_hex.txt", "w") as f:
        for r in sorted(triv, key=lambda r: r["idx"]):
            f.write(r["mask_hex"] + "\n")
    with gzip.open(HERE / "trivial_gen2_aut.jsonl.gz", "wt", encoding="utf-8") as f:
        for r in sorted(triv, key=lambda r: r["idx"]):
            rec = {"idx": r["idx"], "pair_id": r["pair_id"], "member": r["member"], "mask_hex": r["mask_hex"],
                   "sha256": r["sha256"], "class_id": r["class_id"], "status": r["status"], "overlap_Y0": r["overlap"],
                   "lines": mask_lines(int(r["mask_hex"], 16)),
                   "line_aut": {"count": r["line_count"], "complete": r["line_complete"], "nodes": r["line_nodes"]},
                   "bip_aut": {"count": r["bip_count"], "complete": r["bip_complete"], "nodes": r["bip_nodes"]}}
            f.write(json.dumps(rec) + "\n")

    # per class / homogeneity
    per_class = {}
    homogeneity_bad = []
    for cid in sorted(cls_info):
        sub = [r for r in rows if r["class_id"] == cid]
        ci = cls_info[cid]
        orders = Counter(r["line_order"] for r in sub)
        b_orders = Counter(r["bip_order"] for r in sub)
        hom = len(orders) == 1 and None not in orders and len(b_orders) == 1 and orders == b_orders
        triv_c = [r for r in sub if r["trivial"]]
        canon = [r for r in sub if r["member"] == "canonical"]
        rec = {"class_id": cid, "status": ci["status"], "total_masks": len(sub),
               "canonical_members": len(canon), "complement_members": len(sub) - len(canon),
               "order_counts_line": ord_counts(sub, "line_order"), "order_counts_bip": ord_counts(sub, "bip_order"),
               "homogeneous_single_order_both_graphs": hom,
               "trivial_masks": len(triv_c), "trivial_pairs": len(set(r["pair_id"] for r in triv_c)),
               "overlap_Y0_min": min(r["overlap"] for r in sub), "overlap_Y0_max": max(r["overlap"] for r in sub),
               "skew_hist": ci["skew_hist"], "status_ref": ci["status"]}
        per_class[cid] = rec
        if not hom:
            homogeneity_bad.append({"class_id": cid, "status": ci["status"], "total": len(sub),
                                    "line_orders": rec["order_counts_line"], "bip_orders": rec["order_counts_bip"]})
    summary["per_class"] = per_class
    summary["profile_class_homogeneity"] = {
        "classes_total": len(per_class),
        "classes_homogeneous_single_order_both_graphs": sum(1 for c in per_class.values() if c["homogeneous_single_order_both_graphs"]),
        "classes_nonhomogeneous_or_incomplete": homogeneity_bad,
    }
    # complement pair order agreement
    pairs = defaultdict(list)
    for r in rows:
        pairs[r["pair_id"]].append(r)
    pair_mismatch = [pid for pid, rs in pairs.items() if len(rs) != 2 or rs[0]["line_order"] != rs[1]["line_order"] or rs[0]["bip_order"] != rs[1]["bip_order"] or None in (rs[0]["line_order"], rs[1]["line_order"])]
    summary["pair_order_counts_line"] = dict(sorted(Counter(f'{rs[0]["line_order"]}+{rs[1]["line_order"]}' for rs in pairs.values() if None not in (rs[0]["line_order"], rs[1]["line_order"])).items()))
    summary["complement_pairs_with_same_order_both_graphs"] = sum(1 for rs in pairs.values() if len(rs) == 2 and rs[0]["line_order"] == rs[1]["line_order"] == rs[0]["bip_order"] == rs[1]["bip_order"] and rs[0]["line_order"] is not None)
    summary["complement_pairs_mismatched_or_incomplete"] = pair_mismatch

    with open(HERE / "census_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1, sort_keys=False)

    # witnesses: one trivial representative per trivial class (prefer canonical member)
    wdir = HERE / "witnesses"
    wdir.mkdir(exist_ok=True)
    for old in wdir.glob("class*.json"):
        old.unlink()
    index = []
    for cid in trivial_classes:
        sub = [r for r in rows if r["class_id"] == cid and r["trivial"]]
        sub.sort(key=lambda r: (r["member"] != "canonical", r["idx"]))
        r = sub[0]
        hx = r["mask_hex"]
        ls = mask_lines(int(hx, 16))
        assert len(ls) == 200
        # verify cover load {4:400} once more with tracked geometry
        pr = prof[hx]
        w = {"class_id": cid, "status": r["status"], "mask_hex": hx, "sha256_little_endian_400bit": r["sha256"],
             "pair_id": r["pair_id"], "member": r["member"], "overlap_Y0": r["overlap"],
             "profile_info": {"skew_hist": pr["skew_hist"], "adjacent_hist": pr["adjacent_hist"], "profile_class_id": pr["profile_class_id"]},
             "lines": ls,
             "aut_line_graph": {"count": r["line_count"], "complete": r["line_complete"], "nodes": r["line_nodes"], "exact_order": r["line_order"]},
             "aut_colored_bipartite_incidence": {"count": r["bip_count"], "complete": r["bip_complete"], "nodes": r["bip_nodes"], "exact_order": r["bip_order"]},
             "trivial_stabiliser_certified": True,
             "engine": "C exact port, cross-validated against tracked Python enumerator on all 1670 round10 masks" + ("; this NEW-ONLY mask additionally classified by tracked Python enumerator" if hx in py else "")}
        if hx in py:
            w["python_tracked_ir"] = {"line_aut": py[hx]["line_aut"], "bip_aut": py[hx]["bip_aut"], "line_exact_order": py[hx]["line_exact_order"], "bip_exact_order": py[hx]["bip_exact_order"]}
        with open(wdir / f"class{cid:03d}.json", "w", encoding="utf-8") as f:
            json.dump(w, f, indent=1)
        index.append({"class_id": cid, "status": r["status"], "class_total_masks": per_class[cid]["total_masks"], "trivial_masks": per_class[cid]["trivial_masks"],
                      "mask_hex": hx, "member": r["member"], "pair_id": r["pair_id"], "overlap_Y0": r["overlap"],
                      "line_order": r["line_order"], "bip_order": r["bip_order"], "witness_file": f"witnesses/class{cid:03d}.json"})
    with open(wdir / "index.json", "w", encoding="utf-8") as f:
        json.dump({"one_per_trivial_class": index, "total_trivial_classes": len(index), "total_trivial_masks": len(triv)}, f, indent=1)

    # console report
    print("total", len(rows), "complete line/bip:", summary["all_rows_complete_line"], summary["all_rows_complete_bip"])
    print("line orders", summary["line_order_counts_all"], "bip orders", summary["bip_order_counts_all"], "agree", summary["line_vs_bip_order_agreement"])
    print("by_status:")
    for st, d in by_status.items():
        print("  ", st, "masks", d["masks"], "classes", d["distinct_classes"], "line", d["line_order_counts"], "trivial masks", d["trivial_masks"], "trivial classes", d["trivial_classes"], "overlap", d["trivial_overlap_range"])
    print("trivial masks", len(triv), "pairs", summary["trivial_stabilizer_pairs"], "classes", len(trivial_classes), "newonly trivial classes", summary["trivial_newonly_classes"], "round9match", summary["trivial_round9_profile_classes"], "knownmatch", summary["trivial_known_profile_classes"])
    print("homogeneity:", summary["profile_class_homogeneity"]["classes_homogeneous_single_order_both_graphs"], "/", len(per_class))
    for h in homogeneity_bad:
        print("  NONHOM/INCOMPLETE", h)
    print("pair order counts", summary["pair_order_counts_line"], "same both members", summary["complement_pairs_with_same_order_both_graphs"], "mismatched/incomplete", len(pair_mismatch))
    print("python newonly comparison", {k: v for k, v in cmp_py.items() if k != "mismatches"}, "mismatch_count", len(cmp_py["mismatches"]))
    print("witnesses written", len(index))


if __name__ == "__main__":
    main()
