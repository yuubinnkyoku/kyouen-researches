#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""mu5 closed form (derived from d=2..30 complete depth-4 capped BFS data).

mu5 - mu1 as function of (d, k), m = min(k, 2d-k):
  m=0: 8d+4
  m=1: 14 (d=2) / 8d-4 (d>=3)
  m=2: 20 (d=2) / 4d+2 (d=3) / 4d+4 (d=4) / 4d+8 (d>=5)
  m=3: 18 (d=3, m=d) / 16 (d=4) / 4d+2 (d>=5)
  m=d: 20 (d=2) / 18 (d=3) / 4d+2 (d>=4)
  4<=m<=d-1: delta = 3m-2d, V(m) = 24 (m in {4,5}) / 30 (m in {6,7}) / 6m-12 (m>=8)
    delta >= +3 : 4m
    delta == +2 : 20 if m==4 else V(m)     [single exception (d,m)=(5,4)]
    delta == +1 : 4m
    delta == 0  : V(m)
    delta <= -1 : min(4d-2m, V(m))

Status: machine-established for d=2..30 (928 residues, complete depth-4
capped BFS + self-verification), NOT yet universal.
"""
def V(m):
    if m in (4, 5):
        return 24
    if m in (6, 7):
        return 30
    return 6 * m - 12

def mu5_cf(d, k):
    m = min(k, 2 * d - k)
    if m == 0:
        return 8 * d + 4
    if m == 1:
        return 14 if d == 2 else 8 * d - 4
    if m == 2:
        if d == 2:
            return 20
        if d == 3:
            return 4 * d + 2
        if d == 4:
            return 4 * d + 4
        return 4 * d + 8
    if m == 3:
        if d == 3:
            return 18
        if d == 4:
            return 16
        return 4 * d + 2
    if m == d:
        return {2: 20, 3: 18}.get(d, 4 * d + 2)
    # 4 <= m <= d-1
    delta = 3 * m - 2 * d
    if delta >= 3:
        return 4 * m
    if delta == 2:
        return 20 if m == 4 else V(m)
    if delta == 1:
        return 4 * m
    if delta == 0:
        return V(m)
    return min(4 * d - 2 * m, V(m))

if __name__ == "__main__":
    import json
    rows = json.load(open("mu5_data.json"))
    fails = 0
    for r in rows:
        pred = mu5_cf(r["d"], r["k"])
        if pred != r["g5"]:
            fails += 1
            if fails <= 15:
                print(f"FAIL d={r['d']} k={r['k']} m={r['m']}: cf={pred} bfs={r['g5']}")
    print(f"mu5 closed form vs BFS data d=2..30 ({len(rows)} rows): fails={fails}")
