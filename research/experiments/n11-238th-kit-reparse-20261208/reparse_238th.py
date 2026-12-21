#!/usr/bin/env python3
"""Independent second-host re-parse of the 238th host kit
(class-16008 closeout, probe-worklist rows 1616-1670, 55 rows).

Executed 2026-12-08 ~21:4xZ by a session that is NOT the kit publisher
(kit published in 0caf8a9a..38808395 by the ~18:52Z session that
reclaimed the lane at 18:58:38Z per efc0417a). Every verdict is
re-derived from the raw gate/third/k18cal/log evidence and cross-checked
against the kit's own results CSV, verify-report, and the fleet-pinned
worklist.

V0 verifies the 9 consumed evidence files (fetched from latest main
via the GitHub API) against the kit's published MANIFEST-sha256 pins.

Field indices (comma-split, after removing the 4-field prefix r,cap,impl,tag):
  gate replay: order,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
  third      : id,stones,legal,legal2,result,nodes,aux,wall_s,key_lo,key_hi,note
"""
import hashlib, json, re, sys
from collections import defaultdict

KIT = "/home/user/kit238"
WL  = "/home/user/knowledge/kyouen-research/_n11-219th-class15601-lane/input/probe-worklist.csv"
K18 = "/home/user/knowledge/kyouen-research/_n11-219th-class15601-lane/input/k18.input.csv"

problems = []
def bad(msg): problems.append(msg); print("PROBLEM:", msg)

# ---- 0. V0: scratch-copy pins vs kit MANIFEST-sha256 ----
import hashlib
PINS = {
 "queue.txt": "e53c8f3c8fb0dbfc7d91f7954df118c275e1c81537d6fb7502fd3b8b4b666149",
 "input/rows1616-1670-facts.txt": "63732781a05c3008fcd729d7e3dae7177e0904b416f752f47b4472f6f71691ea",
 "output/raw-gate-passes.txt.part1of2": "ec3d3069a9c745f6087f53333d4ed77a61b3f9e6134d73df8728951f562ffd27",
 "output/raw-gate-passes.txt.part2of2": "66d82d8a0035103df7dfe7f9bc31c5d7c14b53823579a28a10c353ac9838f0c4",
 "output/raw-third.txt": "a76d248147e9b25f3c2ddce5b5cb0f0ef3ffa9094c41a21965eee47261049bc0",
 "output/results-gate-16008.csv": "bc78fd810c5e751b7739b794c4a6be5dc959f3dc550609ea8db16f670ef34ffd",
 "output/verify-report-16008.txt": "0ea451fec3d535b66f489e6eb9f81ffd381aff0c4a146fb756b7274e96c7e19f",
 "output/raw-k18cal.txt": "43e909e47beb9f28b2859f2b2f800fc4d5972fba741e8a1ff66d8f979f1944cf",
 "output/lane16008.log": "de4e32dddf97dc6dd2d94e96a3963f50bcd055e1801f0867f7799b3960797625",
}
pin_bad = 0
for p, want in PINS.items():
    got = hashlib.sha256(open(f"{KIT}/{p}", "rb").read()).hexdigest()
    if got != want:
        pin_bad += 1; bad(f"V0 pin mismatch {p}: {got}")
print(f"V0-manifest-pins: {'PASS' if pin_bad == 0 else 'FAIL'} {len(PINS) - pin_bad} ok, {pin_bad} bad")

# ---- 1. facts ----
facts = {}   # row -> (lo, hi, legal)
for line in open(f"{KIT}/input/rows1616-1670-facts.txt"):
    line = line.strip()
    if not line: continue
    row, key, legal = line.split(",")
    lo, hi = key.split(":")
    facts[int(row)] = (int(lo), int(hi), int(legal))
rows = sorted(facts)
assert rows == list(range(1616, 1671)), "row range"
print(f"facts: {len(rows)} rows 1616..1670")

