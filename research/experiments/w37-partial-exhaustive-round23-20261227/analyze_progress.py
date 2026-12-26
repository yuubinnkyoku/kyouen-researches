#!/usr/bin/env python3
"""Aggregate and audit pback progress TSV files into results_summary.json + progress_all.tsv.

Prefix rows (idx 0..9364) from the first binary have exactCalls=0 (recursive exact
cover never entered); they are accepted only if that is verified here. Fully
fixed-binary rows are supplied separately.
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def parse(path):
    rows = []
    for line in Path(path).read_text().splitlines()[1:]:
        if not line.strip():
            continue
        f = line.split("\t")
        rec = {
            "idx": int(f[0]),
            "crossers": [int(x) for x in f[1].split(",") if x],
            "nodes": int(f[2]),
            "capped": int(f[3]),
            "leaves_raw": f[4],
            "completionsTried": int(f[5]),
            "Dleaves": int(f[6]),
            "exactCalls": int(f[7]),
            "exactNodes": int(f[8]),
            "found": int(f[9]),
        }
        leaves = {}
        for kv in f[4].split(","):
            if kv:
                k, v = kv.split(":")
                leaves[int(k[1:])] = int(v)
        rec["leavesByK"] = leaves
        rows.append(rec)
    return rows


def main():
    files = sys.argv[1:] or [str(HERE / "progress_resume.tsv")]
    allrows = {}
    sources = {}
    for fp in files:
        rows = parse(fp)
        sources[Path(fp).name] = len(rows)
        for r in rows:
            idx = r["idx"]
            # prefix evidence rule: rows from first binary accepted only if exactCalls==0
            if "progress_buggy" in fp and r["exactCalls"] != 0:
                raise SystemExit(f"quarantined row {idx} has exactCalls={r['exactCalls']} -> must rerun")
            if idx in allrows:
                raise SystemExit(f"duplicate idx {idx} from {fp}")
            allrows[idx] = (r, Path(fp).name)
    missing = [i for i in range(16807) if i not in allrows]
    summary = {
        "sources": sources,
        "tuples_expected": 16807,
        "tuples_completed": len(allrows),
        "missing_indices": missing[:20],
        "missing_count": len(missing),
    }
    if missing:
        # partial aggregate only
        pass
    nodes = sum(r["nodes"] for r, _ in allrows.values())
    leaves = Counter()
    leaves_per_k = defaultdict(int)
    completions = sum(r["completionsTried"] for r, _ in allrows.values())
    dleaves = sum(r["Dleaves"] for r, _ in allrows.values())
    exact_calls = sum(r["exactCalls"] for r, _ in allrows.values())
    exact_nodes = sum(r["exactNodes"] for r, _ in allrows.values())
    capped = sum(r["capped"] for r, _ in allrows.values())
    founds = [r for r, _ in allrows.values() if r["found"]]
    for r, _ in allrows.values():
        for k, v in r["leavesByK"].items():
            leaves[k] += v
            leaves_per_k[k] += 1
    summary.update({
        "total_nodes": nodes,
        "leaves_by_k": dict(sorted(leaves.items())),
        "total_leaves": sum(leaves.values()),
        "tuples_with_covers": len(leaves_per_k),
        "completionsTried": completions,
        "Dleaves": dleaves,
        "exactCalls": exact_calls,
        "exactNodes": exact_nodes,
        "tuples_capped_or_exact_capped": capped,
        "found_count": len(founds),
        "found": founds,
        "max_nodes_tuple": max((r["nodes"], r["idx"]) for r, _ in allrows.values()),
        "min_nodes_tuple": min((r["nodes"], r["idx"]) for r, _ in allrows.values()),
        "rows_with_leaves": sum(1 for r, _ in allrows.values() if r["leavesByK"]),
        "rows_with_Dleaves": sum(1 for r, _ in allrows.values() if r["Dleaves"] > 0),
        "rows_with_exactCalls": sum(1 for r, _ in allrows.values() if r["exactCalls"] > 0),
    })
    out = HERE / ("results_summary.json" if not missing else "results_partial_summary.json")
    out.write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps({k: v for k, v in summary.items() if k not in ("found",)}, indent=1))
    if not missing:
        with open(HERE / "progress_all.tsv", "w") as fo:
            fo.write("idx\tcrossers\tnodes\tcapped\tleavesByK\tcompletionsTried\tDleaves\texactCalls\texactNodes\tfound\tsource\n")
            for i in range(16807):
                r, src = allrows[i]
                raw = Path(HERE / src).read_text().splitlines()
                # reconstruct line cheaply from parsed record
                lk = ",".join(f"k{k}:{v}" for k, v in sorted(r["leavesByK"].items()))
                fo.write(f"{i}\t{','.join(map(str,r['crossers']))},\t{r['nodes']}\t{r['capped']}\t{lk},\t{r['completionsTried']}\t{r['Dleaves']}\t{r['exactCalls']}\t{r['exactNodes']}\t{r['found']}\t{src}\n")
        print("wrote progress_all.tsv", (HERE / "progress_all.tsv").stat().st_size)


if __name__ == "__main__":
    main()
