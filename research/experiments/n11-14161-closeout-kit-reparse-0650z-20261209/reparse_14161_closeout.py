#!/usr/bin/env python3
"""reparse_14161_closeout.py -- second-host re-parse of the 14161 closeout
preverify kit (research/experiments/n11-14161-closeout-preverify-0625z-20261209,
commit b1535833 + erratum 7e7278e8, owner session 06:0xZ Dec-9).

Independent implementation (does NOT import or reuse preverify_14161.py).
Every substantive claim of the kit is re-derived from primary materials on
this mount (lane raws, pinned worklist, lane log, partner-lane raws for the
cross-class dup groups, and the 247th-host r5778 third-60M battery raws for
the erratum cross-reference). Kit files were fetched from the GitHub API by
this session and pinned by sha256; the pins are re-verified here (Q1).

Checks (exit 0 iff REPARSE_BAD == 0):
  Q1  kit transport pins (5 published files + clean pre-erratum README)
  Q2  pinned probe-worklist sha; class-14161 segment (58 rows, 5738-5795)
  Q3  gate re-derivation: 58 rows, 11W/47L/0I, all 4/4 node-exact at the
      done cap (no INDET gates in this class)
  Q4  third re-derivation: 58 rows, 10W/47L/1I, resolved A/B node-identical
      clean nodes<cap; r5778 INDEF (A runlimit:cap at 15M and 30M)
  Q5  two-impl agreement 57/57, 0 conflicts; INDET set {r5778}
  Q6  headline node values (r5778/r5791/r5794)
  Q7  lane log START lines vs worklist; LANE14161_DONE
  Q8  dup groups by worklist key (7 groups); cross-lane node-exact for the
      partner raws present on this mount (r5755==r1272, r5786==r5902,
      r5793==r2771); open partners disclosed
  Q9  kit snapshot.txt re-derivation (775 entries, byte-exact)
  Q10 kit hashes-manifest.txt pins recomputed (466 entries)
  Q11 kit preverify-output.txt headline summary re-derived
  Q12 erratum cross-reference: r5778 closed two-impl WIN(1) by the 247th
      host 60M third battery (A/B node-identical clean; starved attempt-1
      honestly disclosed as runlimit:wall); corrected closeout state
      58/58 decisive two-impl, OPEN set EMPTY
  Q13 stray connector download-marker line 1 in the published README
      (introduced by erratum commit 7e7278e8; marker embeds the git blob
      SHA1 of the pre-erratum README - machine-verified)

Epistemic state: standard 11x11 empty board UNKNOWN; 19 roots, two-stone
root {60,27}, third move {100,108}, S2 and every closure class (incl.
14161) UNKNOWN at all times; no verdict consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication chain-owner only; nodes/wall_s are df-pn
bookkeeping, not win/loss distance.
"""
import hashlib
import os
import re
import sys

