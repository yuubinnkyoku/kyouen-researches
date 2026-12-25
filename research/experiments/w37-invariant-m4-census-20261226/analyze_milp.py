#!/usr/bin/env python3
"""Analyse covers discovered by the long MILP feasibility runs.

Reads optimal records from <cell>_milp_enum.json (HiGHS no-good-cut run; may
still be running or have hit its time budget, so this is NOT an exhaustive
enumeration unless the enum JSON says complete_exhaustion true). For each
discovered cover: verify 200 distinct lines, loads {4:400}, direct
g-invariance, exact skew common-neighbour histogram, coarse adjacency
spectrum, canonical SHA-256, overlap with Y0, tracked K3310 equality, and
complement relation within the discovered set. Writes <cell>_milp_covers.tsv
and <cell>_milp_analysis.json in the same format as the C census.
"""
from __future__ import annotations

import argparse
import json
import time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np

import census_lib as L

OUT = L.HERE / "output"
_W = {}


def _init_inv(geom_lines, rect, perm, y0_list):
    _W["geom_lines"] = geom_lines
    _W["rect"] = rect
    _W["perm"] = perm
    _W["Y0"] = set(y0_list)


def _inv_job(item):
    idx, mask = item
    geom_lines = _W["geom_lines"]
    perm = _W["perm"]
    lines = L.mask_to_lines(mask)
    checks, _ = L.verify_m4_lines(lines, geom_lines, 200)
    assert checks["all_ok"], (idx, checks)
    assert len(lines) == 200
    assert all(len(geom_lines[li]) == 8 for li in lines)
    assert {perm[li] for li in lines} == set(lines), (idx, "not g-invariant")
    gin = L.graph_invariants_and_spectrum(lines, geom_lines, _W["rect"])
    return dict(idx=idx, edges=gin["edges"], triangles=gin["triangles"],
                skew_pairs=gin["skew_pairs"], hist=gin["skew_common_neighbor_hist"],
                spectrum=gin["spectrum_desc_rounded6"],
                overlap_Y0=len(set(lines) & _W["Y0"]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", required=True)
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()
    geom_lines = L.geometry()[1]
    rect = L.line_incidence_matrix(geom_lines)
    Y0 = set(json.loads(L.Y0_PATH.read_text())["solution"])
    tracked = L.load_tracked_known()
    tracked_mask = {L.line_set_mask(v[0]): k for k, v in tracked.items()}
    singer_profiles = L.load_singer_profiles()
    singer_hists = {json.dumps(p["hist"], sort_keys=True) for p in singer_profiles}
    singer_specs = {tuple(p["spectrum"]) for p in singer_profiles}
    for cell in args.cells.split(","):
        t0 = time.time()
        enum_path = OUT / ("%s_milp_enum.json" % cell)
        e = json.loads(enum_path.read_text())
        opt = [r for r in e["records"] if r.get("status") == "optimal"]
        mod, info, variables = L.model_for(cell)
        M = np.array(L.BY_NAME[cell], dtype=int).reshape(4, 4) % 7
        perm = L.line_permutation(M, geom_lines)
        orbit_masks = []
        for orb in variables:
            m = 0
            for li in orb:
                m |= 1 << li
            orbit_masks.append(m)
        orbit_sizes = [len(o) for o in variables]
        masks = []
        disc_iter = []
        for r in opt:
            mask = int(r["mask_hex"], 16)
            lines = L.mask_to_lines(mask)
            # verify quotient equations from bits: chosen orbits are those whose lines all inside
            chosen = []
            for k, om in enumerate(orbit_masks):
                inside = (om & mask) == om
                if inside:
                    chosen.append(k)
                else:
                    assert (om & mask) == 0, "mask not a union of g-orbits"
            assert sum(orbit_sizes[k] for k in chosen) == 200
            bits = ["1" if k in set(chosen) else "0" for k in range(mod.nvars)]
            for rhs, terms in mod.cons:
                assert sum(w * int(bits[v]) for v, w in terms) == rhs
            assert mask not in masks
            masks.append(mask)
            disc_iter.append(r["iteration"])
        n_discovered = len(masks)
        discovered_set = set(masks)
        # Also classify missing complements (each is another g-invariant m4
        # cover; not returned by MILP itself, added for graph profiles/splits).
        disc_iter_ext = list(disc_iter)
        discovered_flags = [True] * len(masks)
        for src_idx, m in enumerate(list(masks)):
            d = L.ALL_LINE_MASK ^ m
            if d not in discovered_set:
                discovered_set.add(d)
                masks.append(d)
                disc_iter_ext.append(-src_idx - 1)  # negative: complement of idx (-val-1)
                discovered_flags.append(False)
        idx_map = {m: i for i, m in enumerate(masks)}
        jobs = list(enumerate(masks))
        inv_results = [None] * len(jobs)
        workers = max(1, min(args.workers, len(jobs)))
        if workers == 1 or len(jobs) < 16:
            _init_inv(geom_lines, rect, perm, list(Y0))
            for item in jobs:
                r = _inv_job(item)
                inv_results[r["idx"]] = r
        else:
            with ProcessPoolExecutor(max_workers=workers, mp_context=__import__("multiprocessing").get_context("spawn"),
                                     initializer=_init_inv,
                                     initargs=(geom_lines, rect, perm, list(Y0))) as ex:
                futs = [ex.submit(_inv_job, item) for item in jobs]
                for fut in as_completed(futs):
                    r = fut.result()
                    inv_results[r["idx"]] = r
        hist_classes, hist_list = {}, []
        spec_classes, spec_list = {}, []
        graph_classes, graph_list = {}, []
        records = []
        for idx, m in enumerate(masks):
            r = inv_results[idx]
            hkey = json.dumps(r["hist"], sort_keys=True)
            if hkey not in hist_classes:
                hist_classes[hkey] = len(hist_list)
                hist_list.append(dict(id=len(hist_list), hist=r["hist"], count=0,
                                      known_singer_hist_match=hkey in singer_hists,
                                      example_idx=idx))
            hid = hist_classes[hkey]
            hist_list[hid]["count"] += 1
            skey = tuple(r["spectrum"])
            if skey not in spec_classes:
                spec_classes[skey] = len(spec_list)
                spec_list.append(dict(id=len(spec_list), spectrum_desc_rounded6=list(skey),
                                      count=0, known_singer_spectrum_match=skey in singer_specs,
                                      example_idx=idx))
            sid = spec_classes[skey]
            spec_list[sid]["count"] += 1
            gkey = (hid, sid)
            if gkey not in graph_classes:
                graph_classes[gkey] = len(graph_list)
                graph_list.append(dict(id=len(graph_list), hist_id=hid, spectrum_id=sid,
                                       count=0, example_idx=idx))
            gid = graph_classes[gkey]
            graph_list[gid]["count"] += 1
            lines = L.mask_to_lines(m)
            sha = L.lines_sha256(lines)
            tr = tracked_mask.get(m)
            d = L.ALL_LINE_MASK ^ m
            records.append(dict(idx=idx, mask=m, sha=sha, hist_id=hid, spec_id=sid,
                                graph_id=gid, tracked=tr, overlap_Y0=r["overlap_Y0"],
                                complement_idx=idx_map.get(d, -1), edges=r["edges"],
                                triangles=r["triangles"], skew_pairs=r["skew_pairs"],
                                discovery_iteration=disc_iter_ext[idx],
                                discovered_by_milp=discovered_flags[idx]))
        for hc in hist_list:
            hc["example_sha256"] = records[hc["example_idx"]]["sha"]
        tracked_hits = defaultdict(list)
        for rr in records:
            if rr["tracked"]:
                tracked_hits[rr["tracked"]].append(rr["idx"])
        tsv = OUT / ("%s_milp_covers.tsv" % cell)
        with tsv.open("w") as f:
            f.write("idx\tmask_hex\tsha256\thist_class\tspec_class\tgraph_class\t"
                    "tracked\tcomplement_idx\toverlap_Y0\tedges\ttriangles\tskew_pairs\tdiscovery_iteration\tdiscovered_by_milp\n")
            for rr in records:
                f.write("%d\t%0100x\t%s\t%d\t%d\t%d\t%s\t%d\t%d\t%d\t%d\t%d\t%d\t%d\n" % (
                    rr["idx"], rr["mask"], rr["sha"], rr["hist_id"], rr["spec_id"],
                    rr["graph_id"], rr["tracked"] or "-", rr["complement_idx"],
                    rr["overlap_Y0"], rr["edges"], rr["triangles"], rr["skew_pairs"],
                    rr["discovery_iteration"], 1 if rr["discovered_by_milp"] else 0))
        summary = dict(
            cell=cell, method="long HiGHS MILP feasibility/no-good-cut run",
            source_enum_status=e["final_status"],
            source_complete_exhaustion=e["complete_exhaustion"],
            source_iterations=e["iterations"], source_wall_s=e["wall_total_s"],
            n_milp_discovered_covers=sum(1 for rr in records if rr["discovered_by_milp"]),
            n_extra_complements_classified=sum(1 for rr in records if not rr["discovered_by_milp"]),
            n_closed_cover_set=len(records),
            all_loads_4_400=True,
            all_strictly_g_invariant=True, all_edges_2400_triangles_1600=True,
            tracked_matches=dict(tracked_hits),
            n_covers_with_singer_hist=sum(
                1 for rr in records if hist_list[rr["hist_id"]]["known_singer_hist_match"]),
            n_hist_classes=len(hist_list), n_spectrum_classes=len(spec_list),
            n_graph_classes=len(graph_list), hist_classes=hist_list,
            spectrum_classes=spec_list, graph_classes=graph_list,
            n_complements_also_milp_discovered=sum(
                1 for rr in records if rr["discovered_by_milp"] and
                records[rr["complement_idx"]]["discovered_by_milp"]),
            overlaps_Y0=sorted(set(rr["overlap_Y0"] for rr in records)),
            milp_discovered_overlaps_Y0=sorted(set(rr["overlap_Y0"] for rr in records if rr["discovered_by_milp"])),
            tsv=str(tsv), wall_s=round(time.time() - t0, 2),
            caveat="MILP run was time-limited, so this is NOT claimed to be all g-invariant covers")
        (OUT / ("%s_milp_analysis.json" % cell)).write_text(json.dumps(summary, indent=1) + "\n")
        print("[%s] MILP-discovered=%d verified=%d tracked=%s hist_classes=%d spec_classes=%d "
              "singer_matches=%d complements_inside=%d wall=%.2fs"
              % (cell, len(records), len(records), dict(tracked_hits), len(hist_list),
                 len(spec_list), summary["n_covers_with_singer_hist"],
                 summary["n_complements_also_milp_discovered"], time.time() - t0), flush=True)
        for hc in hist_list:
            print("    hist class %d count=%d singer_match=%s hist=%s"
                  % (hc["id"], hc["count"], hc["known_singer_hist_match"], hc["hist"]),
                  flush=True)


if __name__ == "__main__":
    main()
