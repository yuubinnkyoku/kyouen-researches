"""Exhaustive individualization-refinement automorphism classification of all
1670 round9 new m4 masks (both members of every complement pair).

For each mask we run the exact enumerator common.enumerate_isomorphisms on:
  (A) the 200-vertex line-collinearity graph G (adjacency = lines intersect), and
  (B) the colored bipartite incidence graph (200 line vertices color0, 400 point
      vertices color1, 1600 line-point incidences), initial colors [0]*200+[1]*400.
Both groups are upper bounds for the geometric setwise stabilizer:
any g in Aut(W(3,7)) stabilizing C induces a color-preserving incidence-graph
automorphism, and a line-graph automorphism.  Therefore count==1 and
complete==True on either graph certifies trivial stabilizer Stab_{Aut(W)}(C)=1.
Order2 covers are found as complete counts 2 (identity + one involution).
Runs 16 worker processes. Output: results/ir_scan.jsonl.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import os
import sys
import time
from collections import Counter
from pathlib import Path
from multiprocessing import Pool

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

CAP = 16  # enumerate at most CAP automorphisms; complete flag says if exact

G_LINES = []
G_PT = []
G_RECS = []


def init_worker():
    import common
    lines, pt = common.geometry()
    G_LINES[:] = lines
    G_PT[:] = pt
    with gzip.open(common.ROUND9 / "output/new_covers_canonical835.jsonl.gz", "rt") as f:
        G_RECS[:] = [json.loads(l) for l in f]


def bipartite_adj(ls, lines):
    adj = [0] * 600
    for i, l in enumerate(ls):
        for p in lines[l]:
            j = 200 + p
            adj[i] |= 1 << j
            adj[j] |= 1 << i
    return adj


def moved_summary(iso, nline, npoint=None):
    ml = sum(1 for i in range(nline) if iso[i] != i)
    if npoint is None:
        return [ml, nline - ml]
    mp = sum(1 for p in range(npoint) if iso[nline + p] != nline + p)
    return [ml, mp]


def work(task):
    import common
    idx, pair_id, which, hx, ov, class_id, skew_id = task
    m = int(hx, 16)
    ls, adj = common.check_cover(m, G_LINES, G_PT, want_adj=True)
    out = {
        "order": idx, "pair_id": pair_id, "member": which, "mask_hex": hex(m),
        "mask_sha256_little_endian": "sha256:" + hashlib.sha256(m.to_bytes(50, "little")).hexdigest(),
        "hist_profile_class_id": class_id, "skew_profile_class_id": skew_id,
        "overlap_Y0": ov,
    }
    # (A) line graph
    t = time.time()
    isos, nodes, complete = common.enumerate_isomorphisms(adj, [0] * 200, [0] * 200, max_count=CAP)
    out["line_aut"] = {
        "count": len(isos), "complete": complete, "nodes": nodes,
        "elapsed": round(time.time() - t, 3),
        "nonidentity_moved_fixed_lines": [moved_summary(phi, 200) for phi in isos[1:]],
    }
    # (B) colored bipartite incidence graph
    badj = bipartite_adj(ls, G_LINES)
    cs = [0] * 200 + [1] * 400
    t = time.time()
    isos_b, nodes_b, complete_b = common.enumerate_isomorphisms(badj, cs, cs, max_count=CAP)
    out["bip_aut"] = {
        "count": len(isos_b), "complete": complete_b, "nodes": nodes_b,
        "elapsed": round(time.time() - t, 3),
        "nonidentity_moved_lines_points": [moved_summary(phi, 200, 400) for phi in isos_b[1:]],
    }
    # which graph certifies triviality / order?
    out["line_trivial_certified"] = (len(isos) == 1 and complete)
    out["bip_trivial_certified"] = (len(isos_b) == 1 and complete_b)
    out["line_exact_order"] = len(isos) if complete else None
    out["bip_exact_order"] = len(isos_b) if complete_b else None
    return out


def main():
    t0 = time.time()
    cap = int(sys.argv[1]) if len(sys.argv) > 1 else CAP
    with gzip.open(HERE.parents[1] / "research/experiments/w37-automorphic-switch-round9-20261226/output/new_covers_canonical835.jsonl.gz", "rt") as f:
        recs = [json.loads(l) for l in f]
    tasks = []
    for r in recs:
        for which, hx, ov in (("canonical", r["canonical_hex"], r["overlap_Y0"]),
                              ("complement", r["complement_hex"], r["complement_overlap_Y0"])):
            tasks.append((len(tasks), r["pair_id"], which, hx, ov,
                          r["hist_profile_class_id"], r["line_graph"]["skew_profile_class_id"]))
    procs = min(16, os.cpu_count() or 4)
    outpath = HERE / "results" / "ir_scan.jsonl"
    print(f"starting {len(tasks)} masks on {procs} workers cap={CAP}", flush=True)
    rows = []
    with Pool(procs, initializer=init_worker) as pool:
        for res in pool.imap_unordered(work, tasks, chunksize=1):
            rows.append(res)
            if len(rows) % 50 == 0:
                dt = time.time() - t0
                lt = sum(1 for r in rows if r["line_trivial_certified"])
                bt = sum(1 for r in rows if r["bip_trivial_certified"])
                print(f"{len(rows)}/{len(tasks)} {dt:.1f}s line_trivial {lt} bip_trivial {bt}", flush=True)
    rows.sort(key=lambda r: r["order"])
    with open(outpath, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    dt = time.time() - t0
    print(f"DONE {len(rows)} masks in {dt:.1f}s")
    print("line aut count hist:", sorted(Counter((r["line_aut"]["count"], r["line_aut"]["complete"]) for r in rows).items()))
    print("bip aut count hist:", sorted(Counter((r["bip_aut"]["count"], r["bip_aut"]["complete"]) for r in rows).items()))
    print("line trivial certified:", sum(r["line_trivial_certified"] for r in rows))
    print("bip trivial certified:", sum(r["bip_trivial_certified"] for r in rows))
    print("exact order agreement line vs bip:", sum(r["line_exact_order"] == r["bip_exact_order"] for r in rows), "/", len(rows))
    for which in ("canonical", "complement"):
        sub = [r for r in rows if r["member"] == which]
        print(which, "trivial(line)", sum(r["line_trivial_certified"] for r in sub), "/", len(sub),
              "order2(line)", sum(r["line_exact_order"] == 2 for r in sub),
              "order4(line)", sum(r["line_exact_order"] == 4 for r in sub),
              "other/incomplete", sum(1 for r in sub if r["line_exact_order"] not in (1, 2, 4)))
    # per profile class (canonical members) trivial counts
    per = {}
    for r in rows:
        if r["member"] != "canonical":
            continue
        key = r["hist_profile_class_id"]
        d = per.setdefault(key, [0, 0, Counter()])
        d[0] += 1
        ordv = r["bip_exact_order"]
        if ordv is None:
            d[2]["incomplete"] += 1
        else:
            d[2][ordv] += 1
            if ordv == 1:
                d[1] += 1
    print("canonical per class: total, trivial_bip, order_hist")
    for k in sorted(per):
        print(k, per[k][0], per[k][1], dict(per[k][2]))


if __name__ == "__main__":
    main()