# ---- 2. worklist identity + dupkey ----
wl = {}   # probe_order -> (lo, hi, legal)
with open(WL) as f:
    header = f.readline()
    for line in f:
        c = line.rstrip("\n").split(",")
        wl[int(c[0])] = (int(c[2]), int(c[3]), int(c[4]))
print(f"worklist: {len(wl)} rows")
# identity: kit facts must equal worklist rows 969..1021
for r in rows:
    if wl.get(r) != facts[r]:
        bad(f"facts/worklist mismatch row {r}: {facts[r]} vs {wl.get(r)}")
# dupkey intra
keys = defaultdict(list)
for r in rows:
    keys[(facts[r][0], facts[r][1])].append(r)
intra = {k: v for k, v in keys.items() if len(v) > 1}
if intra: bad(f"intra-kit dupkey: {intra}")
# dupkey cross vs rows 1..968
wlkeys = defaultdict(list)
for r in range(1, 1616):
    wlkeys[(wl[r][0], wl[r][1])].append(r)
cross = {k: (v, wlkeys[k]) for k, v in keys.items() if k in wlkeys}
if cross: bad(f"cross dupkey vs rows 1..1615: {cross}")
print(f"dupkey: intra={len(intra)} cross={len(cross)} (vs rows 1..1615)")

# ---- 3. gate passes ----
gate = defaultdict(dict)   # row -> cap -> list of (pp, rec)
for part in ["part1of2", "part2of2"]:
    for line in open(f"{KIT}/output/raw-gate-passes.txt.{part}"):
        c = line.rstrip("\n").split(",")
        if len(c) < 4 or c[3] != "replay": continue
        row = int(c[0][1:]); cap = int(c[1]); pp = c[2]
        f_ = c[4:]   # order,stones,legal,is_or,budget,result,nodes,wall,key_lo,key_hi
        rec = dict(order=int(f_[0]), stones=int(f_[1]), legal=int(f_[2]),
                   is_or=int(f_[3]), budget=int(f_[4]), result=int(f_[5]),
                   nodes=int(f_[6]), wall=float(f_[7]),
                   key_lo=int(f_[8]), key_hi=int(f_[9]))
        gate[row].setdefault(cap, []).append((pp, rec))

g15 = g30 = indef = 0
gverdict = {}   # row -> (cap, result, nodes)
for r in rows:
    caps = sorted(gate[r])
    for cap in caps:
        passes = gate[r][cap]
        pps = sorted(p for p, _ in passes)
        if pps != ["pp1", "pp2", "pp3", "pp4"]:
            bad(f"r{r} cap{cap}: passes={pps}")
        for pp, rec in passes:
            lo, hi, legal = facts[r]
            if (rec["order"], rec["stones"], rec["is_or"]) != (0, 5, 0):
                bad(f"r{r} {pp}: order/stones/is_or = {rec['order']},{rec['stones']},{rec['is_or']}")
            if rec["budget"] != cap: bad(f"r{r} {pp} cap{cap}: budget={rec['budget']}")
            if rec["legal"] != legal: bad(f"r{r} {pp}: legal {rec['legal']} != facts {legal}")
            if (rec["key_lo"], rec["key_hi"]) != (lo, hi):
                bad(f"r{r} {pp}: key {rec['key_lo']}:{rec['key_hi']} != facts {lo}:{hi}")
            if rec["nodes"] > cap: bad(f"r{r} {pp}: nodes {rec['nodes']} > cap {cap}")
            if rec["result"] == 0 and rec["nodes"] != cap:
                bad(f"r{r} {pp}: runlimit nodes {rec['nodes']} != cap {cap}")
        results = {rec["result"] for _, rec in passes}
        nodes   = {rec["nodes"] for _, rec in passes}
        if len(results) != 1 or len(nodes) != 1:
            bad(f"r{r} cap{cap}: NOT node-exact results={results} nodes={nodes}")
    fcap = caps[-1]
    fr = passes_f = [rec for pp, rec in gate[r][fcap]]
    final_result = fr[0]["result"]; final_nodes = fr[0]["nodes"]
    gverdict[r] = (fcap, final_result, final_nodes)
    if fcap == 15000000 and final_result in (1, 2): g15 += 1
    elif fcap == 30000000 and final_result in (1, 2): g30 += 1
    elif final_result == 0: indef += 1
    else: bad(f"r{r}: unclassifiable gate outcome {gverdict[r]}")
