#!/usr/bin/env python3
"""build_registry_outputs.py -- deterministic cross-reference of the
published-winchild registry (0900z, 2026-12-22) against the published u61/u62
band-scan children CSVs.

Inputs (published in this kit unless noted):
  output/published-winchild-registry.csv   -- 86 WIN rows (kid, kit_class,
                                              kit, row_raw), machine-built
                                              from the per-kit
                                              costchild-verdict CSV fetch
  output/published-verdict-rows.csv       -- 1,927 verdict rows (all kits)
  input/children-u61.csv / children-u62.csv -- the published band-scan
                                              children CSVs (NOT republished
                                              in this kit; fetch the cited
                                              paths into input/ to
                                              reproduce; line-ending
                                              agnostic)

Outputs:
  output/citation-closable-classes.csv -- classes (u61-band and u62-band)
      that have at least one published WIN child key, with the WIN kids and
      their source kits
  output/coverage-u61.csv / output/coverage-u62.csv -- per-class pre-measured
      key counts (any published verdict row) for the new-at-band classes

Run: python3 scripts/build_registry_outputs.py   (from the kit root)
"""
import csv
import json
import os
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")
STAGE = os.path.join(ROOT, "input")  # fetch the published children CSVs here


def read_children(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def main() -> None:
    with open(os.path.join(OUT, "published-verdict-rows.csv")) as f:
        verdict_rows = list(csv.DictReader(f))
    with open(os.path.join(OUT, "published-winchild-registry.csv")) as f:
        win_rows = list(csv.DictReader(f))
    win_kids = defaultdict(list)
    for w in win_rows:
        win_kids[w["kid"]].append(w["kit"])
    all_meas = set(v["kid"] for v in verdict_rows)

    for band, path in [("u61", os.path.join(STAGE, "children-u61.csv")),
                       ("u62", os.path.join(STAGE, "children-u62.csv"))]:
        rows = read_children(path)
        cls_unknown = defaultdict(set)
        serves = defaultdict(list)
        for r in rows:
            for c, u in zip(r["serves_classes"].split(),
                            r["serves_unknown_counts"].split()):
                cls_unknown[c].add(int(u))
                serves[c].append(r["s5_index"])
        band_n = int(band[1:])
        new_cls = sorted([c for c, u in cls_unknown.items() if u == {band_n}],
                         key=int)
        # citation-closable: new-at-band class with a published WIN child
        closable = []
        for c in new_cls:
            wins = []
            for kid in serves[c]:
                if kid in win_kids:
                    wins.append((kid, ";".join(win_kids[kid])))
            if wins:
                closable.append((c, band_n, len(serves[c]), len(wins),
                                 " ".join(k for k, _ in wins),
                                 " ".join(kit for _, kits in wins
                                          for kit in kits.split(";"))))
        with open(os.path.join(OUT, f"citation-closable-{band}.csv"), "w",
                  newline="\n") as f:
            f.write("class,band,keys_in_class,win_children,win_kids,source_kits\n")
            for row in closable:
                f.write(",".join(str(x) for x in row) + "\n")
        # coverage
        with open(os.path.join(OUT, f"coverage-{band}.csv"), "w",
                  newline="\n") as f:
            f.write("class,band,keys_in_class,premeasured_keys\n")
            for c in new_cls:
                m = sum(1 for k in serves[c] if k in all_meas)
                f.write(f"{c},{band_n},{len(serves[c])},{m}\n")
        print(f"{band}: new classes={len(new_cls)} "
              f"closable={len(closable)} "
              f"premeasured slots="
              f"{sum(1 for c in new_cls for k in serves[c] if k in all_meas)}"
              f"/{sum(len(serves[c]) for c in new_cls)}")
        for row in closable:
            print(f"  CLOSABLE {row[0]}@{row[1]}: {row[3]} WIN child(ren) "
                  f"{row[4]} from {row[5]}")


if __name__ == "__main__":
    sys.exit(main())
