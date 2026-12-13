#!/usr/bin/env python3
"""pincheck_20423.py -- check the class-20423 lane's completed rows against
the cross-class pin obligations (dupkey partners measured by other lanes).
Run any time; reports MATCH/PENDING/CONFLICT per pin. Node counts are
df-pn ledger counts."""
import os, re, sys
LANE = "/home/user/knowledge/kyouen-research/_n11-183rd-class20423-lane"
OUT = os.path.join(LANE, "output")
# pin table: row -> (partner_row, partner_class, gate_v, gate_nodes, third_v, third_nodes)
PINS = {
 6907: (835, 16901, 2, 5755092, 2, 6623275),
 6909: (1994, 16686, 2, 5181462, 2, 5984537),
 6927: (6717, 18683, 2, 12132825, 2, 14301147),
 6936: (6837, 19299, 2, 5494263, 2, 6297139),
 6942: (914, 19749, 2, 2731189, 2, 3078646),
 6951: (6896, 20417, 2, 5905403, 2, 6862801),  # MUTUAL: both sides measured -> group closes
}
WIN6921 = (6921, 1, 23876171, 1, 28293332)  # WIN-form row: gate 30M, third 30M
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
for row, (pr, pc, gv, gn, tv, tn) in sorted(PINS.items()):
    g, t = read_done(row), read_third(row)
    if g is None:
        print(f"r{row}==r{pr} (class {pc}): PENDING (gate not done)"); continue
    if t is None:
        print(f"r{row}==r{pr} (class {pc}): PENDING (third not done; gate v={g[0]} n={g[1]} cap={g[2]})"); continue
    ok = (g[0] == gv and g[1] == gn and t[0] == tv and t[1] == tn)
    print(f"r{row}==r{pr} (class {pc}): gate {g[0]}@{g[1]}({g[2]}) third {t[0]}@{t[1]}({t[2]}) vs pin gate {gv}@{gn} third {tv}@{tn} -> " + ("MATCH" if ok else "CONFLICT"))
    if not ok: bad += 1
row, gv, gn, tv, tn = WIN6921
g, t = read_done(row), read_third(row)
if g and t:
    ok = (g[0] == gv and g[1] == gn and t[0] == tv and t[1] == tn)
    print(f"r{row} WIN-form: gate {g[0]}@{g[1]}({g[2]}) third {t[0]}@{t[1]}({t[2]}) vs recorded {gv}@{gn}/{tv}@{tn} -> " + ("MATCH" if ok else "CONFLICT"))
    if not ok: bad += 1
else:
    print(f"r{row} WIN-form: PENDING")
sys.exit(1 if bad else 0)
