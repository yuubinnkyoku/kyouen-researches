#!/usr/bin/env python3
"""Finalize/audit a homogeneous run of pback_general.exe for target a in 20/21/22/24.

Round24 generalization of tracked round23 finalize_results.py. Round23 mixed three
run sources and needed reachability arguments; every Round24 run here is a single
homogeneous fully fixed binary (exactCoverN local-remainder pointer fix and
dmask.zero() fix both present in pback_general.cpp), so every completed row is
directly authoritative. This script re-derives all aggregate counts from the raw
per-tuple TSV and enforces per-row invariants; it never trusts the stdout totals.

Usage (from repo root):
  python scratch/partial-general-round24/finalize_results.py a21
  python scratch/partial-general-round24/finalize_results.py a22 --partial
"""
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGETS = {"a20": 20, "a21": 21, "a22": 22, "a24": 24}
NTUPLES = 16807
RAW_HEADER = ["idx", "crossers", "nodes", "capped", "leavesByK", "completionsTried",
              "Dleaves", "exactCalls", "exactNodes", "found"]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def crossers_for(idx):
    """Mixed-radix tuple index: p3..p7 in 0..6 -> lines 22+p3,29+p4,36+p5,43+p6,50+p7."""
    vals = []
    r = idx
    for _ in range(5):
        vals.append(r % 7)
        r //= 7
    assert r == 0
    p7, p6, p5, p4, p3 = vals
    return [1, 13, 19, 22 + p3, 29 + p4, 36 + p5, 43 + p6, 50 + p7]


def parse(raw_path):
    text = raw_path.read_text()
    lines = text.splitlines()
    assert lines and lines[0].split("\t") == RAW_HEADER, ("bad header", lines[:1])
    rows = {}
    for ln, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue
        f = line.split("\t")
        assert len(f) == 10, (ln, len(f), f)
        rec = {
            "idx": int(f[0]),
            "crossers": [int(x) for x in f[1].split(",") if x],
            "nodes": int(f[2]),
            "capped": int(f[3]),
            "completionsTried": int(f[5]),
            "Dleaves": int(f[6]),
            "exactCalls": int(f[7]),
            "exactNodes": int(f[8]),
            "found": int(f[9]),
        }
        assert 0 <= rec["idx"] < NTUPLES, (ln, rec["idx"])
        assert rec["idx"] not in rows, ("duplicate idx", rec["idx"])
        assert rec["crossers"] == crossers_for(rec["idx"]), (ln, rec["idx"], rec["crossers"])
        assert f[1] == ",".join(map(str, rec["crossers"])) + ",", (ln, f[1])
        assert rec["capped"] in (0, 1) and rec["found"] in (0, 1), (ln, rec)
        leaves = {}
        for kv in f[4].split(","):
            if not kv:
                continue
            k, v = kv.split(":")
            assert k.startswith("k")
            kk, vv = int(k[1:]), int(v)
            assert kk not in leaves and vv > 0, (ln, f[4])
            leaves[kk] = vv
        rec["leavesByK"] = leaves
        rows[rec["idx"]] = rec
    return rows


