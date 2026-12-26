#!/usr/bin/env python3
"""Print markdown tables from output/results_summary.json (report helper)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
d = json.loads((HERE / "output/results_summary.json").read_text())
print("DIRECT TABLE")
for r in d["direct_model"]["cases"]:
    att = "; ".join(f"{a['tag']}:{a['status']}@{a['wall']}s/w{a['workers']}" for a in r["attempts"])
    print(f"| {r['n2']} | {{{r['rep'][0]},{r['rep'][1]}}} | {r['final_status']} | {r['solved_in']} | {r['wall_s']} | {r['conflicts']} | {r['branches']} | {r['workers']} | {r['timeout_s']} | {att} |")
print()
print("COMPACT TABLE")
for r in d["compact_model"]["cases"]:
    print(f"| {r['pattern']} | {{{r['rep'][0]},{r['rep'][1]}}} | {r['status']} | {r['solve_s']} | {r['wall_s']} | {r['conflicts']} | {r['branches']} | {r['nP']}/{r['nN']}/{r['shared']} | {r['nmodel_vars']}/{r['nmodel_constraints']} |")
print()
print("ATTEMPTS", json.dumps(d["direct_model"]["attempts"], indent=1))
print("SOLVE STATS", d["compact_model"]["solve_s_stats"], d["compact_model"]["wall_s_stats"])
