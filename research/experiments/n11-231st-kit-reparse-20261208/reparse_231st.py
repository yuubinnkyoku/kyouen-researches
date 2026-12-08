#!/usr/bin/env python3
"""Independent re-derivation of the 231st host kit (class-23966 segment 2111-2165).
Written from scratch against the raw transcripts; shares no code with
assemble_lane23966.py. REPARSE_BAD counts every failed check."""
import re, sys, hashlib, json

KIT = sys.argv[1] if len(sys.argv) > 1 else "/home/user/kwork/231kit-reparse/kit"
fails = []
def bad(msg):
    fails.append(msg); print("FAIL:", msg)

# ---------- gate passes ----------
gate = {}  # row -> list of (cap, pass, fields)
with open(KIT + "/output/raw-gate-passes.txt.part1of2") as f1, open(KIT + "/output/raw-gate-passes.txt.part2of2") as f2:
    for line in f1.read().splitlines() + f2.read().splitlines():
        p = line.split(",")
        if len(p) >= 4 and p[3] == "replay":
            row, cap, ps = p[0], int(p[1]), p[2]
            gate.setdefault(row, []).append((cap, ps, p[3:]))

rows = [str(i) for i in range(2111, 2166)]
verdicts = {}  # row -> (cap, result, nodes)
for r in rows:
    ent = gate.get("r" + r, [])
    caps = {}
    for cap, ps, fields in ent:
        caps.setdefault(cap, []).append((ps, fields))
    # expect exactly one cap used, 4 passes
    if len(caps) != 1: bad(f"r{r}: expected 1 cap, got {sorted(caps)}")
    cap = sorted(caps)[0]
    passes = caps[cap]
    if len(passes) != 4: bad(f"r{r}: expected 4 passes @cap{cap}, got {len(passes)}")
    # node-exact: all fields except wall_s identical across passes
    norm = []
    for ps, fields in passes:
        # fields = ['replay', id, stones, legal, is_or, budget, result, nodes, wall_s, key_lo, key_hi]
        if len(fields) != 11: bad(f"r{r} {ps}: field count {len(fields)}")
        norm.append((ps, fields[:8] + fields[9:]))  # drop wall_s (index 8)
    tuples = set(tuple(n[1]) for n in norm)
    if len(tuples) != 1:
        bad(f"r{r}: gate passes not node-exact: {tuples}")
        continue
    t = norm[0][1]
    result, nodes = int(t[6]), int(t[7])
    if result not in (1, 2):
        bad(f"r{r}: unexpected gate result {result} @cap{cap}")
        continue
    verdicts[r] = (cap, result, nodes)

# ---------- third pairs ----------
third = {}
for line in open(KIT + "/output/raw-third.txt"):
    p = line.split(",")
    if len(p) >= 15 and p[3] == "third":
        third.setdefault(p[0], {})[p[2]] = p
for r in rows:
    ent = third.get("r" + r)
    if not ent or set(ent) != {"A", "B"}:
        bad(f"r{r}: third pair missing ({sorted(ent) if ent else None})"); continue
    a, b = ent["A"], ent["B"]
    # node-identity: all fields equal except impl (idx2) and wall_s (idx11)
    na, nb = a[:2] + a[3:11] + a[12:], b[:2] + b[3:11] + b[12:]
    if na != nb: bad(f"r{r}: third A/B not node-identical")
    if a[14] != "clean": bad(f"r{r}: third status {a[14]}")
    tres, tnodes = int(a[8]), int(a[9])
    gcap, gres, gnodes = verdicts[r]
    if int(a[1]) != gcap: bad(f"r{r}: third cap {a[1]} != gate cap {gcap}")
    if tres != gres: bad(f"r{r}: two-impl DISAGREE gate={gres} third={tres}")

