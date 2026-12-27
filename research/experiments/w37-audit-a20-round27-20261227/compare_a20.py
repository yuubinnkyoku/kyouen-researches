#!/usr/bin/env python3
"""Round27: full independent a20 audit.

Merge the 16 explicit-range raw worker logs produced by run_full.py using the
unmodified tracked indep_enumerator.cpp, normalize to the tracked round23 a20
11-column progress schema, and compare ALL 16,807 rows field-by-field against
the authoritative tracked certificate
research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv.

Adapted from the tracked round26 compare_full.py for the a20 target:
  * tracked a20 certificate lives in round23 (sound mix of three runs);
  * tracked a20 TSV is pure CRLF (round26's a21-a23 targets were LF-only);
  * summary keys are the round23 results_summary.json schema;
  * normalizations/checks are extended with a raw-provenance (sound mix) check.
No worker code is imported. No tracked file is modified.
"""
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
A = 20
NN = 12
MODE = "a20"
FIELDS = ["crossers", "nodes", "leavesByK", "completionsTried", "Dleaves",
          "exactCalls", "exactNodes", "found"]
FIELD_KEYS = {"crossers": "crossers", "nodes": "nodes", "leavesByK": "leaves",
              "completionsTried": "tried", "Dleaves": "Dleaves",
              "exactCalls": "exactCalls", "exactNodes": "exactNodes", "found": "found"}
HEADER = ["idx", "crossers", "nodes", "capped", "leavesByK", "completionsTried",
          "Dleaves", "exactCalls", "exactNodes", "found", "source"]
ROUND23 = ROOT / "research/experiments/w37-partial-exhaustive-round23-20261227"
TRACKED_TSV = ROUND23 / "progress_final.tsv"
SUMMARY_PATH = ROUND23 / "results_summary.json"
RAW_FILES = dict(
    prefix=ROUND23 / "progress_buggy_exactcover.tsv",
    resume=ROUND23 / "progress_resume.tsv",
    affected=ROUND23 / "progress_fixed_affected.tsv",
)
EXPECTED_SOURCE = dict(
    prefix="prefix_exactCalls0_proven",
    affected="pback_fixed.exe(dmask.zero) list rerun",
    resume="resume_fixed_exactCover",
)
TRACKED_ROUND23_SHA = "a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0"
TRACKED_GEOM_SHA = "2678e285910db2c48095f564863e23ef72d566c9ebb955ef51234c5c3fb63d88"
TRACKED_CPP_SHA = "9bc623c74b99b3b94bc0394ab9d1829d82f23eb58c26fe369c729f9efa440e22"
GEOM = HERE / "geom.txt"
INDEP_SOURCE = ("indep_enumerator.cpp (tracked round25 source, unmodified) "
                "a20 TARGET=20 NN=12 std::bitset single-thread; 16 explicit-index processes")
LOG_LINES = []


def log(msg=""):
    print(msg)
    LOG_LINES.append(str(msg))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def decode_lines(raw: bytes, name: str):
    """Accept pure LF or pure CRLF text, reject mixed/bare CR."""
    assert raw.count(b"\r") == raw.count(b"\r\n"), f"bare CR in {name}"
    assert raw.count(b"\n") == raw.count(b"\r\n") or raw.count(b"\r\n") == 0, f"mixed endings in {name}"
    return raw.decode("ascii").splitlines()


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
    endings = "CRLF" if raw.count(b"\r\n") else "LF"
    lines = decode_lines(raw, path.name)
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
    return rows, endings


def parse_raw(path: Path):
    raw = path.read_bytes()
    lines = decode_lines(raw, path.name)
    assert lines[0].split("\t") == HEADER[:10], (path.name, lines[0])
    rows = {}
    for ln in lines[1:]:
        f = ln.split("\t")
        assert len(f) == 10, (path.name, len(f), ln[:100])
        idx = int(f[0])
        assert idx not in rows, (path.name, idx)
        assert f[1].endswith(",")
        # Raw pback TSVs write an empty leavesByK cell as ""; finalize_results.py
        # renders it as "," in the final certificate.  Normalize to final text.
        if f[4] in ("", ","):
            leaves = {}
        else:
            leaves = parse_leaf_field(f[4], f[4].endswith(","))
        leaves_str = fmt_leaves_tracked(leaves)
        raw_fields_norm = f[:4] + [leaves_str] + f[5:10]
        rows[idx] = dict(
            raw_fields=f, raw_fields_normalized=raw_fields_norm,
            crossers=[int(x) for x in f[1][:-1].split(",")],
            nodes=int(f[2]), capped=int(f[3]),
            leaves=leaves, leaves_str=leaves_str,
            tried=int(f[5]), Dleaves=int(f[6]),
            exactCalls=int(f[7]), exactNodes=int(f[8]), found=int(f[9]))
    return rows


