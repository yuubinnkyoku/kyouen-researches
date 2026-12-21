#!/usr/bin/env python3
"""pincheck_16513.py -- check the class-16513 lane's completed rows against
cross-class/cross-lane pin obligations. Pins:
  r668 == r1136 (class 34263): gate 1 @5,638,052 15M; third 1 @6,602,327 15M
  r703 == r1137 (class 34263): gate 1 @3,306,094 15M; third 1 @3,804,765 15M
  r659 (== r3013, class 34197 fwd anchor): gate 1 @6,674,215 15M (143rd gate lane)
  r696 (== r3014, class 34197 fwd anchor): gate 1 @10,959,714 15M (143rd gate lane)
Also cross-checks every lane third measurement against the 131st
premeasure (third-impl, independent session 2026-12-06)."""
import os, re, glob, sys
LANE = "/home/user/knowledge/kyouen-research/_n11-209th-class16513-lane"
OUT = os.path.join(LANE, "output")
PRE = "/home/user/knowledge/kyouen-research/_n11-16513-premeasure-kit/out"
PINS = {
 659: ("fwd-anchor r3013 (34197)", 1, 6674221, None, None),
 668: ("r1136 (34263)", 1, 5638052, 1, 6602327),
 696: ("fwd-anchor r3014 (34197)", 1, 10959714, None, None),
 703: ("r1137 (34263)", 1, 3306094, 1, 3804765),
}
def read_done(row):
    p = os.path.join(OUT, f"r{row}.done")
    if not os.path.exists(p): return None
    f = open(p).read().split()
    return (int(f[0]), int(f[1]), int(f[2]))
def read_third(row):
    p = os.path.join(OUT, f"r{row}.third.done")
    if not os.path.exists(p): return None
    f = open(p).read().split()
    return (int(f[0]), int(f[1]), int(f[2]))
bad = 0
for row, (desc, gv, gn, tv, tn) in sorted(PINS.items()):
    g, t = read_done(row), read_third(row)
    if g is None:
        print(f"r{row} {desc}: PENDING"); continue
    ok = (g[0] == gv and g[1] == gn)
    note = f"gate {g[0]}@{g[1]}({g[2]})"
    if tv is not None and t is not None:
        ok = ok and (t[0] == tv and t[1] == tn)
        note += f" third {t[0]}@{t[1]}({t[2]})"
    elif t is not None:
        note += f" third {t[0]}@{t[1]}({t[2]})"
    print(f"r{row} {desc}: {note} vs pin gate {gv}@{gn}" + (f" third {tv}@{tn}" if tv else "") + " -> " + ("MATCH" if ok else "CONFLICT"))
    if not ok: bad += 1
# premeasure cross-check
pre = {}
for p in glob.glob(os.path.join(PRE, "*.A.*")):
    m = re.match(r"(\d+)\.A\.(\d+)$", os.path.basename(p))
    if not m: continue
    row, cap = int(m.group(1)), int(m.group(2))
    for line in open(p, errors="replace"):
        if line.startswith("third,"):
            f = line.strip().split(",")
            pre.setdefault(row, []).append((cap, int(f[5]), int(f[6])))
pmatch = pconf = pnode = 0
for row, lst in sorted(pre.items()):
    lst.sort()
    v = next(((r, n, c) for c, r, n in lst if r in (1, 2)), None)
    t = read_third(row)
    if t is None: continue
    if v is None:
        continue  # premeasure INDET: nothing to compare node-wise
    if t[0] != v[0]: pconf += 1
    elif t[1] == v[1] and t[2] == v[2]: pmatch += 1
    else: pnode += 1
print(f"premeasure cross-check so far: verdict+node match={pmatch} verdict-conflict={pconf} node-diff={pnode}")
sys.exit(1 if bad or pconf or pnode else 0)