# ---------- summary ----------
wins = sorted(int(r) for r in rows if verdicts.get(r, (0,0,0))[1] == 1)
losses = [r for r in rows if verdicts.get(r, (0,0,0))[1] == 2]
indef = [r for r in rows if r not in verdicts]
gsum = sum(v[2] for v in verdicts.values())
tsum = sum(int(third["r"+r]["A"][9]) for r in rows if "r"+r in third)
gmax = max(verdicts.values(), key=lambda v: v[2])
tmax = max((int(third["r"+r]["A"][9]), r) for r in rows if "r"+r in third) if False else max((int(third["r"+r]["A"][9]), int(r)) for r in rows if "r"+r in third)
print(f"rows={len(rows)} win={len(wins)} loss={len(losses)} indef={len(indef)}")
print(f"win_rows={wins}")
print(f"gate sum={gsum} max={gmax[2]} (r{[r for r,v in verdicts.items() if v[2]==gmax[2]][0]})")
print(f"third sum={tsum} max={tmax[0]} (r{tmax[1]})")
print(f"all-15M: {all(v[0]==15000000 for v in verdicts.values())}")

# ---------- README claims ----------
if wins != [2142]: bad(f"WIN list mismatch: {wins}")
if len(losses) != 54 or indef: bad(f"loss/indef mismatch: loss={len(losses)} indef={indef}")
if gsum != 260073338: bad(f"gate sum {gsum} != 260073338")
if gmax[2] != 9997338: bad(f"gate max {gmax[2]} != 9997338 (r2157 expected)")
if [r for r,v in verdicts.items() if v[2]==9997338] != ["2157"]: bad("gate max row != r2157")
if tsum != 301895094: bad(f"third sum {tsum} != 301895094")
if tmax[0] != 11725770: bad(f"third max {tmax[0]} != 11725770")

# WIN detail r2142
if verdicts.get("2142") != (15000000, 1, 8197596): bad(f"r2142 gate {verdicts.get('2142')} != WIN @8197596")
if int(third["r2142"]["A"][9]) != 9723098 or int(third["r2142"]["A"][8]) != 1: bad("r2142 third != WIN @9723098")

# dupkey anchors node-exact
anchors = {"2142": (1, 8197596, 1, 9723098),   # = r2054 (226th kit)
           "2153": (2, 3362084, 2, 3808677),   # = r961 (154th lane)
           "2161": (2, 4858468, 2, 5639817)}   # = r2108 (212th lane / 219th kit)
for r, (gr, gn, tr, tn) in anchors.items():
    gv = verdicts.get(r); tv = third.get("r" + r)
    if not gv or gv[1] != gr or gv[2] != gn: bad(f"r{r} gate anchor {gv} != ({gr},{gn})")
    if not tv or int(tv["A"][8]) != tr or int(tv["A"][9]) != tn: bad(f"r{r} third anchor mismatch")

# ---------- results CSV cross-check ----------
hdr = None; csvrows = {}
for i, line in enumerate(open(KIT + "/output/results-gate-23966.csv")):
    p = line.strip().split(",")
    if i == 0: hdr = p; continue
    csvrows[p[0]] = p
if hdr != ["row","key","legal","cap","verdict","nodes","third_verdict","third_nodes","third_cap","third_pair"]:
    bad(f"results CSV header: {hdr}")
if len(csvrows) != 55: bad(f"results CSV rows {len(csvrows)}")
for r in rows:
    c = csvrows.get(r)
    if not c: bad(f"r{r} missing from results CSV"); continue
    gcap, gres, gnodes = verdicts[r]
    if int(c[3]) != gcap or int(c[4]) != gres or int(c[5]) != gnodes:
        bad(f"r{r} CSV gate {c[3:6]} != rederived {(gcap,gres,gnodes)}")
    tv = third["r" + r]
    if int(c[6]) != int(tv["A"][8]) or int(c[7]) != int(tv["A"][9]) or int(c[8]) != gcap or c[9] != "identical":
        bad(f"r{r} CSV third mismatch")

# ---------- facts / queue / inputs ----------
facts = {}
for line in open(KIT + "/input/rows2111-2165-facts.txt"):
    p = line.strip().split(",")
    if len(p) >= 3: facts[p[0]] = (p[1], int(p[2]))
