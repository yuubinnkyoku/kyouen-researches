#!/usr/bin/env python3
"""Compact the raw census outputs and write output/census_summary.json.

- Splits JSONs (multi-MB per-cover results) are converted to a small plain
  summary JSON plus a gzipped per-cover detail TSV; the bulky JSON is removed.
- Per-cover TSVs, raw C/MILP solution files, analysis JSONs, pair JSONs, MILP
  enum JSONs and large logs are gzip-compressed (original removed).
- scratch/, __pycache__/, empty candidates/ are removed.
Run after all enumerations/split/pair analyses have finished.
"""
from __future__ import annotations

import gzip
import json
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"


def gz_text(src: Path, dst: Path):
    data = src.read_bytes()
    with gzip.GzipFile(dst, "wb", compresslevel=9, mtime=0) as f:
        f.write(data)
    src.unlink()


def compact_splits(path: Path):
    d = json.loads(path.read_text())
    stem = path.name[: -len("_splits.json")]
    summary = {k: v for k, v in d.items() if k != "results"}
    summary["detail_artifact"] = "output/%s_splits_detail.tsv.gz" % stem
    (OUT / ("%s_splits_summary.json" % stem)).write_text(json.dumps(summary, indent=1) + "\n")
    dst = OUT / ("%s_splits_detail.tsv.gz" % stem)
    lines = ["enumerated_idx\tmask_hex\thighs_status_code\thighs_status\thighs_seconds\t"
             "cadical_sat\tcadical_seconds\twall_s\n"]
    for r in d["results"]:
        lines.append("%d\t%s\t%d\t%s\t%s\t%d\t%s\t%s\n" % (
            r["enumerated_idx"], r["mask_hex"], r["highs"]["status_code"],
            r["highs"]["status"], r["highs"]["seconds"],
            1 if r["cadical195_direct"]["sat"] else 0,
            r["cadical195_direct"]["seconds"], r["wall_s"]))
    with gzip.GzipFile(dst, "wb", compresslevel=9, mtime=0) as f:
        f.write("".join(lines).encode())
    path.unlink()
    return summary