def expected_ranges(nw=16):
    base, rem = divmod(N_TUPLES, nw)
    ranges = []
    lo = 0
    for w in range(nw):
        hi = lo + base + (1 if w < rem else 0)
        ranges.append((lo, hi))
        lo = hi
    assert lo == N_TUPLES
    return ranges


def parse_worker_rows(outdir: Path, mode: str, target: int):
    wdirs = sorted(outdir.glob("worker_*.tsv"))
    assert wdirs, f"no worker logs in {outdir}"
    expected_workers = [f"worker_{w:02d}.tsv" for w in range(16)]
    names = [wp.name for wp in wdirs]
    rows = {}
    per_worker = []
    found_lines = []
    for wp in wdirs:
        w = int(wp.stem.split("_")[1])
        raw_bytes = wp.read_bytes()
        # The unmodified C++ binary writes stdout in Windows text mode (CRLF);
        # accept pure CRLF logs and normalize the merged artifact to LF.
        text_lines = decode_lines(raw_bytes, wp.name)
        assert text_lines and text_lines[0] == f"mode {mode} TARGET {target} NN {target-8} tuples 16807 noEarly 0", (wp.name, text_lines[:1])
        got = []
        for ln in text_lines[1:]:
            if ln.startswith("FOUND\t"):
                found_lines.append(ln)
                continue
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
                               log_bytes=len(raw_bytes), log_sha256=sha256(wp)))
        assert got == list(range(got[0], got[-1] + 1)) if got else False
        want_lo, want_hi = expected_ranges()[w]
        assert got == list(range(want_lo, want_hi)), (w, want_lo, want_hi, got[:3], got[-3:])
        assert len(got) == want_hi - want_lo
    return rows, per_worker, names, found_lines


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
    cross_pts = [sorted(set(geom_lines[l]) & set(line0_pts)) for l in fixed]
    assert cross_pts == [[0], [1], [2]], cross_pts
    return [1, 13, 19] + [pencils[p][d] for p, d in zip(range(3, 8), digits)]


def fmt_leaves_tracked(leaves: dict) -> str:
    if not leaves:
        return ","
    return "".join(f"k{k}:{leaves[k]}," for k in sorted(leaves))


def aggregate(rows):
    tot_nodes = sum(r["nodes"] for r in rows.values())
    leaf_tot = Counter()
    for r in rows.values():
        for k, v in r["leaves"].items():
            leaf_tot[k] += v
    total_leaves = sum(leaf_tot.values())
    tried = sum(r["tried"] for r in rows.values())
    dleaves = sum(r["Dleaves"] for r in rows.values())
    has_inv = all("invocations" in r for r in rows.values())
    inv = sum(r["invocations"] for r in rows.values()) if has_inv else None
    exact_calls = sum(r["exactCalls"] for r in rows.values())
    exact_nodes = sum(r["exactNodes"] for r in rows.values())
    found = sum(r["found"] for r in rows.values())
    capped = sum(r.get("capped", 0) for r in rows.values())
    rows_with_leaves = sum(1 for r in rows.values() if r["leaves"])
    return dict(total_nodes=tot_nodes, leaves_by_k={str(k): leaf_tot[k] for k in sorted(leaf_tot)},
                total_leaves=total_leaves, tried=tried, dleaves=dleaves,
                invocations=inv, exactCalls=exact_calls, exactNodes=exact_nodes,
                found=found, capped=capped, rows_with_leaves=rows_with_leaves)


