"""Collect the JSON lines of every run into results.json and print a table."""
from __future__ import annotations

import glob
import json
import os

LOGS = sorted(glob.glob("run_*.log"))


def main():
    rows = []
    for lg in LOGS:
        txt = open(lg, encoding="utf-8").read().strip()
        if not txt:
            continue
        rec = None
        for ln in txt.split("\n"):
            ln = ln.strip()
            if ln.startswith("{"):
                try:
                    rec = json.loads(ln)
                except json.JSONDecodeError:
                    pass
        if rec:
            rec["log"] = lg
            rows.append(rec)
    ls = []
    for lg in sorted(glob.glob("ls_*.log")):
        txt = open(lg, encoding="utf-8").read().strip()
        best = None
        for ln in txt.split("\n"):
            if '"final"' in ln:
                best = json.loads(ln)
        ls.append({"log": lg, "final": best,
                   "improve_max": max([json.loads(ln)["size"] for ln in txt.split("\n")
                                       if '"improve"' in ln] or [0])})
    out = {"bb": rows, "local_search": ls}
    with open("results.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print(f"{'run':34s} {'graph':20s} {'n':>4s} {'k':>3s} {'best':>4s} {'found':>5s} "
          f"{'completed':>9s} {'nodes':>13s} {'sec':>7s}")
    for r in rows:
        print(f"{os.path.basename(r['log']):34s} {r['graph']:20s} {r['n']:4d} {r['k']:3d} "
              f"{r['best']:4d} {str(r['found']):>5s} {str(r['completed']):>9s} "
              f"{r['nodes']:13d} {r['seconds']:7.1f}")
    for r in ls:
        print(f"{os.path.basename(r['log']):34s} local search, best independent set = "
              f"{r['improve_max']}")
    tot = sum(r["nodes"] for r in rows)
    print(f"\ntotal B&B nodes: {tot:,}")


if __name__ == "__main__":
    main()
