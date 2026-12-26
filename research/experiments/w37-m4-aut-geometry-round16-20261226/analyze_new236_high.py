"""Same geometric-realization test for the two order-24 masks of r11new236
(brand-new beyond all prior explicit covers; tracked census_new236.tsv)."""
from __future__ import annotations
import csv
import json
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK = HERE / "work"
sys.path.insert(0, str(HERE))
import analyze_high as a  # noqa: E402
import common  # noqa: E402

ROOT = HERE.parents[1]
CENSUS = ROOT / "research/experiments/w37-asymmetric-new236-round12-20261226/results/census_new236.tsv"


def main():
    rows = [r for r in csv.DictReader(open(CENSUS, encoding="utf-8"), delimiter="\t") if max(int(r["line_count"]), int(r["bip_count"])) >= 12]
    print("extra high-order rows:", [(r["idx"], r["pair_id"], r["member"], r["line_count"], r["bip_count"], r["brand_new"]) for r in rows], flush=True)
    lines, pt_lines = common.geometry()
    pts = common.wplane.points_lex(a.P)
    pidx = {v: i for i, v in enumerate(pts)}
    frame = [57, 8, 1, 0, 114]
    out = []
    for r in rows:
        idx = int(r["idx"])
        mask = int(r["mask_hex"], 16)
        ls, adj = common.check_cover(mask, lines, pt_lines, want_adj=True)
        badj = [0] * 600
        for i, l in enumerate(ls):
            for p in lines[l]:
                badj[i] |= 1 << (200 + p)
                badj[200 + p] |= 1 << i
        cs = [0] * 200 + [1] * 400
        t = time.time(); isos, nodes, complete = common.enumerate_isomorphisms(badj, cs, cs, max_count=None); dt = time.time() - t
        assert complete and len(isos) == int(r["bip_count"]), (idx, len(isos), r["bip_count"])
        assert isos[0] == tuple(range(600))
        t2 = time.time(); lisos, lnodes, lcomplete = common.enumerate_isomorphisms(adj, [0] * 200, [0] * 200, max_count=None); dt2 = time.time() - t2
        assert lcomplete and len(lisos) == len(isos)
        line_restr = {tuple(phi[:200]): phi for phi in isos}
        assert all(tuple(phi) in line_restr for phi in lisos)
        records = []
        for hi, phi in enumerate(isos):
            pt_perm = [phi[200 + p] - 200 for p in range(400)]
            line_perm_sel = list(phi[:200])
            sols = a.reconstruct_pgl(pts, pidx, pt_perm, frame)
            rec = {"h_index": hi, "point_perm": pt_perm, "line_perm_selected": line_perm_sel,
                   "point_moved": sum(1 for p in range(400) if pt_perm[p] != p),
                   "line_moved_selected": sum(1 for i in range(200) if line_perm_sel[i] != i),
                   "pgl_realized": bool(sols), "pgl_solution_count": len(sols), "matrices": []}
            for M, lam in sols:
                rec["matrices"].append({"M": M, "gsp_lambda": lam, "in_GSp": lam is not None,
                                        "in_PSp_up_to_scalar": lam is not None and lam in (1, 2, 4),
                                        "proj_order": a.proj_order(M), "trace": sum(M[i][i] for i in range(4)) % a.P})
            records.append(rec)
        pgl_count = sum(x["pgl_realized"] for x in records)
        gsp_count = sum(any(m["in_GSp"] for m in x["matrices"]) for x in records)
        psp_count = sum(any(m["in_PSp_up_to_scalar"] for m in x["matrices"]) for x in records)
        ord_dist = Counter()
        for x in records:
            ord_dist[x["matrices"][0]["proj_order"] if x["matrices"] else "NOT_PGL"] += 1
        res = {"idx": idx, "pair_id": int(r["pair_id"]), "member": r["member"], "origin": f"r11new236:{r['status']}:class{r['class_id']}",
               "source": "r11new236", "mask_hex": r["mask_hex"], "line_count": len(isos), "bip_count": len(isos),
               "line_graph_count_python": len(lisos), "line_aut_lifts_bijectively": True, "line_complete": lcomplete, "bip_complete": complete,
               "line_nodes_python": lnodes, "bip_nodes_python": nodes, "seconds_bip": round(dt, 3), "seconds_line": round(dt2, 3),
               "pgl_realized_elements": pgl_count, "gsp_realized_elements": gsp_count, "psp_up_to_scalar_elements": psp_count,
               "proj_order_histogram": dict(sorted((str(k), v) for k, v in ord_dist.items())), "overlap_Y0": int(r["overlap_Y0"]),
               "skew_hist": json.loads(r["skew_hist_json"]), "brand_new": r["brand_new"], "elements": records}
        out.append(res)
        print(f"new236 idx {idx} pair {r['pair_id']} {r['member']} |H|={len(isos)} PGL={pgl_count}/{len(isos)} GSp={gsp_count}/{len(isos)} PSp*={psp_count}/{len(isos)} orders={dict(sorted((str(k),v) for k,v in ord_dist.items()))} t={dt:.2f}/{dt2:.2f}s", flush=True)
    json.dump(out, open(WORK / "high_order_geometry_new236.json", "w", encoding="utf-8"))
    print("saved work/high_order_geometry_new236.json")


if __name__ == "__main__":
    main()
