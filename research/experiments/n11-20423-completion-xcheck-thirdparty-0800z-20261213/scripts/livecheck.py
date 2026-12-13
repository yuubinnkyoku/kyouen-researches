#!/usr/bin/env python3
"""Live third-party consistency check of newly landed lane rows (read-only).
For every row with a .done file in the given list: gate 4/4 node-exact at the
resolving cap, third A/B pair-identical clean, done files consistent.
Field layout as documented in the 0900z kit README / raw headers."""
import os, sys, glob

def parse_replay(path):
    rows = []
    for line in open(path):
        line = line.strip()
        if line.startswith("replay,"):
            rows.append(line.split(","))
    return rows

def parse_third(path):
    if not os.path.exists(path):
        return None
    for line in open(path):
        line = line.strip()
        if line.startswith("third,"):
            return line.split(",")
    return None

OK = BAD = 0
def rep(ok, msg):
    global OK, BAD
    if ok: OK += 1
    else: BAD += 1
    print(("OK " if ok else "BAD ") + msg)

def check_row(outdir, row):
    tag = "r" + row
    done = os.path.join(outdir, tag + ".done")
    tdone = os.path.join(outdir, tag + ".third.done")
    if not os.path.exists(done):
        rep(False, f"{tag}: no .done")
        return
    d = open(done).read().split()
    if len(d) < 3 or d[0] != "2":
        rep(False, f"{tag}: .done not result=2: {d}")
        return
    cap = d[2]
    nodes = d[1]
    # gate 4/4 at resolving cap
    tuples, keys = [], []
    for pp in ("pp1", "pp2", "pp3", "pp4"):
        p = os.path.join(outdir, f"{tag}.{cap}.{pp}.out")
        rs = parse_replay(p)
        if len(rs) != 1:
            rep(False, f"{tag} {pp} at cap {cap}: replay rows={len(rs)}")
            return
        r = rs[0]
        tuples.append(tuple(r[3:8]))
        keys.append((r[9], r[10]))
    same = tuples[0] == tuples[1] == tuples[2] == tuples[3]
    legal, is_or, budget, result, gn = tuples[0]
    rep(same and result == "2" and budget == cap and gn == nodes,
        f"{tag} gate 4/4 node-exact @cap={cap} result=2 nodes={gn} legal={legal}")
    rep(keys[0] == keys[1] == keys[2] == keys[3],
        f"{tag} gate key echo identical ({keys[0][0]}/{keys[0][1]})")
    # third
    ta = parse_third(os.path.join(outdir, f"{tag}.third.A.{cap}"))
    tb = parse_third(os.path.join(outdir, f"{tag}.third.B.{cap}"))
    if not ta or not tb:
        print(f"PENDING {tag}: third A/B not complete yet at cap {cap} (lane in flight)")
        return
    wa, wb = (ta[0:8], ta[9:]), (tb[0:8], tb[9:])
    td = open(tdone).read().split() if os.path.exists(tdone) else []
    rep(wa == wb and ta[11] == "clean" and tb[11] == "clean" and ta[5] == "2"
        and ta[6] == td[1] and td[0] == "2" and td[2] == cap,
        f"{tag} third A/B pair-identical clean result=2 nodes={ta[6]} @cap={cap}")

L17 = os.environ.get("LANE20417_DIR",
      "/home/user/knowledge/kyouen-research/_n11-182nd-class20417-lane") + "/output"
L23 = os.environ.get("LANE20423_DIR",
      "/home/user/knowledge/kyouen-research/_n11-183rd-class20423-lane") + "/output"

for row in [r for r in sys.argv[1].split(",") if r]:
    check_row(L17, row)
for row in [r for r in sys.argv[2].split(",") if r]:
    check_row(L23, row)
print(f"LIVEXCHECK_OK={OK} BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
