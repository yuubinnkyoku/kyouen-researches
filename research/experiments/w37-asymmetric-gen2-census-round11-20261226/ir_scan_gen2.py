"""Exhaustive individualization-refinement census of gen2 new m4 covers.

Adapted (read-only inputs, scratch-only outputs) from tracked
research/experiments/w37-asymmetric-m4-census-round10-20261226/{common.py,ir_scan.py}.
Algorithm is the tracked exact custom joint-refinement / individualization
enumerator, unchanged in common.py (copied verbatim).  This driver changes only
the task source (tracked gen2 profiles), adds interleaved per-class ordering,
streams each completed mask to JSONL and uses a larger enumeration cap.

For each mask we run the exact enumerator on:
  (A) the 200-vertex line-collinearity graph G (adjacent = lines intersect),
  (B) the colored bipartite line-point incidence graph
      (200 line vertices colour 0, 400 point vertices colour 1, 1600 incidences).
Any complement-preserving incidence-graph / line-graph automorphism of C is an
upper bound on the geometric setwise stabiliser Stab_{Aut(W(3,7))}(C).  Hence
complete count==1 on either graph certifies trivial stabiliser.  count is
reported together with complete; only complete=True counts are exact orders.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import sys
import time
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ROOT = HERE.parents[1]
GEN2 = ROOT / "research/experiments/w37-switch-closure-round10-20261226/output"
G_LINES = []
G_PT = []


def init_worker():
    import common
    lines, pt = common.geometry()
    G_LINES[:] = lines
    G_PT[:] = pt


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
    idx, hx, class_id, status, member, pair_id, ov, cap = task
    m = int(hx, 16)
    ls, adj = common.check_cover(m, G_LINES, G_PT, want_adj=True)
    out = {
        "order": idx, "pair_id": pair_id, "member": member, "mask_hex": hex(m),
        "mask_sha256_little_endian": "sha256:" + hashlib.sha256(m.to_bytes(50, "little")).hexdigest(),
        "hist_profile_class_id": class_id, "profile_status": status,
        "overlap_Y0": ov, "cap": cap,
    }
    t = time.time()
    isos, nodes, complete = common.enumerate_isomorphisms(adj, [0] * 200, [0] * 200, max_count=cap)
    out["line_aut"] = {
        "count": len(isos), "complete": complete, "nodes": nodes,
        "elapsed": round(time.time() - t, 3),
        "nonidentity_moved_fixed_lines": [moved_summary(phi, 200) for phi in isos[1:]],
    }
    badj = bipartite_adj(ls, G_LINES)
    cs = [0] * 200 + [1] * 400
    t = time.time()
    isos_b, nodes_b, complete_b = common.enumerate_isomorphisms(badj, cs, cs, max_count=cap)
    out["bip_aut"] = {
        "count": len(isos_b), "complete": complete_b, "nodes": nodes_b,
        "elapsed": round(time.time() - t, 3),
        "nonidentity_moved_lines_points": [moved_summary(phi, 200, 400) for phi in isos_b[1:]],
    }
    out["line_trivial_certified"] = (len(isos) == 1 and complete)
    out["bip_trivial_certified"] = (len(isos_b) == 1 and complete_b)
    out["line_exact_order"] = len(isos) if complete else None
    out["bip_exact_order"] = len(isos_b) if complete_b else None
    return out


def load_tasks(mode, cap):
    with gzip.open(GEN2 / "gen2_profiles_all.jsonl.gz", "rt") as f:
        recs = [json.loads(l) for l in f]
    pairs = {}
    with gzip.open(GEN2 / "gen2_canonical_pairs.jsonl.gz", "rt") as f:
        for l in f:
            r = json.loads(l)
            pairs[r["canonical_hex"]] = (r["pair_id"], "canonical")
            pairs[r["complement_hex"]] = (r["pair_id"], "complement")
    assert len(pairs) == len(recs) == 11524
    byclass = defaultdict(list)
    for j, r in enumerate(recs):
        status = r.get("profile_status")
        if status is None:
            # gen2_profiles_all stores only profile_class_id; status comes from summary
            raise RuntimeError("profile_status missing in gen2_profiles_all record")
        if mode == "newonly" and status != "NEW_ONLY_vs_known383_and_round9_76":
            continue
        if mode == "rest" and status == "NEW_ONLY_vs_known383_and_round9_76":
            continue
        hx = r["mask"]
        pid, member = pairs[hx]
        byclass[r["profile_class_id"]].append((hx, r["profile_class_id"], status, member, pid, r["overlap_Y0"]))
    # interleave classes (round robin) so every class is sampled early
    keys = sorted(byclass, key=lambda k: (-len(byclass[k]), k))
    ordered = []
    pos = {k: 0 for k in keys}
    while True:
        progressed = False
        for k in keys:
            if pos[k] < len(byclass[k]):
                ordered.append(byclass[k][pos[k]])
                pos[k] += 1
                progressed = True
        if not progressed:
            break
    return [(i, hx, cid, st, mem, pid, ov, cap) for i, (hx, cid, st, mem, pid, ov) in enumerate(ordered)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["newonly", "rest", "all"], default="newonly")
    ap.add_argument("--cap", type=int, default=64)
    ap.add_argument("--procs", type=int, default=min(16, os.cpu_count() or 4))
    ap.add_argument("--out", default=None)
    ap.add_argument("--maxtasks", type=int, default=0)
    args = ap.parse_args()
    outp = Path(args.out) if args.out else HERE / "results" / f"ir_gen2_{args.mode}.jsonl"
    with gzip.open(GEN2 / "gen2_profiles_all.jsonl.gz", "rt") as f:
        first = json.loads(f.readline())
    if "profile_status" not in first:
        # attach status from tracked profile_gen2_summary.json to a local joined copy
        import contextlib
        summ = json.load(open(GEN2 / "profile_gen2_summary.json"))
        status_by = {c["class_id"]: c["status"] for c in summ["classes"]}
        recs = []
        with gzip.open(GEN2 / "gen2_profiles_all.jsonl.gz", "rt") as f:
            for l in f:
                r = json.loads(l)
                r["profile_status"] = status_by[r["profile_class_id"]]
                recs.append(r)
        with gzip.open(HERE / "gen2_profiles_with_status.jsonl.gz", "wt") as f:
            for r in recs:
                f.write(json.dumps(r) + "\n")
        # rebind GEN2 for load_tasks to local enriched file
        globals()["GEN2"] = HERE
        # canonical pairs still come from the tracked dir: copy compact pair maps
        import shutil
        # simpler: load_tasks reads both from GEN2; create symlink-free copy of pairs path
        pairs_src = ROOT / "research/experiments/w37-switch-closure-round10-20261226/output/gen2_canonical_pairs.jsonl.gz"
        shutil.copyfile(pairs_src, HERE / "gen2_canonical_pairs.jsonl.gz")
        # gen2_profiles_all name expected by load_tasks
        os.replace(HERE / "gen2_profiles_with_status.jsonl.gz", HERE / "gen2_profiles_all.jsonl.gz")
    tasks = load_tasks(args.mode, args.cap)
    if args.maxtasks:
        tasks = tasks[:args.maxtasks]
    print(f"starting {len(tasks)} masks mode={args.mode} on {args.procs} workers cap={args.cap} out={outp}", flush=True)
    t0 = time.time()
    rows = []
    tmp = str(outp) + ".part"
    with open(tmp, "w", encoding="utf-8") as fo, Pool(args.procs, initializer=init_worker) as pool:
        for res in pool.imap_unordered(work, tasks, chunksize=1):
            rows.append(res)
            fo.write(json.dumps(res) + "\n")
            fo.flush()
            if len(rows) % 25 == 0 or len(rows) == len(tasks):
                dt = time.time() - t0
                lt = sum(1 for r in rows if r["line_trivial_certified"])
                bt = sum(1 for r in rows if r["bip_trivial_certified"])
                donecls = len(set(r["hist_profile_class_id"] for r in rows))
                print(f"{len(rows)}/{len(tasks)} {dt:.1f}s line_trivial {lt} bip_trivial {bt} classes_touched {donecls}", flush=True)
    os.replace(tmp, str(outp))
    dt = time.time() - t0
    print(f"DONE {len(rows)} masks in {dt:.1f}s", flush=True)
    print("line aut (count,complete):", sorted(Counter((r["line_aut"]["count"], r["line_aut"]["complete"]) for r in rows).items()), flush=True)
    print("bip aut (count,complete):", sorted(Counter((r["bip_aut"]["count"], r["bip_aut"]["complete"]) for r in rows).items()), flush=True)
    print("line trivial certified:", sum(r["line_trivial_certified"] for r in rows), "bip trivial certified:", sum(r["bip_trivial_certified"] for r in rows), flush=True)
    print("exact order agreement line vs bip:", sum(r["line_exact_order"] == r["bip_exact_order"] for r in rows), "/", len(rows), flush=True)


if __name__ == "__main__":
    main()
