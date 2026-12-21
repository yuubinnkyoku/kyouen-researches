#!/usr/bin/env python3
"""thirdparty_xcheck_r2280_r2281.py -- third-party re-verification of the
two indef26-closure rows that had no prior third-party xcheck transcript
(r2280, r2281; disclosed as such by n11-indef26-assembly-0935z-20261218).

Independently coded for this kit (not a copy of audit_indef26.py or of
public_ledger_refresh.py): plain line parsing, explicit expected-value
tables, sha256 pin checks against the two evidence kits' own MANIFESTs.

Checks (all against freshly fetched public-main raws):
  P0  sha256 of every consumed raw vs its evidence-kit MANIFEST
  P1  r2280 third A/B pair at 60M: identical on row/stones/legal/result/
      nodes/aux/key_lo/key_hi/status (wall_s excluded), result=1 (WIN),
      nodes=30,786,090, key 1729945206863696384:0, legal 94
  P2  r2280 published-ledger row: third side == raw-derived values;
      gate side (30M WIN, nodes 25,791,918) == the already-consumed
      pre-closure ledger value (gate join, no new measurement)
  P3  r2281 gate 4-pass at 60M: node-exact across pp1..pp4,
      result=1, nodes=30,929,258, budget=60,000,000, legal=96,
      key 1729945206863695876:0
  P4  r2281 third A/B pair at 60M: pair-identical (wall_s excluded),
      result=1, nodes=36,424,190
  P5  r2281 esc.done corroboration: "1 30929258 60000000 esc"
  P6  r2281 esc.log: 4 passes, each "96,0,60000000,1,30929258"
  P7  r2281 published-ledger row == raw-derived values (gate + third +
      two_impl=1)

No new measurements. Re-derivation only. 11x11 empty board: UNKNOWN.
Verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication chain-owner only.
"""
import hashlib
import sys

BASE = "/home/user/work/refresh5/xcheck-r2280-r2281"
K0840 = "research__experiments__n11-4137-r2280-winform-60m-third-battery-0840z-20261213"
K0900 = "research__experiments__n11-4137-r2281-winform-60m-escalation-0900z-20261213"
LEDGER = "/home/user/work/refresh5/research/experiments/n11-public-verdict-ledger-refresh-1015z-20261218/output/ledger-measured-rows.csv"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/user/work/refresh5/xcheck-r2280-r2281/report"
import os
os.makedirs(OUT, exist_ok=True)

report = []
fails = 0

def check(name, ok, detail=""):
    global fails
    report.append(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail else ""))
    if not ok:
        fails += 1

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def load_manifest(path):
    d = {}
    for line in open(path):
        line = line.strip()
        if not line:
            continue
        h, rel = line.split(None, 1)
        d[rel.strip()] = h
    return d

# ---------------------------------------------------------------- P0
m0840 = load_manifest(f"{BASE}/{K0840}__MANIFEST-sha256")
m0900 = load_manifest(f"{BASE}/{K0900}__MANIFEST-sha256")
p0_bad = []
for kit, man in ((K0840, m0840), (K0900, m0900)):
    for rel, want in man.items():
        if rel in ("README.md", "scripts/run60m.sh"):
            continue  # not consumed as evidence raws here (README pin known Finding-B case for 1002z only; these two kits' READMEs are not consumed)
        p = f"{BASE}/{kit}__{rel.replace('/', '__')}"
        got = sha(p)
        if got != want:
            p0_bad.append((rel, got, want))
check("P0 raw sha256 vs evidence-kit MANIFEST", not p0_bad,
      f"{sum(len(m) for m in (m0840, m0900)) - 3} raws checked, bad={p0_bad}")

def third_fields(path):
    """third raw: third,row,stones,legal,legal,result,nodes,aux,wall_s,key_lo,key_hi,status,..."""
    toks = open(path).read().strip().split(",")
    return dict(row=int(toks[1]), stones=int(toks[2]), legal1=toks[3], legal2=toks[4],
                result=int(toks[5]), nodes=int(toks[6]), aux=toks[7], wall=toks[8],
                key_lo=toks[9], key_hi=toks[10], status=toks[11])

def pair_identical(a, b):
    for k in a:
        if k == "wall":
            continue
        if a[k] != b[k]:
            return False
    return True

# ---------------------------------------------------------------- P1
A = third_fields(f"{BASE}/{K0840}__output__third.A.60000000")
B = third_fields(f"{BASE}/{K0840}__output__third.B.60000000")
p1_ok = (pair_identical(A, B)
         and A["row"] == 2280 and A["result"] == 1 and A["nodes"] == 30786090
         and A["key_lo"] == "1729945206863696384" and A["key_hi"] == "0"
         and A["legal1"] == "94" and A["legal2"] == "94" and A["status"] == "clean")