def main():
    split_summaries = {}
    for cell, tag in [("p5_02", "c"), ("p3_00", "c"), ("p3_01", "c"),
                      ("B_pseudo", "milp"), ("C_outer", "milp"),
                      ("A_inner_diag_a", "milp"), ("A_inner_diag_b", "milp"),
                      ("D_class4", "milp")]:
        p = OUT / ("%s_%s_splits.json" % (cell, tag))
        if not p.exists() and tag == "c":
            p = OUT / ("%s_splits.json" % cell)  # early runs used the untagged name
        if p.exists():
            split_summaries["%s/%s" % (cell, tag)] = compact_splits(p)
        else:
            sp = OUT / ("%s_%s_splits_summary.json" % (cell, tag))
            if not sp.exists() and tag == "c":
                sp = OUT / ("%s_splits_summary.json" % cell)
            if sp.exists():
                split_summaries["%s/%s" % (cell, tag)] = json.loads(sp.read_text())
    # gzip patterns (original removed); skip files already gz
    patterns = ["*_c_covers.tsv", "*_milp_covers.tsv", "*_c_analysis.json",
                "*_milp_analysis.json", "*_c_solutions.txt", "*_milp_solutions.txt",
                "*_cpsat_masks.txt", "pair_analysis_*.json", "*_milp_enum.json",
                "analyze_p3_01.log"]
    for pat in patterns:
        for p in sorted(OUT.glob(pat)):
            if p.is_file() and not p.name.endswith(".gz"):
                gz_text(p, p.with_name(p.name + ".gz"))
    # Build compact census summary
    cells = {}
    for cell in ["p5_02", "p3_00", "p3_01"]:
        ap = OUT / ("%s_c_analysis.json.gz" % cell)
        if ap.exists():
            a = json.loads(gzip.decompress(ap.read_bytes()))
            s = split_summaries.get(cell + "/c")
            cells[cell] = dict(
                kind="prime-order C quotient_search enumeration",
                source_status=a["source_status"], c_stats=a["c_stats"],
                raw_solutions=a["raw_complete_solutions"],
                dropped_partial_lines=a["dropped_partial_lines"],
                unique_line_sets=a["unique_line_sets"],
                complete_exhaustion=(a["source_status"] == "exhausted"),
                n_verified=a["n_verified"],
                n_complements_enumerated=a["n_complements_enumerated"],
                all_complements_enumerated=a["all_complements_enumerated"],
                complement_pairs=a["complement_pairs"],
                n_hist_classes=a["n_hist_classes"],
                n_spectrum_classes=a["n_spectrum_classes"],
                n_graph_classes=a["n_graph_classes"],
                n_covers_with_singer_hist=a["n_covers_with_singer_hist"],
                tracked_matches=a["tracked_matches"],
                overlaps_Y0=a["overlaps_Y0"],
                hist_classes=[dict(id=h["id"], count=h["count"],
                                   known_singer_hist_match=h["known_singer_hist_match"],
                                   hist=h["hist"]) for h in a["hist_classes"]],
                splits_summary=s,
            )
    for cell in ["B_pseudo", "C_outer", "A_inner_diag_a", "A_inner_diag_b", "D_class4"]:
        ep = OUT / ("%s_milp_enum.json.gz" % cell)
        ap = OUT / ("%s_milp_analysis.json.gz" % cell)
        e = json.loads(gzip.decompress(ep.read_bytes())) if ep.exists() else None
        a = json.loads(gzip.decompress(ap.read_bytes())) if ap.exists() else None
        s = split_summaries.get(cell + "/milp")
        item = dict(kind="long HiGHS MILP feasibility/no-good-cut run (time-limited)")
        if e:
            item["milp_enum"] = dict(final_status=e["final_status"],
                                     complete_exhaustion=e["complete_exhaustion"],
                                     iterations=e["iterations"],
                                     solutions_found=e["solutions_found"],
                                     unique_line_sets=e["unique_line_sets"],
                                     solve_wall_total_s=e["solve_wall_total_s"],
                                     wall_total_s=e["wall_total_s"])
        if a:
            item.update(
                n_milp_discovered_covers=a["n_milp_discovered_covers"],
                n_extra_complements_classified=a["n_extra_complements_classified"],
                n_closed_cover_set=a["n_closed_cover_set"],
                n_hist_classes=a["n_hist_classes"],
                n_spectrum_classes=a["n_spectrum_classes"],
                n_graph_classes=a["n_graph_classes"],
                n_covers_with_singer_hist=a["n_covers_with_singer_hist"],
                tracked_matches=a["tracked_matches"],
                n_complements_also_milp_discovered=a["n_complements_also_milp_discovered"],
                hist_classes=[dict(id=h["id"], count=h["count"],
                                   known_singer_hist_match=h["known_singer_hist_match"],
                                   hist=h["hist"]) for h in a["hist_classes"]],
                overlaps_Y0=a.get("overlaps_Y0"),
                milp_discovered_overlaps_Y0=a.get("milp_discovered_overlaps_Y0"),
            )
        if s:
            item["splits_summary"] = s
        cells[cell] = item
    # pair summaries
    pairs = {}
    for name in ["p5_02", "p3_00", "p3_01", "global"]:
        candidates = list(OUT.glob("pair_analysis_%s.json.gz" % name))
        if candidates:
            p = json.loads(gzip.decompress(candidates[0].read_bytes()))
            if name == "global":
                pairs[name] = {k: p[k] for k in ["n_unique_closed_covers", "n_pairs",
                                                 "nonconstant_pairs",
                                                 "constant_intersection_counts",
                                                 "constant_r0_is_complement_pairs",
                                                 "duplicate_masks_across_sources",
                                                 "constant_load_candidates", "wall_s"]}
            else:
                g = p["groups"][name]
                pairs[name] = dict(n_covers=g["n_covers"], n_pairs=g["n_pairs"],
                                   nonconstant_pairs=g["nonconstant_pairs"],
                                   constant_intersection_counts=g["constant_intersection_counts"],
                                   closed_under_complement=g["closed_under_complement"],
                                   enumerated_C=g["enumerated_C"],
                                   extra_complements_added=g["extra_complements_added"],
                                   constant_load_candidates_1_2_3=g["constant_load_candidates_1_2_3"],
                                   wall_s=g["wall_s_total"])
    cpsat = None
    if (OUT / "p5_02_cpsat.json").exists():
        cpsat = json.loads((OUT / "p5_02_cpsat.json").read_text())
    summary = dict(
        experiment="w37-invariant-m4-census-20261226",
        geometry="W(3,7), 400 points, 400 isotropic lines; line indices quotient.geometry(7)",
        methods=dict(
            primary_C="tracked w37-quotient-exact-20261206/quotient_search.c compiled in scratch, run on m=4 side=lines quotient systems",
            primary_MILP="HiGHS via scipy.optimize.milp with no-good cuts sum_{k in S}x_k <= |S|-1, time-limited",
            independent_check="OR-Tools CP-SAT enumerate_all_solutions (p5_02 only)",
            splits="HiGHS 0/1 200 binaries 400 eq sum=2 + direct exactly-2-of-4 CaDiCaL195 CNF",
        ),
        cells=cells,
        pairs=pairs,
        p5_02_cpsat=cpsat,
        candidates=[],
        summary_plain_artifacts=["output/census_summary.json",
                                 "output/*_splits_summary.json",
                                 "output/systems_summary.json"],
        detail_gz_artifacts=["output/*_c_covers.tsv.gz", "output/*_milp_covers.tsv.gz",
                             "output/*_splits_detail.tsv.gz", "output/*_analysis.json.gz",
                             "output/*_milp_enum.json.gz", "output/pair_analysis_*.json.gz",
                             "output/*_c_solutions.txt.gz", "output/*_milp_solutions.txt.gz"],
    )
    cand_dir = OUT / "candidates"
    if cand_dir.exists():
        cand_files = sorted(str(p.relative_to(OUT)) for p in cand_dir.glob("*.json"))
        if cand_files:
            summary["candidates"] = cand_files
    (OUT / "census_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    total = 0
    for p in OUT.rglob("*"):
        if p.is_file():
            total += p.stat().st_size
    print("final output total bytes=%d (%.3f MB), files=%d"
          % (total, total / 1048576, sum(1 for p in OUT.rglob("*") if p.is_file())))
    for p in sorted(OUT.rglob("*"), key=lambda x: -x.stat().st_size)[:15]:
        if p.is_file():
            print("  %8.1f KB  %s" % (p.stat().st_size / 1024, p.relative_to(OUT)))


if __name__ == "__main__":
    main()
