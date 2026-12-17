"""Summarize the W64 p=2207 candidate-B (1,1,3) 100k sweep.

Reads output/w64_c4_p2207.json (written by w64_c4_p2207.py) and writes
output/w64_c4_summary.json.  Pure re-aggregation; no solver run.
"""
from __future__ import annotations

import json
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
AGG = HERE / "output" / "w64_c4_p2207.json"
OUT = HERE / "output" / "w64_c4_summary.json"


def boundary_k(p: int) -> int:
    k = 0
    while (2 * k + 1) ** 2 < 3 * p:
        k += 1
    return k


def main() -> int:
    doc = json.loads(AGG.read_text(encoding="utf-8"))
    meta = doc["meta"]
    p = meta["p"]
    k_star = boundary_k(p)
    records = []
    for r in doc["records"]:
        item = {
            "k": r["k"],
            "d": r["d"],
            "status": r["status"],
            "conflicts": r.get("conflicts"),
            "seconds": r.get("seconds"),
            "proof_lines": r.get("proof_lines"),
            "proof_bytes": r.get("proof_bytes"),
            "proof_check": (r.get("check") or {}).get("verdict"),
            "inside_boundary": (2 * r["k"] + 1) ** 2 < 3 * p,
        }
        records.append(item)
    records.sort(key=lambda r: r["k"])

    unsat = [r for r in records if r["status"] == "SOLVER_UNSAT"]
    lines = [r["proof_lines"] for r in unsat]
    sizes = [r["proof_bytes"] for r in unsat]
    runs = []
    run = []
    for r in records:
        if r["status"] == "SOLVER_UNSAT":
            run.append(r["k"])
        elif run:
            runs.append([run[0], run[-1]])
            run = []
    if run:
        runs.append([run[0], run[-1]])

    summary = {
        "p": p,
        "h": meta["h"],
        "size": meta["size"],
        "class": meta["class"],
        "budget": meta["budget"],
        "boundary": {
            "predicate": "(2k+1)^2 < 3p",
            "k_star": k_star,
            "k_star_minus_1": k_star - 1,
            "3p": 3 * p,
        },
        "counts": {
            "SAT": sum(r["status"] == "SAT" for r in records),
            "SOLVER_UNSAT": len(unsat),
            "UNKNOWN": sum(r["status"] == "UNKNOWN" for r in records),
            "UNSAT_verified": sum(r["proof_check"] == "VERIFIED" for r in unsat),
        },
        "unsat_k_range": [unsat[0]["k"], unsat[-1]["k"]],
        "unsat_contiguous_runs": runs,
        "proof_stats_unsat": {
            "n": len(unsat),
            "lines_min": min(lines),
            "lines_median": statistics.median(lines),
            "lines_max": max(lines),
            "bytes_sum": sum(sizes),
            "bytes_min": min(sizes),
            "bytes_median": statistics.median(sizes),
            "bytes_max": max(sizes),
        },
        "unknown_k": [r["k"] for r in records if r["status"] == "UNKNOWN"],
        "records": records,
    }
    tmp = OUT.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8", newline="\n")
    tmp.replace(OUT)
    print(json.dumps({k: summary[k] for k in (
        "boundary", "counts", "unsat_k_range", "unsat_contiguous_runs",
        "proof_stats_unsat", "unknown_k")}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