check("P1 r2280 third A/B pair @60M (pair-identical, WIN, nodes 30,786,090, key/legal)",
      p1_ok, f"A={A['result']}/{A['nodes']} B={B['result']}/{B['nodes']} pair_id={pair_identical(A, B)}")

# ---------------------------------------------------------------- P2
led = {}
for line in open(LEDGER):
    if line.startswith("probe_order"):
        continue
    t = line.strip().split(",")
    led[int(t[0])] = t
r = led[2280]
# columns: probe_order,lo,hi,legal,serving_class,verdict,verdict_label,decisive_cap,
#          decisive_nodes,third_verdict,third_nodes,third_cap,third_pair,two_impl,...
p2_ok = (r[1] == "1729945206863696384" and r[2] == "0" and r[3] == "94"
         and r[5] == "1" and r[7] == "30000000" and r[8] == "25791918"
         and r[9] == "1" and r[10] == "30786090" and r[11] == "60000000"
         and r[12] == "pair-identical" and r[13] == "1")
check("P2 r2280 ledger row (gate join 30M WIN 25,791,918 + third raw values + two_impl=1)",
      p2_ok, f"ledger={r[1:14]}")

# ---------------------------------------------------------------- P3
pp = []
for i in (1, 2, 3, 4):
    toks = None
    for line in open(f"{BASE}/{K0900}__output__r2281.60000000.pp{i}.out"):
        if line.startswith("replay,"):
            toks = line.strip().split(",")
    # replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
    pp.append(dict(stones=toks[2], legal=toks[3], is_or=toks[4], budget=toks[5],
                   result=toks[6], nodes=toks[7], key_lo=toks[9], key_hi=toks[10]))
p3_ok = (len({tuple(sorted(p.items())) for p in pp}) == 1
         and pp[0]["result"] == "1" and pp[0]["nodes"] == "30929258"
         and pp[0]["budget"] == "60000000" and pp[0]["legal"] == "96"
         and pp[0]["key_lo"] == "1729945206863695876" and pp[0]["key_hi"] == "0")
check("P3 r2281 gate 4-pass @60M node-exact (WIN, nodes 30,929,258, legal 96, key)",
      p3_ok, f"results={{{','.join(p['result'] for p in pp)}}} nodes={{{','.join(p['nodes'] for p in pp)}}}")

# ---------------------------------------------------------------- P4
A2 = third_fields(f"{BASE}/{K0900}__output__r2281.third.A.60000000")
B2 = third_fields(f"{BASE}/{K0900}__output__r2281.third.B.60000000")
p4_ok = (pair_identical(A2, B2)
         and A2["row"] == 2281 and A2["result"] == 1 and A2["nodes"] == 36424190
         and A2["key_lo"] == "1729945206863695876" and A2["key_hi"] == "0"
         and A2["legal1"] == "96" and A2["legal2"] == "96" and A2["status"] == "clean")
check("P4 r2281 third A/B pair @60M (pair-identical, WIN, nodes 36,424,190)",
      p4_ok, f"A={A2['result']}/{A2['nodes']} B={B2['result']}/{B2['nodes']} pair_id={pair_identical(A2, B2)}")

# ---------------------------------------------------------------- P5
done = open(f"{BASE}/{K0900}__output__r2281.esc.done").read().split()
p5_ok = done == ["1", "30929258", "60000000", "esc"]
check("P5 r2281 esc.done corroboration (result/nodes/cap)", p5_ok, f"done={' '.join(done)}")

# ---------------------------------------------------------------- P6
passes = []
for line in open(f"{BASE}/{K0900}__output__esc.log"):
    if " done:" in line:
        passes.append(line.split(" done: ")[1].strip())
p6_ok = (len(passes) == 4 and all(p == "96,0,60000000,1,30929258" for p in passes))
check("P6 r2281 esc.log 4 passes (legal,is_or,budget,result,nodes)", p6_ok,
      f"n={len(passes)} uniq={set(passes)}")

# ---------------------------------------------------------------- P7
r = led[2281]
p7_ok = (r[1] == "1729945206863695876" and r[2] == "0" and r[3] == "96"
         and r[5] == "1" and r[7] == "60000000" and r[8] == "30929258"
         and r[9] == "1" and r[10] == "36424190" and r[11] == "60000000"
         and r[12] == "pair-identical" and r[13] == "1")
check("P7 r2281 ledger row == raw-derived (gate+third+two_impl=1)", p7_ok, f"ledger={r[1:14]}")

with open(os.path.join(OUT, "thirdparty-xcheck-report.txt"), "w") as f:
    f.write("\n".join(report) + "\n")
    f.write(f"\nTOTAL {'PASS' if fails == 0 else 'FAIL'}: {len(report) - fails} PASS / {fails} FAIL\n")
print(f"THIRDPARTY_{'OK' if fails == 0 else 'FAIL'} checks={len(report)} fails={fails}")
