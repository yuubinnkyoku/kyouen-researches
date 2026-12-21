#!/usr/bin/env python3
"""Cross of the two published coordinator inputs (resume item 2 of the 1230z
ifadopted refresh):

  input/census-closable-selections.csv
      (n11-plan-align-refresh-1200z-20261218: the 40 pending classes the
      CURRENT frozen lane program can close by census, with their
      plan-required unmeasured children)
  input/closure-candidates-viable-ifadopted.csv
      (n11-19root-ifadopted-frontier-refresh-1230z-20261218: the 638
      still-unknown classes re-ranked by remaining unknown cost children
      under the ifadopted projection)

Output: output/census-viable-cross-1300z.csv -- the intersection ranked by
viable_rank, i.e. the measurement-priority queue for the lane program after
the 5 residual children: classes that are BOTH closable by the current
census program AND cheapest under the ifadopted projection.

Joins only; no new measurements. Both inputs are pinned in MANIFEST-sha256.
"""
import csv
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    cen_path = os.path.join(ROOT, "input", "census-closable-selections.csv")
    via_path = os.path.join(ROOT, "input", "closure-candidates-viable-ifadopted.csv")
    with open(cen_path, newline="") as f:
        census = {int(r["s4_class_index"]): r for r in csv.DictReader(f)}
    with open(via_path, newline="") as f:
        viable = {int(r["class_index"]): r for r in csv.DictReader(f)}
    inter = sorted(set(census) & set(viable),
                   key=lambda c: int(viable[c]["viable_rank"]))
    notv = sorted(set(census) - set(viable))
    out = os.path.join(ROOT, "output", "census-viable-cross-1300z.csv")
    with open(out, "w", newline="\n") as f:
        w = csv.writer(f)
        w.writerow(["cross_rank", "viable_rank", "class_index",
                    "unknown_now_ifadopted", "groups_served_count",
                    "serves_first", "serves_third",
                    "census_plan_req_children", "census_unmeasured",
                    "census_measured_loss", "census_groups",
                    "census_unmeasured_addressable"])
        for i, c in enumerate(inter, 1):
            v, cn = viable[c], census[c]
            w.writerow([i, v["viable_rank"], c, v["unknown_now_ifadopted"],
                        v["groups_served_count"], v["first_group_first"],
                        v["first_group_third"], cn["plan_req_children"],
                        cn["unmeasured"], cn["measured_loss"], cn["groups"],
                        cn["unmeasured_addressable"]])
    print(f"census-closable={len(census)} viable={len(viable)} "
          f"intersection={len(inter)} census_only_not_viable={notv}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
