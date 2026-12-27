#!/usr/bin/env python3
"""Round26: merge independent per-worker rows, normalize to the tracked
progress schema, and compare ALL 16,807 rows field-by-field against the
authoritative tracked certificate.  No worker code is imported."""
import argparse
import hashlib
import json
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
N_TUPLES = 16807
FIELDS = ["crossers", "nodes", "leavesByK", "completionsTried", "Dleaves",
          "exactCalls", "exactNodes", "found"]
FIELD_KEYS = {"crossers": "crossers", "nodes": "nodes", "leavesByK": "leaves",
              "completionsTried": "tried", "Dleaves": "Dleaves",
              "exactCalls": "exactCalls", "exactNodes": "exactNodes", "found": "found"}
HEADER = ["idx", "crossers", "nodes", "capped", "leavesByK", "completionsTried",
          "Dleaves", "exactCalls", "exactNodes", "found", "source"]

TRACKED = {
    "a23": dict(
        tsv=ROOT / "research/experiments/w37-partial-a23-round25-20261227/progress_final.tsv",
        summary=ROOT / "research/experiments/w37-partial-a23-round25-20261227/results_summary_a23.json",
        target=23),
    "a21": dict(
        tsv=ROOT / "research/experiments/w37-partial-general-round24-20261227/progress_final.tsv",
        summary=ROOT / "research/experiments/w37-partial-general-round24-20261227/results_summary_a21.json",
        target=21),
    "a22": dict(
        tsv=ROOT / "research/experiments/w37-partial-general-round24-20261227/progress_a22_final.tsv",
        summary=ROOT / "research/experiments/w37-partial-general-round24-20261227/results_summary_a22.json",
        target=22),
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_leaf_field(s: str, trailing_comma: bool):
    if trailing_comma:
        assert s.endswith(","), repr(s)
        body = s[:-1]
    else:
        body = s
    d = {}
    if body == "":
        return d
    for kv in body.split(","):
        m = re.fullmatch(r"k(\d+):(\d+)", kv)
        assert m, kv
        k = int(m.group(1))
        v = int(m.group(2))
        assert k not in d and v > 0
        d[k] = v
    assert list(d.keys()) == sorted(d.keys()), body
    return d


def parse_tracked(path: Path):
    raw = path.read_bytes()
    assert b"\r" not in raw, "tracked file is LF-only"
    lines = raw.decode("ascii").splitlines()
    assert lines[0].split("\t") == HEADER, lines[0]
    rows = {}
    for ln in lines[1:]:
        f = ln.split("\t")
        assert len(f) == 11, (len(f), f[:2])
        idx = int(f[0])
        assert idx not in rows
        assert f[1].endswith(",")
        cross = [int(x) for x in f[1][:-1].split(",")]
        assert len(cross) == 8
        rows[idx] = dict(
            line=ln, raw_fields=f,
            crossers=cross, crossers_str=f[1],
            nodes=int(f[2]), capped=int(f[3]),
            leaves=parse_leaf_field(f[4], True), leaves_str=f[4],
            tried=int(f[5]), Dleaves=int(f[6]),
            exactCalls=int(f[7]), exactNodes=int(f[8]), found=int(f[9]),
            source=f[10])
    return rows


def parse_worker_rows(outdir: Path, mode: str, target: int):
    wdirs = sorted(outdir.glob("worker_*.tsv"))
    assert wdirs, f"no worker logs in {outdir}"
    rows = {}
    per_worker = []
    for wp in wdirs:
        w = int(wp.stem.split("_")[1])
        raw_bytes = wp.read_bytes()
        # The unmodified C++ binary writes stdout in Windows text mode (CRLF);
        # accept pure CRLF logs and normalize the merged artifact to LF.
        assert raw_bytes.count(b"\r\n") == raw_bytes.count(b"\n"), f"mixed line endings in {wp.name}"
        assert raw_bytes.count(b"\r") == raw_bytes.count(b"\r\n"), f"bare CR in {wp.name}"
        text = raw_bytes.decode("ascii")
        lines = text.splitlines()
        assert lines and lines[0] == f"mode {mode} TARGET {target} NN {target-8} tuples 16807 noEarly 0", (wp.name, lines[:1])
        got = []
        for ln in lines[1:]:
            assert ln.startswith("ROW\t"), (wp.name, ln[:80])
            f = ln.split("\t")
            assert len(f) == 15, (wp.name, len(f), ln[:120])
            assert f[2] == mode
            idx = int(f[1])
            assert idx not in rows, f"duplicate idx {idx} in {wp.name}"
            assert f[3] == ",".join(f[3].split(","))  # canonical no spaces
            cross = [int(x) for x in f[3].split(",")]
            assert len(cross) == 8
            leaves = parse_leaf_field(f[5], False)
            rows[idx] = dict(
                worker=w, raw_fields=f, raw_line=ln,
                crossers=cross, nodes=int(f[4]), leaves=leaves,
                tried=int(f[6]), Dleaves=int(f[7]), invocations=int(f[8]),
                exactCalls=int(f[9]), exactNodes=int(f[10]), found=int(f[11]),
                recCallsAll=int(f[12]), recNodesAll=int(f[13]), recSolutionsAll=int(f[14]))
            got.append(idx)
        err = wp.with_name(wp.name.replace(".tsv", ".err.log"))
        assert err.exists() and err.stat().st_size == 0, f"nonempty stderr {err}"
        per_worker.append(dict(worker=w, log=wp.name, rows=len(got), lo=got[0] if got else None,
                               hi=got[-1] if got else None, contiguous=(got == list(range(got[0], got[-1] + 1)) if got else False),
                               log_sha256=sha256(wp)))
    return rows, per_worker


def expected_crossers(idx: int, geom_lines):
    # pencils through points 3..7 of line0, excluding line0, increasing line ids
    line0_pts = geom_lines[0]
    assert line0_pts == list(range(8)), line0_pts
    pencils = {}
    for p in range(3, 8):
        pencils[p] = [l for l, pts in enumerate(geom_lines) if p in pts and l != 0]
        assert len(pencils[p]) == 7 and pencils[p] == sorted(pencils[p])
    digits = []
    x = idx
    for _ in range(5):
        digits.append(x % 7)
        x //= 7
    assert x == 0
    digits.reverse()
    fixed = [1, 13, 19]
    # normalize fixed crossings from geometry, not hardcoded ids: line1,13,19 meet line0 at 0,1,2
    cross_pts = [sorted(set(geom_lines[l]) & set(line0_pts)) for l in fixed]
    assert cross_pts == [[0], [1], [2]], cross_pts
    return [1, 13, 19] + [pencils[p][d] for p, d in zip(range(3, 8), digits)]


def fmt_leaves_tracked(leaves: dict) -> str:
    if not leaves:
        return ","
    return "".join(f"k{k}:{leaves[k]}," for k in sorted(leaves))


def aggregate(rows, key_prefix=""):
    tot_nodes = sum(r["nodes"] for r in rows.values())
    leaf_tot = Counter()
    for r in rows.values():
        for k, v in r["leaves"].items():
            leaf_tot[k] += v
    total_leaves = sum(leaf_tot.values())
    tried = sum(r["tried"] for r in rows.values())
    dleaves = sum(r["Dleaves"] for r in rows.values())
    inv = sum(r["invocations"] for r in rows.values()) if key_prefix == "indep" else None
    exact_calls = sum(r["exactCalls"] for r in rows.values())
    exact_nodes = sum(r["exactNodes"] for r in rows.values())
    found = sum(r["found"] for r in rows.values())
    capped = sum(r.get("capped", 0) for r in rows.values())
    rows_with_leaves = sum(1 for r in rows.values() if r["leaves"])
    target_km1 = max(leaf_tot) if leaf_tot else None
    return dict(total_nodes=tot_nodes, leaves_by_k={str(k): leaf_tot[k] for k in sorted(leaf_tot)},
                total_leaves=total_leaves, tried=tried, dleaves=dleaves,
                invocations=inv, exactCalls=exact_calls, exactNodes=exact_nodes,
                found=found, capped=capped, rows_with_leaves=rows_with_leaves)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=list(TRACKED))
    ap.add_argument("--outdir", default=None)
    args = ap.parse_args()
    mode = args.mode
    spec = TRACKED[mode]
    a = spec["target"]
    outdir = Path(args.outdir) if args.outdir else HERE / f"runs_{mode}"
    tsv_tracked = spec["tsv"]
    t_import_start = time.perf_counter()

    tracked = parse_tracked(tsv_tracked)
    indep, per_worker = parse_worker_rows(outdir, mode, a)

    problems = []
    # completeness of both sides
    expected_idxs = set(range(N_TUPLES))
    if set(tracked) != expected_idxs:
        problems.append(dict(kind="tracked_index_set", missing=sorted(expected_idxs - set(tracked)), extra=sorted(set(tracked) - expected_idxs)))
    if set(indep) != expected_idxs:
        problems.append(dict(kind="indep_index_set", missing=sorted(expected_idxs - set(indep)), extra=sorted(set(indep) - expected_idxs)))
    # worker partition covers all indices exactly once and each log is its contiguous block
    seen_workers = defaultdict(list)
    for idx, r in indep.items():
        seen_workers[r["worker"]].append(idx)
    for w, idxs in seen_workers.items():
        if idxs != list(range(idxs[0], idxs[-1] + 1)):
            problems.append(dict(kind="worker_noncontiguous", worker=w, first=idxs[0], last=idxs[-1]))
    ranges = sorted((min(v), max(v), len(v), len(set(v)), v == list(range(min(v), max(v) + 1))) for v in seen_workers.values())
    if sum(x[2] for x in ranges) != N_TUPLES or len(ranges) != len(set(seen_workers)):
        problems.append(dict(kind="worker_partition_count", ranges=ranges))

    # geometry-derived expected tuples
    geom_path = HERE / "geom.txt"
    geom_vals = [int(x) for x in geom_path.read_text().split()]
    assert len(geom_vals) == 400 * 8
    geom_lines = [geom_vals[i * 8:(i + 1) * 8] for i in range(400)]
    tuple_mismatch = 0
    for idx in range(N_TUPLES):
        exp = expected_crossers(idx, geom_lines)
        if tracked.get(idx, {}).get("crossers") != exp:
            tuple_mismatch += 1
            problems.append(dict(kind="tracked_crossers_formula", idx=idx, got=tracked.get(idx, {}).get("crossers"), expected=exp))
        if indep.get(idx, {}).get("crossers") != exp:
            tuple_mismatch += 1
            problems.append(dict(kind="indep_crossers_formula", idx=idx, got=indep.get(idx, {}).get("crossers"), expected=exp))

    # row-by-row field comparison over ALL rows (not just the intersection)
    mismatches = []
    inv_bad = []
    indep_zero_bad = []
    normalized_lines = ["\t".join(HEADER)]
    col09_mismatch = []
    for idx in range(N_TUPLES):
        if idx not in tracked or idx not in indep:
            continue
        t = tracked[idx]
        r = indep[idx]
        for key in FIELDS:
            dkey = FIELD_KEYS[key]
            if t[dkey] != r[dkey]:
                mismatches.append(dict(idx=idx, field=key, tracked=t[dkey], indep=r[dkey]))
        if t["capped"] != 0:
            mismatches.append(dict(idx=idx, field="capped", tracked=t["capped"], indep="independent binary has no caps and found=0"))
        # independent semantic invariants
        if r["tried"] != sum(r["leaves"].values()):
            inv_bad.append(dict(idx=idx, kind="tried!=sum(leaves)", tried=r["tried"], leaves=r["leaves"]))
        if r["invocations"] != r["leaves"].get(a - 1, 0) + r["Dleaves"]:
            inv_bad.append(dict(idx=idx, kind="invocations!=leaves[k=a-1]+Dleaves", invocations=r["invocations"], leaves=r["leaves"], Dleaves=r["Dleaves"]))
        if r["exactCalls"] != 0 or r["exactNodes"] != 0 or r["found"] != 0 or r["recCallsAll"] != 0 or r["recNodesAll"] != 0 or r["recSolutionsAll"] != 0:
            indep_zero_bad.append(dict(idx=idx, exactCalls=r["exactCalls"], exactNodes=r["exactNodes"], found=r["found"], recCallsAll=r["recCallsAll"], recNodesAll=r["recNodesAll"], recSolutionsAll=r["recSolutionsAll"]))
        if t["tried"] != sum(t["leaves"].values()):
            problems.append(dict(kind="tracked_tried!=sum(leaves)", idx=idx))
        # normalized independent row in tracked schema (11 columns), source column differs by design
        cross_str = ",".join(str(x) for x in r["crossers"]) + ","
        leaves_str = fmt_leaves_tracked(r["leaves"])
        indep_source = f"indep_enumerator.exe (unmodified round25 tracked source) {mode} TARGET={a} NN={a-8} std::bitset single-thread 16 explicit-index processes"
        norm_fields = [str(idx), cross_str, str(r["nodes"]), "0", leaves_str, str(r["tried"]),
                       str(r["Dleaves"]), str(r["exactCalls"]), str(r["exactNodes"]), str(r["found"]), indep_source]
        normalized_lines.append("\t".join(norm_fields))
        # exact textual equality for the ten data columns 0..9 against tracked
        if norm_fields[0:10] != t["raw_fields"][0:10]:
            col09_mismatch.append(dict(idx=idx, indep="\t".join(norm_fields[0:10]), tracked="\t".join(t["raw_fields"][0:10])))
        if [int(norm_fields[i]) for i in (2, 5, 6, 7, 8, 9)] != [int(t["raw_fields"][i]) for i in (2, 5, 6, 7, 8, 9)]:
            problems.append(dict(kind="normalized_numeric_mismatch", idx=idx))

    # write independent merged raw and normalized progress files
    rows_path = HERE / f"rows_all_{mode}.tsv"
    rows_path.write_text("".join(indep[i]["raw_line"] + "\n" for i in range(N_TUPLES)), newline="\n")
    prog_path = HERE / f"progress_all_{mode}.tsv"
    prog_path.write_text("\n".join(normalized_lines) + "\n", newline="\n")

    # aggregates
    agg_t = aggregate(tracked)
    agg_i = aggregate(indep, "indep")
    # compare aggregates independently computed from both sides
    agg_keys = ["total_nodes", "leaves_by_k", "total_leaves", "tried", "dleaves", "exactCalls", "exactNodes", "found", "capped", "rows_with_leaves"]
    agg_mismatch = []
    for k in agg_keys:
        if agg_t[k] != agg_i[k]:
            agg_mismatch.append(dict(key=k, tracked=agg_t[k], indep=agg_i[k]))
    # summary cross-check (tracked summary is metadata; independent totals are recomputed from rows)
    summary = json.loads(spec["summary"].read_text())
    summary_checks = dict(
        total_nodes=summary.get("total_nodes") == agg_i["total_nodes"],
        leaves_by_k={str(k): summary.get("leaves_by_k", {}).get(str(k)) == v for k, v in agg_i["leaves_by_k"].items()},
        total_leaves=summary.get("total_leaves") == agg_i["total_leaves"],
        completionsTried=summary.get("completionsTried") == agg_i["tried"],
        Dleaves=summary.get("Dleaves_final") == agg_i["dleaves"],
        exactCoverN_invocations=summary.get("exactCoverN_invocations_total") == agg_i["invocations"],
        exactCalls=summary.get("exactCalls") == agg_i["exactCalls"],
        exactNodes=summary.get("exactNodes") == agg_i["exactNodes"],
        found=summary.get("found_count") == agg_i["found"],
        capped=summary.get("tuples_capped") == agg_i["capped"],
    )
    # max/min nodes, D, leaf extrema
    max_nodes = max(indep.items(), key=lambda kv: (kv[1]["nodes"], -kv[0]))
    min_nodes = min(indep.items(), key=lambda kv: (kv[1]["nodes"], kv[0]))
    max_d = max(indep.items(), key=lambda kv: (kv[1]["Dleaves"], -kv[0]))
    max_leaves = max(indep.items(), key=lambda kv: (sum(kv[1]["leaves"].values()), -kv[0]))
    leaf_patterns = Counter(tuple(sorted(r["leaves"])) for r in indep.values())
    rows_with_klt = sum(1 for r in indep.values() if any(k < a - 1 for k in r["leaves"]))
    rows_with_d = sum(1 for r in indep.values() if r["Dleaves"] > 0)
    rows_only_km1 = sum(1 for r in indep.values() if r["leaves"] and set(r["leaves"]) == {a - 1})
    rows_no_leaf = sum(1 for r in indep.values() if not r["leaves"])
    k_distribution = {}
    for k in sorted(set(k for r in indep.values() for k in r["leaves"])):
        vals = Counter(r["leaves"][k] for r in indep.values() if k in r["leaves"])
        k_distribution[str(k)] = dict(rows=int(sum(vals.values())), total=int(sum(kk * vv for kk, vv in vals.items())),
                                     min_per_row=min(vals), max_per_row=max(vals), common=dict(sorted(vals.items(), key=lambda x: (-x[1], x[0]))[:8]))
    # Extended cross-check of independently recomputed row classes / extrema against
    # the tracked target summary metadata.
    summary_checks.update(
        leaves_by_k_exact_keys=(sorted(summary.get("leaves_by_k", {})) == sorted(agg_i["leaves_by_k"])),
        rows_with_leaves=summary.get("rows_with_leaves") == agg_i["rows_with_leaves"],
        rows_with_klt_a_minus_1_leaves=summary.get("rows_with_klt_a_minus_1_leaves") == rows_with_klt,
        rows_with_Dleaves=summary.get("rows_with_Dleaves") == rows_with_d,
        d0_leaves_k_eq_a_minus_1=summary.get("d0_leaves_k_eq_a_minus_1") == agg_i["leaves_by_k"].get(str(a - 1), 0),
        max_nodes_tuple=summary.get("max_nodes_tuple") == [max_nodes[1]["nodes"], max_nodes[0]],
        min_nodes_tuple=summary.get("min_nodes_tuple") == [min_nodes[1]["nodes"], min_nodes[0]],
        tuples_completed=(summary.get("tuples_completed") == N_TUPLES and summary.get("missing_count") == 0),
        run_complete=summary.get("run_complete") is True and summary.get("all_rows_invariants_ok") is True,
    )
    summary_all_ok = (all(v is True for k, v in summary_checks.items() if k != "leaves_by_k")
                      and all(summary_checks["leaves_by_k"].values()))
    # hashes
    run_meta_path = HERE / f"run_{mode}.json"
    run_meta = json.loads(run_meta_path.read_text()) if run_meta_path.exists() else None
    hashes = dict(
        tracked_source_cpp=ROOT / "research/experiments/w37-audit-backtrack-round25-20261227/indep_enumerator.cpp",
        scratch_source_copy=HERE / "indep_enumerator_tracked.cpp",
        scratch_exe=HERE / "indep_unmodified.exe",
        geom=geom_path,
        tracked_progress_final=tsv_tracked,
        indep_rows_all=rows_path,
        indep_progress_all=prog_path,
    )
    sha = {k: sha256(v) for k, v in hashes.items()}
    sha["workers_logs"] = per_worker

    elapsed_import = time.perf_counter() - t_import_start
    report = dict(
        mode=mode, target_a=a, NN=a - 8, n_tuples_expected=N_TUPLES,
        tracked_rows=len(tracked), indep_rows=len(indep),
        rows_compared=sum(1 for i in range(N_TUPLES) if i in tracked and i in indep),
        fields_compared=FIELDS + ["capped"],
        mismatches=mismatches, mismatch_count=len(mismatches),
        all_fields_equal=(not mismatches),
        normalized_col0_9_exact_text_mismatch_count=len(col09_mismatch),
        normalized_col0_9_exact_text_mismatches=col09_mismatch[:20],
        indep_invariant_violations=inv_bad[:50], indep_invariant_violation_count=len(inv_bad),
        indep_zero_field_violations=indep_zero_bad[:50], indep_zero_field_violation_count=len(indep_zero_bad),
        tuple_formula_mismatch_count=tuple_mismatch,
        problems=problems[:100], problem_count=len(problems),
        workers=per_worker,
        worker_ranges=ranges,
        aggregate_tracked=agg_t, aggregate_indep=agg_i,
        aggregate_mismatches=agg_mismatch,
        summary_crosscheck=summary_checks,
        summary_crosscheck_all_ok=summary_all_ok,
        extrema=dict(max_nodes=dict(idx=max_nodes[0], nodes=max_nodes[1]["nodes"]),
                     min_nodes=dict(idx=min_nodes[0], nodes=min_nodes[1]["nodes"]),
                     max_Dleaves=dict(idx=max_d[0], Dleaves=max_d[1]["Dleaves"]),
                     max_total_leaves=dict(idx=max_leaves[0], leaves=sum(max_leaves[1]["leaves"].values()), leaves_by_k=max_leaves[1]["leaves"])),
        row_classes=dict(rows_with_leaves=agg_i["rows_with_leaves"], rows_with_klt_a_minus_1_leaves=rows_with_klt,
                         rows_with_Dleaves=rows_with_d, rows_only_k_a_minus_1_leaves=rows_only_km1,
                         rows_with_no_leaf=rows_no_leaf,
                         leaf_key_patterns={"+".join(map(str, k)) or "none": v for k, v in sorted(leaf_patterns.items())}),
        leaf_by_k_distribution=k_distribution,
        run_metadata=run_meta,
        hashes=sha,
        elapsed_import_seconds=elapsed_import,
    )
    out_json = HERE / f"full_independent_{mode}_comparison.json"
    out_json.write_text(json.dumps(report, indent=1) + "\n")

    print(f"mode {mode}: tracked_rows={len(tracked)} indep_rows={len(indep)} rows_compared={report['rows_compared']}")
    print(f"mismatches={len(mismatches)} all_fields_equal={report['all_fields_equal']} col0_9_text_mismatches={len(col09_mismatch)} tuple_mismatch={tuple_mismatch} problems={len(problems)} inv_bad={len(inv_bad)} zero_bad={len(indep_zero_bad)}")
    print("indep aggregate:", json.dumps(agg_i))
    print("aggregate mismatches:", agg_mismatch)
    print("summary crosscheck:", summary_checks)
    print("extrema:", report["extrema"])
    print("row classes:", report["row_classes"])
    print("leaf distribution:", json.dumps(k_distribution))
    if run_meta:
        print(f"wall_seconds={run_meta['wall_seconds']} workers={run_meta['workers']} worker_wall_sum={run_meta['worker_wall_seconds_sum']} all_exit_zero={run_meta['all_exit_zero']}")
    print("hashes:")
    for k in sha:
        if k != "workers_logs":
            print(f"  {k}: {sha[k]}")
    print(f"json -> {out_json}")
    return 0 if (report["all_fields_equal"] and not col09_mismatch and not problems and not inv_bad and not indep_zero_bad and not agg_mismatch and report["summary_crosscheck_all_ok"]) else 1


if __name__ == "__main__":
    sys.exit(main())