KJ = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KJ, "_n11-220th-class14161-lane", "output")
WORKLIST = os.path.join(KJ, "_coverage-census-20261208-2230z", "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
HERE = os.path.dirname(os.path.abspath(__file__))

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
pins = {}
for ln in rd(os.path.join(HERE, "kit-pins.txt")).splitlines():
    h, name = ln.split(None, 1)
    pins[name.strip()] = h
for name in ["api-README.md", "api-preverify_14161.py", "api-kit-preverify-output.txt",
             "api-kit-snapshot.txt", "api-kit-hashes-manifest.txt", "api-README-b1535833.md"]:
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
        WL[f[0]] = f
CLS = sorted(int(r) for r, f in WL.items() if f[5] == "14161")
if len(CLS) == 58 and CLS == list(range(5738, 5796)):
    ok("Q2", "class-14161 segment: 58 rows, probe_order 5738..5795 contiguous")
else:
    fail("Q2", f"class-14161 segment unexpected: n={len(CLS)}")

names = sorted(os.listdir(LANE))
gate_done = {int(n[1:-5]) for n in names if re.fullmatch(r"r\d+\.done", n)}
third_done = {int(n.split(".")[0][1:]) for n in names if n.endswith(".third.done")}
gate, third = {}, {}
for r in sorted(gate_done):
    d = rd(os.path.join(LANE, f"r{r}.done")).split()
    gate[r] = (d[0], d[1], d[2], d[3] if len(d) > 3 else "")
for r in sorted(third_done):
    d = rd(os.path.join(LANE, f"r{r}.third.done")).split()
    third[r] = (d[0], d[1], d[2], d[3] if len(d) > 3 else "")
if gate_done == set(CLS) and third_done == set(CLS):
    ok("Q2", "58/58 gate-done and 58/58 third-done markers, exactly the worklist segment")
else:
    fail("Q2", f"done sets != segment: gate {len(gate_done)} third {len(third_done)}")

# ---------------- Q3: gate ----------------
gdist = {}
for r in sorted(gate):
    v, nodes, cap, marker = gate[r]
    wl = WL[str(r)]
    gdist[v] = gdist.get(v, 0) + 1
    probs = []
    nodes_set = set()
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
            probs.append(f"{fn}: facts mismatch")
    if probs or nodes_set != {nodes}:
        fail("Q3", f"r{r} gate: {probs}")
    else:
        ok("Q3", f"r{r} gate {v} @ {nodes} @ {cap}: 4/4 pp node-exact, facts == worklist")
if gdist == {"1": 11, "2": 47}:
    ok("Q3", "gate distribution 11W/47L/0I re-derived (no INDET gates)")
else:
    fail("Q3", f"gate distribution {gdist} != kit claim 11W/47L/0I")

# ---------------- Q4: third ----------------
tdist = {}
tind = []
for r in sorted(third):
    tv, tnodes, tcap, marker = third[r]
    wl = WL[str(r)]
    tdist[tv] = tdist.get(tv, 0) + 1
    if tv == "0":
        tind.append(r)
        acaps = sorted(int(n.split(".")[-1]) for n in names if n.startswith(f"r{r}.third.A."))
        probs = []
        if marker != "indef" or tnodes != str(int(tcap) + 1):
            probs.append(f"marker/nodes {marker}/{tnodes}")
        for c in acaps:
            f = rd(os.path.join(LANE, f"r{r}.third.A.{c}")).strip().split(",")
            if f[5] != "0" or f[6] != str(int(c) + 1) or f[11] != "runlimit:cap":
                probs.append(f"A@{c}: {f[5]}/{f[6]}/{f[11]}")
            if f[9] != wl[2] or f[10] != wl[3] or f[3] != wl[4]:
                probs.append(f"A@{c}: facts")
        if probs:
            fail("Q4", f"r{r} INDEF third: {probs}")
        else:
            ok("Q4", f"r{r} third INDEF: A-side runlimit:cap at caps {acaps}, marker indef")
        continue
    fa = rd(os.path.join(LANE, f"r{r}.third.A.{tcap}")).strip().split(",")
    fb = rd(os.path.join(LANE, f"r{r}.third.B.{tcap}")).strip().split(",")
    probs = []
    if ",".join(fa[0:8] + fa[9:]) != ",".join(fb[0:8] + fb[9:]):
        probs.append("A/B pair mismatch")
    if fa[5] != tv or fa[6] != tnodes:
        probs.append(f"raw vs marker {fa[5]}/{fa[6]} != {tv}/{tnodes}")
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
if tdist == {"1": 10, "2": 47, "0": 1} and tind == [5778]:
    ok("Q4", "third distribution 10W/47L/1I re-derived; INDET set {r5778}")
else:
    fail("Q4", f"third distribution {tdist} INDET {tind} != kit claim")

# ---------------- Q5: two-impl ----------------
n_two = 0
conf = []
for r in sorted(third):
    if third[r][0] == "0":
        continue
    if gate[r][0] == third[r][0]:
        n_two += 1
    else:
        conf.append(r)
if n_two == 57 and not conf:
    ok("Q5", "two-impl agreement 57/57 resolved-third rows, 0 conflicts; third-INDET set {r5778} (external battery reference: Q12)")
else:
    fail("Q5", f"two-impl n={n_two} conflicts={conf}")

# ---------------- Q6: headline values ----------------
exp = {
    5778: ("1", "29379147", "30000000"),
    5791: ("1", "14107041", "15000000"),
    5794: ("2", "11227634", "15000000"),
}
for r, (v, nodes, cap) in exp.items():
    if gate[r][:3] == (v, nodes, cap):
        ok("Q6", f"r{r} gate {v} @ {nodes} @ {cap} (kit headline value re-derived)")
    else:
        fail("Q6", f"r{r} gate {gate[r][:3]} != {(v, nodes, cap)}")
if third[5791][:2] == ("1", "16848100") and third[5794][:2] == ("2", "13241289"):
    ok("Q6", "r5791 third 1 @ 16848100 @ 30M, r5794 third 2 @ 13241289 @ 15M (kit headline values)")
else:
    fail("Q6", f"third 5791/5794 {third[5791][:2]}/{third[5794][:2]}")

# ---------------- Q7: lane log ----------------
log = rd(os.path.join(LANE, "lane14161.log"))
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
if "05:58:04 LANE14161_DONE (queue complete)" in log:
    ok("Q7", "LANE14161_DONE 05:58:04 (queue complete) present (05:55:51 earlier generation also recorded)")
else:
    fail("Q7", "LANE14161_DONE 05:58:04 not found")

# ---------------- Q8: dup groups ----------------
def key(r):
    return (WL[str(r)][2], WL[str(r)][3])


groups = [(5755, 1272), (5772, 583), (5779, 636), (5786, 5902), (5793, 2771), (5791, 5844), (5794, 5960)]
for a, b in groups:
    if key(a) == key(b):
        ok("Q8", f"r{a} == r{b} by worklist key {key(a)}")
    else:
        fail("Q8", f"r{a} key {key(a)} != r{b} key {key(b)}")
# cross-lane node-exact for partner raws present on this mount
partners = [
    (5755, 1272, os.path.join(KJ, "_n11-164th-class12857-lane", "output"), "12857"),
    (5786, 5902, os.path.join(KJ, "_n11-14168-preverify-20261209", ""), "14168-staging"),  # placeholder, replaced below
    (5793, 2771, os.path.join(KJ, "_n11-218th-class14171-lane", "output"), "14171"),
]
# 14168 lane dir on mount:
import glob as _g
d14168 = _g.glob(os.path.join(KJ, "_n11-*class14168-lane"))[0] if _g.glob(os.path.join(KJ, "_n11-*class14168-lane")) else None
partners[1] = (5786, 5902, os.path.join(d14168, "output") if d14168 else "", "14168")
for a, b, pdir, lbl in partners:
    if not pdir or not os.path.exists(os.path.join(pdir, f"r{b}.done")):
        print(f"Q8 note: r{b} ({lbl}) partner raws not on this mount; census-record consistency only")
        continue
    gd = rd(os.path.join(pdir, f"r{b}.done")).split()
    td = rd(os.path.join(pdir, f"r{b}.third.done")).split()
    if gd[:3] == list(gate[a][:3]) and td[:2] == list(third[a][:2]):
        ok("Q8", f"r{a} == r{b} cross-lane node-exact ({lbl} lane raws, independent driver): gate {gd[0]} @ {gd[1]} + third {td[0]} @ {td[1]}")
    else:
        fail("Q8", f"r{a} vs r{b}: {gd} / {td} vs {gate[a]} / {third[a]}")
print("Q8 note: r5791==r5844 (14165) and r5794==r5960 (14170) partners unmeasured on this mount (open obligations); "
      "the 14161-side values (r5791 WIN(1) @14,107,041 + third @16,848,100; r5794 LOSS(2) @11,227,634 + third @13,241,289) "
      "are the node-exact predictions for the partners (deterministic engine, dup-group kit de8a7c1f)")

# ---------------- Q9: kit snapshot ----------------
mine = "".join(f"{n} {os.stat(os.path.join(LANE, n)).st_size}\n" for n in sorted(os.listdir(LANE)))
kit_snap = rd(os.path.join(HERE, "api-kit-snapshot.txt"))
if mine == kit_snap:
    ok("Q9", f"kit snapshot.txt re-derived byte-exact ({mine.count(chr(10))} entries; lane static post-DONE)")
else:
    ml, kl = mine.splitlines(), kit_snap.splitlines()
    diff = [f"line {i}" for i in range(min(len(ml), len(kl))) if ml[i] != kl[i]]
    fail("Q9", f"snapshot differs: {len(ml)} vs {len(kl)} lines; diffs {diff[:3]}")

# ---------------- Q10: kit hashes-manifest ----------------
n_h = 0
probs = []
for ln in rd(os.path.join(HERE, "api-kit-hashes-manifest.txt")).splitlines():
    h, name = ln.split(None, 1)
    name = name.strip()
    fp = WORKLIST if name == "probe-worklist.csv" else os.path.join(LANE, name)
    if not os.path.exists(fp):
        probs.append(f"missing {name}")
        continue
    if sha(fp) != h:
        probs.append(f"hash {name}")
    n_h += 1
if not probs:
    ok("Q10", f"kit hashes-manifest: {n_h} pins recomputed, all match (kit S6 printed 465 pre-log; manifest correctly includes lane14161.log = {n_h} entries)")
else:
    fail("Q10", f"hashes-manifest problems: {probs[:5]} (n={n_h})")

# ---------------- Q11: kit preverify-output headline ----------------
kv = rd(os.path.join(HERE, "api-kit-preverify-output.txt"))
m = re.search(r"SUMMARY: gate (\d+) rows = (\d+)W/(\d+)L/(\d+)I; third (\d+) rows = (\d+)W/(\d+)L/(\d+)I; two-impl (\d+)/(\d+)", kv)
m2 = re.search(r"PREVERIFY_OK=(\d+) PREVERIFY_BAD=(\d+)", kv)
if m and m2 and m.groups() == ("58", "11", "47", "0", "58", "10", "47", "1", "57", "57") and m2.groups() == ("180", "0"):
    ok("Q11", "kit preverify-output SUMMARY (58=11W/47L/0I; 58=10W/47L/1I; 57/57) and PREVERIFY_OK=180 BAD=0 consistent with this re-derivation")
else:
    fail("Q11", f"kit summary parse: {m and m.groups()} {m2 and m2.groups()}")

# ---------------- Q12: erratum cross-ref (r5778 external battery) ----------------
BAT = os.path.join(KJ, "_r5778-third60m-battery")
a = rd(os.path.join(BAT, "r5778.third.A.60000000")).strip().split(",")
b = rd(os.path.join(BAT, "r5778.third.B.60000000")).strip().split(",")
att1 = rd(os.path.join(BAT, "r5778.third.A.60000000.attempt1")).strip().split(",")
wl = WL["5778"]
probs = []
if ",".join(a[0:8] + a[9:]) != ",".join(b[0:8] + b[9:]):
    probs.append("A/B pair mismatch")
if a[5] != "1" or a[6] != "34961532" or a[11] != "clean":
    probs.append(f"A {a[5]}/{a[6]}/{a[11]}")
if a[9] != wl[2] or a[10] != wl[3] or a[3] != wl[4]:
    probs.append("battery facts vs worklist r5778")
if att1[11] != "runlimit:wall" or att1[6] != "6029312":
    probs.append(f"attempt1 {att1[6]}/{att1[11]}")
if gate[5778][0] == "1" and a[5] == "1" and not probs:
    ok("Q12", "erratum cross-ref re-derived from 247th-host battery raws: in-lane gate WIN(1) @29,379,147 @30M + battery third A/B node-identical WIN(1) @34,961,532 @60M clean (walls 607.39/220.18 excluded; starved attempt-1 runlimit:wall @6,029,312 honestly disclosed); corrected closeout state 58/58 decisive two-impl, OPEN set EMPTY")
else:
    fail("Q12", f"erratum cross-ref problems: {probs} gate={gate[5778]}")

# ---------------- Q13: stray marker line ----------------
def gitblob(p):
    d = open(p, "rb").read()
    return hashlib.sha1(b"blob %d\x00" % len(d) + d).hexdigest()


clean = os.path.join(HERE, "api-README-b1535833.md")
pub = rd(os.path.join(HERE, "api-README.md"))
blob = gitblob(clean)
first = pub.split("\n", 1)[0]
if first.startswith("successfully downloaded text file (SHA: " + blob + ")"):
    ok("Q13", f"published README (post-erratum 7e7278e8) line 1 is a stray connector download-marker embedding the pre-erratum blob SHA {blob[:12]}... - cosmetic publication defect (non-verdict)")
else:
    fail("Q13", f"marker check: first={first[:80]!r} blob={blob}")

print(f"REPARSE_OK={N_OK} REPARSE_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
