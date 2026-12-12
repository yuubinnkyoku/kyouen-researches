#!/usr/bin/env python3
"""Independent third-party re-derivation of the 0900z laneside xcheck claims.
Written from the raw formats directly (not reusing verify_laneside.py logic).
Field indexing (1-based, counting the leading tag as field 1):
  replay: 1=replay 2=id 3=stones 4=legal 5=is_or 6=budget 7=result 8=nodes
          9=wall_s 10=key_lo 11=key_hi
  third:  1=third 2=id 3=stones 4=legalA 5=legalB 6=result 7=nodes 8=quads
          9=wall_s 10=key_lo 11=key_hi 12=clean 13+=stats
Checks (per 0900z README):
  gate: fields 4-8 (legal,is_or,budget,result,nodes) identical across pp1..pp4
        at the resolving cap; wall_s (9) excluded; key echo 10-11 identical.
  third: A vs B identical on fields 1-8,10- (wall_s 9 excluded); clean required.
  done files consistent with raws.
  registry cross-check: lane row tuple == block pin registry partner row.
"""
import sys

import os
KIT = os.environ.get("KIT0900Z_DIR", "/home/user/work/kit0900z")
REG = os.environ.get("REGISTRY_CSV",
                     "/home/user/work/kit0950/input/kit0920z/output/registry.csv")

def parse_replay(path):
    rows = []
    for line in open(path):
        line = line.strip()
        if line.startswith("replay,"):
            rows.append(line.split(","))
    return rows

def parse_third(path):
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

# registry (CRLF csv), manual parse
reg = {}
for line in open(REG, "r", newline=""):
    line = line.rstrip("\r\n")
    if not line or line.startswith("row,"):
        continue
    p = line.split(",")
    reg[p[0]] = p[1:6]  # gate_result,gate_nodes,budget,third_result,third_nodes

OBS = [
    ("20417", "6849", "r842",  "6115460", "7010880"),
    ("20417", "6851", "r1995", "4159179", "4778031"),
    ("20417", "6869", "r6723", "4719242", "5449443"),
    ("20423", "6907", "r835",  "5755092", "6623275"),
    ("20423", "6909", "r1994", "5181462", "5984537"),
]

for lane, row, partner, gate_n, third_n in OBS:
    base = f"{KIT}/input/r{row}.15000000"
    tuples = []
    keys = []
    for pp in ("pp1", "pp2", "pp3", "pp4"):
        rs = parse_replay(f"{base}.{pp}.out")
        if len(rs) != 1:
            rep(False, f"r{row} {pp}: expected 1 replay row, got {len(rs)}")
            continue
        r = rs[0]
        tuples.append(tuple(r[3:8]))  # legal,is_or,budget,result,nodes
        keys.append((r[9], r[10]))
    if len(tuples) == 4:
        same = tuples[0] == tuples[1] == tuples[2] == tuples[3]
        legal, is_or, budget, result, nodes = tuples[0]
        rep(same and result == "2" and budget == "15000000" and nodes == gate_n,
            f"r{row} gate 4/4 node-exact result=2 nodes={nodes} (pin {gate_n})")
        rep(keys[0] == keys[1] == keys[2] == keys[3],
            f"r{row} gate key echo identical across pp1-4 ({keys[0][0]}/{keys[0][1]})")
    ta = parse_third(f"{KIT}/input/r{row}.third.A.15000000")
    tb = parse_third(f"{KIT}/input/r{row}.third.B.15000000")
    if ta and tb:
        wa = (ta[0:8], ta[9:])  # fields 1-8, then 10- (skip 9=wall_s)
        wb = (tb[0:8], tb[9:])
        clean = ta[11] == "clean" and tb[11] == "clean"
        rep(wa == wb and clean and ta[5] == "2" and ta[6] == third_n,
            f"r{row} third A/B pair-identical clean result=2 nodes={ta[6]} (pin {third_n})")
    else:
        rep(False, f"r{row} third A/B missing")
    d1 = open(f"{KIT}/input/r{row}.done").read().split()
    d2 = open(f"{KIT}/input/r{row}.third.done").read().split()
    rep(d1 == ["2", gate_n, "15000000"], f"r{row}.done == 2 {gate_n} 15000000")
    rep(d2[:3] == ["2", third_n, "15000000"] and "pair-identical" in d2,
        f"r{row}.third.done == 2 {third_n} 15000000 pair-identical")
    if partner in reg and len(tuples) == 4 and ta:
        p = reg[partner]  # gate_result,gate_nodes,budget,third_result,third_nodes
        lane_tuple = [tuples[0][3], tuples[0][4], tuples[0][2], ta[5], ta[6]]
        rep(p == lane_tuple,
            f"r{row} lane raws == registry {partner} tuple {p}")

# k18cal rows: pp1/pp2 node-exact identical, third clean
for lane in ("20417", "20423"):
    t = []
    for pp in ("pp1", "pp2"):
        rs = parse_replay(f"{KIT}/input/{lane}.k18cal.{pp}.out")
        t.append(tuple(rs[0][3:8]) if len(rs) == 1 else None)
    rep(t[0] is not None and t[0] == t[1],
        f"{lane} k18cal pp1/pp2 node-exact identical {t[0]}")
    th = parse_third(f"{KIT}/input/{lane}.k18cal.third.txt")
    rep(th is not None and th[11] == "clean" and th[5] == "2",
        f"{lane} k18cal third clean result=2 nodes={th[6] if th else '?'}")

print(f"XCHECK0900Z_IND_OK={OK} BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
