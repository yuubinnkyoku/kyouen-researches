"""Aggregate mip_*.json into result.json and a markdown variant table for SUMMARY.md."""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORDER = ["a", "b", "c", "d", "e", "ctrl29", "ctrl29pairs", "ctrl27", "ctrl26"]

VERDICT = {0: "optimal (feasible)", 1: "time limit", 2: "INFEASIBLE", 3: "unbounded", 4: "error"}

# scipy returns mip_node_count = None for status-1 runs, so these were captured from
# instrumented reruns with the HiGHS log on (disp_probe.py) / the variant-e log.
INSTRUMENTED = {
    "b": {"nodes": 325, "lp_iters": 58430, "at_seconds": 120, "source": "log_disp_b.txt"},
    "d": {"nodes": 3190, "lp_iters": 263376, "at_seconds": 120, "source": "log_disp_d.txt"},
    "e": {"nodes": 5106, "lp_iters": 1081645, "at_seconds": 400, "source": "log_e_stdout.txt"},
}


def load():
    runs = {}
    for p in sorted(HERE.glob("mip_*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        runs[d["name"]] = d
    return runs


def main():
    runs = load()
    rows = []
    for name in ORDER:
        d = runs.get(name)
        if d is None:
            continue
        v = d.get("verification", {})
        rows.append({
            "variant": name,
            "K": d["K"],
            "model": " + ".join(d["blocks"]),
            "nvars": d["nvars"],
            "nrows": d["nrows"],
            "status": d["status"],
            "verdict": VERDICT.get(d["status"], "?"),
            "message": d["message"],
            "seconds": d["seconds"],
            "time_limit": d["time_limit"],
            "nodes": d["mip_node_count"],
            "dual_bound": d["mip_dual_bound"],
            "size": v.get("size"),
            "blocking": v.get("blocking"),
            "E": v.get("E_collinear_pairs"),
            "t3": v.get("t3"),
            "histogram": v.get("histogram"),
            "point_set": d.get("point_set"),
        })
    out = {"scipy": "1.18.0", "numpy": "2.5.1", "runs": rows}
    (HERE / "result.json").write_text(json.dumps(out, indent=1), encoding="utf-8")

    hdr = ("| variant | K | model | status | verdict | s | limit | nodes | |C| | blocking | E | t3 |\n"
           "|---|---|---|---|---|---|---|---|---|---|---|---|\n")
    body = ""
    for r in rows:
        body += "| %s | %d | %s | %d | %s | %.1f | %d | %s | %s | %s | %s | %s |\n" % (
            r["variant"], r["K"], r["model"], r["status"], r["verdict"], r["seconds"],
            r["time_limit"], r["nodes"], r["size"], r["blocking"], r["E"], r["t3"])
    (HERE / "variant_table.md").write_text(hdr + body, encoding="utf-8")
    print(hdr + body)


if __name__ == "__main__":
    main()