queue = [l.strip() for l in open(KIT + "/queue.txt") if l.strip()]
if queue != rows: bad("queue.txt != rows 2111..2165")
for r in rows:
    key, legal = facts[r]
    inp = open(KIT + f"/input/r{r}.input.csv").read().strip().split(",")
    # target,0,5,key_lo,key_hi,legal,...
    if inp[0] != "target" or inp[3] + ":" + inp[4] != key or int(inp[5]) != legal:
        bad(f"r{r} input CSV key/legal mismatch: {inp[:6]} vs {key},{legal}")
    c = csvrows[r]
    if c[1] != key or int(c[2]) != legal: bad(f"r{r} results CSV key/legal != facts")
    # gate replay key fields (key_lo,key_hi at fields 9,10 of norm) match
    gk = gate["r" + r][0][2]
    if gk[9] + ":" + gk[10] != key: bad(f"r{r} gate replay key {gk[9]}:{gk[10]} != {key}")
    tk = third["r" + r]["A"]
    if tk[12] + ":" + tk[13] != key: bad(f"r{r} third key mismatch")

# ---------- k18cal ----------
k18 = [l for l in open(KIT + "/output/raw-k18cal.txt")]
k18_gate = [l for l in k18 if ",pp" in l and ",replay," in l]
k18_third = [l for l in k18 if ",third,third," in l]
if len(k18_gate) != 2: bad(f"k18cal gate passes {len(k18_gate)} != 2")
for l in k18_gate:
    p = l.strip().split(",")
    if p[7:10] != ["0", "15000000", "2"] or p[10] != "2794769":
        bad(f"k18cal gate tuple {p[7:11]} != 0,15000000,2,2794769")
if len(k18_third) != 1: bad(f"k18cal third lines {len(k18_third)}")
p = k18_third[0].strip().split(",")
if p[3:11] != ["third","k18cal","5","88","88","2","3206199","1825665"]:
    bad(f"k18cal third prefix {p[:8]}")

print(f"\nREPARSE_BAD={len(fails)}")

# ---------- lane log consistency (appended checks) ----------
import collections
keys_f = {}
for line in open(KIT + "/input/rows2111-2165-facts.txt"):
    p = line.strip().split(",")
    if len(p) >= 3:
        if p[1] in keys_f: bad(f"dup key {p[1]} rows {keys_f[p[1]]},{p[0]}")
        keys_f[p[1]] = p[0]
print(f"unique keys: {len(keys_f)} of 55")
log = open(KIT + "/output/lane23966.log").read().splitlines()
starts = [l for l in log if "LANE23966_START" in l]
dones = [l for l in log if "LANE23966_DONE" in l]
print(f"START banners: {len(starts)} DONE banners: {len(dones)} SKIP lines: {sum(1 for l in log if ' SKIP ' in l)}")
if len(starts) != 7: bad(f"START banners {len(starts)} != 7")
if len(dones) != 1: bad(f"DONE banners {len(dones)}")
gate_done = collections.Counter(); third_done = collections.Counter()
for l in log:
    m = re.match(r"\d\d:\d\d:\d\d r(\d+) 15M 4/4", l)
    if m: gate_done[m.group(1)] += 1
    m = re.match(r"\d\d:\d\d:\d\d r(\d+) third pair", l)
    if m: third_done[m.group(1)] += 1
mg = [r for r, c in gate_done.items() if c > 1]
mt = [r for r, c in third_done.items() if c > 1]
if mg: bad(f"re-measured gate rows: {mg}")
if mt: bad(f"re-measured third rows: {mt}")
if set(gate_done) != set(rows): bad("gate completion set != 55 rows")
if set(third_done) != set(rows): bad("third completion set != 55 rows")
esc = [l for l in log if "30M" in l and "escalation" in l]
if esc: bad(f"unexpected 30M escalations: {esc}")
print(f"30M escalation lines: {len(esc)}")
print(f"FINAL_REPARSE_BAD={len(fails)}")
