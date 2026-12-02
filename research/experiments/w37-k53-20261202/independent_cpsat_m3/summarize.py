#!/usr/bin/env python3
"""Collect every results/*.json produced by cpsat_m3.py into one markdown table."""
import glob
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = []
for f in sorted(glob.glob(str(HERE / "results" / "*.json"))):
    d = json.load(open(f))
    if not isinstance(d, dict) or "tag" not in d:
        continue  # e.g. imported witnesses, not solver runs
    rows.append(d)

hdr = ("| tag | board | m | mode | sym | workers | limit (s) | status | solve (s) | conflicts "
       "| branches | deterministic time | witness | verified |")
sep = "|" + "---|" * len(hdr.split("|")[1:-1])
print(hdr)
print(sep)
for d in rows:
    w = ""
    if d.get("solution_points") is not None:
        w = str(len(d["solution_points"]))
    ver = d.get("verified_exact", d.get("verified_safe", ""))
    print(f"| `{d['tag']}` | {Path(d['board']).name} | {d['m']} | {d['mode']} | {d['sym']} | "
          f"{d['workers']} | {d['time_limit_s']} | **{d['status']}** | {d['wall_solve_s']} | "
          f"{d['stats']['num_conflicts']} | {d['stats']['num_branches']} | "
          f"{d['stats']['deterministic_time']} | {w} | {ver} |")
