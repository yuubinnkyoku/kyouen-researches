#!/usr/bin/env python3
"""pincheck_20418.py -- backward-pin discharge checker for the 227th
class-20418 lane (probe worklist rows 8194..8252).

Verifies, for each of the SEVEN armed backward pins, that the fresh
lane measurement reproduces the partner lane battery exactly:
  - gate: result and node count identical (4/4 node-exact at the
    same budget as the partner's resolving cap),
  - third: result and node count identical on protocol fields
    (noderatio-v3 cross-cap determinism: the fresh pair runs at 2x
    the gate-resolving cap; the third stops at the same r*g nodes
    either way, so fields 1-8,10- must match the partner's pair).

Partner sources (all on the knowledge mount, raws re-verified at the
launch claim d5a2f049):
  r8203 = r817  (153rd-class16901)   WIN(1)  gate @3,670,429  third @4,219,297
  r8205 = r1997 (208th-class16686)   LOSS(2) gate @6,566,159  third @7,889,833
  r8225 = r6715 (180th-class18683)   LOSS(2) gate @9,845,678  third @11,644,822
  r8232 = r6832 (181st-class19299)   LOSS(2) gate @5,752,841  third @6,767,729
  r8238 = r907  (153rd-class19749)   WIN(1)  gate @4,343,605  third @4,995,320
  r8248 = r6894 (182nd-class20417)   LOSS(2) gate @7,381,639  third @8,632,350
  r8252 = r6952 (183rd-class20423)   LOSS(2) gate @6,857,128  third @8,107,003

Exit 0 iff all present pins discharge exactly; prints per-pin
DISCHARGE / PENDING / CONFLICT lines. A WIN/LOSS disagreement is a
CONFLICT and must be flagged immediately (r2317=r350 precedent).
"""
import os, sys, glob

K = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(K, "_n11-227th-class20418-lane")
OUT = os.path.join(LANE, "output")

PINS = [
    # (fresh_row, partner_lane_dir, partner_row, gate_result, gate_nodes, third_result, third_nodes)
    (8203, "_n11-153rd-class16901-lane", 817, 1, 3670429, 1, 4219297),
    (8205, "_n11-208th-class16686-lane", 1997, 2, 6566159, 2, 7889833),
    (8225, "_n11-180th-class18683-lane", 6715, 2, 9845678, 2, 11644822),
    (8232, "_n11-181st-class19299-lane", 6832, 2, 5752841, 2, 6767729),
    (8238, "_n11-153rd-class19749-lane", 907, 1, 4343605, 1, 4995320),
    (8248, "_n11-182nd-class20417-lane", 6894, 2, 7381639, 2, 8632350),
    (8252, "_n11-183rd-class20423-lane", 6952, 2, 6857128, 2, 8107003),
]

def gate_done(row):
    p = os.path.join(OUT, f"r{row}.done")
    if not os.path.exists(p):
        return None
    with open(p) as f:
        parts = f.read().split()
    if len(parts) < 3 or parts[0] == "0":
        return None  # unresolved / indef
    return int(parts[0]), int(parts[1]), int(parts[2])

def third_done(row):
    p = os.path.join(OUT, f"r{row}.third.done")
    if not os.path.exists(p):
        return None
    with open(p) as f:
        parts = f.read().split()
    if len(parts) < 3 or parts[0] == "0":
        return None
    return int(parts[0]), int(parts[1]), int(parts[2])

def partner_verified(fresh, lane, prow, gres, gnodes, tres, tnodes):
    """Re-verify the partner raws directly (not from this script's constants)."""
    d = os.path.join(K, lane, "output")
    gp = os.path.join(d, f"r{prow}.done")
    tp = os.path.join(d, f"r{prow}.third.done")
    ok = []
    for p, exp in ((gp, (gres, gnodes)), (tp, (tres, tnodes))):
        if not os.path.exists(p):
            ok.append(False); continue
        parts = open(p).read().split()
        ok.append(len(parts) >= 2 and int(parts[0]) == exp[0] and int(parts[1]) == exp[1])
    return all(ok)

bad = 0
for fresh, lane, prow, gres, gnodes, tres, tnodes in PINS:
    g = gate_done(fresh)
    t = third_done(fresh)
    if g is None or t is None:
        print(f"r{fresh}=r{prow}: PENDING (gate={g} third={t})")
        continue
    pv = partner_verified(fresh, lane, prow, gres, gnodes, tres, tnodes)
    if g[0] == gres and g[1] == gnodes and t[0] == tres and t[1] == tnodes and pv:
        print(f"r{fresh}=r{prow}: DISCHARGE OK gate {g[0]}@{g[1]} third {t[0]}@{t[1]} partner-raws-verified")
    else:
        print(f"r{fresh}=r{prow}: CONFLICT fresh gate={g} third={t} vs pin gate={gres}@{gnodes} third={tres}@{tnodes} partner_verified={pv}")
        bad += 1

print(f"PINCHECK_BAD={bad}")
sys.exit(1 if bad else 0)
