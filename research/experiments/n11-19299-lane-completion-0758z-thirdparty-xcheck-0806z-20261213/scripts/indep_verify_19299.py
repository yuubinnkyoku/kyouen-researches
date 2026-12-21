#!/usr/bin/env python3
"""Independent third-party verifier for the n11 class-19299 lane completion kit
(n11-19299-lane-completion-0758z-20261213, commit c013749e).

Written from the kit README / raw-file format descriptions only; shares no
code with the published assembler. Re-derives every row from the lane raws,
checks the four backward pin obligations + the MUTUAL pair node-exactly
against the PARTNER lanes' raws (not against the kit prose), and compares the
derived table against the published results CSV field-by-field.
"""
import os, sys, hashlib

K = "/home/user/knowledge/kyouen-research"
LANE = K + "/_n11-181st-class19299-lane"
OUT = LANE + "/output"
FACTS = LANE + "/input/rows6782-6839-facts.txt"
ROWS = range(6782, 6840)

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

def gate_replay(row, bud, p):
    path = f"{OUT}/r{row}.{bud}.pp{p}.out"
    if not os.path.exists(path):
        return None
    for line in open(path, errors="replace"):
        if line.startswith("replay,"):
            parts = line.strip().split(",")
            # id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
            return dict(id=int(parts[1]), stones=int(parts[2]), legal=int(parts[3]),
                        is_or=int(parts[4]), budget=int(parts[5]), result=int(parts[6]),
                        nodes=int(parts[7]), key_lo=parts[9], key_hi=parts[10])
    return None

def third_line(path):
    if not os.path.exists(path):
        return None
    for line in open(path, errors="replace"):
        if line.startswith("third,"):
            return line.strip().split(",")
    return None

facts = {}
for line in open(FACTS):
    row, key, legal = line.strip().split(",")
    facts[int(row)] = (key, int(legal))

derived = {}
problems = []
for row in ROWS:
    key, legal = facts[row]
    # gate: 4 passes at 15M, all identical replay
    passes = [gate_replay(row, "15000000", p) for p in (1, 2, 3, 4)]
    if any(x is None for x in passes):
        problems.append(f"r{row}: missing gate pass")
        continue
    sigs = {(x["legal"], x["is_or"], x["budget"], x["result"], x["nodes"]) for x in passes}
    if len(sigs) != 1:
        problems.append(f"r{row}: gate passes not node-exact: {sigs}")
        continue
    g = passes[0]
    if g["result"] == 0:
        problems.append(f"r{row}: gate INDET at 15M (kit claims zero escalations)")
        continue
    # key/legal agreement with facts
    if f"{g['key_lo']}:{g['key_hi']}" != key:
        problems.append(f"r{row}: gate key {g['key_lo']}:{g['key_hi']} != facts {key}")
    if g["legal"] != legal:
        problems.append(f"r{row}: gate legal {g['legal']} != facts {legal}")
    if g["stones"] != 5:
        problems.append(f"r{row}: stones {g['stones']} != 5")
    # .done marker
    done = open(f"{OUT}/r{row}.done").read().split()
    if int(done[0]) != g["result"] or int(done[1]) != g["nodes"]:
        problems.append(f"r{row}: .done {done} != gate {g['result']},{g['nodes']}")
    # third pair
    ta = third_line(f"{OUT}/r{row}.third.A.15000000")
    tb = third_line(f"{OUT}/r{row}.third.B.15000000")
    if ta is None or tb is None:
        problems.append(f"r{row}: missing third raw")
        continue
    # fields: third,row,stones,legal,legal2,result,nodes,?,wallS,key_lo,key_hi,...
    # pair identity on all fields except wallS (index 8)
    if [f for i, f in enumerate(ta) if i != 8] != [f for i, f in enumerate(tb) if i != 8]:
        problems.append(f"r{row}: third A/B not pair-identical (wallS excluded)")
    tres, tnodes = int(ta[5]), int(ta[6])
    tkey = f"{ta[9]}:{ta[10]}"
    if tkey != key:
        problems.append(f"r{row}: third key {tkey} != facts {key}")
    if int(ta[3]) != legal or int(ta[4]) != legal:
        problems.append(f"r{row}: third legal fields {ta[3]},{ta[4]} != {legal}")
    if tres != g["result"]:
        problems.append(f"r{row}: two-impl verdict disagreement gate={g['result']} third={tres}")
    tdone = open(f"{OUT}/r{row}.third.done").read().split()
    if int(tdone[0]) != tres or int(tdone[1]) != tnodes:
        problems.append(f"r{row}: third.done {tdone} != third {tres},{tnodes}")
    derived[row] = dict(key=key, legal=legal, cap=15000000, verdict=g["result"],
                        nodes=g["nodes"], third_verdict=tres, third_nodes=tnodes,
                        third_cap=15000000, third_pair="identical")

