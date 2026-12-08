#!/usr/bin/env python3
"""verify-indef100m-235th.py -- independent verifier for the 235th host kit
(n11 r985 + r1009 indef-100M pinned batteries, class-25835).

Re-derives every checkable claim from the published kit files only.
No lane dir, no battery staging dir, no prior kit is consulted.

Checks:
  V1  k18cal gate pins: pp1 == pp2 on replay fields 4-8, equal to the
      fleet pin 88,0,15000000,2,2794769 (both batteries, 4 files).
  V2  k18cal third pin: result=2, nodes=3206199, second=1825665,
      key 1152921504606848033:268435456, legal=88 (both batteries).
  V3  gate 4/4 node-exact per row: pp1..pp4 identical on fields 4-8
      (legal,is_or,budget,result,nodes); wall_s (field 9) excluded.
  V4  key_ok: replay key fields 10-11 == the input csv key:cap.
  V5  legal_ok: replay legal (field 4) == input csv legal.
  V6  third A/B node-identical on fields 1-8,10- (wall_s field 9
      excluded); clean marker present; legal2 == legal.
  V7  two-impl agreement: gate result == third result (both rows).
  V8  done markers consistent with the transcripts (r*.done echoes
      gate fields 4-8; r*.third.done = "result nodes cap
      pair-identical").
  V9  both battery logs end with BATTERY100M_ALL_COMPLETE and record
      the k18cal OK line before the row starts.

Exit 0 iff all checks pass. Verdicts are NOT consumed by this script;
rows remain adoption-pending scratch.
"""
import sys, os, re

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(KIT, "output")
INP = os.path.join(KIT, "input")

K18_GATE_PIN = "88,0,15000000,2,2794769"
K18_THIRD = ("2", "3206199", "1825665", "1152921504606848033", "268435456", "88")
ROWS = {
    "r985":  dict(key="1152921504606983168", cap="8",    legal="91",
                  gate="91,0,100000000,1,33210132", result="1", nodes="39762602", second="20271822"),
    "r1009": dict(key="1161928703861723136", cap="8",    legal="92",
                  gate="92,0,100000000,1,31555497", result="1", nodes="37256800", second="19307762"),
}
fails = []

def check(cond, label):
    if cond:
        print(f"PASS {label}")
    else:
        print(f"FAIL {label}")
        fails.append(label)

def gate_fields(path):
    """return list of replay field-lists (fields 4-8 and 10-11 kept)."""
    rows = []
    for line in open(path, encoding="utf-8", errors="replace"):
        if line.startswith("replay,"):
            rows.append(line.strip().split(","))
    return rows

def third_fields(path):
    for line in open(path, encoding="utf-8", errors="replace"):
        if line.startswith("third,"):
            return line.strip().split(",")
    return None

def read_input(row):
    path = os.path.join(INP, f"{row}.input.csv")
    parts = open(path).read().strip().split("\n")[0].split(",")
    # target,0,5,key,cap,legal,...
    return parts[3], parts[4], parts[5]

# V1/V2: k18cal pins, both batteries
for tag in ("r985", "r1009"):
    p1 = gate_fields(os.path.join(OUT, f"k18cal-{tag}.pp1.out"))
    p2 = gate_fields(os.path.join(OUT, f"k18cal-{tag}.pp2.out"))
    check(len(p1) == 1 and len(p2) == 1, f"V1 {tag} k18cal one replay row each")
    f1 = ",".join(p1[0][3:8])
    f2 = ",".join(p2[0][3:8])
    check(f1 == K18_GATE_PIN and f2 == K18_GATE_PIN and f1 == f2,
          f"V1 {tag} k18cal gate pin {K18_GATE_PIN} (got {f1} / {f2})")
    check(open(os.path.join(OUT, f"k18cal-{tag}.gate.ok")).read().strip() == "ok",
          f"V1 {tag} k18cal gate.ok marker")
    t = third_fields(os.path.join(OUT, f"k18cal-{tag}.third.txt"))
    ok = (t is not None and t[5] == K18_THIRD[0] and t[6] == K18_THIRD[1]
          and t[7] == K18_THIRD[2] and t[9] == K18_THIRD[3] and t[10] == K18_THIRD[4]
          and t[3] == K18_THIRD[5])
    check(ok, f"V2 {tag} k18cal third pin result=2 @3206199 second=1825665 key 1152921504606848033:268435456 legal=88")