def extrema(rows):
    max_nodes = max(rows.items(), key=lambda kv: (kv[1]["nodes"], -kv[0]))
    min_nodes = min(rows.items(), key=lambda kv: (kv[1]["nodes"], kv[0]))
    max_d = max(rows.items(), key=lambda kv: (kv[1]["Dleaves"], -kv[0]))
    max_leaves = max(rows.items(), key=lambda kv: (sum(kv[1]["leaves"].values()), -kv[0]))
    return dict(
        max_nodes=dict(idx=max_nodes[0], nodes=max_nodes[1]["nodes"]),
        min_nodes=dict(idx=min_nodes[0], nodes=min_nodes[1]["nodes"]),
        max_Dleaves=dict(idx=max_d[0], Dleaves=max_d[1]["Dleaves"]),
        max_total_leaves=dict(idx=max_leaves[0], leaves=sum(max_leaves[1]["leaves"].values()),
                              leaves_by_k=max_leaves[1]["leaves"]))


def find_key(obj, key):
    if isinstance(obj, dict):
        if key in obj:
            return obj[key]
        for v in obj.values():
            r = find_key(v, key)
            if r is not None:
                return r
    elif isinstance(obj, list):
        for v in obj:
            r = find_key(v, key)
            if r is not None:
                return r
    return None