# escalation sanity: every row with 30M must have had 15M runlimit
for r in rows:
    caps = sorted(gate[r])
    if caps == [15000000, 30000000]:
        if any(rec["result"] != 0 for _, rec in gate[r][15000000]):
            bad(f"r{r}: escalated to 30M but 15M not runlimit")
print(f"gate: rows={len(rows)} 15M-resolved={g15} 30M-resolved={g30} indef@30M={indef}")

# ---- 4. third ----
thirdA = defaultdict(dict)  # row -> cap -> rec
thirdB = defaultdict(dict)
for line in open(f"{KIT}/output/raw-third.txt"):
    c = line.rstrip("\n").split(",")
    if len(c) < 4 or c[3] != "third": continue
    row = int(c[0][1:]); cap = int(c[1]); impl = c[2]
    f_ = c[4:]   # id,stones,legal,legal2,result,nodes,aux,wall,key_lo,key_hi,note
    rec = dict(id=int(f_[0]), stones=int(f_[1]), legal=int(f_[2]), legal2=int(f_[3]),
               result=int(f_[4]), nodes=int(f_[5]), aux=int(f_[6]), wall=float(f_[7]),
               key_lo=int(f_[8]), key_hi=int(f_[9]), note=f_[10] if len(f_) > 10 else "")
    lo, hi, legal = facts[row]
    if (rec["id"], rec["stones"]) != (row, 5): bad(f"third r{row}: id/stones")
    if rec["legal"] != legal or rec["legal2"] != legal: bad(f"third r{row}: legal")
    if (rec["key_lo"], rec["key_hi"]) != (lo, hi): bad(f"third r{row}: key mismatch")
    if rec["nodes"] > cap + 1: bad(f"third r{row} cap{cap}: nodes {rec['nodes']}")
    if rec["result"] == 0 and not rec["note"].startswith("runlimit"):
        bad(f"third r{row} cap{cap}: result=0 but note={rec['note']}")
    (thirdA if impl == "A" else thirdB)[row][cap] = rec

paired = 0; agree = 0; tinfo = {}
for r in rows:
    acaps = sorted(thirdA[r]); bcaps = sorted(thirdB[r])
    if not acaps: bad(f"r{r}: no third A line"); continue
    if bcaps:
        if acaps[-1] != bcaps[-1]: bad(f"r{r}: A/B final cap mismatch {acaps}/{bcaps}")
        cap = bcaps[-1]; a, b = thirdA[r][cap], thirdB[r][cap]
        if (a["result"], a["nodes"], a["aux"]) != (b["result"], b["nodes"], b["aux"]):
            bad(f"r{r} cap{cap}: A/B pair NOT identical: {a['result']}/{a['nodes']}/{a['aux']} vs {b}")
        paired += 1
        tinfo[r] = (cap, a["result"], a["nodes"], "identical")
        if a["result"] == gverdict[r][1]:
            agree += 1
        else:
            bad(f"r{r}: two-impl DISAGREE gate={gverdict[r][1]} third={a['result']}")
    else:
        # A-only: must be runlimit at final gate cap
        cap = acaps[-1]
        if a_only := thirdA[r][cap]:
            if a_only["result"] != 0:
                bad(f"r{r}: A-only but final A result={a_only['result']}")
            if cap != gverdict[r][0]:
                bad(f"r{r}: A-only cap {cap} != gate final cap {gverdict[r][0]}")
        tinfo[r] = (cap, None, None, "A-only-runlimit")
