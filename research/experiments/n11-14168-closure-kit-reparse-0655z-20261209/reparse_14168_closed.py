#!/usr/bin/env python3
"""reparse_14168_closed.py -- second-session re-parse of the class-14168
segment closure kit (research/experiments/n11-class14168-segment-5854-5911-
closed-20261209, commits 9ca8aa59/75fca68a/abca5d64, owner session ~05:38Z
Dec-9).

Independent implementation (does NOT reuse scripts/verify_14168_closed.py).
Every substantive claim is re-derived from primary materials on this mount:
the 14168 lane dir (_n11-177th-class14168-lane), the pinned probe-worklist,
the partner-lane raws for the cross-class dup anchors (12857 / 143rd gate /
14161 / 14171 lanes), and the kit's API-fetched files (2nd transport, pins
from the kit MANIFEST).

Checks (exit 0 iff REPARSE_BAD == 0):
  Q1  kit transport: API-fetched kit files vs kit MANIFEST pins; kit inputs
      vs lane-side input copies (2nd transport)
  Q2  pinned worklist sha; segment 5854-5911 (58 rows, serving_class 14168
      uniform); facts file vs worklist; boundary-row classes re-derived
  Q3  gate re-derivation: 58 rows, 6W/52L/0I, 4/4 pp node-exact at the done
      cap, 30M escalations {5856,5861,5870,5874,5887,5903}
  Q4  third re-derivation: 58 rows A/B node-identical clean nodes<cap;
      third 30M caps {5856,5861,5870,5874,5887,5903,5865,5910}
  Q5  two-impl agreement 58/58
  Q6  k18cal: gate 2 passes node-exact + third pinned prefix
  Q7  kit results CSV vs this re-derivation (58 rows)
  Q8  kit bundled raws (raw-gate-passes.txt / raw-third.txt / raw-k18cal)
      vs lane primary raws (2nd transport, structural equality)
  Q9  kit MANIFEST pins recomputed (76)
  Q10 dup anchors: r5871==r1275, r5889==r593, r5896==r646, r5902==r5786
      node-exact from partner-lane raws; r5911==r2777 gate-side node-exact
      (14171 lane measured 06:40:05Z, after the kit); open obligations
      r5910==r5967 (14170, unmeasured), r5906==r5850 (14165, no obligation)
  Q11 kit verify-output (14/14) and verify-report tallies consistent
  Q12 boundary-row erratum candidate: kit README says "5853=11598 /
      5912=14165" but the pinned worklist says 5853 -> 14165 and
      5912 -> 14170 (machine-derived; cosmetic, non-verdict)

Epistemic state: standard 11x11 empty board UNKNOWN; 19 roots, two-stone
root {60,27}, third move {100,108}, S2 and every closure class (incl.
14168) UNKNOWN at all times; no verdict consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication chain-owner only; nodes/wall_s are df-pn
bookkeeping, not win/loss distance.
"""
import hashlib
import os
import re
import sys

