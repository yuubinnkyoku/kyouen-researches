#!/usr/bin/env python3
"""Independent re-parse of the 231st host kit (class-23966 segment 2111-2165).
Second-host verification: independent parser, no code shared with the kit assembler."""
import hashlib, sys, csv

KIT = "/home/user/knowledge/kyouen-research/_231kit-reparse-20261208/231kit"
BAD = []
def bad(msg): BAD.append(msg)

# 1. raw-gate-passes concatenation sha256
p1 = open(f"{KIT}/output/raw-gate-passes.txt.part1of2","rb").read()
p2 = open(f"{KIT}/output/raw-gate-passes.txt.part2of2","rb").read()
cat_sha = hashlib.sha256(p1+p2).hexdigest()
print("concat sha256:", cat_sha)
if not cat_sha.startswith("327a4578cfeb4b77"): bad(f"concat sha {cat_sha}")

# 2. gate passes. line: rROW,CAP,ppN,replay,id,stones,legal,is_or,budget,result,nodes,wall_s,klo,khi
gate = {}; done_markers = {}
for line in (p1+p2).decode().splitlines():
    f = line.split(",")
    if len(f) < 4: continue
    if f[3] == "replay":
        # node-exact comparison fields: everything except pp tag and wall_s
        key = (f[1], f[4], f[5], f[6], f[7], f[8], f[9], f[10], f[12], f[13])
        gate.setdefault(f[0][1:], {})[f[2]] = key
    elif f[3].startswith("# replay_done"):
        done_markers.setdefault(f[0][1:], set()).add(f[2])

ROWS = list(range(2111, 2166))
gate_verdict = {}; gate_nodes = {}; gate_cap = {}
for r in ROWS:
    rs = str(r)
    passes = gate.get(rs, {})
    if set(passes.keys()) != {"pp1","pp2","pp3","pp4"}:
        bad(f"r{rs}: gate passes found {sorted(passes.keys())}"); continue
    if done_markers.get(rs, set()) != {"pp1","pp2","pp3","pp4"}:
        bad(f"r{rs}: replay_done markers {done_markers.get(rs)}")
    vals = set(passes.values())
    if len(vals) != 1:
        bad(f"r{rs}: gate passes NOT node-exact: {vals}")
    v = passes["pp1"]
    # v = cap,id,stones,legal,is_or,budget,result,nodes,klo,khi
    cap, rid, stones, legal, is_or, budget, result, nodes, klo, khi = v
    if int(budget) != 15000000: bad(f"r{rs}: gate budget {budget} != 15M")
    gate_verdict[r] = int(result); gate_nodes[r] = int(nodes); gate_cap[r] = int(cap)

# 3. third pairs. line: rROW,CAP,SIDE,third,id,stones,legal,legal2,result,nodes,X,wall_s,klo,khi,clean,...
third = {}
for line in open(f"{KIT}/output/raw-third.txt"):
    f = line.strip().split(",")
    if len(f) < 15 or f[3] != "third": continue
    # compare everything except wall_s (f[11])
    payload = (f[1],) + tuple(f[4:11]) + tuple(f[12:])
    third.setdefault(int(f[0][1:]), {})[f[2]] = payload

third_verdict = {}; third_nodes = {}; third_cap = {}; third_pair = {}
for r in ROWS:
    t = third.get(r, {})
    if set(t.keys()) != {"A","B"}:
        bad(f"r{r}: third sides {sorted(t.keys())} != A,B"); continue
    if t["A"] != t["B"]:
        bad(f"r{r}: third A/B NOT pair-identical (excl wall_s)")
        third_pair[r] = "DIFFER"
    else:
        third_pair[r] = "identical"
    # payload = (cap, id, stones, legal, legal2, result, nodes, X, klo, khi, clean, ...)
    cap = int(t["A"][0]); result = t["A"][5]; nodes = t["A"][6]
    third_verdict[r] = int(result); third_nodes[r] = int(nodes); third_cap[r] = cap

# 4. cross-check vs published results CSV
csv_rows = {}
with open(f"{KIT}/output/results-gate-23966.csv") as fh:
    for row in csv.DictReader(fh): csv_rows[int(row["row"])] = row