def main():
    t_start = time.perf_counter()
    outdir = HERE / f"runs_{MODE}"
    tracked, tracked_endings = parse_tracked(TRACKED_TSV)
    indep, per_worker, worker_names, found_lines = parse_worker_rows(outdir, MODE, A)
    log(f"mode {MODE}: tracked_rows={len(tracked)} indep_rows={len(indep)} tracked_line_endings={tracked_endings}")
    log(f"worker_logs={len(per_worker)} names_exact={worker_names == [f'worker_{w:02d}.tsv' for w in range(16)]} found_lines_in_logs={len(found_lines)}")

    problems = []
    expected_idxs = set(range(N_TUPLES))
    if set(tracked) != expected_idxs:
        problems.append(dict(kind="tracked_index_set", missing=sorted(expected_idxs - set(tracked)), extra=sorted(set(tracked) - expected_idxs)))
    if set(indep) != expected_idxs:
        problems.append(dict(kind="indep_index_set", missing=sorted(expected_idxs - set(indep)), extra=sorted(set(indep) - expected_idxs)))
    seen_workers = defaultdict(list)
    for idx, r in indep.items():
        seen_workers[r["worker"]].append(idx)
    for w, idxs in sorted(seen_workers.items()):
        if idxs != list(range(idxs[0], idxs[-1] + 1)):
            problems.append(dict(kind="worker_noncontiguous", worker=w, first=idxs[0], last=idxs[-1]))
    ranges = sorted((min(v), max(v), len(v), len(set(v)), v == list(range(min(v), max(v) + 1))) for v in seen_workers.values())
    if sum(x[2] for x in ranges) != N_TUPLES or len(ranges) != len(seen_workers):
        problems.append(dict(kind="worker_partition_count", ranges=ranges))
    # Explicit expected partition 7 x 1051 + 9 x 1050.
    expected_part = sorted((lo, hi - 1, hi - lo, hi - lo, True) for lo, hi in expected_ranges())
    if ranges != expected_part:
        problems.append(dict(kind="worker_partition_not_expected", got=ranges, expected=expected_part))
    log(f"worker ranges: {[(lo, hi, n) for lo, hi, n, uniq, contig in ranges]}")

    # geometry-derived expected tuples
    geom_sha = sha256(GEOM)
    tracked_geom_sha = sha256(ROUND23 / "geom.txt")
    geom_vals = [int(x) for x in GEOM.read_text().split()]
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
    log(f"geometry: scratch/tracked geom sha equal={geom_sha == tracked_geom_sha == TRACKED_GEOM_SHA} tuple_formula_mismatches={tuple_mismatch}")

    # Row-by-row comparison over ALL rows.
    mismatches = []
    inv_bad = []
    indep_zero_bad = []
    normalized_lines = ["\t".join(HEADER)]
    col09_mismatch = []
    normalized_numeric_bad = []
    rows_path = HERE / f"rows_all_{MODE}.tsv"
    rows_path.write_text("".join(indep[i]["raw_line"] + "\n" for i in range(N_TUPLES)), newline="\n")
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
            mismatches.append(dict(idx=idx, field="capped", tracked=t["capped"], indep="independent binary has no cap (found=0)"))
        # independent semantic invariants
        if r["tried"] != sum(r["leaves"].values()):
            inv_bad.append(dict(idx=idx, kind="tried!=sum(leaves)", tried=r["tried"], leaves=r["leaves"]))
        if r["invocations"] != r["leaves"].get(A - 1, 0) + r["Dleaves"]:
            inv_bad.append(dict(idx=idx, kind="invocations!=leaves[k=a-1]+Dleaves", invocations=r["invocations"], leaves=r["leaves"], Dleaves=r["Dleaves"]))
        if any(v != 0 for v in (r["exactCalls"], r["exactNodes"], r["found"], r["recCallsAll"], r["recNodesAll"], r["recSolutionsAll"])):
            indep_zero_bad.append(dict(idx=idx, exactCalls=r["exactCalls"], exactNodes=r["exactNodes"], found=r["found"],
                                       recCallsAll=r["recCallsAll"], recNodesAll=r["recNodesAll"], recSolutionsAll=r["recSolutionsAll"]))
        if t["tried"] != sum(t["leaves"].values()):
            problems.append(dict(kind="tracked_tried!=sum(leaves)", idx=idx))
        if r["Dleaves"] > 0 and not any(k < A - 1 for k in r["leaves"]):
            problems.append(dict(kind="indep_Dleaves_without_klt19", idx=idx))
        # normalized independent row in tracked schema (11 columns); source differs by design
        cross_str = ",".join(str(x) for x in r["crossers"]) + ","
        leaves_str = fmt_leaves_tracked(r["leaves"])
        norm_fields = [str(idx), cross_str, str(r["nodes"]), "0", leaves_str, str(r["tried"]),
                       str(r["Dleaves"]), str(r["exactCalls"]), str(r["exactNodes"]), str(r["found"]), INDEP_SOURCE]
        normalized_lines.append("\t".join(norm_fields))
        # exact textual equality for the ten data columns 0..9 against tracked
        if norm_fields[0:10] != t["raw_fields"][0:10]:
            col09_mismatch.append(dict(idx=idx, indep="\t".join(norm_fields[0:10]), tracked="\t".join(t["raw_fields"][0:10])))
        if [int(norm_fields[i]) for i in (2, 5, 6, 7, 8, 9)] != [int(t["raw_fields"][i]) for i in (2, 5, 6, 7, 8, 9)]:
            normalized_numeric_bad.append(dict(idx=idx))
    prog_path = HERE / f"progress_all_{MODE}.tsv"
    prog_path.write_text("\n".join(normalized_lines) + "\n", newline="\n")

    # Raw-provenance (sound-mix) cross-check of the tracked final certificate.
    raw = {k: parse_raw(p) for k, p in RAW_FILES.items()}
    affected_set = set(raw["affected"])
    raw_structure_checks = dict(
        prefix_rows=len(raw["prefix"]), prefix_is_0_to_9364=(set(raw["prefix"]) == set(range(0, 9365))),
        resume_rows=len(raw["resume"]), resume_is_9365_to_16806=(set(raw["resume"]) == set(range(9365, N_TUPLES))),
        affected_rows=len(raw["affected"]), affected_unique=len(affected_set),
        affected_all_in_prefix_or_resume=affected_set <= (set(raw["prefix"]) | set(raw["resume"])),
    )
    raw_all_exact_zero = all(r["exactCalls"] == 0 and r["exactNodes"] == 0 and r["found"] == 0 and r["capped"] == 0
                             for name in raw for r in raw[name].values())
    raw_structure_checks["all_raw_rows_exactCalls0_exactNodes0_found0_capped0"] = raw_all_exact_zero
    raw_final_mismatch = []
    source_counts = Counter()
    branch_counts = Counter()
    affected_from = Counter()
    for idx in range(N_TUPLES):
        t = tracked.get(idx)
        if idx in affected_set:
            src = "affected"
            raw_row = raw["affected"][idx]
            affected_from["prefix" if idx < 9365 else "resume"] += 1
        elif idx < 9365:
            src = "prefix"
            raw_row = raw["prefix"][idx]
        else:
            src = "resume"
            raw_row = raw["resume"][idx]
        branch_counts[src] += 1
        if t is None:
            raw_final_mismatch.append(dict(idx=idx, kind="missing_final"))
            continue
        source_counts[t["source"]] += 1
        if t["source"] != EXPECTED_SOURCE[src]:
            raw_final_mismatch.append(dict(idx=idx, kind="source_label", got=t["source"], expected=EXPECTED_SOURCE[src]))
        if t["raw_fields"][:10] != raw_row["raw_fields_normalized"]:
            raw_final_mismatch.append(dict(idx=idx, kind="raw_vs_final", final=t["raw_fields"][:10], raw=raw_row["raw_fields_normalized"]))
        # Unaffected rows must never have entered the D path or exact recursion.
        if src != "affected":
            if any(k < A - 1 for k in t["leaves"]) or t["Dleaves"] != 0 or t["exactCalls"] != 0:
                raw_final_mismatch.append(dict(idx=idx, kind="unaffected_row_reads_D_or_exact", leaves=t["leaves"], Dleaves=t["Dleaves"], exactCalls=t["exactCalls"]))
    # Affected rows: old (dmask-bug) vs new (fully fixed) raw logs; only Dleaves may differ.
    inv_old_new_bad = []
    dleaves_increase = dleaves_equal = dleaves_decrease = 0
    old_d_sum = new_d_sum = 0
    for idx in sorted(affected_set):
        old = raw["prefix"][idx] if idx < 9365 else raw["resume"][idx]
        new = raw["affected"][idx]
        old_d_sum += old["Dleaves"]
        new_d_sum += new["Dleaves"]
        if new["Dleaves"] > old["Dleaves"]:
            dleaves_increase += 1
        elif new["Dleaves"] == old["Dleaves"]:
            dleaves_equal += 1
        else:
            dleaves_decrease += 1
        for key in ("crossers", "nodes", "leaves", "tried", "capped", "exactCalls", "exactNodes", "found"):
            if old[key] != new[key]:
                inv_old_new_bad.append(dict(idx=idx, field=key, old=old[key], new=new[key]))
    expected_source_counts = {EXPECTED_SOURCE["prefix"]: 8294, EXPECTED_SOURCE["affected"]: 1890, EXPECTED_SOURCE["resume"]: 6623}
    raw_provenance = dict(
        structure=raw_structure_checks,
        final_source_counts=dict(source_counts),
        final_source_counts_expected=expected_source_counts,
        source_counts_equal=(dict(source_counts) == expected_source_counts),
        final_rows_from_branch=dict(branch_counts),
        affected_from=dict(affected_from),
        raw_vs_final_mismatch_count=len(raw_final_mismatch),
        raw_vs_final_mismatches=raw_final_mismatch[:20],
        affected_old_Dleaves_sum=old_d_sum, affected_new_Dleaves_sum=new_d_sum,
        affected_Dleaves_increased=dleaves_increase, affected_Dleaves_equal=dleaves_equal,
        affected_Dleaves_decreased=dleaves_decrease,
        affected_old_vs_fixed_other_field_mismatch_count=len(inv_old_new_bad),
        affected_old_vs_fixed_other_field_mismatches=inv_old_new_bad[:20],
    )
    log(f"raw provenance: {raw_structure_checks}")
    log(f"raw provenance: final source counts={dict(source_counts)} expected_match={dict(source_counts) == expected_source_counts} branches={dict(branch_counts)} affected_from={dict(affected_from)} raw_vs_final_mismatches={len(raw_final_mismatch)}")
    log(f"raw provenance: affected old Dleaves sum={old_d_sum} -> new={new_d_sum}; increased={dleaves_increase} equal={dleaves_equal} decreased={dleaves_decrease}; other-field mismatches old-vs-fixed={len(inv_old_new_bad)}")

    # Aggregates independently from both sides.
    agg_t = aggregate(tracked)
    agg_i = aggregate(indep)
    agg_keys = ["total_nodes", "leaves_by_k", "total_leaves", "tried", "dleaves", "exactCalls", "exactNodes", "found", "capped", "rows_with_leaves"]
    agg_mismatch = [dict(key=k, tracked=agg_t[k], indep=agg_i[k]) for k in agg_keys if agg_t[k] != agg_i[k]]
    tracked_implied_invocations = agg_t["leaves_by_k"].get(str(A - 1), 0) + agg_t["dleaves"]
    invocations_equal = tracked_implied_invocations == agg_i["invocations"]

    # Extrema, row classes, leaf distribution.
    ext_t = extrema(tracked)
    ext_i = extrema(indep)
    ext_equal = ext_t == ext_i
    leaf_patterns = Counter(tuple(sorted(r["leaves"])) for r in indep.values())
    rows_with_klt = sum(1 for r in indep.values() if any(k < A - 1 for k in r["leaves"]))
    rows_with_d = sum(1 for r in indep.values() if r["Dleaves"] > 0)
    rows_only_km1 = sum(1 for r in indep.values() if r["leaves"] and set(r["leaves"]) == {A - 1})
    rows_no_leaf = sum(1 for r in indep.values() if not r["leaves"])
    k_distribution = {}
    for k in sorted(set(k for r in indep.values() for k in r["leaves"])):
        vals = Counter(r["leaves"][k] for r in indep.values() if k in r["leaves"])
        k_distribution[str(k)] = dict(rows=int(sum(vals.values())), total=int(sum(kk * vv for kk, vv in vals.items())),
                                     min_per_row=min(vals), max_per_row=max(vals), common=dict(sorted(vals.items(), key=lambda x: (-x[1], x[0]))[:8]))
    row_classes = dict(rows_with_leaves=agg_i["rows_with_leaves"], rows_with_klt19_leaves=rows_with_klt,
                       rows_with_Dleaves=rows_with_d, rows_only_k19_leaves=rows_only_km1,
                       rows_with_no_leaf=rows_no_leaf,
                       leaf_key_patterns={"+".join(map(str, k)) or "none": v for k, v in sorted(leaf_patterns.items())})
    all_rows_k_ok = all(all(k in (16, 18, 19) for k in r["leaves"]) for r in indep.values())

    # Summary cross-check against tracked round23 results_summary.json.
    summary_raw = SUMMARY_PATH.read_bytes()
    summary = json.loads(summary_raw)
    sc = dict(
        tuples_expected=summary.get("tuples_expected") == N_TUPLES,
        tuples_completed=summary.get("tuples_completed") == N_TUPLES,
        missing_empty=summary.get("missing") == [],
        found_empty=summary.get("found") == [] and agg_i["found"] == 0,
        total_nodes=summary.get("total_nodes") == agg_i["total_nodes"],
        leaves_by_k=summary.get("leaves_by_k") == agg_i["leaves_by_k"],
        total_leaves=summary.get("total_leaves") == agg_i["total_leaves"],
        completionsTried=summary.get("completionsTried") == agg_i["tried"],
        Dleaves_final=summary.get("Dleaves_final") == agg_i["dleaves"],
        exactCalls=summary.get("exactCalls") == agg_i["exactCalls"],
        exactNodes=summary.get("exactNodes") == agg_i["exactNodes"],
        tuples_capped=summary.get("tuples_capped") == agg_i["capped"],
        found_count=summary.get("found_count") == agg_i["found"],
        rows_with_leaves=summary.get("rows_with_leaves") == agg_i["rows_with_leaves"],
        rows_with_klt19_leaves=summary.get("rows_with_klt19_leaves") == rows_with_klt,
        rows_with_Dleaves=summary.get("rows_with_Dleaves") == rows_with_d,
        max_nodes_tuple=summary.get("max_nodes_tuple") == [ext_i["max_nodes"]["nodes"], ext_i["max_nodes"]["idx"]],
        min_nodes_tuple=summary.get("min_nodes_tuple") == [ext_i["min_nodes"]["nodes"], ext_i["min_nodes"]["idx"]],
        source_counts=summary.get("source_counts") == expected_source_counts,
    )
    cov = summary.get("sound_coverage", {})
    cov_checks = dict(
        prefix_0_9364_rows=cov.get("prefix_0_9364_rows") == 9365,
        prefix_all_exactCalls0=cov.get("prefix_all_exactCalls0") is True and raw_all_exact_zero,
        prefix_dmask_unaffected_rows_kept=cov.get("prefix_dmask_unaffected_rows_kept") == branch_counts["prefix"],
        resume_fixed_exactCover_rows_kept_unaffected_by_dmask=cov.get("resume_fixed_exactCover_rows_kept_unaffected_by_dmask") == branch_counts["resume"],
        affected_rows_rerun_with_fully_fixed_binary=cov.get("affected_rows_rerun_with_fully_fixed_binary") == len(affected_set) == 1890,
        affected_fixed_binary_is_dmask_and_exactcover_fixed="dmask.zero()" in str(cov.get("affected_fixed_binary")) and "exactCoverN" in str(cov.get("affected_fixed_binary")),
        invariance_checks_failed=cov.get("invariance_checks_failed") == 0 and len(inv_old_new_bad) == 0,
        Dleaves_old_sum_affected=cov.get("Dleaves_old_sum_affected") == old_d_sum,
        Dleaves_new_sum_affected=cov.get("Dleaves_new_sum_affected") == new_d_sum,
        affected_rows_Dleaves_increased=cov.get("affected_rows_Dleaves_increased") == dleaves_increase,
        affected_rows_Dleaves_equal=cov.get("affected_rows_Dleaves_equal") == dleaves_equal,
        affected_rows_Dleaves_decreased=cov.get("affected_rows_Dleaves_decreased") == dleaves_decrease,
    )
    summary_checks = dict(row_and_total=sc, sound_coverage=cov_checks)
    summary_all_ok = all(sc.values()) and all(cov_checks.values())

    # Optional tracked round24 a20 regression cross-reference (metadata only).
    round24_path = ROOT / "research/experiments/w37-partial-general-round24-20261227/results_summary.json"
    round24_summary = json.loads(round24_path.read_text())
    reg = find_key(round24_summary, "a20_regression_against_round23_final_certificate")
    r24_leaves = find_key(round24_summary, "round23_a20_leaves")
    round24_checks = dict(
        regression_present=reg is not None,
        matched_count=reg is not None and reg.get("matched_count") == 13,
        mismatches_empty=reg is not None and reg.get("mismatches") == [],
        matched_indices_expected=reg is not None and reg.get("matched_indices") == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 7890],
        matched_indices_all_agree=reg is not None and reg.get("matched_indices") == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 7890]
            and all(all(indep[i][k] == tracked[i][k] for k in ("crossers", "nodes", "leaves", "tried", "Dleaves", "exactCalls", "exactNodes", "found"))
                    for i in reg.get("matched_indices", [])),
        idx4_Dleaves=reg is not None and reg.get("idx4_Dleaves") == 7 and indep[4]["Dleaves"] == 7,
        idx7_Dleaves=reg is not None and reg.get("idx7_Dleaves") == 7 and indep[7]["Dleaves"] == 7,
        idx7890_nodes=reg is not None and reg.get("idx7890_nodes") == 808803 and indep[7890]["nodes"] == 808803,
        idx7890_Dleaves=reg is not None and reg.get("idx7890_Dleaves") == 588 and indep[7890]["Dleaves"] == 588,
        all_found0_capped0=reg is not None and reg.get("all_found0_capped0") is True,
        round23_a20_leaves_equal=r24_leaves == agg_i["leaves_by_k"],
    )
    round24_all_ok = all(round24_checks.values())

    run_meta_path = HERE / f"run_{MODE}.json"
    run_meta = json.loads(run_meta_path.read_text()) if run_meta_path.exists() else None
    hashes = dict(
        tracked_source_cpp=ROOT / "research/experiments/w37-audit-backtrack-round25-20261227/indep_enumerator.cpp",
        scratch_source_copy=HERE / "indep_enumerator_tracked.cpp",
        scratch_exe=HERE / "indep_unmodified.exe",
        geom=GEOM,
        tracked_geom=ROUND23 / "geom.txt",
        tracked_progress_final=TRACKED_TSV,
        tracked_results_summary=SUMMARY_PATH,
        tracked_raw_prefix=RAW_FILES["prefix"],
        tracked_raw_resume=RAW_FILES["resume"],
        tracked_raw_affected=RAW_FILES["affected"],
        round24_results_summary=round24_path,
        indep_rows_all=rows_path,
        indep_progress_all=prog_path,
    )
    sha = {k: sha256(v) for k, v in hashes.items()}
    sha_checks = dict(
        tracked_source_equals_expected=sha["tracked_source_cpp"] == TRACKED_CPP_SHA,
        scratch_copy_byte_identical_to_tracked=sha["scratch_source_copy"] == sha["tracked_source_cpp"],
        geom_equals_tracked_and_expected=sha["geom"] == sha["tracked_geom"] == TRACKED_GEOM_SHA,
        tracked_final_equals_round23_report_sha=sha["tracked_progress_final"] == TRACKED_ROUND23_SHA,
    )
    sha["workers_logs"] = per_worker

    all_ok = (not mismatches and not col09_mismatch and not normalized_numeric_bad and not problems
              and not inv_bad and not indep_zero_bad and not agg_mismatch and invocations_equal
              and ext_equal and all_rows_k_ok and summary_all_ok and round24_all_ok
              and raw_provenance["source_counts_equal"] and len(raw_final_mismatch) == 0
              and len(inv_old_new_bad) == 0 and all(sha_checks.values())
              and run_meta is not None and run_meta["all_exit_zero"] and run_meta["all_err_empty"])
    report = dict(
        mode=MODE, target_a=A, NN=NN, n_tuples_expected=N_TUPLES,
        tracked_rows=len(tracked), indep_rows=len(indep),
        rows_compared=sum(1 for i in range(N_TUPLES) if i in tracked and i in indep),
        fields_compared=FIELDS + ["capped"],
        mismatches=mismatches, mismatch_count=len(mismatches),
        all_fields_equal=(not mismatches),
        normalized_col0_9_exact_text_mismatch_count=len(col09_mismatch),
        normalized_col0_9_exact_text_mismatches=col09_mismatch[:20],
        normalized_numeric_mismatch_count=len(normalized_numeric_bad),
        indep_invariant_violations=inv_bad[:50], indep_invariant_violation_count=len(inv_bad),
        indep_zero_field_violations=indep_zero_bad[:50], indep_zero_field_violation_count=len(indep_zero_bad),
        tuple_formula_mismatch_count=tuple_mismatch,
        problems=problems[:100], problem_count=len(problems),
        workers=per_worker, worker_ranges=ranges,
        tracked_line_endings=tracked_endings, worker_log_line_endings="CRLF",
        aggregate_tracked=agg_t, aggregate_indep=agg_i,
        tracked_implied_invocations=tracked_implied_invocations,
        tracked_implied_invocations_equals_indep=invocations_equal,
        aggregate_mismatches=agg_mismatch,
        summary_crosscheck=summary_checks, summary_crosscheck_all_ok=summary_all_ok,
        round24_a20_regression_crosscheck=round24_checks, round24_crosscheck_all_ok=round24_all_ok,
        extrema_tracked=ext_t, extrema_indep=ext_i, extrema_equal=ext_equal,
        row_classes=row_classes, leaf_by_k_distribution=k_distribution,
        all_rows_only_k16_k18_k19=all_rows_k_ok,
        raw_provenance=raw_provenance,
        run_metadata=run_meta, hashes=sha, hash_checks=sha_checks,
        all_ok=all_ok, elapsed_compare_seconds=time.perf_counter() - t_start,
    )
    out_json = HERE / "results_a20_round27.json"
    out_json.write_text(json.dumps(report, indent=1) + "\n")

    log(f"mismatches={len(mismatches)} all_fields_equal={report['all_fields_equal']} col0_9_text_mismatches={len(col09_mismatch)} normalized_numeric_mismatches={len(normalized_numeric_bad)} tuple_mismatch={tuple_mismatch} problems={len(problems)} inv_bad={len(inv_bad)} zero_bad={len(indep_zero_bad)}")
    log("indep aggregate: " + json.dumps(agg_i))
    log("tracked aggregate: " + json.dumps(agg_t))
    log("aggregate mismatches: " + json.dumps(agg_mismatch))
    log(f"tracked implied invocations = leaves[k19]+Dleaves = {tracked_implied_invocations} equals indep invocations={invocations_equal}")
    log("summary crosscheck: " + json.dumps(summary_checks))
    log("round24 a20 regression crosscheck: " + json.dumps(round24_checks))
    log("extrema indep: " + json.dumps(ext_i))
    log(f"extrema tracked==indep: {ext_equal}")
    log("row classes: " + json.dumps(row_classes))
    log("leaf distribution: " + json.dumps(k_distribution))
    if run_meta:
        log(f"wall_seconds={run_meta['wall_seconds']} workers={run_meta['workers']} worker_wall_sum={run_meta['worker_wall_seconds_sum']} max_worker_wall={run_meta['max_worker_wall_seconds']} min_worker_wall={run_meta['min_worker_wall_seconds']} all_exit_zero={run_meta['all_exit_zero']} all_err_empty={run_meta['all_err_empty']}")
    log("hash checks: " + json.dumps(sha_checks))
    log("hashes:")
    for k in sha:
        if k != "workers_logs":
            log(f"  {k}: {sha[k]}")
    log(f"all_ok={all_ok} json -> {out_json}")
    (HERE / "compare_a20.log").write_text("\n".join(LOG_LINES) + "\n", newline="\n")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
