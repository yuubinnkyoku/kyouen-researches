#!/usr/bin/env python3
import json
from pathlib import Path
here = Path(__file__).resolve().parent
d = json.loads((here / "results_summary.json").read_text())
lines = ["|run|heur|seed|nodes|nodes/s|restarts|deadends|prop-fail|branch attempts|best depth|",
         "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
for r in d["runs"]:
    lines.append(f"|{r['name']}|{r['mode']}|{r['seed']}|{r['nodes']:,}|{r['rate_per_s']:,.0f}|{r['restarts']}|{r['deadends']:,}|{r['prop_failures']:,}|{r['branch_attempts']:,}|{r['best_selected_depth']}|")
lines.append(f"|**TOTAL (14)**|0..6|-|**{d['total_nodes']:,}**|-|**{d['total_restarts']}**|**{d['total_deadends']:,}**|**{d['total_prop_failures']:,}**|**{d['total_branch_attempts']:,}**|**max {d['max_selected_depth']}**|")
(here / "table.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
