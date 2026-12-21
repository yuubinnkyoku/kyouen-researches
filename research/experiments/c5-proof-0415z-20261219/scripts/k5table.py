#!/usr/bin/env python3
"""k5table.py — named W/D claim table for the 52-piece map (proof.md input).
W claims are named as column/y pair diffs of the signed model; D claims as
u/v pair diffs with rung descriptions. Exact (Fraction) endpoints.
"""
import json
from fractions import Fraction as Fr
import k5core2 as C
from poly import psub, padd, pmul, pneg, to_int_poly

def pk(p): return tuple(to_int_poly([Fr(c) for c in p]))

x = {r: C.M['x%d' % r] for r in range(1, 6)}
H = {r: C.M['H%d' % r] for r in range(6)}
# W candidate names: pair diffs over COLS (11) and YS (12)
WNAMES = {}
def addw(nm, p):
    WNAMES[pk(p)] = nm
addw("0", [0])
for r in range(1, 6):
    addw("x%d" % r, x[r]); addw("-x%d" % r, pneg(x[r]))
    addw("2x%d" % r, pmul([2], x[r])); addw("-2x%d" % r, pmul([-2], x[r]))
    addw("H%d" % r, H[r]); addw("-H%d" % r, pneg(H[r]))
    addw("2H%d" % r, pmul([2], H[r])); addw("-2H%d" % r, pmul([-2], H[r]))
for r in range(1, 6):
    for s in range(1, 6):
        if r == s: continue
        addw("x%d+x%d" % (r, s), padd(x[r], x[s]))
        addw("x%d-x%d" % (r, s), psub(x[r], x[s]))
        addw("H%d+H%d" % (r, s), padd(H[r], H[s]))
        addw("H%d-H%d" % (r, s), psub(H[r], H[s]))
    addw("x%d+H0" % r, padd(x[r], H[0]))
    addw("H0-x%d" % r, psub(H[0], x[r]))
    addw("H%d+H0" % r, padd(H[r], H[0]))
    addw("H0-H%d" % r, psub(H[0], H[r]))
# D candidate names: U/V pair diffs with point rung labels
# point i: 0,1 = (0,+-H0); i>=2: rung r = (i-2)//4 + 1, sign combo k=(i-2)%4
def plabel(i):
    if i == 0: return "(0,+H0)"
    if i == 1: return "(0,-H0)"
    r = (i - 2) // 4 + 1
    k = (i - 2) % 4
    sx = "+" if k in (0, 1) else "-"
    sy = "+" if k in (0, 2) else "-"
    return "(%sx%d,%sH%d)" % (sx, r, sy, r)
DNAMES = {}
for i in range(22):
    for j in range(22):
        if i == j: continue
        DNAMES[pk(psub(C.U[j], C.U[i]))] = "u[%s-%s]" % (plabel(j), plabel(i))
        DNAMES[pk(psub(C.V[j], C.V[i]))] = "v[%s-%s]" % (plabel(j), plabel(i))

st = json.load(open("k5walk-state.json"))
P = st["pieces"]
rows = []
for i, p in enumerate(P):
    a = Fr(p["a"]); b = Fr(p["b"]) if p["b"] else None
    w = [Fr(c) for c in p["w"]]; d = [Fr(c) for c in p["d"]]
    wn = WNAMES.get(pk(w), "deg%d" % (len(w) - 1))
    dn = DNAMES.get(pk(d), "deg%d" % (len(d) - 1))
    rows.append((i, a, b, wn, dn, p["fail"]))
json.dump([[r[0], str(r[1]), (str(r[2]) if r[2] else None), r[3], r[4], r[5]] for r in rows],
          open("k5table.json", "w"), indent=1)
for (i, a, b, wn, dn, f) in rows:
    print("p%02d (%12.9f,%s) fail=%-5s W=%-12s D=%s" %
          (i, float(a), ("inf" if b is None else "%12.9f" % float(b)), f, wn, dn))