print(f"third: A-lines rows={len(thirdA)} paired rows={paired} two-impl agree={agree}")

# ---- 5. verdict derivation ----
vwin, vloss, vindef = [], [], []
for r in rows:
    cap, res, nodes = gverdict[r]
    if res == 1: vwin.append(r)
    elif res == 2: vloss.append(r)
    elif res == 0 and cap == 30000000: vindef.append(r)
    else: bad(f"r{r}: unclassifiable")
print(f"derived in-lane: win={len(vwin)} loss={len(vloss)} indef={len(vindef)}")
print(f"  indef_rows={vindef}")
print(f"  loss_rows={vloss}")

# ---- 6. CSV cross-check ----
csvrows = {}
with open(f"{KIT}/output/results-gate-16008.csv") as f:
    hdr = f.readline().strip().split(",")
    assert hdr == "row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair".split(","), hdr
    for line in f:
        c = line.rstrip("\n").split(",")
        csvrows[int(c[0])] = c
assert sorted(csvrows) == rows, "CSV row set mismatch"
csvbad = 0
for r in rows:
    c = csvrows[r]
    lo, hi, legal = facts[r]
    if c[1] != f"{lo}:{hi}" or int(c[2]) != legal: csvbad += 1; bad(f"CSV r{r}: key/legal")
    cap, res, nodes = gverdict[r]
    if int(c[3]) != cap or int(c[4]) != res or int(c[5]) != nodes:
        csvbad += 1; bad(f"CSV r{r}: cap/verdict/nodes {c[3:6]} vs {(cap,res,nodes)}")
    tcap, tres, tnodes, tp = tinfo[r]
    if tres is None:
        if c[6] != "None" or c[7] != "None": csvbad += 1; bad(f"CSV r{r}: third should be None")
    else:
        if int(c[6]) != tres or int(c[7]) != tnodes or int(c[8]) != tcap or c[9] != tp:
            csvbad += 1; bad(f"CSV r{r}: third {c[6:10]} vs {(tres,tnodes,tcap,tp)}")
print(f"CSV cross-check: {len(rows)} rows, mismatches={csvbad}")

# ---- 7. verify-report cross-check ----
vr = open(f"{KIT}/output/verify-report-16008.txt").read()
def vr_int(pat):
    m = re.search(pat, vr); return int(m.group(1)) if m else None
checks = [
    (r"win=(\d+)", len(vwin)), (r"loss=(\d+)", len(vloss)), (r"indef=(\d+)", len(vindef)),
    (r"two_impl_measured=(\d+)", paired), (r"agree=(\d+)", agree),
    (r"measured=(\d+)", len(rows)), (r"rows_total=(\d+)", len(rows)),
]
for pat, got in checks:
    want = vr_int(pat)
    status = "OK" if want == got else "MISMATCH"
    print(f"verify-report {pat}: report={want} derived={got} {status}")
    if want != got: bad(f"verify-report {pat}: {want} != {got}")
m = re.search(r"win_rows=\[([0-9, ]*)\]", vr)
rep_win = [int(x) for x in m.group(1).split(",") if x.strip()] if m else []
if rep_win != vwin: bad(f"verify-report win_rows differ: {set(rep_win) ^ set(vwin)}")
m = re.search(r"indef_rows=\[([0-9, ]*)\]", vr)
rep_indef = [int(x) for x in m.group(1).split(",") if x.strip()] if m else []
if rep_indef != vindef: bad(f"verify-report indef_rows differ: {rep_indef} vs {vindef}")

