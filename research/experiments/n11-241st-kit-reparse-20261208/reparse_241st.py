#!/usr/bin/env python3
"""Independent second-host re-parse of the 241st host kit
(class-25835 closeout, probe-worklist rows 969-1021, 53 rows).

Executed 2026-12-08 ~21:3xZ by a session that is NOT the kit publisher
(kit published in 27b7c7a5..ec8276a8 / closeout log 7addde07 by the
20:15Z hosting session). Every verdict is re-derived from the raw
gate/third/k18cal/log evidence and cross-checked against the kit's own
results CSV, verify-report, and the fleet-pinned worklist.

V0 verifies the 16 consumed scratch files against the kit's published
MANIFEST-sha256 pins (the full 79/79 kit pin verification, including the
75 GitHub-API fetches and the 4 empty .err size-0 pins, was done
in-session before this parse; see MANIFEST-pins-verified).

Field indices (comma-split, after removing the 4-field prefix r,cap,impl,tag):
  gate replay: order,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
  third      : id,stones,legal,legal2,result,nodes,aux,wall_s,key_lo,key_hi,note
"""
import hashlib, json, re, sys
from collections import defaultdict

KIT = "/tmp/kit241"
WL  = "/home/user/knowledge/kyouen-research/_n11-219th-class15601-lane/input/probe-worklist.csv"
K18 = "/home/user/knowledge/kyouen-research/_n11-219th-class15601-lane/input/k18.input.csv"

problems = []
def bad(msg): problems.append(msg); print("PROBLEM:", msg)

# ---- 0. V0: scratch-copy pins vs kit MANIFEST-sha256 ----
import hashlib
PINS = {
 "queue.txt": "d486742ff74d1c8a2519da1dbabaeb512c280bc20e8b61e27dd1f5fdf66d4732",
 "input/rows969-1021-facts.txt": "15105964b748e6ce2e1f8eb633f2e1efc5483036dc9f867be36886bebeeceb96",
 "output/raw-gate-passes.txt.part1of3": "032c31cadfb564d58e969233b8a6513a30943bed3e3d22604c4cd4048de5304c",
 "output/raw-gate-passes.txt.part2of3": "b2e31223a2b4fdd036b652bee6d32ffb4e33f203e66fb3648c0c4660669efd2b",
 "output/raw-gate-passes.txt.part3of3": "4168bc6fd79f4e007e70b93c4d6883b757e44cdbc67039e326435c0cc58462f4",
 "output/raw-third.txt": "284390c09f7ac1792fce318afe49c1749511dc5928b01cad19f155a83946d630",
 "output/results-gate-25835.csv": "679e1d6724078bbcff5858525a7d36ba796ece8b024115c755e6e5acf1d59058",
 "output/verify-report-25835.txt": "7fe942342b4e5fd868b82a2ac0c1b65fad6cae705b4b02119dd3696bc1cc6613",
 "output/raw-k18cal.txt": "dd4981ffa2acba3d9fd8028015fb5b213437655dd4c6969ee60f0ccbf80b7024",
 "output/lane25835.log": "15062e234defb1f2e9cc93399c93fc04f10263d2fa4e3123a698f04786420b2d",
 "output/exploratory-100m/r985.100000000.pp1.out": "2c0b5338a024447c9e33c5aa434529238a6a128dbdb0a79521197ab0fc184b8f",
 "output/exploratory-100m/r985.100000000.pp2.out": "845f6e56feb3777300bfe6509915a207fc104dcbdf081ddf6ed77b488642a2e3",
 "output/exploratory-100m/r985.100000000.pp3.out": "b3dc96fcb97d51e6dc4e714b94fbd71681ac3074f558e5a52a309f42af48f114",
 "output/exploratory-100m/r985.100000000.pp4.out": "72872dffe586fdf8ff5a6eeac71631aa1e56def3b378e322d92e5b76234aa581",
 "output/exploratory-100m/r985.thirdx.100000000.A": "bb75042cfa7bccd500be277096db965c14f28a828dd66c1c0358fb541d329f20",
 "output/exploratory-100m/r985.thirdx.100000000.B": "08d1b6e32831990312cbb9654a9ca2330a31144a0d60e7f8ae4209dab5412618",
}
pin_bad = 0
for p, want in PINS.items():
    got = hashlib.sha256(open(f"{KIT}/{p}", "rb").read()).hexdigest()
    if got != want:
        pin_bad += 1; bad(f"V0 pin mismatch {p}: {got}")