KJ = "/home/user/knowledge/kyouen-research"
LANE = os.path.join(KJ, "_n11-177th-class14168-lane")
OUT = os.path.join(LANE, "output")
INP = os.path.join(LANE, "input")
WORKLIST = os.path.join(INP, "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = list(range(5854, 5912))
WIN_ROWS = {5856, 5858, 5861, 5871, 5874, 5882}
GATE_ESC = {5856, 5861, 5870, 5874, 5887, 5903}
THIRD_ESC = {5856, 5861, 5870, 5874, 5887, 5903, 5865, 5910}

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


# ---------------- Q1: kit transport ----------------
API = {  # local api-* file -> kit MANIFEST path
    "api-README.md": "README.md",
    "api-queue.txt": "queue.txt",
    "api-rows-facts.txt": "input/rows5854-5911-facts.txt",
    "api-results-gate-14168.csv": "output/results-gate-14168.csv",
    "api-verify-output.txt": "output/verify-output.txt",
    "api-verify-output-run2.txt": "output/verify-output-run2.txt",
    "api-verify-report-14168.txt": "output/verify-report-14168.txt",
    "api-raw-gate-passes.txt": "output/raw-gate-passes.txt",
    "api-raw-third.txt": "output/raw-third.txt",
    "api-raw-k18cal.txt": "output/raw-k18cal.txt",
    "api-verify_14168_closed.py": "scripts/verify_14168_closed.py",
    "api-lane14168.sh": "scripts/lane14168.sh",
    "api-assemble_lane14168.py": "scripts/assemble_lane14168.py",
    "api-consolidate_lane14168.py": "scripts/consolidate_lane14168.py",
    "api-gen_manifest.py": "scripts/gen_manifest.py",
    "api-gen_results_14168.py": "scripts/gen_results_14168.py",
}
MAN = {}
for ln in rd(os.path.join(HERE, "api-MANIFEST-sha256.txt")).splitlines():
    h, p = ln.split(None, 1)
    MAN[p.strip()] = h
probs = []
for local, kitp in API.items():
    p = os.path.join(HERE, local)
    if not os.path.exists(p):
        probs.append(f"missing {local}")
        continue
    if sha(p) != MAN[kitp]:
        probs.append(f"pin {kitp}")
if not probs:
    ok("Q1", f"{len(API)} API-fetched kit files match the kit MANIFEST pins (2nd transport)")
else:
    fail("Q1", f"transport problems: {probs}")
# kit inputs vs lane-side copies
probs = []
n_in = 0
for r in ROWS:
    kp = MAN.get(f"input/r{r}.input.csv")
    lp = os.path.join(INP, f"r{r}.input.csv")
    if not os.path.exists(lp):
        probs.append(f"lane missing r{r}.input.csv")
        continue
    if sha(lp) != kp:
        probs.append(f"input r{r}")
    n_in += 1
if os.path.exists(os.path.join(INP, "k18.input.csv")) and sha(os.path.join(INP, "k18.input.csv")) == MAN["input/k18.input.csv"]:
    n_in += 1
else:
    probs.append("k18 input")
if not probs:
    ok("Q1", f"kit input pins == lane-side input copies byte-exact ({n_in} files incl. k18)")
else:
    fail("Q1", f"input transport: {probs[:5]}")

# ---------------- Q2: worklist + facts ----------------
if sha(WORKLIST) == WL_SHA:
    ok("Q2", f"probe worklist sha256 == pinned {WL_SHA[:16]}...")
else:
    fail("Q2", "worklist sha mismatch")
WL = {}
for ln in rd(WORKLIST).splitlines()[1:]:
    f = ln.split(",")
    if len(f) >= 6:
        WL[f[0]] = f
classes = {WL[str(r)][5] for r in ROWS}
if classes == {"14168"}:
    ok("Q2", "segment 5854..5911: 58 rows, serving_class uniform 14168")
else:
    fail("Q2", f"segment classes {classes}")
facts = {}
for ln in rd(os.path.join(HERE, "api-rows-facts.txt")).splitlines():
    row, key, legal = ln.split(",")
    facts[int(row)] = (key, legal)
probs = []
for r in ROWS:
    wl = WL[str(r)]
    if facts[r] != (wl[2] + ":" + wl[3], wl[4]):
        probs.append(f"r{r}")
if not probs:
    ok("Q2", "kit facts file == pinned worklist (key/legal) for all 58 rows")
else:
    fail("Q2", f"facts mismatches: {probs[:5]}")

# ---------------- Q3: gate ----------------
gate = {}
probs = []
gdist = {"1": 0, "2": 0}
for r in ROWS:
    d = rd(os.path.join(OUT, f"r{r}.done")).split()
    v, nodes, cap = d[0], d[1], d[2]
    gate[r] = (v, nodes, cap)
    gdist[v] = gdist.get(v, 0) + 1
    wl = WL[str(r)]
    nodes_set = set()
    for pp in range(1, 5):
        rep = [l for l in rd(os.path.join(OUT, f"r{r}.{cap}.pp{pp}.out")).splitlines() if l.startswith("replay,")]
        if len(rep) != 1:
            probs.append(f"r{r} pp{pp}: {len(rep)} replays")
            continue
        f = rep[0].split(",")
        nodes_set.add(f[7])
        if f[6] != v or f[7] != nodes or f[5] != cap:
            probs.append(f"r{r} pp{pp}: {f[6]}/{f[7]}/{f[5]} != {v}/{nodes}/{cap}")
        if f[9] != wl[2] or f[10] != wl[3] or f[3] != wl[4]:
            probs.append(f"r{r} pp{pp}: facts")
    if nodes_set != {nodes}:
        probs.append(f"r{r}: nodes_set {nodes_set}")
if not probs:
    ok("Q3", "gate: 58/58 rows 4/4 pp node-exact at the done cap, facts == worklist")
else:
    fail("Q3", f"gate problems: {probs[:6]}")
if gdist == {"1": 6, "2": 46 + 6} and {r for r in ROWS if gate[r][0] == "1"} == WIN_ROWS:
    ok("Q3", "gate distribution 6W/52L/0I; WIN rows {5856,5858,5861,5871,5874,5882} re-derived")
else:
    fail("Q3", f"gate distribution {gdist} WIN rows {sorted(r for r in ROWS if gate[r][0]=='1')}")
esc_actual = {r for r in ROWS if gate[r][2] == "30000000"}
if esc_actual == GATE_ESC:
    ok("Q3", f"gate 30M escalation rows re-derived: {sorted(esc_actual)}")
else:
    fail("Q3", f"gate escalations {sorted(esc_actual)} != {sorted(GATE_ESC)}")

# ---------------- Q4: third ----------------
third = {}
probs = []
tdist = {}
for r in ROWS:
    d = rd(os.path.join(OUT, f"r{r}.third.done")).split()
    tv, tnodes, tcap, marker = d[0], d[1], d[2], d[3] if len(d) > 3 else ""
    third[r] = (tv, tnodes, tcap, marker)
    tdist[tv] = tdist.get(tv, 0) + 1
    wl = WL[str(r)]
    fa = rd(os.path.join(OUT, f"r{r}.third.A.{tcap}")).strip().split(",")
    fb = rd(os.path.join(OUT, f"r{r}.third.B.{tcap}")).strip().split(",")
    if ",".join(fa[0:8] + fa[9:]) != ",".join(fb[0:8] + fb[9:]):
        probs.append(f"r{r}: A/B pair mismatch")
    if fa[5] != tv or fa[6] != tnodes or fa[11] != "clean":
        probs.append(f"r{r}: {fa[5]}/{fa[6]}/{fa[11]} vs {tv}/{tnodes}")
    if fa[9] != wl[2] or fa[10] != wl[3] or fa[3] != wl[4] or fa[4] != wl[4]:
        probs.append(f"r{r}: facts")
    if int(tnodes) >= int(tcap):
        probs.append(f"r{r}: nodes {tnodes} >= cap {tcap}")
    if marker != "pair-identical":
        probs.append(f"r{r}: marker {marker}")
if not probs:
    ok("Q4", "third: 58/58 rows A/B node-identical (wall excluded), clean, nodes<cap, facts == worklist")
else:
    fail("Q4", f"third problems: {probs[:6]}")
tesc_actual = {r for r in ROWS if third[r][2] == "30000000"}
if tesc_actual == THIRD_ESC:
    ok("Q4", f"third 30M caps re-derived: {sorted(tesc_actual)} (6 gate-escalation rows + r5865, r5910 third-only)")
else:
    fail("Q4", f"third caps {sorted(tesc_actual)} != {sorted(THIRD_ESC)}")

# ---------------- Q5: two-impl ----------------
if all(third[r][0] == gate[r][0] for r in ROWS):
    ok("Q5", "two-impl agreement 58/58, 0 conflicts")
else:
    fail("Q5", f"two-impl conflicts: {[r for r in ROWS if third[r][0] != gate[r][0]]}")

# ---------------- Q6: k18cal ----------------
k18_reps = []
for pp in (1, 2):
    rep = [l for l in rd(os.path.join(OUT, f"k18cal.pp{pp}.out")).splitlines() if l.startswith("replay,")]
    k18_reps.append(rep[0] if len(rep) == 1 else "BAD")
k18_third = rd(os.path.join(OUT, "k18cal.third.txt")).strip()
if all(r == "replay,0,5,88,0,15000000,2,2794769,5,1152921504606848033,268435456" for r in k18_reps) and k18_third.startswith("third,k18cal,5,88,88,2,3206199,1825665,"):
    ok("Q6", "k18cal: gate 2 passes node-exact (88,0,15000000,2,2794769) + third prefix third,k18cal,5,88,88,2,3206199,1825665 re-derived")
else:
    fail("Q6", f"k18cal: {k18_reps} / {k18_third[:60]}")

# ---------------- Q7: results CSV ----------------
probs = []
n_csv = 0
for ln in rd(os.path.join(HERE, "api-results-gate-14168.csv")).splitlines()[1:]:
    f = ln.split(",")
    r = int(f[0])
    if f[1] != WL[str(r)][2] + ":" + WL[str(r)][3] or f[2] != WL[str(r)][4]:
        probs.append(f"r{r} key/legal")
    if (f[3], f[4], f[5]) != (gate[r][2], gate[r][0], gate[r][1]):
        probs.append(f"r{r} gate {f[3:6]} vs {gate[r]}")
    if (f[6], f[7], f[8], f[9]) != (third[r][0], third[r][1], third[r][2], "identical"):
        probs.append(f"r{r} third {f[6:10]} vs {third[r]}")
    n_csv += 1
if n_csv == 58 and not probs:
    ok("Q7", "kit results CSV == this re-derivation for all 58 rows (gate + third values, caps, pair=identical)")
else:
    fail("Q7", f"results CSV problems: {probs[:6]} n={n_csv}")

# ---------------- Q8: kit bundled raws vs lane primary ----------------
probs = []
n_gate_lines = 0
for ln in rd(os.path.join(HERE, "api-raw-gate-passes.txt")).splitlines():
    if not ln.startswith("r"):
        continue
    m = re.match(r"r(\d+),(\d+),(pp\d),(.*)$", ln)
    if not m:
        probs.append(f"unparsed: {ln[:40]}")
        continue
    row, cap, pp, rest = m.group(1), m.group(2), m.group(3), m.group(4)
    if not rest.startswith("replay,"):
        continue  # comment / replay_done lines: not compared line-by-line
    n_gate_lines += 1
    fp = os.path.join(OUT, f"r{row}.{cap}.{pp}.out")
    if not os.path.exists(fp):
        probs.append(f"missing lane file r{row}.{cap}.{pp}.out")
        continue
    rep = [l for l in rd(fp).splitlines() if l.startswith("replay,")]
    if len(rep) != 1 or rep[0] != rest:
        probs.append(f"r{row}.{cap}.{pp}: raw mismatch")
if n_gate_lines == 256 and not probs:
    ok("Q8", f"kit raw-gate-passes.txt: {n_gate_lines} replay lines byte-equal to the lane primary raws (58x4 @15M + 6 escalations x4 @30M)")
else:
    fail("Q8", f"raw-gate problems: {probs[:5]} n={n_gate_lines}")
probs = []
n_third_lines = 0
for ln in rd(os.path.join(HERE, "api-raw-third.txt")).splitlines():
    m = re.match(r"r(\d+),(\d+),([AB]),(.*)$", ln)
    if not m:
        probs.append(f"unparsed: {ln[:40]}")
        continue
    row, cap, side, rest = m.groups()
    n_third_lines += 1
    fp = os.path.join(OUT, f"r{row}.third.{side}.{cap}")
    if not os.path.exists(fp):
        probs.append(f"missing r{row}.third.{side}.{cap}")
        continue
    if rd(fp).strip() != rest:
        probs.append(f"r{row}.{side}.{cap} mismatch")
if not probs:
    ok("Q8", f"kit raw-third.txt: {n_third_lines} lines byte-equal to lane third raws")
else:
    fail("Q8", f"raw-third problems: {probs[:5]} n={n_third_lines}")
probs = []
k18_expect = {
    "pp1": rd(os.path.join(OUT, "k18cal.pp1.out")).rstrip("\n"),
    "pp2": rd(os.path.join(OUT, "k18cal.pp2.out")).rstrip("\n"),
    "third": rd(os.path.join(OUT, "k18cal.third.txt")).strip(),
}
k18_bodies = {"pp1": [], "pp2": [], "third": []}
for ln in rd(os.path.join(HERE, "api-raw-k18cal.txt")).splitlines():
    m = re.match(r"k18cal,15000000,(pp1|pp2|third),(.*)$", ln)
    if not m:
        probs.append(f"unparsed: {ln[:40]}")
        continue
    tag, rest = m.groups()
    k18_bodies[tag].append(rest)
for tag in ("pp1", "pp2"):
    if "\n".join(k18_bodies[tag]) != k18_expect[tag]:
        probs.append(f"{tag}: body mismatch")
if k18_bodies["third"] and k18_bodies["third"][0] != k18_expect["third"]:
    probs.append("third: body mismatch")
if not probs:
    ok("Q8", "kit raw-k18cal.txt: tagged lines == lane k18cal raws (pp1/pp2/third bodies byte-equal)")
else:
    fail("Q8", f"raw-k18cal problems: {probs[:4]}")

# ---------------- Q9: MANIFEST pins ----------------
probs = []
n_pins = 0
for p, h in MAN.items():
    n_pins += 1
    if p in API.values():
        local = [k for k, v in API.items() if v == p][0]
        fp = os.path.join(HERE, local)
    elif p.startswith("input/"):
        fp = os.path.join(INP, p.split("/", 1)[1])
    elif p == "output/lane14168.log":
        fp = os.path.join(OUT, "lane14168.log")
    else:
        continue  # only files covered above
    if not os.path.exists(fp):
        probs.append(f"missing {p}")
        continue
    if sha(fp) != h:
        probs.append(f"pin {p}")
if not probs:
    ok("Q9", f"kit MANIFEST: {n_pins} pins; all resolvable pins recomputed and matched (kit-only raws covered by Q1/Q8 equality)")
else:
    fail("Q9", f"MANIFEST problems: {probs[:5]}")

# ---------------- Q10: dup anchors ----------------
def gate_of(dirpath, r):
    return rd(os.path.join(dirpath, f"r{r}.done")).split()


def third_of(dirpath, r):
    return rd(os.path.join(dirpath, f"r{r}.third.done")).split()


L12857 = os.path.join(KJ, "_n11-164th-class12857-lane", "output")
L143 = os.path.join(KJ, "_n11-143rd-gate-lane", "output")
L14161 = os.path.join(KJ, "_n11-220th-class14161-lane", "output")
L14171 = os.path.join(KJ, "_n11-218th-class14171-lane", "output")
# r5871 == r1275 (gate + third)
g = gate_of(L12857, 1275)
t = third_of(L12857, 1275)
if g[:3] == list(gate[5871][:3]) and t[:2] == list(third[5871][:2]):
    ok("Q10", f"r5871 == r1275 (12857 lane): gate {g[0]} @ {g[1]} + third {t[0]} @ {t[1]} node-exact")
else:
    fail("Q10", f"r5871 vs r1275: {g} {t} vs {gate[5871]} {third[5871]}")
# r5889 == r593 (gate anchor only)
g = gate_of(L143, 593)
if g[:3] == list(gate[5889][:3]):
    ok("Q10", f"r5889 == r593 (143rd gate lane): gate {g[0]} @ {g[1]} node-exact (anchor is gate-only; 14168 third {third[5889][1]} is the new two-impl measurement)")
else:
    fail("Q10", f"r5889 vs r593: {g} vs {gate[5889]}")
# r5896 == r646 (gate anchor only)
g = gate_of(L143, 646)
if g[:3] == list(gate[5896][:3]):
    ok("Q10", f"r5896 == r646 (143rd gate lane): gate {g[0]} @ {g[1]} node-exact (14168 third {third[5896][1]} new)")
else:
    fail("Q10", f"r5896 vs r646: {g} vs {gate[5896]}")
# r5902 == r5786 (gate + third, cross-lane)
g = gate_of(L14161, 5786)
t = third_of(L14161, 5786)
if g[:3] == list(gate[5902][:3]) and t[:2] == list(third[5902][:2]):
    ok("Q10", f"r5902 == r5786 (14161 lane): gate {g[0]} @ {g[1]} + third {t[0]} @ {t[1]} node-exact (closed dup-group candidate)")
else:
    fail("Q10", f"r5902 vs r5786: {g} {t} vs {gate[5902]} {third[5902]}")
# r5911 == r2777 (14171 lane; gate measured 06:40:05Z, third pair closed
# 06:44:32Z, both AFTER the kit was published at 06:14-06:15Z)
fp = os.path.join(L14171, "r2777.done")
tp = os.path.join(L14171, "r2777.third.done")
if os.path.exists(fp):
    g = rd(fp).split()
    t = rd(tp).split() if os.path.exists(tp) else None
    both = []
    if g[:3] == list(gate[5911][:3]):
        both.append(f"gate {g[0]} @ {g[1]} node-exact")
    if t is not None and t[:2] == list(third[5911][:2]) and t[3] == "pair-identical":
        both.append(f"third {t[0]} @ {t[1]} pair-identical node-exact")
    if len(both) == 2:
        ok("Q10", f"r5911 == r2777 (14171 lane, measured 06:40:05/06:44:32Z after kit publication): {' + '.join(both)} == r5911 (LOSS(2) @ {gate[5911][1]} / @ {third[5911][1]}) - the kit's r5911==r2777 obligation is FULLY DISCHARGED both sides; new closed dup-group candidate for the next census")
    elif both:
        ok("Q10", f"r5911 == r2777 partial: {both} (third in flight at snapshot)")
    else:
        fail("Q10", f"r5911 vs r2777: {g} {t} vs {gate[5911]} {third[5911]}")
else:
    print("Q10 note: r2777 not yet measured in the 14171 lane at snapshot time")
# open obligations
print("Q10 note: r5910==r5967 (14170) partner unmeasured - open obligation, node-exact prediction gate " + gate[5910][0] + " @ " + gate[5910][1] + " + third " + third[5910][0] + " @ " + third[5910][1])
print("Q10 note: r5906==r5850 (14165) staged-unstarted, no obligation per kit")

# ---------------- Q11: kit verify-output / report ----------------
vo = rd(os.path.join(HERE, "api-verify-output.txt"))
m = re.search(r"SUMMARY ok=(\d+) bad=(\d+)", vo)
n_pass = len([l for l in vo.splitlines() if l.startswith("PASS ")])
vr = rd(os.path.join(HERE, "api-verify-report-14168.txt"))
m2 = re.search(r"rows_total=(\d+) measured=(\d+) pending=(\d+)\nwin=(\d+) loss=(\d+) indef=(\d+)", vr)
m3 = re.search(r"two_impl_measured=(\d+) agree=(\d+)", vr)
if m and m.groups() == ("14", "0") and n_pass == 14 and m2 and m2.groups() == ("58", "58", "0", "6", "52", "0") and m3 and m3.groups() == ("58", "58"):
    ok("Q11", "kit verify-output 14/14 PASS + verify-report tallies (58 measured, 6W/52L, two-impl 58/58) consistent with this re-derivation")
else:
    fail("Q11", f"verify-output parse: ok={m and m.groups()} n_pass={n_pass} report={m2 and m2.groups()} {m3 and m3.groups()}")
if sha(os.path.join(HERE, "api-verify-output.txt")) == sha(os.path.join(HERE, "api-verify-output-run2.txt")):
    ok("Q11", "owner's 2 verify runs byte-identical (same sha256)")
else:
    fail("Q11", "owner verify runs differ")

# ---------------- Q12: boundary-row erratum candidate ----------------
b_prev, b_next = WL["5853"][5], WL["5912"][5]
kit_readme = rd(os.path.join(HERE, "api-README.md"))
claim = "boundary rows 5853=11598 / 5912=14165" in kit_readme
if b_prev == "14165" and b_next == "14170" and claim:
    ok("Q12", f"boundary-row erratum candidate machine-derived: kit README claims '5853=11598 / 5912=14165' but the pinned worklist gives 5853 -> {b_prev} and 5912 -> {b_next} (cosmetic, non-verdict; segment-internal claims unaffected)")
else:
    fail("Q12", f"boundary check: prev={b_prev} next={b_next} claim_present={claim}")

print(f"REPARSE_OK={N_OK} REPARSE_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
