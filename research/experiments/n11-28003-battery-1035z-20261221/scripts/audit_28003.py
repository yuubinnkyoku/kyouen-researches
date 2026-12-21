#!/usr/bin/env python3
"""audit_28003.py -- final closure audit for the 59-key class-28003 battery.

Re-parses the per-key raw transcripts (gate/third/legal/done) from scratch,
independently of build_verdict_28003.py, and checks per key:
  - legal probe count (legal-<kid>.txt field 4) == keys-28003.txt legal
    == gate legal field == third legal/legalD fields
  - gate: exactly 4 replay passes at the resolving cap with an identical
    node-exact replay signature (all replay fields except wall_s), and a
    verdict consistent across the 4 passes
  - third: A/B pair identical on all fields except wall_s (and the id/cap/tag
    prefix), at the resolving cap; third verdict == gate verdict
  - done marker capres == resolving cap
  - costchild-verdict-28003.csv row agrees with the raws on verdict, nodes,
    third verdict, third nodes, third cap and pair
Prints one line per key and a final ALL PASS / FAIL summary with the gate
node sum. Exit code 0 iff all keys pass.
"""
import csv, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "output", "raw")

keys = {}
with open(os.path.join(ROOT, "input", "keys-28003.txt")) as f:
    for line in f:
        parts = line.split()
        if len(parts) == 3:
            keys[parts[0]] = (parts[1], parts[2])

def gate_sig(row):
    # row: kid,cap,tag,replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
    return (row[4], row[5], row[6], row[7], row[8], row[9], row[10], row[12], row[13])

fails = []
gate_sum = 0
n_keys = 0
for kid in sorted(keys):
    n_keys += 1
    key, legal = keys[kid]
    lo, hi = key.split(":")
    problems = []

    # legal probe
    lrow = None
    with open(os.path.join(RAW, f"legal-{kid}.txt")) as f:
        for line in f:
            p = line.rstrip("\n").split(",")
            if p[0] == "third":
                lrow = p
    if lrow is None:
        problems.append("no legal probe row")
    elif lrow[4] != legal:
        problems.append(f"legal probe {lrow[4]} != keys {legal}")

    # gate passes
    passes = {}
    with open(os.path.join(RAW, f"gate-{kid}.txt")) as f:
        for row in csv.reader(l for l in f if ",replay," in l):
            passes[(row[1], row[2])] = row
    caps = sorted({c for (c, t) in passes})
    if len(caps) != 1:
        problems.append(f"gate caps {caps} != 1")
        print(f"FAIL {kid}: {problems}")
        fails.append(kid)
        continue
    cap = caps[0]
    tags = sorted(t for (c, t) in passes if c == cap)
    if len(tags) != 4:
        problems.append(f"gate pass count {len(tags)} != 4 at cap {cap}")
    sigs = {gate_sig(r) for r in passes.values()}
    if len(sigs) != 1:
        problems.append(f"gate replay signatures not node-exact: {len(sigs)} distinct")
    gsig = list(sigs)[0] if len(sigs) == 1 else None
    if gsig is not None:
        # gsig: replay_id,stones,legal,is_or,budget,result,nodes,key_lo,key_hi
        # (replay_id is the engine's replay order id, not the key id)
        if gsig[2] != legal:
            problems.append(f"gate legal {gsig[2]} != keys {legal}")
        if gsig[7] != lo or gsig[8] != hi:
            problems.append(f"gate key {gsig[7]}:{gsig[8]} != {key}")
        gate_sum += int(gsig[6]) * len(tags)
        gres, gnodes = gsig[5], gsig[6]
    else:
        gres, gnodes = None, None

    # third pair
    trows = {}
    with open(os.path.join(RAW, f"third-{kid}.txt")) as f:
        for line in f:
            p = line.rstrip("\n").split(",")
            if len(p) > 12 and p[3] == "third":
                trows[(p[1], p[2])] = p
    tA = trows.get((cap, "A"))
    tB = trows.get((cap, "B"))
    if tA is None or tB is None:
        problems.append(f"third A/B missing at cap {cap}: {sorted(trows)}")
    else:
        # identical on fields 3..10 and 12.. (exclude prefix 0..2 and wallS 11)
        sa = tA[3:11] + tA[12:]
        sb = tB[3:11] + tB[12:]
        if sa != sb:
            problems.append("third A/B pair MISMATCH")
        tres = tA[8]
        if gres is not None and tres != gres:
            problems.append(f"third result {tres} != gate result {gres}")
        if tA[6] != legal or tA[7] != legal:
            problems.append(f"third legal {tA[6]}/{tA[7]} != keys {legal}")
        if tA[4] != kid:
            problems.append(f"third id {tA[4]} != {kid}")
        if tA[14] != "clean":
            problems.append(f"third status {tA[14]} != clean")

    # done marker
    dm = open(os.path.join(RAW, f"done-{kid}.txt")).read()
    m = re.search(r"capres=(\d+)", dm)
    if not m or m.group(1) != cap:
        problems.append(f"done capres mismatch vs gate cap {cap}")

    # verdict CSV row
    vrow = None
    with open(os.path.join(ROOT, "output", "costchild-verdict-28003.csv")) as f:
        for row in csv.reader(f):
            if row and row[0] == kid:
                vrow = row
    if vrow is None:
        problems.append("no verdict CSV row")
    else:
        if vrow[1] != key or vrow[2] != legal:
            problems.append("verdict CSV key/legal mismatch")
        if vrow[3] != cap:
            problems.append(f"verdict CSV cap {vrow[3]} != {cap}")
        if gres is not None and (vrow[4] != gres or vrow[5] != gnodes):
            problems.append("verdict CSV gate verdict/nodes mismatch")
        if tA is not None and (vrow[6] != tA[8] or vrow[7] != tA[9]):
            problems.append("verdict CSV third verdict/nodes mismatch")
        if vrow[8] != cap:
            problems.append(f"verdict CSV third_cap {vrow[8]} != {cap}")
        if vrow[9] != "identical":
            problems.append(f"verdict CSV pair {vrow[9]} != identical")

    if problems:
        fails.append(kid)
        print(f"FAIL {kid}: {problems}")
    else:
        print(f"PASS {kid} cap={cap} verdict={gres} gate_nodes={gnodes} third_nodes={tA[9]}")

print(f"keys: {n_keys}  gate_sum(all 4 passes): {gate_sum}  fails: {len(fails)}")
if fails:
    print("AUDIT FAIL:", " ".join(fails))
    sys.exit(1)
print("AUDIT ALL PASS")
