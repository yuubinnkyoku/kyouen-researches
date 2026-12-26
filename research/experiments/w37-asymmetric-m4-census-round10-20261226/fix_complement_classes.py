"""Attach the true skew-profile class id to complement rows of ir_scan.jsonl.

ir_scan.py passed the canonical record's class id for both members of a pair.
Canonical members' ids are correct.  Here we recompute the exact skew common-
neighbour histogram of every complement mask from wplane geometry and look it
up in the signature->class_id map of the 835 canonical members.
Writes results/ir_scan_fixed.jsonl (original kept unchanged) and prints
per-class aut-order census over all 1670 masks.
"""
from __future__ import annotations

import gzip
import json
import os
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path
from multiprocessing import Pool

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402

G_LINES = []
G_PT = []


def init_worker():
    lines, pt = common.geometry()
    G_LINES[:] = lines
    G_PT[:] = pt


def skew_hist_of_mask(hx):
    m = int(hx, 16)
    ls, adj = common.check_cover(m, G_LINES, G_PT, want_adj=True)
    # check exact profile uses all pairs
    h = Counter()
    for i in range(200):
        ai = adj[i]
        for j in range(i + 1, 200):
            if not ((ai >> j) & 1):
                h[(ai & adj[j]).bit_count()] += 1
    # sanity: total pairs 19900 = 2340 adjacent pairs? edges2400 => skew pairs 19900-2400=17500
    assert sum(h.values()) == 17500, sum(h.values())
    return tuple(sorted(h.items()))


def main():
    with gzip.open(common.ROUND9 / "output/new_covers_canonical835.jsonl.gz", "rt") as f:
        recs = [json.loads(l) for l in f]
    rows = [json.loads(l) for l in open(HERE / "results/ir_scan.jsonl")]
    sig2class = {}
    for r in recs:
        sig = tuple(sorted((int(k), int(v)) for k, v in r["line_graph"]["skew_common_neighbors_hist"].items()))
        cid = r["hist_profile_class_id"]
        if sig in sig2class:
            assert sig2class[sig] == cid
        sig2class[sig] = cid
    print("distinct canonical profile signatures:", len(sig2class), "classes:", len(set(sig2class.values())))
    assert len(sig2class) == 76 and len(set(sig2class.values())) == 76
    # sanity: canonical rows match their stored signatures
    comp_tasks = []
    for r in rows:
        if r["member"] == "canonical":
            sig = tuple(sorted((int(k), int(v)) for k, v in recs[r["pair_id"]]["line_graph"]["skew_common_neighbors_hist"].items()))
            assert sig2class[sig] == r["hist_profile_class_id"]
        else:
            comp_tasks.append((r["order"], r["mask_hex"]))
    t0 = time.time()
    procs = min(8, os.cpu_count() or 4)
    sigs = {}
    with Pool(procs, initializer=init_worker) as pool:
        for (order, hx), sig in zip(comp_tasks, pool.imap(skew_hist_of_mask, [hx for _, hx in comp_tasks], chunksize=4)):
            sigs[order] = sig
    print("computed complement profiles:", len(sigs), "in", round(time.time() - t0, 2), "s")
    out = []
    for r in rows:
        r = dict(r)
        r["pair_canonical_profile_class_id"] = r["hist_profile_class_id"]
        if r["member"] == "complement":
            sig = sigs[r["order"]]
            assert sig in sig2class, ("unknown complement profile signature", r["order"], r["mask_hex"][:20])
            r["hist_profile_class_id"] = sig2class[sig]
            r["skew_profile_class_id"] = sig2class[sig]
        out.append(r)
    with open(HERE / "results/ir_scan_fixed.jsonl", "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r) + "\n")
    # census over all 1670 masks by TRUE profile class
    per = defaultdict(lambda: {"total": 0, "members": Counter(), "orders": Counter(), "overlap": [], "rows": []})
    for r in out:
        d = per[r["hist_profile_class_id"]]
        d["total"] += 1
        d["members"][r["member"]] += 1
        d["orders"][r["bip_exact_order"]] += 1
        d["overlap"].append(r["overlap_Y0"])
        d["rows"].append(r["order"])
    mixed = {k: v for k, v in per.items() if len(v["orders"]) > 1}
    print("classes:", len(per), "mixed-order classes:", {k: dict(v["orders"]) for k, v in mixed.items()})
    print("class -> total masks, order counter, overlap[min,max], canonical-member order counter:")
    summary = {}
    for k in sorted(per):
        d = per[k]
        can_orders = Counter(r["bip_exact_order"] for r in out if r["hist_profile_class_id"] == k and r["member"] == "canonical")
        comp_orders = Counter(r["bip_exact_order"] for r in out if r["hist_profile_class_id"] == k and r["member"] == "complement")
        summary[str(k)] = {"total": d["total"], "member_counts": dict(d["members"]), "order_counts": dict(d["orders"]),
                           "canonical_orders": dict(can_orders), "complement_orders": dict(comp_orders),
                           "overlap_min": min(d["overlap"]), "overlap_max": max(d["overlap"]),
                           "overlaps": sorted(Counter(d["overlap"]).items())}
        print(k, d["total"], dict(d["orders"]), f"ov[{min(d['overlap'])},{max(d['overlap'])}]", "can", dict(can_orders), "comp", dict(comp_orders))
    (HERE / "results" / "class_census.json").write_text(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
