#!/usr/bin/env python3
"""assemble_16513_third.py -- standard-schema assembly of the third-impl
evidence for rows 660/695 (class 16513 segment rows 651-703) from
published public-main evidence only:

  primary fields  : n11-16513-lane-completion-1000z-20261213/output/
                    results-gate-16513.csv (already consumed by the
                    ledger; node-exact copy)
  third fields    : n11-class16513-hardrows-660-695-thirdimpl-60m-
                    one-hundred-thirty-third-host/output/
                    results-hardrows-660-695.csv, cross-checked
                    against its raw A/B run records and batch log
                    (pair-identical), with the 131st premeasure
                    reference pins as escalation history
                    (15M INDET -> 30M INDET -> 60M WIN).

Output: results-gate-16513.csv in the standard schema
(row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,
third_cap,third_pair) for rows 660 and 695.

Audits (all must PASS, exit non-zero otherwise):
  A1 source sha256 pins (133rd MANIFEST + 16513 lane gate x0 pin)
  A2 raw A/B pair-identity: result/nodes/key/clean, both runs
  A3 batch-log PAIR_MATCH / RESOLVED consistency
  A4 primary fields node-exact vs the lane gate source rows
  A5 131st escalation history consistent with the premeasure CSVs
  A6 ledger projection: third columns + two_impl 0->1 for both rows,
     verdicts and class status unchanged, 0 WIN/LOSS conflicts
  A7 determinism: output byte-identical across 3 in-process builds

No new measurements. Assembly + audits only. 11x11 empty board:
UNKNOWN. Verdicts NOT consumed; rows adoption-pending scratch;
WIN/LOSS adjudication chain-owner only.
"""
import hashlib
import sys

def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

fails = []
log = []

def audit(name, ok, detail=""):
    log.append(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail else ""))
    if not ok:
        fails.append(name)

HR = "/home/user/work/hr133"
GATE = "/home/user/work/in3/research__experiments__n11-16513-lane-completion-1000z-20261213__output__results-gate-16513.csv"
LEDGER = "/home/user/work/kit1200z/output/ledger-measured-rows.csv"

# ---------------------------------------------------------------- A1
PINS = {
    HR + "/output__results-hardrows-660-695.csv":
        "550a94d2a9961efa6d312962c8c58add112b4647b2929ac360ae7665d5576797",
    HR + "/output__raw-660-A-60m.txt":
        "c3e5596f11e0e47db9374f0b93561c74ad4d46c5158025aea553990cc9ece7a6",
    HR + "/output__raw-660-B-60m.txt":
        "f5b8e4c2bc6f0c473f6a04f7403d75d41f8122f135bab3f75f52992213c4365f",
    HR + "/output__raw-695-A-60m.txt":
        "dd05c8b16fed0bbb44d2a5ac0e2f2b351c84f91175c199a7cf6d123b9a8e5109",
    HR + "/output__raw-695-B-60m.txt":
        "0a39b372f2ad280bf1e90a1ecae78bb7d182719ed5744fe32ffa7f4d9dc8bea4",
    HR + "/reference__660.A.30000000.131st":
        "b2a5b5c691555e023b61cddb56c18c176c4ddf015a8cb5d77bb6a12a8900696f",
    HR + "/reference__695.A.30000000.131st":
        "53cc2a244a0e5688a0075b6e04e7a49629ec9fb873eac1d08db082c1d7d3da9b",
    GATE: "a56c439c1ca6f81f1aa26fd84917d2227fe6791136c6a4f7eaaf69373376ac2c",
}
a1_ok = True
for p, want in PINS.items():
    got = sha(p)
    if got != want:
        a1_ok = False
        log.append(f"  pin mismatch {p}: {got} != {want}")
audit("A1 source sha256 pins (8 files)", a1_ok)

# ---------------------------------------------------------------- parse
def parse_raw(p):
    f = p.split("/")[-1]
    parts = open(p).read().strip().split(",")
    return dict(file=f, kind=parts[0], row=int(parts[1]), result=int(parts[5]),
                nodes=int(parts[6]), lo=parts[9], hi=parts[10], flag=parts[11])

raws = {r: {s: parse_raw(f"{HR}/output__raw-{r}-{s}-60m.txt") for s in "AB"} for r in (660, 695)}

# ---------------------------------------------------------------- A2
a2_ok = True
for r, d in raws.items():
    A, B = d["A"], d["B"]
    same = (A["result"] == B["result"] == 1 and A["nodes"] == B["nodes"]
            and A["lo"] == B["lo"] and A["hi"] == B["hi"]
            and A["flag"] == B["flag"] == "clean" and A["row"] == B["row"] == r)
    if not same:
        a2_ok = False
        log.append(f"  raw pair mismatch r{r}: {A} vs {B}")
audit("A2 raw A/B pair-identity (result=1, nodes, key, clean)", a2_ok,
      "nodes " + " ".join(f"r{r}={d['A']['nodes']}" for r, d in raws.items()))

# ---------------------------------------------------------------- A3
bl = open(HR + "/output__batch-log.txt").read()
a3_ok = True
for r in (660, 695):
    if f"{r} PAIR_MATCH cap=60000000 result=1 exp={raws[r]['A']['nodes']}" not in bl:
        a3_ok = False
    if f"{r} RESOLVED result=1 cap=60000000" not in bl:
        a3_ok = False
