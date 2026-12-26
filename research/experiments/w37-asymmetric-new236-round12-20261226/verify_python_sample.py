"""Independent cross-check of the C census on a deterministic sample of the 236 masks.

Runs the tracked custom Python individualization-refinement enumerator
(scratch copy common.py, verbatim from tracked round11 common.py) on BOTH graphs
for one representative of every one of the 36 round11 skew-histogram classes
(hence every observed Aut order 1,2,4,24 and every status bucket).
Compares count, complete flag and search-tree nodes with the freshly compiled C
results/c_new236.jsonl.  Scratch-only outputs: results/python_sample.jsonl, log.

Usage: python verify_python_sample.py [--procs 16] [--cap 64]
"""
from __future__ import annotations
import argparse
import csv
import json
import os
import sys
import time
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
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


def work(task):
    import common
    pyidx, idx, hx, cid, status, member, pair_id, ov, c_line, c_bip, cap = task
    m = int(hx, 16)
    ls, adj = common.check_cover(m, G_LINES, G_PT, want_adj=True)
    t = time.time()
    isos, nodes, complete = common.enumerate_isomorphisms(adj, [0] * 200, [0] * 200, max_count=cap)
    el_line = time.time() - t
    badj = bipartite_adj(ls, G_LINES)
    cs = [0] * 200 + [1] * 400
    t = time.time()
    isos_b, nodes_b, complete_b = common.enumerate_isomorphisms(badj, cs, cs, max_count=cap)
    el_bip = time.time() - t
    return {
        "sample_idx": pyidx, "idx": idx, "pair_id": pair_id, "member": member,
        "mask_hex": hx, "class_id": cid, "status": status, "overlap_Y0": ov,
        "cap": cap,
        "python_line": {"count": len(isos), "complete": complete, "nodes": nodes, "elapsed": round(el_line, 3)},
        "python_bip": {"count": len(isos_b), "complete": complete_b, "nodes": nodes_b, "elapsed": round(el_bip, 3)},
        "c_line": c_line, "c_bip": c_bip,
        "agree_line": len(isos) == c_line["count"] and complete == c_line["complete"] and nodes == c_line["nodes"],
        "agree_bip": len(isos_b) == c_bip["count"] and complete_b == c_bip["complete"] and nodes_b == c_bip["nodes"],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--procs", type=int, default=min(16, os.cpu_count() or 4))
    ap.add_argument("--cap", type=int, default=64)
    ap.add_argument("--out", default=str(HERE / "results" / "python_sample.jsonl"))
    args = ap.parse_args()
    meta = list(csv.DictReader(open(HERE / "meta_new236.tsv"), delimiter="\t"))
    res = [json.loads(l) for l in open(HERE / "results" / "c_new236.jsonl")]
    assert len(meta) == len(res) == 236
    by_idx = {int(m["idx"]): (m, r) for m, r in zip(meta, res)}
    # one representative per (class_id, exact line order), preferring canonical, then smallest idx
    chosen = {}
    for idx, (m, r) in sorted(by_idx.items()):
        key = (int(m["class_id"]), r["line"]["count"])
        rank = (m["member"] != "canonical", idx)
        if key not in chosen or rank < chosen[key][0]:
            chosen[key] = (rank, idx)
    tasks = []
    for pyidx, (key, (rank, idx)) in enumerate(sorted(chosen.items(), key=lambda kv: (kv[0][0], kv[0][1]))):
        m, r = by_idx[idx]
        tasks.append((pyidx, idx, m["mask_hex"], int(m["class_id"]), m["status"], m["member"],
                      int(m["pair_id"]), int(m["overlap_Y0"]), r["line"], r["bip"], args.cap))
    print(f"sample: {len(tasks)} masks = one per (round11 class, C Aut order); procs={args.procs} cap={args.cap}", flush=True)
    t0 = time.time()
    rows = []
    outp = Path(args.out)
    tmp = outp.with_suffix(".jsonl.part")
    with open(tmp, "w", encoding="utf-8") as fo, Pool(args.procs, initializer=init_worker) as pool:
        for r in pool.imap_unordered(work, tasks, chunksize=1):
            rows.append(r)
            fo.write(json.dumps(r) + "\n")
            fo.flush()
            print(f"[{len(rows):2d}/{len(tasks)}] cls{r['class_id']:2d} idx{r['idx']:3d} order C={r['c_line']['count']:2d} Py={r['python_line']['count']:2d} nodes Py={r['python_line']['nodes']}/{r['python_bip']['nodes']} agree={r['agree_line']}/{r['agree_bip']} t={r['python_line']['elapsed']:.2f}+{r['python_bip']['elapsed']:.2f}s", flush=True)
    os.replace(tmp, outp)
    rows.sort(key=lambda r: r["sample_idx"])
    with open(outp, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    n = len(rows)
    print(f"DONE sample={n} wall={time.time()-t0:.2f}s", flush=True)
    print("agree count+complete+nodes line:", sum(r["agree_line"] for r in rows), "/", n, flush=True)
    print("agree count+complete+nodes bip :", sum(r["agree_bip"] for r in rows), "/", n, flush=True)
    print("orders (Python line == Python bip == C):", sorted({(r["python_line"]["count"], r["python_bip"]["count"], r["c_line"]["count"]) for r in rows}), flush=True)
    print("all complete Python:", all(r["python_line"]["complete"] and r["python_bip"]["complete"] for r in rows), flush=True)
    bad = [r for r in rows if not (r["agree_line"] and r["agree_bip"])]
    if bad:
        print("MISMATCHES:", json.dumps(bad), flush=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