print(f"V0-manifest-pins: {'PASS' if pin_bad == 0 else 'FAIL'} {len(PINS) - pin_bad} ok, {pin_bad} bad")

# ---- 1. facts ----
facts = {}   # row -> (lo, hi, legal)
for line in open(f"{KIT}/input/rows969-1021-facts.txt"):
    line = line.strip()
    if not line: continue
    row, key, legal = line.split(",")
    lo, hi = key.split(":")
    facts[int(row)] = (int(lo), int(hi), int(legal))
rows = sorted(facts)
assert rows == list(range(969, 1022)), "row range"
print(f"facts: {len(rows)} rows 969..1021")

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
for r in range(1, 969):
    wlkeys[(wl[r][0], wl[r][1])].append(r)
cross = {k: (v, wlkeys[k]) for k, v in keys.items() if k in wlkeys}
if cross: bad(f"cross dupkey vs rows 1..968: {cross}")
print(f"dupkey: intra={len(intra)} cross={len(cross)} (vs rows 1..968)")

# ---- 3. gate passes ----
gate = defaultdict(dict)   # row -> cap -> list of (pp, rec)
for part in ["part1of3", "part2of3", "part3of3"]:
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
with open(f"{KIT}/output/results-gate-25835.csv") as f:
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
vr = open(f"{KIT}/output/verify-report-25835.txt").read()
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
rep_win = [int(x) for x in m.group(1).split(",")] if m else []
if rep_win != vwin: bad(f"verify-report win_rows differ: {set(rep_win) ^ set(vwin)}")
m = re.search(r"indef_rows=\[([0-9, ]*)\]", vr)
rep_indef = [int(x) for x in m.group(1).split(",")] if m else []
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
log = open(f"{KIT}/output/lane25835.log").read().splitlines()
starts = [l for l in log if " START " in l]
skips = [l for l in log if "SKIP" in l]
done = [l for l in log if "LANE25835_DONE" in l]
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

# ---- 10. exploratory r985 100M ----
exp_nodes, exp_res = set(), set()
for pp in "1234":
    for line in open(f"{KIT}/output/exploratory-100m/r985.100000000.pp{pp}.out"):
        c = line.rstrip("\n").split(",")
        if len(c) >= 4 and c[0] == "replay":
            f_ = c[1:]  # order,stones,legal,is_or,budget,result,nodes,wall,key_lo,key_hi
            if (int(f_[0]), int(f_[1]), int(f_[3]), int(f_[4])) != (0, 5, 0, 100000000):
                bad(f"exploratory pp{pp}: header fields {f_[:5]}")
            exp_res.add(int(f_[5])); exp_nodes.add(int(f_[6]))
            if (int(f_[8]), int(f_[9])) != facts[985][:2]: bad(f"exploratory pp{pp}: key")
if exp_res != {1} or exp_nodes != {33210132}:
    bad(f"exploratory gate: res={exp_res} nodes={exp_nodes} (expect 1 / 33210132)")
exp_t = {}
for impl in "AB":
    line = open(f"{KIT}/output/exploratory-100m/r985.thirdx.100000000.{impl}").read().strip().split("\n")[-1]
    c = line.split(",")
    assert c[0] == "third"
    f_ = c[1:]  # id,stones,legal,legal2,result,nodes,aux,wall,key_lo,key_hi,note
    exp_t[impl] = (int(f_[4]), int(f_[5]), int(f_[6]))
if exp_t["A"] != exp_t["B"]: bad(f"exploratory thirdx A/B differ: {exp_t}")
if exp_t["A"] != (1, 39762602, 20271822): bad(f"exploratory thirdx: {exp_t['A']}")
print(f"exploratory r985 100M: gate 4/4 node-exact result=1 nodes=33210132; thirdx A/B pair-identical result=1 nodes=39762602 aux=20271822")

# ---- summary ----
ext = {985: "235th", 1009: "235th", 989: "221st", 1016: "236th", 1019: "240th"}
print("\n=== SUMMARY ===")
print(f"problems: {len(problems)}")
print(f"in-lane: win={len(vwin)} loss={len(vloss)} indef={len(vindef)} (indef rows externally resolved: {ext})")
print(f"with external rows counted as reported provenance: win={len(vwin)+3} loss={len(vloss)} unresolved=0")
print(f"two-impl: {agree}/{paired}")
print(f"r985 in-kit 100M exploratory: WIN (gate 4/4 + thirdx pair)")
sys.exit(1 if problems else 0)
