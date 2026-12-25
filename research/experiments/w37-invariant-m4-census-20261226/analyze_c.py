#!/usr/bin/env python3
"""Analyse quotient_search bit-string solutions for m=4 line-side covers.

For each cell: parse the C sol-out bit strings, re-check every quotient
equation and the expanded geometry (200 distinct lines, point loads {4:400}),
verify direct g-invariance, compute exact skew common-neighbour histogram and
coarse adjacency spectrum, canonical line-set SHA-256, mark the tracked K3310
covers, and pair each cover with its enumerated complement. Writes a compact
per-cover TSV and a class-summary JSON. Graph invariants/spectra are computed
in parallel worker processes.
"""
from __future__ import annotations

import argparse
import json
import multiprocessing as mp
import time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np

import census_lib as L

OUT = L.HERE / "output"
_W = {}


def parse_log(path):
    stats = {}
    if not Path(path).exists():
        return stats, None
    for line in Path(path).read_text(errors="replace").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) == 2 and parts[0] in {
                "nvars", "ncons", "terms", "status", "solutions", "nodes",
                "entries", "conflicts", "forced", "dp_calls", "max_depth",
                "capped", "limited", "timeout", "elapsed_s"}:
            stats[parts[0]] = parts[1]
    return stats, stats.get("status")


def parse_solutions(path, nvars):
    sols = []
    dropped_partial = 0
    p = Path(path)
    if not p.exists():
        return sols, dropped_partial
    raw = p.read_text(errors="replace")
    lines = raw.splitlines()
    for k, line in enumerate(lines):
        line = line.strip()
        if not line:
            continue
        bits = line[4:].strip() if line.startswith("sol ") else line
        if len(bits) != nvars or any(c not in "01" for c in bits):
            if k == len(lines) - 1 and all(c in "01" for c in bits) and len(bits) < nvars:
                # killed process left a partial final buffered line
                dropped_partial += 1
                continue
            raise AssertionError("bad solution bitstring length/chars: %r" % line[:60])
        sols.append(bits)
    return sols, dropped_partial


def _init_inv(geom_lines, rect, perm, y0_list):
    _W["geom_lines"] = geom_lines
    _W["rect"] = rect
    _W["perm"] = perm
    _W["Y0"] = set(y0_list)


