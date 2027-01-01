#!/usr/bin/env python3
"""Cross-validate fastfront against the direct engine and the
published FRONTIER-ARITH table (arith_results.json)."""

import json
import sys
import time
from math import factorial

sys.path.insert(0, ".")
from engine import d_direct
from fastfront import scan, DiagScan

PUBLISHED = {(1,1):10,(1,2):10,(1,3):31,(1,4):None,(10,1):45,(10,2):71,
(11,1):49,(11,2):78,(12,1):53,(12,2):85,(13,1):58,(13,2):91,(14,1):62,
(14,2):98,(15,1):66,(15,2):105,(16,1):71,(16,2):112,(17,1):75,(17,2):118,
(18,1):79,(18,2):125,(19,1):84,(19,2):132,(2,1):10,(2,2):17,(2,3):48,
(2,4):None,(20,1):88,(20,2):138,(21,1):92,(22,1):97,(23,1):101,(24,1):105,
(25,1):110,(26,1):114,(27,1):118,(28,1):123,(29,1):127,(3,1):14,(3,2):24,
(3,3):64,(3,4):None,(30,1):131,(4,1):18,(4,2):31,(4,3):81,(5,1):23,(5,2):38,
(5,3):97,(6,1):27,(6,2):44,(6,3):114,(7,1):32,(7,2):51,(7,3):130,(8,1):36,
(8,2):58,(8,3):147,(9,1):40,(9,2):64}


def main():
    t0 = time.time()
    # 1) exact identity on a small grid: d*S^(j+1) == k! * D_int
    n_id = 0
    for j in (1, 2, 3, 5):
        for v in (1, 2, 3):
            for k in (11, 14, 17, 23, 29):
                sc = DiagScan(j, v, 10)
                while sc.k < k:
                    sc.step()
                D = sc.cell()
                dd = d_direct(k, j, v)
                S = v * (v + 1)
                assert dd * S ** (j + 1) == factorial(k) * D, (j, v, k)
                n_id += 1
    print(f"identity checks: {n_id} exact matches (d*S^(j+1) == k!*D_int)")

    # 2) reproduce the published frontier table (j<=30 v=1, j<=20 v=2,
    #    j<=8 v=3, j<=4 v=4) up to k=160
    pub = dict(PUBLISHED)
    mism = []
    t1 = time.time()
    for j in range(1, 31):
        v = 1
        r = scan(j, v, 160)
        if r["frontier"] != pub.get((j, 1)):
            mism.append(((j, v), r["frontier"], pub.get((j, 1))))
    for j in range(1, 21):
        v = 2
        r = scan(j, v, 160)
        if r["frontier"] != pub.get((j, 2)):
            mism.append(((j, v), r["frontier"], pub.get((j, 2))))
    for j in range(1, 9):
        v = 3
        r = scan(j, v, 160)
        if r["frontier"] != pub.get((j, 3)):
            mism.append(((j, v), r["frontier"], pub.get((j, 3))))
    for j in range(1, 5):
        v = 4
        r = scan(j, v, 160)
        if r["frontier"] != pub.get((j, 4)):
            mism.append(((j, v), r["frontier"], pub.get((j, 4))))
    print(f"published-table reproduction: {len(mism)} mismatches "
          f"({round(time.time()-t1,1)}s)")
    if mism:
        print(mism)
        sys.exit(1)
    print(f"ALL PASS in {round(time.time()-t0,1)}s")


if __name__ == "__main__":
    main()
