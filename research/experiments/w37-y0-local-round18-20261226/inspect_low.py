#!/usr/bin/env python3
"""Inspect defect structure of low-energy best masks from TSV files."""
import json
import sys
from pathlib import Path
from collections import Counter

HERE = Path(__file__).resolve().parent
info = json.loads((HERE / "free_to_orig.json").read_text())
tok = (HERE / "problem.txt").read_text().split()
it = iter(tok)
m = int(next(it)); n = int(next(it))
lpts = [[int(next(it)) for _ in range(8)] for _ in range(m)]
ptlines = [[int(next(it)) for _ in range(6)] for _ in range(n)]
free = info["free_to_orig"]; y0 = set(info["y0"]); orig2free = {o: i for i, o in enumerate(free)}


def loads_of(hexstr):
    mask = int(hexstr, 16)
    bits = [i for i in range(400) if mask >> i & 1]
    fl = [orig2free[i] for i in bits]
    loads = [0] * n
    for x in fl:
        for p in lpts[x]:
            loads[p] += 1
    return fl, loads


for fn in sys.argv[1:]:
    for ln in Path(fn).read_text().splitlines():
        c = ln.split("\t")
        if c[0] != "TASK":
            continue
        mode = c[1]
        if mode == "descent":
            continue
        E = int(c[6]); hx = c[11]
        if E > int(sys.argv[0] and 24):
            continue
        fl, loads = loads_of(hx)
        E2 = sum((l - 2) ** 2 for l in loads)
        assert E2 == E
        low = [p for p in range(n) if loads[p] < 2]
        high = [p for p in range(n) if loads[p] > 2]
        hist = Counter(loads)
        print(f"{fn} task={c[2]} E={E} hist={dict(sorted(hist.items()))}")
        if E <= 16:
            print("  low", low, "high", high)
            # classify selected line contributions
            sel_touch = []
            for x in fl:
                c_low = sum(loads[p] == 1 for p in lpts[x]); c_high = sum(loads[p] == 3 for p in lpts[x])
                if c_low or c_high:
                    sel_touch.append((x, c_low, c_high, [p for p in lpts[x] if loads[p] != 2]))
            unsel_touch = []
            for x in range(m):
                if x in fl:
                    continue
                c_low = sum(loads[p] == 1 for p in lpts[x]); c_high = sum(loads[p] == 3 for p in lpts[x])
                if c_low or c_high:
                    unsel_touch.append((x, c_low, c_high, [p for p in lpts[x] if loads[p] != 2]))
            print("  selected lines touching defects (x,#low,#high,pts):", sel_touch)
            print("  unselected lines touching defects (x,#low,#high,pts):", unsel_touch)
            # best single swap delta and 2-swap scan
            best_d = 10 ** 9
            for a in fl:
                for b in range(m):
                    if b in fl:
                        continue
                    ip = set(lpts[a]) & set(lpts[b])
                    d = 0
                    for p in lpts[a]:
                        if p not in ip:
                            d += (loads[p] - 1 - 2) ** 2 - (loads[p] - 2) ** 2
                    for p in lpts[b]:
                        if p not in ip:
                            d += (loads[p] + 1 - 2) ** 2 - (loads[p] - 2) ** 2
                    if d < best_d:
                        best_d = d
            print("  best single-swap delta:", best_d)
            # point pair co-incidence
            print("  low pts each on free lines:", [(p, ptlines[p]) for p in low])
            print("  high pts each on free lines:", [(p, ptlines[p]) for p in high])
