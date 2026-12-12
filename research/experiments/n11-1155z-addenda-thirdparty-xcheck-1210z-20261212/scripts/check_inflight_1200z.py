#!/usr/bin/env python3
"""Supplementary in-flight row checks for the 1200z laneside livecheck kit.

Covers the two rows the byte-identical livecheck.py cannot close at this
snapshot, plus the node-ratio band screening for all four new 20417 rows:

1. 20417 r6890: gate battery complete (4/4 node-exact, .done present) and
   third A/B raws both complete and pair-identical, but the .third.done
   marker had not been written when the ~10:50Z mount snapshot was taken
   (lane in flight). We verify everything that exists and report the
   missing marker as an INFLIGHT note (not a data defect).
2. 20423 r6921: 15M gate battery complete 4/4 in the INDET form
   (result=0 at the 15M runlimit) and the 30M escalation in flight with
   pp1/pp2 landed node-identical (result=1). No .done at snapshot.
3. Node-ratio screening (1115z noderatio kit heuristic): third/gate node
   ratio for r6887-r6890 against the anomaly band [1.10, 1.21]
   (n=131 measured rows: mean 1.1490, sd 0.0151, min 1.1176, max 1.2060).

Read-only. Deterministic. Exit 0 iff zero BAD.
"""
import os, sys

OK = BAD = 0
def rep(ok, msg):
    global OK, BAD
    if ok: OK += 1
    else: BAD += 1
    print(("OK " if ok else "BAD ") + msg)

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

L17 = os.environ.get("LANE20417_DIR",
      "/home/user/knowledge/kyouen-research/_n11-182nd-class20417-lane") + "/output"
L23 = os.environ.get("LANE20423_DIR",
      "/home/user/knowledge/kyouen-research/_n11-183rd-class20423-lane") + "/output"

# ---------- 20417 r6890: gate complete + third pair complete, marker in flight
tag = "r6890"
d = open(os.path.join(L17, tag + ".done")).read().split()
rep(d == ["2", "3558141", "15000000"], f"{tag}: .done == 2 3558141 15000000 (got {' '.join(d)})")
tuples, keys = [], []
for pp in ("pp1", "pp2", "pp3", "pp4"):
    rs = parse_replay(os.path.join(L17, f"{tag}.15000000.{pp}.out"))
    rep(len(rs) == 1, f"{tag} {pp}: replay rows={len(rs)}")
    tuples.append(tuple(rs[0][3:8]))
    keys.append((rs[0][9], rs[0][10]))
same = tuples[0] == tuples[1] == tuples[2] == tuples[3]
legal, is_or, budget, result, gn = tuples[0]
rep(same and result == "2" and budget == "15000000" and gn == "3558141",
    f"{tag} gate 4/4 node-exact @cap=15000000 result=2 nodes={gn} legal={legal}")
rep(keys[0] == keys[1] == keys[2] == keys[3],
    f"{tag} gate key echo identical ({keys[0][0]}/{keys[0][1]})")
ta = parse_third(os.path.join(L17, f"{tag}.third.A.15000000"))
tb = parse_third(os.path.join(L17, f"{tag}.third.B.15000000"))
rep(ta is not None and tb is not None, f"{tag} third A/B raws both contain a complete third record")
wa, wb = (ta[0:8], ta[9:]), (tb[0:8], tb[9:])
rep(wa == wb and ta[11] == "clean" and tb[11] == "clean" and ta[5] == "2" and ta[6] == "4033719",
    f"{tag} third A/B pair-identical clean result=2 nodes={ta[6]} (wall_s {ta[8]} vs {tb[8]} excluded)")
if not os.path.exists(os.path.join(L17, tag + ".third.done")):
    print(f"INFLIGHT {tag}: .third.done marker not yet written at snapshot; row not authoritative until it lands")

# ---------- 20423 r6921: 15M gate INDET form + 30M escalation in flight
tag = "r6921"
tuples, keys = [], []
for pp in ("pp1", "pp2", "pp3", "pp4"):
    rs = parse_replay(os.path.join(L23, f"{tag}.15000000.{pp}.out"))
    rep(len(rs) == 1, f"{tag} 15M {pp}: replay rows={len(rs)}")
    tuples.append(tuple(rs[0][3:8]))
    keys.append((rs[0][9], rs[0][10]))
same = tuples[0] == tuples[1] == tuples[2] == tuples[3]
legal, is_or, budget, result, gn = tuples[0]
rep(same and result == "0" and budget == "15000000" and gn == "15000000",
    f"{tag} 15M gate 4/4 node-exact INDET form @cap=15000000 result=0 nodes={gn} legal={legal}")
rep(keys[0] == keys[1] == keys[2] == keys[3],
    f"{tag} 15M gate key echo identical ({keys[0][0]}/{keys[0][1]})")
t30, k30 = [], []
for pp in ("pp1", "pp2"):
    rs = parse_replay(os.path.join(L23, f"{tag}.30000000.{pp}.out"))
    rep(len(rs) == 1, f"{tag} 30M {pp}: replay rows={len(rs)}")
    t30.append(tuple(rs[0][3:8]))
    k30.append((rs[0][9], rs[0][10]))
legal, is_or, budget, result, gn = t30[0]
rep(t30[0] == t30[1] and result == "1" and budget == "30000000" and gn == "23876171",
    f"{tag} 30M escalation pp1/pp2 node-identical result=1 nodes={gn} (2/4 passes at snapshot)")
rep(k30[0] == k30[1] and k30[0] == keys[0],
    f"{tag} 30M key echo identical to 15M ({k30[0][0]}/{k30[0][1]})")
if not os.path.exists(os.path.join(L23, tag + ".done")):
    print(f"INFLIGHT {tag}: no .done at snapshot; 30M escalation in flight (pp3/pp4 and third pending)")

# ---------- node-ratio band screening (1115z heuristic)
print("NOTE node-ratio screening band [1.10, 1.21] from noderatio kit n=131 (mean 1.1490 sd 0.0151)")
for row, gate_n, third_n in (("r6887", 3664811, 4212523),
                              ("r6888", 3316697, 3784774),
                              ("r6889", 2680392, 3073958),
                              ("r6890", 3558141, 4033719)):
    ratio = third_n / gate_n
    rep(1.10 <= ratio <= 1.21,
        f"{row} third/gate node ratio {ratio:.4f} within band (third {third_n} / gate {gate_n})")

print(f"INFLIGHTCHECK1200Z_OK={OK} BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