def _inv_job(item):
    idx, mask = item
    geom_lines = _W["geom_lines"]
    rect = _W["rect"]
    perm = _W["perm"]
    lines = L.mask_to_lines(mask)
    checks, _loads = L.verify_m4_lines(lines, geom_lines, 200)
    assert checks["all_ok"], (idx, checks)
    assert len(lines) == 200
    assert all(len(geom_lines[li]) == 8 for li in lines)
    assert {perm[li] for li in lines} == set(lines), (idx, "not g-invariant")
    gin = L.graph_invariants_and_spectrum(lines, geom_lines, rect)
    return dict(idx=idx, edges=gin["edges"], triangles=gin["triangles"],
                skew_pairs=gin["skew_pairs"],
                hist=gin["skew_common_neighbor_hist"],
                spectrum=gin["spectrum_desc_rounded6"],
                overlap_Y0=len(set(lines) & _W["Y0"]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", required=True, help="comma-separated")
    ap.add_argument("--workers", type=int, default=8)
    args = ap.parse_args()
    cells = args.cells.split(",")
    geom_lines = L.geometry()[1]
    rect = L.line_incidence_matrix(geom_lines)
    Y0 = set(json.loads(L.Y0_PATH.read_text())["solution"])
    tracked = L.load_tracked_known()
    tracked_mask = {L.line_set_mask(v[0]): k for k, v in tracked.items()}
    assert len(tracked_mask) == 4
    singer_profiles = L.load_singer_profiles()
    singer_hists = {json.dumps(p["hist"], sort_keys=True) for p in singer_profiles}
    singer_specs = {tuple(p["spectrum"]) for p in singer_profiles}
    tracked_info = {name: dict(matrix=v[1], mask="%0100x" % L.line_set_mask(v[0]),
                               sha256=L.lines_sha256(v[0]), size=len(v[0]))
                    for name, v in tracked.items()}

    for cell in cells:
        t0 = time.time()
        mod, info, variables = L.model_for(cell)
        M = np.array(L.BY_NAME[cell], dtype=int).reshape(4, 4) % 7
        perm = L.line_permutation(M, geom_lines)
        stats, source_status = parse_log(OUT / ("%s_c.log" % cell))
        raw, dropped_partial = parse_solutions(OUT / ("%s_c_solutions.txt" % cell), mod.nvars)
        orbit_masks = []
        for orb in variables:
            m = 0
            for li in orb:
                m |= 1 << li
            orbit_masks.append(m)
        orbit_sizes = [len(o) for o in variables]
        assert len(variables) == mod.nvars
        assert set(orbit_sizes) <= {1, 2, 3, 5, 7}
        bad = 0
        masks = []
        for bits in raw:
            vals = [1 if c == "1" else 0 for c in bits]
            ok = True
            for rhs, terms in mod.cons:
                if sum(w * vals[v] for v, w in terms) != rhs:
                    ok = False
                    break
            if not ok:
                bad += 1
                continue
            assert sum(orbit_sizes[k] for k in range(mod.nvars) if vals[k]) == 200
            m = 0
            for k in range(mod.nvars):
                if vals[k]:
                    m |= orbit_masks[k]
            masks.append(m)
        if bad:
            raise AssertionError("%d raw solutions violate quotient equations" % bad)
        unique_masks = sorted(set(masks))
        dup = len(masks) - len(unique_masks)
        mask_to_idx = {m: i for i, m in enumerate(unique_masks)}
        t_parse = time.time() - t0
        # Parallel exact invariants.
        jobs = list(enumerate(unique_masks))
        inv_results = [None] * len(unique_masks)
        workers = max(1, min(args.workers, len(jobs)))
        if workers == 1 or len(jobs) < 16:
            _init_inv(geom_lines, rect, perm, list(Y0))
            for item in jobs:
                r = _inv_job(item)
                inv_results[r["idx"]] = r
        else:
            with ProcessPoolExecutor(max_workers=workers, mp_context=mp.get_context("spawn"),
                                     initializer=_init_inv,
                                     initargs=(geom_lines, rect, perm, list(Y0))) as ex:
                futs = [ex.submit(_inv_job, item) for item in jobs]
                done = 0
                for fut in as_completed(futs):
                    r = fut.result()
                    inv_results[r["idx"]] = r
                    done += 1
                    if done % 1000 == 0 or done == len(jobs):
                        print("  [%s] invariants %d/%d elapsed=%.1fs"
                              % (cell, done, len(jobs), time.time() - t0), flush=True)
        hist_classes = {}
        hist_class_list = []
        spec_classes = {}
        spec_class_list = []
        graph_classes = {}
        graph_class_list = []
        complement_idx = []
        records = []
        for idx, m in enumerate(unique_masks):
            r = inv_results[idx]
            assert r is not None and r["idx"] == idx
            gin_hist = r["hist"]
            hkey = json.dumps(gin_hist, sort_keys=True)
            skey = tuple(r["spectrum"])
            if hkey not in hist_classes:
                hid = len(hist_class_list)
                hist_classes[hkey] = hid
                hist_class_list.append(dict(
                    id=hid, hist=gin_hist, count=0,
                    known_singer_hist_match=hkey in singer_hists,
                    example_idx=idx))
            hid = hist_classes[hkey]
            hist_class_list[hid]["count"] += 1
            if skey not in spec_classes:
                sid = len(spec_class_list)
                spec_classes[skey] = sid
                spec_class_list.append(dict(
                    id=sid, spectrum_desc_rounded6=list(skey), count=0,
                    known_singer_spectrum_match=skey in singer_specs,
                    example_idx=idx))
            sid = spec_classes[skey]
            spec_class_list[sid]["count"] += 1
            gkey = (hid, sid)
            if gkey not in graph_classes:
                gid = len(graph_class_list)
                graph_classes[gkey] = gid
                graph_class_list.append(dict(
                    id=gid, hist_id=hid, spectrum_id=sid, count=0,
                    example_idx=idx))
            gid = graph_classes[gkey]
            graph_class_list[gid]["count"] += 1
            lines = L.mask_to_lines(m)
            sha = L.lines_sha256(lines)
            tr = tracked_mask.get(m)
            d = L.ALL_LINE_MASK ^ m
            complement_idx.append(mask_to_idx.get(d, -1))
            records.append(dict(
                idx=idx, mask=m, lines=lines, sha=sha, hist_id=hid, spec_id=sid,
                graph_id=gid, tracked=tr, overlap_Y0=r["overlap_Y0"],
                complement_idx=mask_to_idx.get(d, -1), complement_mask=d,
                edges=r["edges"], triangles=r["triangles"],
                skew_pairs=r["skew_pairs"]))
        for hc in hist_class_list:
            hc["example_sha256"] = records[hc["example_idx"]]["sha"]
        n_comp_found = sum(1 for r in records if r["complement_idx"] >= 0)
        pairs = []
        for r in records:
            j = r["complement_idx"]
            if j >= 0:
                assert records[j]["complement_idx"] == r["idx"], "complement not involutive"
                if r["idx"] < j:
                    pairs.append((r["idx"], j))
        all_complemented = n_comp_found == len(records)
        tracked_matches = defaultdict(list)
        for r in records:
            if r["tracked"]:
                tracked_matches[r["tracked"]].append(r["idx"])
        tsv = OUT / ("%s_c_covers.tsv" % cell)
        with tsv.open("w") as f:
            f.write("idx\tmask_hex\tsha256\thist_class\tspec_class\tgraph_class\t"
                    "tracked\tcomplement_idx\toverlap_Y0\tedges\ttriangles\tskew_pairs\n")
            for r in records:
                f.write("%d\t%0100x\t%s\t%d\t%d\t%d\t%s\t%d\t%d\t%d\t%d\t%d\n" % (
                    r["idx"], r["mask"], r["sha"], r["hist_id"], r["spec_id"],
                    r["graph_id"], r["tracked"] or "-", r["complement_idx"],
                    r["overlap_Y0"], r["edges"], r["triangles"], r["skew_pairs"]))
        summary = dict(
            cell=cell, matrix=M.tolist(), nvars=mod.nvars,
            source=str(tsv), source_status=source_status,
            c_stats=stats,
            raw_complete_solutions=len(raw), dropped_partial_lines=dropped_partial,
            unique_line_sets=len(unique_masks), duplicate_line_sets=dup,
            all_quotient_equations_checked=True,
            all_geometric_checks_passed=True,
            n_verified=len(records),
            all_size_200_distinct_lines=True, all_loads_4_400=True,
            all_strictly_g_invariant=True,
            all_edges_2400_triangles_1600=all(
                r["edges"] == 2400 and r["triangles"] == 1600 for r in records),
            overlaps_Y0=sorted(set(r["overlap_Y0"] for r in records)),
            n_hist_classes=len(hist_class_list),
            n_spectrum_classes=len(spec_class_list),
            n_graph_classes=len(graph_class_list),
            hist_classes=hist_class_list,
            spectrum_classes=spec_class_list,
            graph_classes=graph_class_list,
            tracked_K3310_info=tracked_info,
            tracked_matches=dict(tracked_matches),
            n_covers_with_singer_hist=sum(
                1 for r in records if hist_class_list[r["hist_id"]]["known_singer_hist_match"]),
            n_complements_enumerated=n_comp_found,
            all_complements_enumerated=all_complemented,
            complement_pairs=len(pairs),
            summary_artifact_MB=round(tsv.stat().st_size / 1e6, 4),
            parse_wall_s=round(t_parse, 2),
            wall_s=round(time.time() - t0, 2),
        )
        (OUT / ("%s_c_analysis.json" % cell)).write_text(json.dumps(summary, indent=1) + "\n")
        print("[%s] raw=%d unique=%d dup=%d verified=%d hist_classes=%d "
              "spec_classes=%d graph_classes=%d singer_hist_matches=%d "
              "complement_pairs=%d all_complemented=%s tracked=%s wall=%.2fs"
              % (cell, len(raw), len(unique_masks), dup, len(records),
                 len(hist_class_list), len(spec_class_list), len(graph_class_list),
                 summary["n_covers_with_singer_hist"], len(pairs), all_complemented,
                 dict(tracked_matches), time.time() - t0), flush=True)
        for hc in hist_class_list:
            print("    hist class %d count=%d singer_match=%s hist=%s"
                  % (hc["id"], hc["count"], hc["known_singer_hist_match"],
                     hc["hist"]), flush=True)


if __name__ == "__main__":
    main()
