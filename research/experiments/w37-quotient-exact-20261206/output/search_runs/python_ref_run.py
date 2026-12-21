"""Reference run of quotient.py's own enumerator (independent of the C code).

usage: python python_ref_run.py <cell> <side> <node_cap> <sol_out>

Kept next to the C program's runs so the C node counts can be compared with
quotient.Model.solve on exactly the same system.
"""
import json, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(HERE))
import quotient as Q

cell, side, cap, solout = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
reps = {}
for f in ("classes.json", "extra_classes.json"):
    d = json.load(open(Q.SRC / f))
    rows = d["classes"] if isinstance(d, dict) else d
    for r in rows:
        reps[r["name"]] = [x for row in r["matrix"] for x in row]
if cell == "W33-identity-m2":
    rep, q, m = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1], 3, 2
else:
    rep, q, m = reps[cell], 7, 3

t = time.time()
mod, info, geo = Q.model_for(cell, rep, q=q, m=m, verbose=True, side=side)
sols, stats, capped = mod.solve(node_cap=cap)
el = time.time() - t
with open(solout, "w") as fh:
    for s in sols:
        bits = ["0"] * mod.nvars
        for i in s:
            bits[i] = "1"
        fh.write("sol " + "".join(bits) + "\n")
sizes, bad = set(), None
for s in sols:
    sz, b = Q.verify_solution(geo[0], geo[1], geo[2], s, m, side=side)
    sizes.add(sz)
    bad = b if bad is None else max(bad, b)
print("PYRESULT cell=%s side=%s solutions=%d nodes=%d capped=%s secs=%.2f "
      "sizes=%s max_bad_lines=%s"
      % (cell, side, len(sols), stats["nodes"], capped, el, sorted(sizes), bad),
      flush=True)
