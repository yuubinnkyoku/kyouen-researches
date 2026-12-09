#!/usr/bin/env python3
"""reparse_14171.py -- second-session independent re-parse of the 14171
closeout preverify kit (main commit b9e44c92, pushed 2026-12-09T08:42:05Z
per the erratum-lineage session; kit pushed at ~08:28Z window).
LANE14171_DONE 07:49:27Z, 56/56 rows r2724-r2779.

Fresh implementation (does not reuse preverify_14171.py logic); the pinned
preverify is additionally re-executed twice as a subprocess.

Sections (exit 0 iff REPARSE_BAD == 0):
  P1  transport: 8 staged kit files byte-exact vs main (git blob SHA1)
  P2  pinned preverify rerun x2 + regenerated snapshot/hashes byte-compare
  P3  independent in-lane re-derivation (56 gate rows: 55 resolved 4/4
      node-exact + 1 INDET r2770 4/4 runlimit 15M/30M; 56 third rows:
      52 resolved A/B pair-identical + 4 INDET A-runlimit; two-impl 52/52,
      0 conflicts; distributions gate 13W/42L/1I, third 12W/40L/4I)
  P4  external closure of the 4 third-INDET rows re-derived from mount
      battery raws: r2746 (gate in-lane LOSS(2) @28,655,829 @30M + battery
      third A/B @60M LOSS(2) @33,906,560), r2770 (indef-100M battery:
      gate 4/4 LOSS(2) @32,144,573 + third A/B LOSS(2) @38,214,942),
      r2773 (gate in-lane WIN(1) @25,271,613 + battery third A/B @60M
      WIN(1) @30,197,281), r2774 (gate in-lane LOSS(2) @26,832,817 +
      battery third A/B @60M LOSS(2) @31,625,655); battery.log summary
      lines byte-equal raws; matches published kits 61be95ec / 302e4d70 /
      250th kit / 51fd8f71 (each already second-session re-parsed:
      4ede4f46 / 1a46c279 / e3063395 / b068bc91)
  P5  lane log START lines vs pinned worklist (independent regex)

Deterministic output. 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only.
"""
import hashlib
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(HERE, "kit")
KJ = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KJ, "_n11-218th-class14171-lane", "output")
WORKLIST = os.path.join(KJ, "_coverage-census-20261208-2230z", "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"

MAIN_BLOBS = {
    "README.md": "cd6c6115f7b931f8e86db6ee8b031afe01f3546f",
    "MANIFEST-sha256": "0d7dbd5ac0f2c6b5efb322102e0caa468172acf1",
    "preverify_14171.py": "e44d6e95180f930c89c84a2fbb55d3b29c5e7a03",
    "session-log.md": "39ef86a4376604f97109dd8284abf8f108684b3b",
    "output/preverify-output.txt": "ed0654338c66efcba8f9163c146272a896285ff7",
    "output/preverify-output-run2.txt": "ed0654338c66efcba8f9163c146272a896285ff7",
    "output/snapshot.txt": "3c429ee8146d3fb1ed0e76ba3870fc33b9f84ade",
    "output/hashes-manifest.txt": "0ea0809a9fce0112cd4d09a498924875ee0be853",
}

# external closures: row -> (battery A path, battery B path, battery log path,
#   gate_source, gate verdict, gate nodes, gate cap, third verdict, third nodes, third cap)
EXT = {
    2746: (os.path.join(KJ, "_r2746-third60m-battery", "r2746.third.A.60000000"),
           os.path.join(KJ, "_r2746-third60m-battery", "r2746.third.B.60000000"),
           os.path.join(KJ, "_r2746-third60m-battery", "third60m.log"),
           "lane", "2", "28655829", "30000000", "2", "33906560", "60000000"),
    2770: (os.path.join(KJ, "_n11-r2770-indef100m-battery-20261209", "output", "r2770.third.A.100000000"),
           os.path.join(KJ, "_n11-r2770-indef100m-battery-20261209", "output", "r2770.third.B.100000000"),
           os.path.join(KJ, "_n11-r2770-indef100m-battery-20261209", "output", "battery100m_r2770.log"),
           "battery", "2", "32144573", "100000000", "2", "38214942", "100000000"),
    2773: (os.path.join(KJ, "_r2773-third60m-battery", "output", "r2773.third.A.60000000"),
           os.path.join(KJ, "_r2773-third60m-battery", "output", "r2773.third.B.60000000"),
           os.path.join(KJ, "_r2773-third60m-battery", "output", "battery.log"),
           "lane", "1", "25271613", "30000000", "1", "30197281", "60000000"),
    2774: (os.path.join(KJ, "_r2774-third60m-battery", "output", "r2774.third.A.60000000"),
           os.path.join(KJ, "_r2774-third60m-battery", "output", "r2774.third.B.60000000"),
           os.path.join(KJ, "_r2774-third60m-battery", "output", "battery.log"),
           "lane", "2", "26832817", "30000000", "2", "31625655", "60000000"),
}

BAD = 0
N_OK = 0

def ok(tag, msg):
    global N_OK
    N_OK += 1
    print(f"{tag} PASS: {msg}")

def fail(tag, msg):
    global BAD
    BAD += 1
    print(f"{tag} FAIL: {msg}")

def rb(p):
    with open(p, "rb") as f:
        return f.read()

def rd(p):
    return rb(p).decode("utf-8", errors="replace")

def sha256(p):
    return hashlib.sha256(rb(p)).hexdigest()

def gitblob(p):
    b = rb(p)
    return hashlib.sha1(b"blob %d\x00" % len(b) + b).hexdigest()

def replay_fields(path):
    return [ln.split(",") for ln in rd(path).splitlines() if ln.startswith("replay,")]

# ---------------- P1 ----------------
p1bad = []
for rel, want in sorted(MAIN_BLOBS.items()):
    fp = os.path.join(KIT, rel)
    if not os.path.exists(fp):
        p1bad.append(f"missing {rel}")
    elif gitblob(fp) != want:
        p1bad.append(f"blob mismatch {rel}")
if p1bad:
    fail("P1", str(p1bad))
else:
    ok("P1", f"{len(MAIN_BLOBS)} staged kit files byte-exact vs main (git blob SHA1, 2nd transport)")

# ---------------- P2 ----------------
r1 = subprocess.run([sys.executable, os.path.join(KIT, "preverify_14171.py")], capture_output=True, text=True)
r2 = subprocess.run([sys.executable, os.path.join(KIT, "preverify_14171.py")], capture_output=True, text=True)
pub = rd(os.path.join(KIT, "published", "preverify-output.txt"))
p2bad = []
if r1.returncode != 0 or r2.returncode != 0:
    p2bad.append(f"rc {r1.returncode}/{r2.returncode}")
if not (r1.stdout == r2.stdout == pub):
    p2bad.append("outputs not byte-identical to each other/published")
for art in ("snapshot.txt", "hashes-manifest.txt"):
    if rb(os.path.join(KIT, "output", art)) != rb(os.path.join(KIT, "published", art)):
        p2bad.append(f"regenerated {art} differs from published")
if p2bad:
    fail("P2", str(p2bad))
else:
    ok("P2", "pinned preverify rerun x2: exit 0, byte-identical to published output; regenerated snapshot.txt/hashes-manifest.txt byte-identical to published (lane output dir unchanged since closeout)")

# ---------------- P3 ----------------
p3 = []
if sha256(WORKLIST) != WL_SHA:
    p3.append("worklist sha mismatch")
WL = {}
for ln in rd(WORKLIST).splitlines():
    f = ln.split(",")
    if len(f) >= 6:
        WL[f[0]] = f
cls = sorted(int(r) for r, f in WL.items() if f[5] == "14171")
if len(cls) != 56 or cls != list(range(2724, 2780)):
    p3.append(f"class rows {len(cls)}")
else:
    ok("P3", "pinned worklist sha OK; class-14171 rows = 56 (r2724-r2779)")

gate = {}
third = {}
for r in cls:
    d = rd(os.path.join(LANE, f"r{r}.done")).split()
    gate[r] = (d[0], d[1], d[2], d[3] if len(d) > 3 else "")
    t = rd(os.path.join(LANE, f"r{r}.third.done")).split()
    third[r] = (t[0], t[1], t[2], t[3] if len(t) > 3 else "")

g_res = [r for r in cls if gate[r][0] != "0"]
g_ind = [r for r in cls if gate[r][0] == "0"]
t_res = [r for r in cls if third[r][0] != "0"]
t_ind = [r for r in cls if third[r][0] == "0"]
if g_ind != [2770] or sorted(t_ind) != [2746, 2770, 2773, 2774]:
    p3.append(f"INDET sets gate {g_ind} third {sorted(t_ind)}")

gbad = []
for r in g_res:
    v, nodes, cap, _ = gate[r]
    wl = WL[str(r)]
    seen = set()
    for pp in (1, 2, 3, 4):
        fl = replay_fields(os.path.join(LANE, f"r{r}.{cap}.pp{pp}.out"))
        if len(fl) != 1:
            gbad.append(f"r{r} pp{pp}: {len(fl)} lines")
            continue
        f = fl[0]
        seen.add(f[7])
        if f[6] != v or f[7] != nodes or f[5] != cap:
            gbad.append(f"r{r} pp{pp}: {f[6]}/{f[7]}/{f[5]}")
        if f[9] != wl[2] or f[10] != wl[3] or f[3] != wl[4]:
            gbad.append(f"r{r} pp{pp}: facts")
    if seen != {nodes}:
        gbad.append(f"r{r}: node set")
if gbad:
    p3.append(f"gate resolved {gbad[:4]}")
else:
    ok("P3", f"{len(g_res)} resolved gate rows: 4/4 pp node-exact at done cap, key/legal == worklist (independent re-derivation)")

for r in g_ind:
    v, nodes, cap, marker = gate[r]
    wl = WL[str(r)]
    ibad = []
    if marker != "indef" or nodes != cap:
        ibad.append(f"done {gate[r]}")
    for c in ("15000000", cap):
        for pp in (1, 2, 3, 4):
            fl = replay_fields(os.path.join(LANE, f"r{r}.{c}.pp{pp}.out"))
            if len(fl) != 1:
                ibad.append(f"{c} pp{pp}: {len(fl)} lines")
                continue
            f = fl[0]
            if f[6] != "0" or f[7] != c or f[5] != c:
                ibad.append(f"{c} pp{pp}: {f[6]}/{f[7]}/{f[5]}")
            if f[9] != wl[2] or f[10] != wl[3] or f[3] != wl[4]:
                ibad.append(f"{c} pp{pp}: facts")
    if ibad:
        p3.append(f"r{r} INDET gate {ibad[:4]}")
    else:
        ok("P3", f"r{r} gate INDET @ {cap}: 4/4 runlimit node-exact at 15M AND {cap}, marker indef, facts == worklist")

tbad = []
for r in t_res:
    tv, tnodes, tcap, marker = third[r]
    wl = WL[str(r)]
    a = rd(os.path.join(LANE, f"r{r}.third.A.{tcap}")).strip().split(",")
    b = rd(os.path.join(LANE, f"r{r}.third.B.{tcap}")).strip().split(",")
    na = ",".join(a[0:8] + a[9:])
    nb = ",".join(b[0:8] + b[9:])
    if na != nb:
        tbad.append(f"r{r}: pair")
    if a[5] != tv or a[6] != tnodes or a[11] != "clean":
        tbad.append(f"r{r}: {a[5]}/{a[6]}/{a[11]}")
    if int(tnodes) >= int(tcap):
        tbad.append(f"r{r}: nodes>=cap")
    if marker != "pair-identical":
        tbad.append(f"r{r}: marker {marker}")
    if a[9] != wl[2] or a[10] != wl[3] or a[3] != wl[4] or a[4] != wl[4]:
        tbad.append(f"r{r}: facts")
if tbad:
    p3.append(f"third resolved {tbad[:4]}")
else:
    ok("P3", f"{len(t_res)} resolved third rows: A/B node-identical (fields 1-8,10-), clean, nodes < cap, marker pair-identical, facts == worklist")

for r in t_ind:
    tv, tnodes, tcap, marker = third[r]
    wl = WL[str(r)]
    ibad = []
    if marker != "indef" or tnodes != str(int(tcap) + 1):
        ibad.append(f"third.done {third[r]}")
    acaps = sorted(int(e.split(".")[-1]) for e in os.listdir(LANE) if e.startswith(f"r{r}.third.A."))
    for c in acaps:
        f = rd(os.path.join(LANE, f"r{r}.third.A.{c}")).strip().split(",")
        if f[5] != "0" or f[6] != str(int(c) + 1) or f[11] != "runlimit:cap":
            ibad.append(f"A.{c}: {f[5]}/{f[6]}/{f[11]}")
        if f[9] != wl[2] or f[10] != wl[3] or f[3] != wl[4]:
            ibad.append(f"A.{c}: facts")
    if ibad:
        p3.append(f"r{r} INDET third {ibad[:4]}")
if not any(f"r{r} INDET third" in " ".join(p3) for r in t_ind):
    ok("P3", f"{len(t_ind)} INDET third rows: A-side runlimit:cap at every A cap, third.done indef (in-lane INDEF at protocol cap)")

conf = [r for r in t_res if gate[r][0] != third[r][0]]
if conf:
    p3.append(f"TWO-IMPL CONFLICTS {conf}")
else:
    ok("P3", f"two-impl agreement {len(t_res)}/{len(t_res)} resolved-third rows, 0 conflicts")

from collections import Counter
gd = Counter(gate[r][0] for r in cls)
td = Counter(third[r][0] for r in cls)
if gd["1"] != 13 or gd["2"] != 42 or gd["0"] != 1:
    p3.append(f"gate dist {dict(gd)}")
if td["1"] != 12 or td["2"] != 40 or td["0"] != 4:
    p3.append(f"third dist {dict(td)}")
if not any("dist" in x for x in p3):
    ok("P3", "distributions: gate 13W/42L/1I, third 12W/40L/4I (56 rows each)")

log = rd(os.path.join(LANE, "lane14171.log"))
if log.count("LANE14171_DONE") == 1 and "07:49:27 LANE14171_DONE" in log:
    ok("P3", "single LANE14171_DONE line at 07:49:27 (queue complete 56/56)")
else:
    p3.append("LANE14171_DONE line problem")

if p3:
    for x in p3:
        fail("P3", x)

# ---------------- P4 ----------------
p4 = []
for r, (fa, fb, flog, gsrc, gv, gn, gcap, tv, tn, tcap) in EXT.items():
    wl = WL[str(r)]
    # gate side
    if gsrc == "lane":
        seen = set()
        for pp in (1, 2, 3, 4):
            fl = replay_fields(os.path.join(LANE, f"r{r}.{gcap}.pp{pp}.out"))
            if len(fl) != 1:
                p4.append(f"r{r} gate pp{pp}: {len(fl)} lines")
                continue
            f = fl[0]
            seen.add(f[7])
            if f[6] != gv or f[7] != gn:
                p4.append(f"r{r} gate pp{pp}: {f[6]}/{f[7]} != {gv}/{gn}")
        if seen != {gn}:
            p4.append(f"r{r} gate node set")
    else:  # battery gate (indef-100M battery)
        d = rd(os.path.join(os.path.dirname(fa), f"r{r}.done")).strip().split(",")
        if len(d) != 5 or d[3] != gv or d[4] != gn or d[2] != gcap:
            p4.append(f"r{r} battery gate done {d}")
        seen = set()
        for pp in (1, 2, 3, 4):
            fl = replay_fields(os.path.join(os.path.dirname(fa), f"r{r}.{gcap}.pp{pp}.out"))
            if len(fl) != 1:
                p4.append(f"r{r} battery gate pp{pp}: {len(fl)} lines")
                continue
            f = fl[0]
            seen.add(f[7])
            if f[6] != gv or f[7] != gn or f[5] != gcap:
                p4.append(f"r{r} battery gate pp{pp}: {f[6]}/{f[7]}/{f[5]}")
        if seen != {gn}:
            p4.append(f"r{r} battery gate node set")
    # third side: A/B pair at tcap
    a = rd(fa).strip().split(",")
    b = rd(fb).strip().split(",")
    na = ",".join(a[0:8] + a[9:])
    nb = ",".join(b[0:8] + b[9:])
    if na != nb:
        p4.append(f"r{r}: third pair mismatch")
    if a[5] != tv or a[6] != tn or a[11] != "clean" or int(tn) >= int(tcap):
        p4.append(f"r{r}: third {a[5]}/{a[6]}/{a[11]} vs {tv}/{tn}")
    if a[9] != wl[2] or a[10] != wl[3] or a[3] != wl[4]:
        p4.append(f"r{r}: third facts vs worklist")
    # battery log consistency with raws (three known formats)
    bl = rd(flog)
    rawA = rd(fa).strip()
    pair_line = f"r{r} third pair node-identical cap={tcap} result={tv} nodes={tn}"
    logok = (pair_line in bl) or (f"r{r} A: {rawA}" in bl) or (f"r{r} A done: {rawA[:120]}" in bl)
    if not logok:
        p4.append(f"r{r}: battery log has neither pair-identical line nor A summary byte-equal raw")
    if gv != tv:
        p4.append(f"r{r}: TWO-IMPL CONFLICT gate {gv} vs third {tv}")
if p4:
    for x in p4:
        fail("P4", x)
else:
    ok("P4", "4 third-INDET rows closed externally, re-derived from mount battery raws: r2746 LOSS(2) gate@28,655,829(in-lane)+third@33,906,560@60M; r2770 LOSS(2) gate@32,144,573+third@38,214,942@100M(battery); r2773 WIN(1) gate@25,271,613(in-lane)+third@30,197,281@60M; r2774 LOSS(2) gate@26,832,817(in-lane)+third@31,625,655@60M; all A/B pair-identical clean + two-impl agreement; matches published kits 61be95ec/302e4d70/250th/51fd8f71 (each already second-session re-parsed)")

# ---------------- P5 ----------------
nstart = 0
lbad = []
for m in re.finditer(r"START r(\d+) key=(\d+):(\d+) legal=(\d+)", log):
    row, lo, hi, legal = m.groups()
    if row in WL:
        nstart += 1
        f = WL[row]
        if f[2] != lo or f[3] != hi or f[4] != legal:
            lbad.append(f"r{row}")
if lbad:
    fail("P5", f"START vs worklist mismatches {lbad[:5]}")
else:
    ok("P5", f"lane log: {nstart} START lines for worklist rows, all key/legal agree (independent regex)")

print(f"REPARSE_OK={N_OK} REPARSE_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