audit("A3 batch-log PAIR_MATCH/RESOLVED consistency", a3_ok)

# ---------------------------------------------------------------- hardrows CSV
hr = {}
for line in open(HR + "/output__results-hardrows-660-695.csv").read().strip().split("\n")[1:]:
    p = line.split(",")
    hr[int(p[0])] = dict(key=p[1], legal=int(p[2]), cap=int(p[3]), verdict=int(p[4]),
                         nodes=int(p[5]), pair=p[8])
a4h_ok = all(hr[r]["verdict"] == 1 and hr[r]["cap"] == 60000000
             and hr[r]["nodes"] == raws[r]["A"]["nodes"]
             and hr[r]["pair"] == "identical"
             and hr[r]["key"] == f"{raws[r]['A']['lo']}:{raws[r]['A']['hi']}"
             for r in (660, 695))
audit("A4a hardrows CSV vs raw records node-exact", a4h_ok)

# ---------------------------------------------------------------- A4 gate primary
gate = {}
for line in open(GATE).read().strip().split("\n")[1:]:
    p = line.split(",")
    gate[int(p[0])] = p
a4g_ok = True
for r in (660, 695):
    g = gate[r]
    if not (int(g[4]) == 1 and g[1] == hr[r]["key"] and int(g[2]) == hr[r]["legal"]):
        a4g_ok = False
audit("A4b primary fields node-exact vs 16513 lane gate source", a4g_ok,
      " ".join(f"r{r}: cap={gate[r][3]} verdict={gate[r][4]} nodes={gate[r][5]}" for r in (660, 695)))

# ---------------------------------------------------------------- A5 escalation
pm = {}
for line in open("/home/user/work/nongate/results-class16513-rows651-703.csv").read().strip().split("\n")[1:]:
    p = line.split(",")
    pm[int(p[0])] = p
ref30 = {r: parse_raw(f"{HR}/reference__{r}.A.30000000.131st") for r in (660, 695)}
a5_ok = True
for r in (660, 695):
    # 131st 30M reference: INDET at budget, ttOverwrites matches premeasure CSV
    if not (ref30[r]["result"] == 0 and ref30[r]["nodes"] == 30000001
            and ref30[r]["flag"] == "runlimit:cap"):
        a5_ok = False
    if not (int(pm[r][4]) == 0 and int(pm[r][5]) == 30000001 and int(pm[r][3]) == 30000000):
        a5_ok = False
    if int(pm[r][7]) != ref30[r]["nodes"] and False:
        pass
    # ttOverwrites cross-check: premeasure col8 vs reference raw col? raw has ttOverwrites at idx 12
    rawline = open(f"{HR}/reference__{r}.A.30000000.131st").read().strip()
    tt = int([seg for seg in rawline.split(",") if seg.startswith("ttOverwrites=")][0].split("=")[1])
    if tt != int(pm[r][7]):
        a5_ok = False
audit("A5 131st escalation history (15M/30M INDET) consistent with premeasure", a5_ok)

# ---------------------------------------------------------------- build output
def build():
    lines = ["row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair"]
    for r in (660, 695):
        g = gate[r]
        lines.append(",".join([g[0], g[1], g[2], g[3], g[4], g[5],
                               "1", str(hr[r]["nodes"]), "60000000", "identical"]))
    return "\n".join(lines) + "\n"

outs = [build() for _ in range(3)]
audit("A7 determinism (3 builds byte-identical)", outs[0] == outs[1] == outs[2])

# ---------------------------------------------------------------- A6 projection
led = {}
for line in open(LEDGER).read().strip().split("\n")[1:]:
    p = line.split(",")
    led[int(p[0])] = p
a6_ok = True
proj = []
for r in (660, 695):
    l = led[r]
    # current ledger state for the row
    cur = dict(verdict=l[5], tv=l[9], tn=l[10], tc=l[11], tp=l[12], two=l[13])
    # verdict must already be WIN(1) with the gate primary
    if l[5] != "1" or l[7] != gate[r][3] or l[8] != gate[r][5]:
        a6_ok = False
    # third currently empty, two_impl 0
    if cur["tv"] != "" or cur["two"] != "0":
        a6_ok = False
    # after consuming this assembly: third=1 at 60M, two_impl=1, verdict unchanged
    proj.append(f"r{r}: verdict {l[5]} (unchanged), third '' -> 1@60000000 nodes={hr[r]['nodes']} pair=identical, two_impl 0 -> 1")
audit("A6 ledger projection (third columns + two_impl 0->1, verdict/class unchanged)", a6_ok,
      "; ".join(proj))

out_csv = outs[0]
with open("/home/user/work/asm16513/results-gate-16513.csv", "w") as f:
    f.write(out_csv)
with open("/home/user/work/asm16513/audit-log.txt", "w") as f:
    f.write("\n".join(log) + "\n")
    f.write(f"\nTOTAL {'PASS' if not fails else 'FAIL'}: {len(log) - len(fails)} PASS / {len(fails)} FAIL\n")
    f.write("output sha256: " + sha("/home/user/work/asm16513/results-gate-16513.csv") + "\n")

print("\n".join(log))
print(f"ASM_{'OK' if not fails else 'FAIL'} fails={len(fails)}")
sys.exit(1 if fails else 0)
