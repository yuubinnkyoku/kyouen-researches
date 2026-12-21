#!/usr/bin/env python3
"""reparse_34197_closeout.py -- second-host re-parse of the 34197 closeout
preverify kit (research/experiments/n11-34197-closeout-preverify-0625z-20261209,
commit 6da67675, owner session 06:0xZ Dec-9).

Independent implementation (does NOT import or reuse preverify_34197.py).
Every substantive claim of the kit is re-derived from primary materials on
this mount (lane raws, pinned worklist, lane log, 162nd class-34263 lane
raws for the r3058==r1175 cross-lane dup claim). Kit files were fetched
from the GitHub API by this session and pinned by sha256; the pins are
re-verified here (Q1) so the compared kit text is the published one.

Checks (exit 0 iff REPARSE_BAD == 0):
  Q1  kit transport pins (5 files, sha256, API-fetched copies)
  Q2  pinned probe-worklist sha; class-34197 segment (56 rows, 3004-3059)
  Q3  gate re-derivation: 56 rows, 8W/46L/2I, resolved 4/4 node-exact at
      the done cap, INDET (r3005/r3024) 4/4 runlimit at 15M+30M
  Q4  third re-derivation: 56 rows, 6W/46L/4I, resolved A/B node-identical
      clean nodes<cap, INDEF (r3005/r3006/r3024/r3029) A runlimit:cap
  Q5  two-impl agreement 52/52, 0 conflicts; open rows re-derived
  Q6  headline node values (r3006/r3029 gates, r3058/r3059 rows)
  Q7  lane log START lines vs worklist; LANE34197_DONE 06:12:49
  Q8  dup groups by worklist key: r3054==r1174, r3013==r659, r3014==r696,
      r3058==r1175; r3058 vs r1175 cross-lane node-exact (gate+third)
  Q9  kit snapshot.txt re-derivation (741 entries, byte-exact)
  Q10 kit hashes-manifest.txt: 457 sha256 pins recomputed
  Q11 kit preverify-output.txt headline summary re-derived

Epistemic state: standard 11x11 empty board UNKNOWN; 19 roots, two-stone
root {60,27}, third move {100,108}, S2 and every closure class (incl.
34197) UNKNOWN at all times; no verdict consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication chain-owner only; nodes/wall_s are df-pn
bookkeeping, not win/loss distance.
"""
import hashlib
import os
import re
import sys

