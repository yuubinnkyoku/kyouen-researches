#!/usr/bin/env python3
"""full_livecheck_19299.py -- third-party full-lane internal-consistency check
of the COMPLETED class-19299 lane (rows 6782-6839, 58 rows, LANE19299_DONE
observed 08:26Z). Read-only. For every row: gate 4/4 node-exact at the
resolving cap, key echo identical, third A/B pair-identical clean, done
markers consistent; plus a pin cross-check of the 7 pin-covered rows
(4 backward obligations r6791/r6793/r6810/r6822, 3 forward OB-d pins
r6832/r6837/r6838) against the published pin values. Deterministic,
stdlib only. Field layout as documented in the 0900z kit README."""
import os, sys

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

# published pins: row -> (gate_result, gate_nodes, third_result, third_nodes)
PINS = {
    "6791": ("2", "4408264", "2", "5058506"),  # OB1 == r1973 (208th, 0530z kit)
    "6793": ("2", "3531578", "2", "4022698"),  # OB2 == r862 (0545z xcheck)
    "6810": ("2", "4223674", "2", "4901213"),  # OB3 == r6701 FW1 (0630z valuepin)
    "6822": ("2", "3240501", "2", "3679363"),  # OB4 == r894 (0545z xcheck)
    "6832": ("2", "5752841", "2", "6767729"),  # OB-d forward -> 20418 (0835z kit)
    "6837": ("2", "5494263", "2", "6297139"),  # OB-d forward -> 20423 (0835z kit)
    "6838": ("2", "5873953", "2", "6805505"),  # OB-d forward -> 20417 (0835z kit)
}

def check_row(outdir, row):
    tag = "r" + row
    done = os.path.join(outdir, tag + ".done")
    tdone = os.path.join(outdir, tag + ".third.done")
    if not os.path.exists(done):
        rep(False, f"{tag}: no .done")
        return
    d = open(done).read().split()
    if len(d) < 3:
        rep(False, f"{tag}: .done malformed: {d}")
        return
    cap, nodes, result = d[2], d[1], d[0]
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
    legal, is_or, budget, gres, gn = tuples[0]
    rep(same and budget == cap and gn == nodes and gres == result,
        f"{tag} gate 4/4 node-exact @cap={cap} result={result} nodes={gn} legal={legal}")
    rep(keys[0] == keys[1] == keys[2] == keys[3],
        f"{tag} gate key echo identical ({keys[0][0]}/{keys[0][1]})")
    ta = parse_third(os.path.join(outdir, f"{tag}.third.A.{cap}"))
    tb = parse_third(os.path.join(outdir, f"{tag}.third.B.{cap}"))
    if not ta or not tb:
        rep(False, f"{tag}: third A/B missing at cap {cap}")
        return
    wa, wb = (ta[0:8], ta[9:]), (tb[0:8], tb[9:])
    td = open(tdone).read().split() if os.path.exists(tdone) else []
    rep(wa == wb and ta[11] == "clean" and tb[11] == "clean"
        and ta[5] == result and ta[6] == td[1] and td[0] == result and td[2] == cap,
        f"{tag} third A/B pair-identical clean result={result} nodes={ta[6]} @cap={cap}")
    if row in PINS:
        gr, gn_, tr, tn = PINS[row]
        rep((result, nodes) == (gr, gn_) and (td[0], td[1]) == (tr, tn),
            f"{tag} pin row: gate {gr} {gn_} / third {tr} {tn} == published pin")

L = os.environ.get("LANE19299_DIR",
      "/home/user/knowledge/kyouen-research/_n11-181st-class19299-lane") + "/output"

results = {}
for row in [str(r) for r in range(6782, 6840)]:
    p = os.path.join(L, "r" + row + ".done")
    if os.path.exists(p):
        results[row] = open(p).read().split()[0]
for row in [str(r) for r in range(6782, 6840)]:
    check_row(L, row)
n2 = sum(1 for v in results.values() if v == "2")
n1 = sum(1 for v in results.values() if v == "1")
n0 = sum(1 for v in results.values() if v == "0")
print(f"CENSUS rows={len(results)} result2={n2} result1={n1} result0={n0}")
print(f"FULLLIVECHECK19299_OK={OK} BAD={BAD}")
sys.exit(0 if BAD == 0 and len(results) == 58 else 1)
