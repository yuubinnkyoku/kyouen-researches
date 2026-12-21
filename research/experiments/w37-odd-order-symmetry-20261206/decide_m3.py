"""Decide the m = 3 orbit-subset problem for every prime-order class on both sides.

Two independent methods are recorded per cell:
  * orbsearch2.exe  -- exact combinatorial DFS; 'complete' says whether the whole
                      tree was explored (a complete 0 is a proof).
  * HiGHS ILP       -- different algorithm, floating point, so an 'infeasible'
                      from it is evidence but not a certificate.
"""

import glob
import json
import os
import subprocess

import ilp

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
DFS_NODES = 60_000_000
DFS_TIMEOUT = 25
ILP_TIME = 300.0


def main():
    names = []
    for f in sorted(glob.glob(os.path.join(OUT, "orbinc_*_points.txt"))):
        names.append(os.path.basename(f)[len("orbinc_"):-len("_points.txt")])
    res = {}
    for name in names:
        for side in ("points", "lines"):
            path = os.path.join(OUT, f"orbinc_{name}_{side}.txt")
            if not os.path.exists(path):
                continue
            rec = {}
            try:
                out = subprocess.run([os.path.join(HERE, "orbsearch2.exe"), path, "3",
                                      "--size", "150", "--max-nodes", str(DFS_NODES)],
                                     capture_output=True, text=True, timeout=DFS_TIMEOUT)
                rec["dfs"] = json.loads(out.stdout.strip())
            except subprocess.TimeoutExpired:
                rec["dfs"] = dict(complete=False, solutions=None, nodes=None, timeout=True)
            r = ilp.solve(path, 3, time_limit=ILP_TIME)
            rec["ilp"] = dict(status=r["status"], message=r["message"],
                              infeasible=r["status"] == 2,
                              k=r["K"], chosen=None if r["x"] is None else sum(r["x"]))
            res[f"{name}/{side}"] = rec
            print("%-8s %-6s  DFS sols=%-5s complete=%-5s nodes=%-10s | ILP status=%d %s"
                  % (name, side, rec["dfs"].get("solutions"), rec["dfs"].get("complete"),
                     rec["dfs"].get("nodes"), rec["ilp"]["status"],
                     "INFEASIBLE" if rec["ilp"]["infeasible"] else rec["ilp"]["message"][:28]),
                  flush=True)
    json.dump(res, open(os.path.join(OUT, "decide_m3.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