KJ = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KJ, "_n11-217th-class34197-lane", "output")
LANE1175 = os.path.join(KJ, "_n11-162nd-class34263-lane", "output")
WORKLIST = os.path.join(KJ, "_coverage-census-20261208-2230z", "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
HERE = os.path.dirname(os.path.abspath(__file__))

# kit files fetched from the GitHub API by this session (2nd transport);
# pins are the sha256 of the published blobs.
KIT_PINS = {
    "api-README.md": None,  # filled below from pins file
    "api-preverify_34197.py": None,
    "api-kit-preverify-output.txt": None,
    "api-kit-snapshot.txt": None,
    "api-kit-hashes-manifest.txt": None,
}

BAD = 0
N_OK = 0


def ok(tag, msg):
    global N_OK
    N_OK += 1
    print(f"{tag} ok: {msg}")


def fail(tag, msg):
    global BAD
    BAD += 1
    print(f"{tag} FAIL: {msg}")


def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def rd(p):
    with open(p, "r", errors="replace") as f:
        return f.read()


# ---------------- Q1: kit transport pins ----------------
pins_path = os.path.join(HERE, "kit-pins.txt")
pins = {}
for ln in rd(pins_path).splitlines():
    h, name = ln.split(None, 1)
    pins[name.strip()] = h
for name in KIT_PINS:
    p = os.path.join(HERE, name)
    if not os.path.exists(p):
        fail("Q1", f"missing API-fetched kit file {name}")
        continue
    got = sha(p)
    if name in pins and got == pins[name]:
        ok("Q1", f"{name} sha256 == pin {got[:16]}... (API transport)")
    else:
        fail("Q1", f"{name} sha256 {got} != pin {pins.get(name)}")

# ---------------- Q2: worklist ----------------
if sha(WORKLIST) == WL_SHA:
    ok("Q2", f"probe worklist sha256 == pinned {WL_SHA[:16]}...")
else:
    fail("Q2", "worklist sha mismatch")
WL = {}
for ln in rd(WORKLIST).splitlines()[1:]:
    f = ln.split(",")
    if len(f) >= 6:
        WL[f[0]] = f  # f[2]=lo f[3]=hi f[4]=legal f[5]=serving_class
CLS = sorted(int(r) for r, f in WL.items() if f[5] == "34197")
if len(CLS) == 56 and CLS == list(range(3004, 3060)):
    ok("Q2", "class-34197 segment: 56 rows, probe_order 3004..3059 contiguous")
else:
    fail("Q2", f"class-34197 segment unexpected: n={len(CLS)} first={CLS[:3]} last={CLS[-3:]}")

# ---------------- build row table from primary raws ----------------
names = sorted(os.listdir(LANE))
gate_done = {int(n[1:-5]) for n in names if re.fullmatch(r"r\d+\.done", n)}
third_done = {int(n.split(".")[0][1:]) for n in names if n.endswith(".third.done")}

gate = {}   # row -> (verdict, nodes, cap, marker)
third = {}  # row -> (verdict, nodes, cap, marker)
for r in sorted(gate_done):
    d = rd(os.path.join(LANE, f"r{r}.done")).split()
    gate[r] = (d[0], d[1], d[2], d[3] if len(d) > 3 else "")
for r in sorted(third_done):
    d = rd(os.path.join(LANE, f"r{r}.third.done")).split()
    third[r] = (d[0], d[1], d[2], d[3] if len(d) > 3 else "")

if gate_done == set(CLS) and third_done == set(CLS):
    ok("Q2", "56/56 gate-done and 56/56 third-done markers, exactly the worklist segment")
else:
    fail("Q2", f"done sets != segment: gate {len(gate_done)} third {len(third_done)}")

# ---------------- Q3: gate re-derivation ----------------
gdist = {"1": 0, "2": 0, "0": 0}
gdet_rows, gind_rows = [], []
for r in sorted(gate):
    v, nodes, cap, marker = gate[r]
    wl = WL[str(r)]
    gdist[v] = gdist.get(v, 0) + 1
    if v == "0":
        gind_rows.append(r)
        probs = []
        if marker != "indef" or nodes != cap:
            probs.append(f"marker/nodes {marker}/{nodes} vs indef/{cap}")
        for c in ("15000000", cap):
            for pp in range(1, 5):
                fn = f"r{r}.{c}.pp{pp}.out"
                fp = os.path.join(LANE, fn)
                if not os.path.exists(fp):
                    probs.append(f"missing {fn}")
                    continue
                rep = [l for l in rd(fp).splitlines() if l.startswith("replay,")]
                if len(rep) != 1:
                    probs.append(f"{fn}: {len(rep)} replay lines")
                    continue
                f = rep[0].split(",")
                if f[6] != "0" or f[7] != c or f[5] != c:
                    probs.append(f"{fn}: {f[6]}/{f[7]}/{f[5]} != 0/{c}/{c}")
                if f[9] != wl[2] or f[10] != wl[3] or f[3] != wl[4]:
                    probs.append(f"{fn}: facts mismatch")
        if probs:
            fail("Q3", f"r{r} INDET gate: {probs}")
        else:
            ok("Q3", f"r{r} gate INDET @ {cap}: 4/4 runlimit node-exact at 15M and {cap}, facts == worklist")
        continue
    gdet_rows.append(r)
    nodes_set = set()
    probs = []
    for pp in range(1, 5):
        fn = f"r{r}.{cap}.pp{pp}.out"
        fp = os.path.join(LANE, fn)
        if not os.path.exists(fp):
            probs.append(f"missing {fn}")
            continue
        rep = [l for l in rd(fp).splitlines() if l.startswith("replay,")]
        if len(rep) != 1:
            probs.append(f"{fn}: {len(rep)} replay lines")
            continue
        f = rep[0].split(",")
        nodes_set.add(f[7])
        if f[6] != v or f[7] != nodes or f[5] != cap:
            probs.append(f"{fn}: {f[6]}/{f[7]}/{f[5]} != {v}/{nodes}/{cap}")
        if f[9] != wl[2] or f[10] != wl[3] or f[3] != wl[4]:
            probs.append(f"{fn}: facts {f[9]}:{f[10]}/{f[3]} vs wl {wl[2]}:{wl[3]}/{wl[4]}")
    if probs or nodes_set != {nodes}:
        fail("Q3", f"r{r} gate: {probs} nodes_set={nodes_set}")
    else:
        ok("Q3", f"r{r} gate {v} @ {nodes} @ {cap}: 4/4 pp node-exact, facts == worklist")
if gdist == {"1": 8, "2": 46, "0": 2} and sorted(gind_rows) == [3005, 3024]:
    ok("Q3", f"gate distribution 8W/46L/2I re-derived; INDET rows {gind_rows}")
else:
    fail("Q3", f"gate distribution {gdist} INDET {gind_rows} != kit claim")

# ---------------- Q4: third re-derivation ----------------
tdist = {"1": 0, "2": 0, "0": 0}
tind_rows = []
for r in sorted(third):
    tv, tnodes, tcap, marker = third[r]
    wl = WL[str(r)]
    tdist[tv] = tdist.get(tv, 0) + 1
    if tv == "0":
        tind_rows.append(r)
        acaps = sorted(int(n.split(".")[-1]) for n in names if n.startswith(f"r{r}.third.A."))
        probs = []
        if marker != "indef" or tnodes != str(int(tcap) + 1):
            probs.append(f"marker/nodes {marker}/{tnodes}")
        for c in acaps:
            fp = os.path.join(LANE, f"r{r}.third.A.{c}")
            f = rd(fp).strip().split(",")
            if f[5] != "0" or f[6] != str(int(c) + 1) or f[11] != "runlimit:cap":
                probs.append(f"A@{c}: {f[5]}/{f[6]}/{f[11]}")
            if f[9] != wl[2] or f[10] != wl[3] or f[3] != wl[4]:
                probs.append(f"A@{c}: facts mismatch")
        if probs:
            fail("Q4", f"r{r} INDEF third: {probs}")
        else:
            ok("Q4", f"r{r} third INDEF: A-side runlimit:cap at caps {acaps}, marker indef")
        continue
    fa = rd(os.path.join(LANE, f"r{r}.third.A.{tcap}")).strip().split(",")
    fb = rd(os.path.join(LANE, f"r{r}.third.B.{tcap}")).strip().split(",")
    na = ",".join(fa[0:8] + fa[9:])
    nb = ",".join(fb[0:8] + fb[9:])
    probs = []
    if na != nb:
        probs.append("A/B pair mismatch")
    if fa[5] != tv or fa[6] != tnodes:
        probs.append(f"raw {fa[5]}/{fa[6]} vs marker {tv}/{tnodes}")
    if fa[11] != "clean":
        probs.append(f"status {fa[11]}")
    if fa[9] != wl[2] or fa[10] != wl[3] or fa[3] != wl[4] or fa[4] != wl[4]:
        probs.append("facts mismatch")
    if int(tnodes) >= int(tcap):
        probs.append(f"nodes {tnodes} >= cap {tcap}")
    if marker != "pair-identical":
        probs.append(f"marker {marker}")
    if probs:
        fail("Q4", f"r{r} third: {probs}")
    else:
        ok("Q4", f"r{r} third {tv} @ {tnodes} @ {tcap}: A/B node-identical (walls {fa[8]}/{fb[8]} excluded), clean, nodes<cap")
if tdist == {"1": 6, "2": 46, "0": 4} and sorted(tind_rows) == [3005, 3006, 3024, 3029]:
    ok("Q4", f"third distribution 6W/46L/4I re-derived; INDEF rows {tind_rows}")
else:
    fail("Q4", f"third distribution {tdist} INDEF {tind_rows} != kit claim")

# ---------------- Q5: two-impl ----------------
n_two = 0
conflicts = []
for r in sorted(third):
    tv = third[r][0]
    if tv == "0":
        continue
    if gate[r][0] == tv:
        n_two += 1
    else:
        conflicts.append(r)
both_indet = sorted(r for r in tind_rows if gate[r][0] == "0")
gate_decided = sorted(r for r in tind_rows if gate[r][0] != "0")
if n_two == 52 and not conflicts and both_indet == [3005, 3024] and gate_decided == [3006, 3029]:
    ok("Q5", f"two-impl agreement {n_two}/52, 0 conflicts; both-INDET {both_indet}; gate-decided/third-INDEF {gate_decided} (two-impl OPEN)")
else:
    fail("Q5", f"two-impl n={n_two} conflicts={conflicts} both={both_indet} decided={gate_decided}")

# ---------------- Q6: headline node values ----------------
expect = {
    3006: ("1", "25812344", "30000000"),
    3029: ("1", "29892243", "30000000"),
    3058: ("2", "2875877", "15000000"),
    3059: ("1", "7171339", "15000000"),
}
for r, (v, nodes, cap) in expect.items():
    if gate[r][:3] == (v, nodes, cap):
        ok("Q6", f"r{r} gate {v} @ {nodes} @ {cap} (kit headline value re-derived)")
    else:
        fail("Q6", f"r{r} gate {gate[r][:3]} != {(v, nodes, cap)}")
if third[3058][:2] == ("2", "3298421") and third[3059][:2] == ("1", "8554313"):
    ok("Q6", "r3058 third 2 @ 3298421, r3059 third 1 @ 8554313 (kit headline values)")
else:
    fail("Q6", f"third 3058/3059 {third[3058][:2]}/{third[3059][:2]}")

# ---------------- Q7: lane log ----------------
log = rd(os.path.join(LANE, "lane34197.log"))
nstart = 0
probs = []
for m in re.finditer(r"START r(\d+) key=(\d+):(\d+) legal=(\d+)", log):
    row, lo, hi, legal = m.groups()
    if row in WL:
        nstart += 1
        if (WL[row][2], WL[row][3], WL[row][4]) != (lo, hi, legal):
            probs.append(f"r{row}")
if not probs:
    ok("Q7", f"lane log: {nstart} START lines, all key/legal == worklist")
else:
    fail("Q7", f"lane log START mismatches: {probs[:5]}")
if "LANE34197_DONE (queue complete)" in log and "06:12:49 LANE34197_DONE" in log:
    ok("Q7", "LANE34197_DONE 06:12:49 (queue complete) present in lane log")
else:
    fail("Q7", "LANE34197_DONE 06:12:49 not found")

# ---------------- Q8: dup groups + cross-lane r3058==r1175 ----------------
def key(r):
    return (WL[str(r)][2], WL[str(r)][3])


for a, b in [(3054, 1174), (3013, 659), (3014, 696), (3058, 1175)]:
    if key(a) == key(b):
        ok("Q8", f"r{a} == r{b} by worklist key {key(a)}")
    else:
        fail("Q8", f"r{a} key {key(a)} != r{b} key {key(b)}")
# cross-lane: r1175 raws in the 162nd class-34263 lane
probs = []
g1175 = rd(os.path.join(LANE1175, "r1175.done")).split()
if g1175[:3] != ["2", "2875877", "15000000"]:
    probs.append(f"r1175.done {g1175[:3]}")
for pp in range(1, 5):
    rep = [l for l in rd(os.path.join(LANE1175, f"r1175.15000000.pp{pp}.out")).splitlines() if l.startswith("replay,")]
    if len(rep) != 1:
        probs.append(f"r1175 pp{pp}: {len(rep)} replays")
        continue
    f = rep[0].split(",")
    if f[6] != "2" or f[7] != "2875877":
        probs.append(f"r1175 pp{pp}: {f[6]}/{f[7]}")
t1175 = rd(os.path.join(LANE1175, "r1175.third.done")).split()
if t1175[:3] != ["2", "3298421", "15000000"]:
    probs.append(f"r1175.third.done {t1175[:3]}")
for side in ("A", "B"):
    f = rd(os.path.join(LANE1175, f"r1175.third.{side}.15000000")).strip().split(",")
    if f[5] != "2" or f[6] != "3298421" or f[11] != "clean":
        probs.append(f"r1175 third {side}: {f[5]}/{f[6]}/{f[11]}")
    if f[9] != WL["1175"][2] or f[10] != WL["1175"][3]:
        probs.append(f"r1175 third {side}: facts")
if probs:
    fail("Q8", f"r3058==r1175 cross-lane: {probs}")
else:
    ok("Q8", "r3058 == r1175 cross-lane node-exact: gate LOSS(2) @2,875,877 @15M 4/4 + third LOSS(2) @3,298,421 A/B clean (162nd class-34263 lane raws, independent driver)")

# ---------------- Q9: kit snapshot re-derivation ----------------
mine = "".join(f"{n} {os.stat(os.path.join(LANE, n)).st_size}\n" for n in sorted(os.listdir(LANE)))
kit_snap = rd(os.path.join(HERE, "api-kit-snapshot.txt"))
if mine == kit_snap:
    ok("Q9", f"kit snapshot.txt re-derived byte-exact ({mine.count(chr(10))} entries; lane static post-DONE)")
else:
    ml, kl = mine.splitlines(), kit_snap.splitlines()
    diff = [f"line {i}: {ml[i]} vs {kl[i]}" for i in range(min(len(ml), len(kl))) if ml[i] != kl[i]]
    fail("Q9", f"snapshot differs: {len(ml)} vs {len(kl)} lines; first diffs {diff[:3]}")

# ---------------- Q10: kit hashes-manifest ----------------
n_h = 0
probs = []
for ln in rd(os.path.join(HERE, "api-kit-hashes-manifest.txt")).splitlines():
    h, name = ln.split(None, 1)
    name = name.strip()
    if name == "probe-worklist.csv":
        fp = WORKLIST  # owner's script hashed the pinned worklist too (rd() path)
    else:
        fp = os.path.join(LANE, name)
    if not os.path.exists(fp):
        probs.append(f"missing {name}")
        continue
    if sha(fp) != h:
        probs.append(f"hash {name}")
    n_h += 1
if not probs:
    ok("Q10", f"kit hashes-manifest: {n_h} pins recomputed, all match")
else:
    fail("Q10", f"hashes-manifest problems: {probs[:5]} (n={n_h})")

# ---------------- Q11: kit preverify-output headline ----------------
kv = rd(os.path.join(HERE, "api-kit-preverify-output.txt"))
m = re.search(r"SUMMARY: gate (\d+) rows = (\d+)W/(\d+)L/(\d+)I; third (\d+) rows = (\d+)W/(\d+)L/(\d+)I; two-impl closed (\d+)/(\d+)", kv)
m2 = re.search(r"PREVERIFY_OK=(\d+) PREVERIFY_BAD=(\d+)", kv)
if m and m2 and m.groups() == ("56", "8", "46", "2", "56", "6", "46", "4", "52", "52") and m2.groups() == ("171", "0"):
    ok("Q11", "kit preverify-output SUMMARY (56=8W/46L/2I; 56=6W/46L/4I; 52/52) and PREVERIFY_OK=171 BAD=0 consistent with this re-derivation")
else:
    fail("Q11", f"kit summary parse: {m and m.groups()} {m2 and m2.groups()}")

# ---------------- Q12: erratum cross-references (external batteries) ----------------
# The kit README erratum (commit 7e7278e8, 06:33:46Z) states that the 4 INDEF
# rows were already resolved by published high-cap batteries. Re-derive each
# external resolution from the battery primary raws on this mount.
def third_raw(path):
    return rd(path).strip().split(",")


ext = []
# r3005: 232nd host kit battery (gate 4/4 @100M + third A/B @100M)
B3005 = os.path.join(KJ, "_n11-r3005-indef100m-battery-20261208", "output")
d5 = rd(os.path.join(B3005, "r3005.done")).strip().split(",")
if d5 == ["99", "0", "100000000", "2", "41580593"]:
    ext.append("r3005 battery gate marker 99,0,100000000,2,41580593")
nodes5 = set()
for pp in range(1, 5):
    f = [l for l in rd(os.path.join(B3005, f"r3005.100000000.pp{pp}.out")).splitlines() if l.startswith("replay,")][0].split(",")
    nodes5.add((f[6], f[7]))
if nodes5 == {("2", "41580593")}:
    ext.append("r3005 battery gate 4/4 node-exact LOSS(2) @41,580,593 @100M")
a5 = third_raw(os.path.join(B3005, "r3005.third.A.100000000"))
b5 = third_raw(os.path.join(B3005, "r3005.third.B.100000000"))
t5 = rd(os.path.join(B3005, "r3005.third.done")).split()
if a5[0:8] + a5[9:] == b5[0:8] + b5[9:] and a5[5] == "2" and a5[6] == "49313183" and a5[11] == "clean" and t5[:3] == ["2", "49313183", "100000000"]:
    ext.append("r3005 battery third A/B node-identical LOSS(2) @49,313,183 @100M clean")
# r3006: 233rd host kit third-60M battery (gate in-lane WIN(1) @30M + third A/B @60M)
B3006 = os.path.join(KJ, "_n11-r3006-third60m-battery-20261208", "output")
a6 = third_raw(os.path.join(B3006, "r3006.third.A.60000000"))
b6 = third_raw(os.path.join(B3006, "r3006.third.B.60000000"))
if a6[0:8] + a6[9:] == b6[0:8] + b6[9:] and a6[5] == "1" and a6[6] == "30500189" and a6[11] == "clean":
    ext.append("r3006 battery third A/B node-identical WIN(1) @30,500,189 @60M clean")
# r3024: 249th host kit battery (gate 4/4 @100M + third A/B @100M)
B3024 = os.path.join(KJ, "_n11-r3024-indef100m-battery-20261208", "output")
d24 = rd(os.path.join(B3024, "r3024.done")).strip().split(",")
nodes24 = set()
for pp in range(1, 5):
    f = [l for l in rd(os.path.join(B3024, f"r3024.100000000.pp{pp}.out")).splitlines() if l.startswith("replay,")][0].split(",")
    nodes24.add((f[6], f[7]))
a24 = third_raw(os.path.join(B3024, "r3024.third.A.100000000"))
b24 = third_raw(os.path.join(B3024, "r3024.third.B.100000000"))
t24 = rd(os.path.join(B3024, "r3024.third.done")).split()
if d24 == ["98", "0", "100000000", "1", "31775130"] and nodes24 == {("1", "31775130")} and a24[0:8] + a24[9:] == b24[0:8] + b24[9:] and a24[5] == "1" and a24[6] == "37968773" and a24[11] == "clean" and t24[:3] == ["1", "37968773", "100000000"]:
    ext.append("r3024 battery gate 4/4 node-exact WIN(1) @31,775,130 @100M + third A/B WIN(1) @37,968,773 clean")
# r3029: 248th host kit third-60M battery
B3029 = os.path.join(KJ, "_n11-r3029-third60m-battery-20261209", "output")
a29 = third_raw(os.path.join(B3029, "r3029.third.A.60000000"))
b29 = third_raw(os.path.join(B3029, "r3029.third.B.60000000"))
if a29[0:8] + a29[9:] == b29[0:8] + b29[9:] and a29[5] == "1" and a29[6] == "35618404" and a29[11] == "clean":
    ext.append("r3029 battery third A/B node-identical WIN(1) @35,618,404 @60M clean")
# two-impl agreement of the external resolutions: battery gate vs battery
# third for r3005/r3024 (both measured in the battery); battery third vs
# in-lane gate for r3006/r3029 (gate decided in-lane @30M, third @60M battery).
probs12 = []
if a5[5] != "2":
    probs12.append("r3005 battery gate/third")
if a24[5] != "1":
    probs12.append("r3024 battery gate/third")
if a6[5] != gate[3006][0]:
    probs12.append(f"r3006 third {a6[5]} vs lane gate {gate[3006][0]}")
if a29[5] != gate[3029][0]:
    probs12.append(f"r3029 third {a29[5]} vs lane gate {gate[3029][0]}")
# battery raw facts vs worklist keys
for nm, raw, row in [("r3005", a5, "3005"), ("r3006", a6, "3006"), ("r3024", a24, "3024"), ("r3029", a29, "3029")]:
    wl = WL[row]
    if raw[9] != wl[2] or raw[10] != wl[3] or raw[3] != wl[4]:
        probs12.append(f"{nm} battery facts {raw[9]}:{raw[10]}/{raw[3]} vs wl {wl[2]}:{wl[3]}/{wl[4]}")
if len(ext) == 6 and not probs12:
    ok("Q12", "erratum cross-refs re-derived from battery raws: " + "; ".join(ext) + " - battery-internal two-impl agreement on r3005/r3024, battery-third == lane-gate on r3006/r3029; corrected closeout state 56/56 decisive two-impl, OPEN set EMPTY")
else:
    fail("Q12", f"erratum cross-ref problems: ext={ext} probs={probs12}")

# ---------------- Q13: stray marker line in the published README ----------------
# The erratum commit (7e7278e8) accidentally prepended the connector's
# download-marker text to the README. Machine-check: the marker embeds the git
# blob SHA1 of the PRE-erratum README, which we re-derive from the clean copy.
import hashlib


def gitblob(p):
    d = open(p, "rb").read()
    return hashlib.sha1(b"blob %d\x00" % len(d) + d).hexdigest()


clean = os.path.join(HERE, "api-README.md")  # fetched at ~06:32Z, pre-erratum
v2 = rd(os.path.join(HERE, "api-README-v2.md"))  # fetched at ~06:36Z, post-erratum
blob = gitblob(clean)
first = v2.split("\n", 1)[0]
if first.startswith("successfully downloaded text file (SHA: " + blob + ")"):
    ok("Q13", f"published README (post-erratum 7e7278e8) line 1 is a stray connector download-marker embedding the pre-erratum blob SHA {blob[:12]}... - cosmetic publication defect (non-verdict); clean README blob re-derived {blob[:12]}")
else:
    fail("Q13", f"marker check: first={first[:80]!r} blob={blob}")

print(f"REPARSE_OK={N_OK} REPARSE_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
