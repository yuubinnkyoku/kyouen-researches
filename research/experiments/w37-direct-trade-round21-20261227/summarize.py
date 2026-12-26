#!/usr/bin/env python3
"""Aggregate tracked direct a19 results with round21 scratch confirmations."""
from __future__ import annotations
import glob, json, os
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TRACKED = ROOT / "research/experiments/w37-a19-trade-round19-20261226/output"
REPS = [(2, 3), (2, 4), (2, 6), (2, 7), (4, 6)]


def load_rows():
    rows = {}
    # final tracked statuses come from results_summary.json direct_model.cases
    d = json.loads((TRACKED / "results_summary.json").read_text())
    for c in d["direct_model"]["cases"]:
        key = (int(c["n2"]), tuple(c["rep"]))
        rows[key] = dict(n2=key[0], rep=list(key[1]), status=c["final_status"],
                         source="tracked_round19_final", wall=c.get("wall_s"),
                         conflicts=c.get("conflicts"), branches=c.get("branches"),
                         timeout=c.get("timeout_s"), workers=c.get("workers"))
    return rows


def apply_scratch(rows):
    history = []
    paths = sorted(glob.glob(str(HERE / "output/direct/*/*.json")))
    for f in paths:
        b = os.path.basename(f)
        if "summary" in b:
            continue
        r = json.loads(Path(f).read_text())
        key = (int(r["n2"]), tuple(r["rep"]))
        prev = rows.get(key, {}).get("status")
        rel = Path(f).relative_to(HERE).as_posix()
        tag_from_path = rel.split("/")[2] if rel.startswith("output/direct/") else r.get("tag")
        history.append(dict(case=f"n{key[0]}_r{key[1][0]}{key[1][1]}",
                            previous=prev, new=r["status"], wall=r.get("wall"),
                            conflicts=r.get("conflicts"), branches=r.get("branches"),
                            timeout=r.get("timeout"), workers=r.get("workers"),
                            seed=r.get("seed"), tag=r.get("tag") or tag_from_path,
                            file=rel))
        if r["status"] == "INFEASIBLE":
            rows[key] = dict(n2=key[0], rep=list(key[1]), status="INFEASIBLE",
                             source="round21_scratch", wall=r.get("wall"),
                             conflicts=r.get("conflicts"), branches=r.get("branches"),
                             timeout=r.get("timeout"), workers=r.get("workers"))
        elif r.get("FOUND"):
            rows[key] = dict(n2=key[0], rep=list(key[1]), status="FOUND",
                             source="round21_scratch", wall=r.get("wall"),
                             conflicts=r.get("conflicts"), branches=r.get("branches"),
                             timeout=r.get("timeout"), workers=r.get("workers"))
    return history


def main():
    rows = load_rows()
    history = apply_scratch(rows)
    ordered = [rows[(n2, r)] for n2 in range(1, 12) for r in REPS]
    counts = {}
    for r in ordered:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    by_n = {}
    for n2 in range(1, 12):
        by_n[str(n2)] = {}
        for r in REPS:
            s = rows[(n2, r)]["status"]
            by_n[str(n2)]["r%d%d" % r] = s
    out = dict(scope="a=19 nonpartial direct full-400-line CP-SAT: tracked round19 final + round21 scratch confirmations",
               n_cases=len(ordered), status_counts=dict(sorted(counts.items())),
               all_55_infeasible=all(r["status"] == "INFEASIBLE" for r in ordered),
               any_found=any(r["status"] == "FOUND" for r in ordered),
               by_n2=by_n, round21_history=history, cases=ordered)
    dst = HERE / "output/direct_round21_summary.json"
    dst.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: out[k] for k in ("n_cases", "status_counts", "all_55_infeasible", "any_found", "by_n2")}, indent=1))
    print("history:")
    for h in history:
        print(" ", h["case"], h["previous"], "->", h["new"], "wall", h["wall"], "conf", h["conflicts"],
              "timeout", h["timeout"], "workers", h["workers"], "tag", h["tag"])
    print("wrote", dst)


if __name__ == "__main__":
    main()