# ---- compare with published CSV ----
pub_path = sys.argv[1] if len(sys.argv) > 1 else "results-gate-19299.csv"
csv_mismatch = 0
header = None
for line in open(pub_path):
    line = line.strip()
    if not line:
        continue
    if header is None:
        header = line.split(",")
        continue
    f = line.split(",")
    row = int(f[0])
    d = derived.get(row)
    if d is None:
        print(f"CSV-EXTRA row {row}")
        csv_mismatch += 1
        continue
    expect = [str(row), d["key"], str(d["legal"]), str(d["cap"]), str(d["verdict"]),
              str(d["nodes"]), str(d["third_verdict"]), str(d["third_nodes"]),
              str(d["third_cap"]), d["third_pair"]]
    if f != expect:
        print(f"CSV-MISMATCH r{row}: pub={f} derived={expect}")
        csv_mismatch += 1
if len(derived) != 58:
    print(f"DERIVED-COUNT {len(derived)} != 58")
    csv_mismatch += 1

# ---- OB pins vs PARTNER lane raws (node-exact) ----
def partner(lane_dir, prow):
    g = open(f"{K}/{lane_dir}/output/r{prow}.done").read().split()
    t = open(f"{K}/{lane_dir}/output/r{prow}.third.done").read().split()
    return (int(g[0]), int(g[1]), int(t[0]), int(t[1]))

ob = {
    "OB1 r6791==r1973": (6791, "_n11-208th-class16686-lane", 1973),
    "OB2 r6793==r862": (6793, "_n11-153rd-class16901-lane", 862),
    "OB3 r6810==r6701": (6810, "_n11-180th-class18683-lane", 6701),
    "OB4 r6822==r894": (6822, "_n11-153rd-class19749-lane", 894),
    "MUTUAL r6838==r6876": (6838, "_n11-182nd-class20417-lane", 6876),
}
ob_fail = 0
for label, (row, lane, prow) in ob.items():
    d = derived[row]
    pv = partner(lane, prow)
    mine = (d["verdict"], d["nodes"], d["third_verdict"], d["third_nodes"])
    ok = mine == pv
    print(f"{label}: 19299-side {mine} vs partner {pv} -> {'MATCH' if ok else 'FAIL'}")
    if not ok:
        ob_fail += 1

# ---- verdict census ----
loss = sum(1 for d in derived.values() if d["verdict"] == 2)
win = sum(1 for d in derived.values() if d["verdict"] == 1)
print(f"derived rows={len(derived)} win={win} loss={loss} other={len(derived)-win-loss}")
print(f"problems={len(problems)} csv_mismatch={csv_mismatch} ob_fail={ob_fail}")
for p in problems:
    print("PROBLEM:", p)
print("XCHECK19299_0800Z " + ("OK" if (not problems and csv_mismatch == 0 and ob_fail == 0
      and loss == 58 and win == 0) else "BAD"))