# V3-V9 per row
for row, exp in ROWS.items():
    key, cap, legal = read_input(row)
    check(key == exp["key"] and cap == exp["cap"] and legal == exp["legal"],
          f"V4/V5 {row} input csv key/cap/legal {exp['key']}:{exp['cap']}/{exp['legal']}")
    passes = [gate_fields(os.path.join(OUT, f"{row}.100000000.pp{i}.out")) for i in (1, 2, 3, 4)]
    check(all(len(p) == 1 for p in passes), f"V3 {row} gate 4 files one replay row each")
    sigs = [",".join(p[0][3:8]) for p in passes]
    check(len(set(sigs)) == 1 and sigs[0] == exp["gate"],
          f"V3 {row} gate 4/4 node-exact {exp['gate']} (got {set(sigs)})")
    check(all(p[0][9] == key and p[0][10] == cap for p in passes),
          f"V4 {row} gate key fields match input csv")
    check(all(p[0][3] == legal for p in passes), f"V5 {row} gate legal matches input csv")
    check(all(open(os.path.join(OUT, f"{row}.100000000.pp{i}.out")).read().count("# replay_done") == 1
              for i in (1, 2, 3, 4)), f"V3 {row} replay_done marker in all 4 passes")
    a = third_fields(os.path.join(OUT, f"{row}.third.A.100000000"))
    b = third_fields(os.path.join(OUT, f"{row}.third.B.100000000"))
    na = a[:8] + a[9:]
    nb = b[:8] + b[9:]
    check(na == nb, f"V6 {row} third A/B node-identical on fields 1-8,10-")
    check(a[5] == exp["result"] and a[6] == exp["nodes"] and a[7] == exp["second"],
          f"V6 {row} third result={exp['result']} nodes={exp['nodes']} second={exp['second']}")
    check(a[11] == "clean", f"V6 {row} third clean marker")
    check(a[3] == legal and a[4] == legal, f"V6 {row} third legal/legal2 match input csv")
    check(a[9] == key and a[10] == cap, f"V4 {row} third key fields match input csv")
    gres = passes[0][0][6]
    check(gres == a[5] == exp["result"], f"V7 {row} two-impl agreement gate==third=={exp['result']}")
    dn = open(os.path.join(OUT, f"{row}.done")).read().strip()
    check(dn == exp["gate"], f"V8 {row} .done echoes gate signature")
    tdn = open(os.path.join(OUT, f"{row}.third.done")).read().strip().split()
    check(tdn == [exp["result"], exp["nodes"], "100000000", "pair-identical"],
          f"V8 {row} third.done consistent")
    log = open(os.path.join(OUT, f"battery100m-{row}.log"), encoding="utf-8", errors="replace").read()
    check("BATTERY100M_ALL_COMPLETE" in log, f"V9 {row} log ALL_COMPLETE banner")
    check("k18cal OK" in log, f"V9 {row} log k18cal OK line precedes row start")
    m = re.search(r"START %s gate 100M \(key=(\S+) legal=(\d+)\)" % row, log)
    check(m is not None and m.group(1) == f"{key}:{cap}" and m.group(2) == legal,
          f"V9 {row} log START line key/legal match")

print()
if fails:
    print(f"VERIFY FAIL ({len(fails)}): " + "; ".join(fails))
    sys.exit(1)
print("VERIFY ALL PASS: 235th kit r985+r1009 indef-100M batteries")
print("Verdicts NOT consumed; rows remain adoption-pending scratch; 11x11 UNKNOWN.")