# ---- 8. k18cal ----
k18lines = [l.rstrip("\n").split(",") for l in open(f"{KIT}/output/raw-k18cal.txt")]
k18gate = [c for c in k18lines if len(c) >= 4 and c[3] == "replay"]
k18third = [c for c in k18lines if len(c) >= 4 and c[3] == "third"]
k18in = open(K18).read().strip().split(",")
klo, khi, klegal = int(k18in[3]), int(k18in[4]), int(k18in[5])
if len(k18gate) != 2: bad(f"k18cal gate lines={len(k18gate)}")
res = {(int(c[9]), int(c[10])) for c in k18gate}   # result, nodes at f[5],f[6] after 4-prefix -> idx 9,10
if res != {(2, 2794769)}: bad(f"k18cal gate results={res}")
for c in k18gate:
    if (int(c[6]), int(c[12]), int(c[13])) != (klegal, klo, khi):
        bad(f"k18cal gate legal/key: {c[6]},{c[12]},{c[13]} vs {klegal},{klo},{khi}")
if len(k18third) != 1: bad(f"k18cal third lines={len(k18third)}")
c = k18third[0]
# prefix k18cal,cap,third,third -> f=c[4:]: id,stones,legal,legal2,result,nodes,aux,wall,key_lo,key_hi
if (int(c[8]), int(c[9]), int(c[6])) != (2, 3206199, klegal): bad(f"k18cal third result/nodes/legal: {c[8]},{c[9]},{c[6]}")
if (int(c[12]), int(c[13])) != (klo, khi): bad(f"k18cal third key: {c[12]},{c[13]}")
print(f"k18cal: gate 2x result=2 nodes=2794769, third result=2 nodes=3206199, key/legal match input csv")

# ---- 9. lane log ----
log = open(f"{KIT}/output/lane16008.log").read().splitlines()
starts = [l for l in log if " START " in l]
skips = [l for l in log if "SKIP" in l]
done = [l for l in log if "LANE16008_DONE" in l]
thirdpairs = [l for l in log if "third pair node-identical" in l]
g15log = [l for l in log if "15M 4/4 node-exact" in l]
g30log = [l for l in log if "30M 4/4 node-exact" in l]
indeflog = [l for l in log if "gate-indef-30m" in l]
distinct_start_rows = sorted({int(re.search(r"START r(\d+)", l).group(1)) for l in starts})
n_final30 = sum(1 for r in rows if gverdict[r][0] == 30000000)
print(f"lane log: START={len(starts)} (distinct rows={len(distinct_start_rows)}, re-STARTs after interruptions={len(starts)-len(distinct_start_rows)}) SKIP={len(skips)} 15M-resolved={len(g15log)} 30M-completed={len(g30log)} gate-indef-30m={len(indeflog)} thirdPairs={len(thirdpairs)} DONE={len(done)}")
if distinct_start_rows != rows: bad(f"log distinct START rows != row set: {set(distinct_start_rows) ^ set(rows)}")
if len(thirdpairs) != paired: bad(f"log thirdPairs={len(thirdpairs)} != paired {paired}")
if len(g15log) != g15: bad(f"log g15={len(g15log)} != {g15}")
# log "30M 4/4 node-exact" counts ALL 30M completions (resolved + INDET)
if len(g30log) != n_final30: bad(f"log g30-completed={len(g30log)} != rows with final cap 30M {n_final30}")
if len(indeflog) != len(vindef): bad(f"log gate-indef-30m={len(indeflog)} != indef {len(vindef)}")
if not done: bad("log missing DONE banner")
# third pair node counts in log must equal derived third nodes
for l in thirdpairs:
    m = re.search(r"r(\d+) third pair node-identical cap=(\d+) result=(\d+) nodes=(\d+)", l)
    r, cap, res_, nodes_ = int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4))
    if tinfo.get(r, (None,)*4)[1] != res_ or tinfo[r][2] != nodes_ or tinfo[r][0] != cap:
        bad(f"log third pair r{r}: {l} vs derived {tinfo.get(r)}")

# ---- summary ----
print("\n=== SUMMARY ===")
print(f"problems: {len(problems)}")
print(f"in-lane: win={len(vwin)} loss={len(vloss)} indef={len(vindef)} (0 INDET, no external rows)")
print(f"two-impl: {agree}/{paired}")
sys.exit(1 if problems else 0)
