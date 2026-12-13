#!/usr/bin/env python3
"""Third-party live verification of a landed lane row (gate battery + third pair).

Usage: livecheck_row.py <lane_dir> <row> <facts_file> [cap]

Re-derives, from the lane raws only (no lane scripts shared):
  - gate 4-pass node-exactness at the resolving cap (replay fields 4-8),
  - if 15M INDET: the 4 INDET passes + the 30M escalation battery,
  - .done / third.done marker consistency,
  - third A/B pair identity (wallS excluded) and verdict,
  - key/legal agreement with the pinned facts file.
"""
import os, sys

lane = sys.argv[1]
row = int(sys.argv[2])
facts = sys.argv[3]
cap = sys.argv[4] if len(sys.argv) > 4 else None
OUT = os.path.join(lane, "output")

fk = None
for line in open(facts):
    if line.startswith(f"{row},"):
        fk = line.strip().split(",")
        break
assert fk, f"row {row} not in facts"
key, legal = fk[1], int(fk[2])

def gate(bud, p):
    path = f"{OUT}/r{row}.{bud}.pp{p}.out"
    if not os.path.exists(path):
        return None
    for line in open(path, errors="replace"):
        if line.startswith("replay,"):
            f = line.strip().split(",")
            return (f[3], f[4], f[5], f[6], f[7], f[9], f[10])  # legal,is_or,budget,result,nodes,keylo,keyhi
    return None

def third(path):
    if not os.path.exists(path):
        return None
    for line in open(path, errors="replace"):
        if line.startswith("third,"):
            return line.strip().split(",")
    return None

ok = True
def check(cond, msg):
    global ok
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        ok = False

# 15M battery
g15 = [gate("15000000", p) for p in (1, 2, 3, 4)]
check(all(x is not None for x in g15), f"r{row}: 15M gate 4 passes present")
sigs = {(x[0], x[1], x[2], x[3], x[4]) for x in g15}
check(len(sigs) == 1, f"r{row}: 15M node-exact 4/4 {sigs}")
r15 = int(list(sigs)[0][3])
for x in g15:
    check(f"{x[5]}:{x[6]}" == key, f"r{row}: 15M key {x[5]}:{x[6]} == facts {key}")

rescap = "15000000"
if r15 == 0:
    # escalation
    g30 = [gate("30000000", p) for p in (1, 2, 3, 4)]
    check(all(x is not None for x in g30), f"r{row}: 30M gate 4 passes present")
    sigs30 = {(x[0], x[1], x[2], x[3], x[4]) for x in g30}
    check(len(sigs30) == 1, f"r{row}: 30M node-exact 4/4 {sigs30}")
    rescap = "30000000"
    s = list(sigs30)[0]
    result, nodes = int(s[3]), int(s[4])
    for x in g30:
        check(f"{x[5]}:{x[6]}" == key, f"r{row}: 30M key agreement")
else:
    s = list(sigs)[0]
    result, nodes = int(s[3]), int(s[4])
if cap:
    check(rescap == cap, f"r{row}: resolving cap {rescap} == expected {cap}")

# .done
d = open(f"{OUT}/r{row}.done").read().split()
check(int(d[0]) == result and int(d[1]) == nodes and int(d[2]) == int(rescap),
      f"r{row}: .done {d} == gate {result},{nodes},{rescap}")

# third pair at resolving cap
ta = third(f"{OUT}/r{row}.third.A.{rescap}")
tb = third(f"{OUT}/r{row}.third.B.{rescap}")
check(ta is not None and tb is not None, f"r{row}: third A/B present at {rescap}")
check([f for i, f in enumerate(ta) if i != 8] == [f for i, f in enumerate(tb) if i != 8],
      f"r{row}: third A/B pair-identical (wallS excluded; A wallS={ta[8]}, B wallS={tb[8]})")
tres, tnodes = int(ta[5]), int(ta[6])
check(int(ta[3]) == legal and int(ta[4]) == legal, f"r{row}: third legal == facts {legal}")
check(f"{ta[9]}:{ta[10]}" == key, f"r{row}: third key == facts")
check(tres == result, f"r{row}: two-impl verdict agreement gate={result} third={tres}")
td = open(f"{OUT}/r{row}.third.done").read().split()
check(int(td[0]) == tres and int(td[1]) == tnodes and int(td[2]) == int(rescap) and td[3] == "pair-identical",
      f"r{row}: third.done {td} == third {tres},{tnodes},{rescap}")

print(f"r{row}: verdict={result} ({'WIN-form' if result == 1 else 'LOSS-form' if result == 2 else 'INDET'}) "
      f"gate nodes={nodes} third nodes={tnodes} cap={rescap} key={key} legal={legal}")
print("LIVECHECK " + ("OK" if ok else "BAD"))
sys.exit(0 if ok else 1)
