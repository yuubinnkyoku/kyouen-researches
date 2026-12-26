"""Run the TRACKED Python exact IR enumerator (common.enumerate_isomorphisms,
copied verbatim from round10) directly on every trivial-class witness mask and
merge its results into the witness JSON files.

This is independent of the C port.  It is feasible for the 24 witness masks
(each has trivial Aut, search tree ~201 nodes).
"""
from __future__ import annotations
import json, sys, time, hashlib
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
W = HERE / "witnesses"
G_LINES = []
G_PT = []


def init():
    import common
    lines, pt = common.geometry()
    G_LINES[:] = lines
    G_PT[:] = pt


def work(task):
    import common
    cid, hx, cap = task
    m = int(hx, 16)
    ls, adj = common.check_cover(m, G_LINES, G_PT, want_adj=True)
    t = time.time()
    isos, nodes, complete = common.enumerate_isomorphisms(adj, [0] * 200, [0] * 200, max_count=cap)
    la = {"count": len(isos), "complete": complete, "nodes": nodes, "elapsed": round(time.time() - t, 3),
          "nonidentity_moved_fixed_lines": [[sum(1 for i in range(200) if phi[i] != i), sum(1 for i in range(200) if phi[i] == i)] for phi in isos[1:]]}
    badj = [0] * 600
    for i, l in enumerate(ls):
        for p in G_LINES[l]:
            j = 200 + p
            badj[i] |= 1 << j
            badj[j] |= 1 << i
    cs = [0] * 200 + [1] * 400
    t = time.time()
    isos_b, nodes_b, complete_b = common.enumerate_isomorphisms(badj, cs, cs, max_count=cap)
    ba = {"count": len(isos_b), "complete": complete_b, "nodes": nodes_b, "elapsed": round(time.time() - t, 3),
          "nonidentity_moved_lines_points": [[sum(1 for i in range(200) if phi[i] != i), sum(1 for p in range(400) if phi[200 + p] != 200 + p)] for phi in isos_b[1:]]}
    return {"class_id": cid, "mask_hex": hx, "cap": cap, "line_aut": la, "bip_aut": ba,
            "line_exact_order": len(isos) if complete else None, "bip_exact_order": len(isos_b) if complete_b else None}


def main():
    idx = json.load(open(W / "index.json"))
    tasks = [(e["class_id"], e["mask_hex"], 64) for e in idx["one_per_trivial_class"]]
    t0 = time.time()
    rows = {}
    with Pool(min(16, len(tasks)), initializer=init) as pool:
        for r in pool.imap_unordered(work, tasks, chunksize=1):
            rows[r["mask_hex"]] = r
            print(f"{len(rows)}/{len(tasks)} class{r['class_id']} line {r['line_aut']['count']}/{r['line_aut']['complete']} bip {r['bip_aut']['count']}/{r['bip_aut']['complete']} {time.time()-t0:.1f}s", flush=True)
    with open(HERE / "results/witness_python_verify.jsonl", "w") as f:
        for e in idx["one_per_trivial_class"]:
            f.write(json.dumps(rows[e["mask_hex"]]) + "\n")
    ok = 0
    for e in idx["one_per_trivial_class"]:
        r = rows[e["mask_hex"]]
        wf = W / f"class{e['class_id']:03d}.json"
        w = json.load(open(wf))
        w["python_tracked_ir"] = {"cap": 64, "line_aut": r["line_aut"], "bip_aut": r["bip_aut"],
                                   "line_exact_order": r["line_exact_order"], "bip_exact_order": r["bip_exact_order"]}
        agree = (r["line_aut"]["count"] == w["aut_line_graph"]["count"] == 1 and r["line_aut"]["complete"] and
                 r["bip_aut"]["count"] == w["aut_colored_bipartite_incidence"]["count"] == 1 and r["bip_aut"]["complete"] and
                 r["line_aut"]["nodes"] == w["aut_line_graph"]["nodes"] and r["bip_aut"]["nodes"] == w["aut_colored_bipartite_incidence"]["nodes"])
        w["tracked_python_ir_agreement"] = bool(agree)
        w["engine"] = "C exact port validated on all 1670 round10 masks and tracked Python enumerator run directly on this witness"
        if agree:
            ok += 1
        else:
            print("MISMATCH", e["class_id"], w["mask_hex"], r["line_aut"], w["aut_line_graph"], r["bip_aut"], w["aut_colored_bipartite_incidence"])
        with open(wf, "w", encoding="utf-8") as f:
            json.dump(w, f, indent=1)
    print(f"witnesses tracked-Python exact agreement {ok}/{len(tasks)} in {time.time()-t0:.1f}s")
    # update index with python confirmation flag
    for e in idx["one_per_trivial_class"]:
        r = rows[e["mask_hex"]]
        e["python_tracked_ir_line"] = [r["line_aut"]["count"], r["line_aut"]["complete"], r["line_aut"]["nodes"]]
        e["python_tracked_ir_bip"] = [r["bip_aut"]["count"], r["bip_aut"]["complete"], r["bip_aut"]["nodes"]]
    idx["tracked_python_ir_confirmed"] = ok
    with open(W / "index.json", "w") as f:
        json.dump(idx, f, indent=1)
    # summary update
    sp = HERE / "census_summary.json"
    s = json.load(open(sp))
    s["trivial_class_witnesses_python_tracked_confirmed"] = ok
    s["trivial_class_witnesses_total"] = len(tasks)
    s["witness_python_nodes"] = {str(e["class_id"]): {"line": rows[e["mask_hex"]]["line_aut"]["nodes"], "bip": rows[e["mask_hex"]]["bip_aut"]["nodes"], "elapsed_line": rows[e["mask_hex"]]["line_aut"]["elapsed"], "elapsed_bip": rows[e["mask_hex"]]["bip_aut"]["elapsed"]} for e in idx["one_per_trivial_class"]}
    json.dump(s, open(sp, "w"), indent=1)


if __name__ == "__main__":
    main()
