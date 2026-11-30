#!/usr/bin/env python3
"""Print the result table as markdown (for reports/transcripts)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "result.json"), encoding="utf-8"))
recs = sorted(d["results"].values(), key=lambda x: (x["q"], x["m"]))
print("| q | m | \\|S\\| | t3 | int? | t3 >= forced | C4 | C4 >= forced | flags |")
print("|---:|---:|---:|---:|:--:|:--:|---:|:--:|:--|")
for x in recs:
    dd = x["details"]
    intok = "Y" if x["t3_integral"] else "N"
    lbok = "Y" if x["t3_lower_bound_ok"] else "N"
    c4ok = "Y" if x["C4_lower_bound_ok"] else "N"
    fl = "-" if not x["flags"] else ", ".join(x["flags"])
    print("| {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
        x["q"], x["m"], dd["n_S"], x["t3"], intok, lbok, x["C4"], c4ok, fl))
print()
print("proved_nonexistence:", d["proved_nonexistence"])