if sorted(csv_rows.keys()) != ROWS: bad(f"CSV row set mismatch ({len(csv_rows)} rows)")
for r in ROWS:
    c = csv_rows.get(r)
    if not c: bad(f"r{r}: no CSV row"); continue
    if int(c["verdict"]) != gate_verdict.get(r): bad(f"r{r}: CSV verdict {c['verdict']} != raw {gate_verdict.get(r)}")
    if int(c["nodes"]) != gate_nodes.get(r): bad(f"r{r}: CSV nodes {c['nodes']} != raw {gate_nodes.get(r)}")
    if int(c["cap"]) != gate_cap.get(r): bad(f"r{r}: CSV cap mismatch")
    if int(c["third_verdict"]) != third_verdict.get(r): bad(f"r{r}: CSV third_verdict mismatch")
    if int(c["third_nodes"]) != third_nodes.get(r): bad(f"r{r}: CSV third_nodes mismatch")
    if c["third_pair"] != third_pair.get(r): bad(f"r{r}: CSV third_pair mismatch")
    if int(c["third_cap"]) != third_cap.get(r): bad(f"r{r}: CSV third_cap mismatch")

# 5. aggregates vs README claims
wins = [r for r in ROWS if gate_verdict.get(r) == 1]
losses = [r for r in ROWS if gate_verdict.get(r) == 2]
indef = [r for r in ROWS if gate_verdict.get(r) not in (1,2)]
print(f"rows=55 win={len(wins)}{wins} loss={len(losses)} indef={len(indef)}")
if wins != [2142]: bad(f"WIN rows {wins} != [2142]")
if len(losses) != 54: bad(f"LOSS count {len(losses)} != 54")
if indef: bad(f"INDET rows {indef}")
agree = [r for r in ROWS if gate_verdict.get(r) == third_verdict.get(r)]
print(f"two_impl agree {len(agree)}/55")
if len(agree) != 55: bad(f"two-impl agreement {len(agree)} != 55")
gsum = sum(gate_nodes.get(r,0) for r in ROWS)
tsum = sum(third_nodes.get(r,0) for r in ROWS)
gmax = max(ROWS, key=lambda r: gate_nodes.get(r,0)); tmax = max(ROWS, key=lambda r: third_nodes.get(r,0))
print(f"gate sum={gsum} max={gate_nodes[gmax]}@r{gmax}; third sum={tsum} max={third_nodes[tmax]}@r{tmax}")
if gsum != 260073338: bad(f"gate node sum {gsum} != 260073338")
if gate_nodes[gmax] != 9997338 or gmax != 2157: bad(f"gate max {gate_nodes[gmax]}@r{gmax} != 9997338@r2157")
if tsum != 301895094: bad(f"third node sum {tsum} != 301895094")
if third_nodes[tmax] != 11725770: bad(f"third max {third_nodes[tmax]}@r{tmax} != 11725770")
if any(gate_cap.get(r) != 15000000 for r in ROWS): bad("not all gate caps 15M")
if any(third_cap.get(r) != 15000000 for r in ROWS): bad("not all third caps 15M")

# 6. keys vs input CSVs
for r in ROWS:
    inp = open(f"{KIT}/input/r{r}.input.csv").read().strip()
    c = csv_rows.get(r)
    if c:
        klo, _, khi = c["key"].partition(":")
        if klo not in inp or khi not in inp: bad(f"r{r}: key {c['key']} not in input csv")
        # legal from raw vs csv
        if int(c["legal"]) < 92 or int(c["legal"]) > 110: bad(f"r{r}: legal {c['legal']} outside 92..110")

# 7. k18cal pins
k18 = open(f"{KIT}/output/raw-k18cal.txt").read()
if k18.count("88,0,15000000,2,2794769") < 2: bad("k18cal gate pin not x2")
if "third,k18cal,5,88,88,2,3206199,1825665" not in k18: bad("k18cal third prefix pin missing")

# 8. queue.txt
q = [l.strip() for l in open(f"{KIT}/queue.txt") if l.strip()]
if len(q) != 55: bad(f"queue.txt {len(q)} rows != 55")

# 9. WIN detail claim: r2142 gate 15M WIN @8,197,596 + third pair-identical WIN @9,723,098
if gate_verdict.get(2142) != 1 or gate_nodes.get(2142) != 8197596: bad("r2142 WIN detail gate mismatch")
if third_verdict.get(2142) != 1 or third_nodes.get(2142) != 9723098: bad("r2142 WIN detail third mismatch")
if third_pair.get(2142) != "identical": bad("r2142 third not pair-identical")

print()
print(f"REPARSE_BAD={len(BAD)}")
for b in BAD: print("BAD:", b)
sys.exit(1 if BAD else 0)
