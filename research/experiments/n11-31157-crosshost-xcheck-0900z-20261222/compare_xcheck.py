#!/usr/bin/env python3
"""compare_xcheck.py -- compare the 0900z session's independent fresh-cold
re-measure of keys 907132 / 908550 (class 31157 battery, host instance B)
against the 0750z session's published rck1 raws (host instance A).

Row-level comparison excludes wall_s (field 12 in third rows, field 11 in
gate replay rows) and any timestamp/comment lines: engine determinism is
asserted on the replay fields (result, nodes) and the third fields
(result, nodes, nodes2, ttOverwrites, quads, legal). Exit 1 on any
mismatch.
"""
import os
import sys

PUB = "/home/user/work/pub31157"
MINE = "/home/user/work/n11-31157-battery-0750z-20261222/output/raw"

def gate_rows(path):
    rows = []
    if not os.path.exists(path):
        return rows
    with open(path) as f:
        for line in f:
            line = line.rstrip("\n")
            if ",replay," not in line:
                continue
            p = line.split(",")
            # kid,cap,tag,replay,id,stones,legal,is_or,budget,result,nodes,wall_s,lo,hi
            rows.append(",".join(p[:11] + [p[12], p[13]]))  # keep nodes (p[10]), drop wall_s (p[11])
    return rows

def third_rows(path):
    rows = []
    if not os.path.exists(path):
        return rows
    with open(path) as f:
        for line in f:
            line = line.rstrip("\n")
            if ",third," not in line:
                continue
            p = line.split(",")
            # kid,cap,tag,third,row,stones,legal,legal2,res,nodes,nodes2,wall,lo,hi,clean,quads,ttOv,memo
            rows.append(",".join(p[:11] + [p[12], p[13], p[14], p[15], p[16], p[17]]))
    return rows

fails = 0
checks = 0
for kid in ("907132", "908550"):
    for kind, fn in (("gate", "gate-%s.txt"), ("third", "third-%s.txt")):
        pub_path = os.path.join(PUB, ("output__raw__" + fn % kid))
        mine_path = os.path.join(MINE, fn % kid)
        pub = gate_rows(pub_path) if kind == "gate" else third_rows(pub_path)
        mine = gate_rows(mine_path) if kind == "gate" else third_rows(mine_path)
        if pub == mine:
            checks += 1
            print(f"MATCH {kid} {kind}: {len(mine)} rows identical on replay fields")
        else:
            fails += 1
            print(f"MISMATCH {kid} {kind}: pub {len(pub)} rows vs mine {len(mine)} rows")
            for a, b in zip(pub, mine):
                if a != b:
                    print(f"  pub : {a}")
                    print(f"  mine: {b}")
            if len(pub) != len(mine):
                print(f"  row-count differs (pub={len(pub)} mine={len(mine)})")

# legal rows: single line, compare derived legal only
for kid in ("907132", "908550"):
    pub_p = os.path.join(PUB, "output__raw__legal-%s.txt" % kid)
    mine_p = os.path.join(MINE, "legal-%s.txt" % kid)
    def legal_val(p):
        with open(p) as f:
            for line in f:
                if line.startswith("third,"):
                    return line.split(",")[4]
        return None
    if os.path.exists(pub_p) and os.path.exists(mine_p):
        checks += 1
        if legal_val(pub_p) == legal_val(mine_p):
            print(f"MATCH {kid} legal derived={legal_val(mine_p)}")
        else:
            fails += 1
            print(f"MISMATCH {kid} legal: pub={legal_val(pub_p)} mine={legal_val(mine_p)}")

print(f"COMPARE done checks={checks} fails={fails}")
sys.exit(1 if fails else 0)