def main(argv):
    tag = argv[1] if len(argv) > 1 else "a21"
    partial_ok = "--partial" in argv[2:]
    assert tag in TARGETS, tag
    a = TARGETS[tag]
    nn = a - 8
    raw = HERE / f"progress_{tag}.tsv"
    rows = parse(raw)
    completed = sorted(rows)
    missing = [i for i in range(NTUPLES) if i not in rows]
    complete = not missing
    if not complete and not partial_ok:
        raise SystemExit(f"INCOMPLETE RUN {tag}: {len(rows)}/{NTUPLES} rows, {len(missing)} missing; use --partial for an honest partial summary")
    source = f"pback_general.exe {tag} TARGET={a} NN={nn} homogeneous fully-fixed single binary"
    violations = []
    leaves = Counter()
    for i in completed:
        r = rows[i]
        if r["capped"]:
            violations.append((i, "capped!=0"))
        if r["completionsTried"] != sum(r["leavesByK"].values()):
            violations.append((i, "completionsTried != total leaves"))
        if any(k >= a for k in r["leavesByK"]):
            violations.append((i, "leaf k>=a"))
        if not any(k < a - 1 for k in r["leavesByK"]) and r["Dleaves"] != 0:
            violations.append((i, "Dleaves>0 without d>0 leaf"))
        if r["exactCalls"] == 0 and r["exactNodes"] != 0:
            violations.append((i, "exactNodes>0 with exactCalls=0"))
        if r["found"]:
            violations.append((i, "found row present: handle/verify separately"))
        for k, v in r["leavesByK"].items():
            leaves[k] += v
    founds = [rows[i] for i in completed if rows[i]["found"]]
    d0_leaves = leaves.get(a - 1, 0)
    log_path = HERE / f"run_{tag}.log"
    elapsed = threads = None
    if log_path.exists():
        log_text = log_path.read_text()
        m = re.search(r"range (\d+)\.\.(\d+) threads (\d+) elapsed ([0-9.]+) s", log_text)
        if m:
            assert int(m.group(1)) == 0 and int(m.group(2)) == NTUPLES
            threads, elapsed = int(m.group(3)), float(m.group(4))
    summary = {
        "target_tag": tag,
        "target_a": a,
        "NN": nn,
        "tuples_expected": NTUPLES,
        "tuples_completed": len(rows),
        "missing_count": len(missing),
        "missing": missing,
        "run_complete": complete,
        "status": ("COMPLETE homogeneous fully-fixed run" if complete else "HONEST PARTIAL homogeneous run (observed tuples only; no exclusion claim for missing tuples)"),
        "homogeneous": True,
        "run_source": source,
        "binary": "pback_general.exe",
        "binary_sha256": sha256(HERE / "pback_general.exe"),
        "source_file": "pback_general.cpp",
        "source_sha256": sha256(HERE / "pback_general.cpp"),
        "raw_progress_file": raw.name,
        "raw_progress_sha256": sha256(raw),
        "run_log": log_path.name if log_path.exists() else None,
        "threads": threads,
        "elapsed_seconds_wall": elapsed,
        "decomposition": {
            "P": "line0 + C (k lines, covers Z0 56 points) + D (d=a-1-k lines in C12, pairwise skew, disjoint from NC)",
            "N": "8 crossers (1,13,19 + one of 7 lines through each of points 3..7) + NN=a-8 N-extra lines",
            "NC_size": "8k-56",
            "R_size": "8d",
            "Z1_size": "8(a-8)=8*NN",
            "exact_cover_N": "NN=a-8 C12 lines excluding D, exact partition of Z1",
        },
        "all_rows_invariants_ok": len(violations) == 0,
        "invariant_violations": violations,
        "total_nodes": sum(r["nodes"] for r in rows.values()),
        "leaves_by_k": dict(sorted(leaves.items())),
        "total_leaves": sum(leaves.values()),
        "completionsTried": sum(r["completionsTried"] for r in rows.values()),
        "Dleaves_final": sum(r["Dleaves"] for r in rows.values()),
        "d0_leaves_k_eq_a_minus_1": d0_leaves,
        "exactCoverN_invocations_total": d0_leaves + sum(r["Dleaves"] for r in rows.values()),
        "exactCalls": sum(r["exactCalls"] for r in rows.values()),
        "exactNodes": sum(r["exactNodes"] for r in rows.values()),
        "tuples_capped": sum(r["capped"] for r in rows.values()),
        "found_count": len(founds),
        "found_indices": [r["idx"] for r in founds],
        "rows_with_leaves": sum(1 for r in rows.values() if r["leavesByK"]),
        "rows_with_klt_a_minus_1_leaves": sum(1 for r in rows.values() if any(k < a - 1 for k in r["leavesByK"])),
        "rows_with_Dleaves": sum(1 for r in rows.values() if r["Dleaves"] > 0),
        "max_nodes_tuple": list(max((r["nodes"], i) for i, r in rows.items())),
        "min_nodes_tuple": list(min((r["nodes"], i) for i, r in rows.items())),
        "source_counts": {source: len(rows)},
    }
    if tag == "a21" and complete:
        prog_out = HERE / "progress_final.tsv"
        summ_out = HERE / "results_summary_a21.json"
    elif complete:
        prog_out = HERE / f"progress_{tag}_final.tsv"
        summ_out = HERE / f"results_summary_{tag}.json"
    else:
        prog_out = HERE / f"progress_{tag}_partial.tsv"
        summ_out = HERE / f"results_summary_{tag}_partial.json"
    with open(prog_out, "w", newline="\n") as fo:
        fo.write("\t".join(RAW_HEADER) + "\tsource\n")
        for i in completed:
            r = rows[i]
            lk = ",".join(f"k{k}:{v}" for k, v in sorted(r["leavesByK"].items()))
            fo.write(f"{i}\t{','.join(map(str, r['crossers']))},\t{r['nodes']}\t{r['capped']}\t{lk},\t"
                     f"{r['completionsTried']}\t{r['Dleaves']}\t{r['exactCalls']}\t{r['exactNodes']}\t{r['found']}\t{source}\n")
    summary["final_progress_file"] = prog_out.name
    summary["final_progress_sha256"] = sha256(prog_out)
    summ_out.write_text(json.dumps(summary, indent=1) + "\n", newline="\n")
    print(json.dumps({k: v for k, v in summary.items() if k not in ("missing", "decomposition", "run_source", "source_counts")}, indent=1))
    print("wrote", prog_out.name, prog_out.stat().st_size, "bytes; summary", summ_out.name)
    print("invariants_ok", len(violations) == 0, "violations", violations[:10])
    return 0 if not violations else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
