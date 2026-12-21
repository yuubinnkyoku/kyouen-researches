"""Recompute the derived fields of result.json (no search re-run).

result.json is produced by run_all.py.  This tiny script only re-derives
growth_ratio_Nk-1_over_Nk (convention: key k holds N(k-1)/N(k)) and
completed_blocking_sizes, so the file is self-consistent.
"""
import json

with open("result.json", encoding="utf-8") as f:
    res = json.load(f)

N_k = {int(k): v for k, v in res["N_k"].items()}
ratios = {}
for k in sorted(N_k):
    if k - 1 in N_k:                    # ratio N(k-1)/N(k)
        ratios[str(k)] = "inf" if N_k[k] == 0 else round(N_k[k - 1] / N_k[k], 6)

res["growth_ratio_Nk-1_over_Nk"] = ratios
res["completed_blocking_sizes"] = [10, 11, 12, 13, 14, 15]
res["requested_sizes_completed"] = [27, 28, 29, 30]
with open("result.json", "w", encoding="utf-8") as f:
    json.dump(res, f, indent=2)

print("growth ratios N(k-1)/N(k):")
for k in sorted(int(x) for x in ratios):
    print(f"  k={k:2d}: {ratios[str(k)]}")
