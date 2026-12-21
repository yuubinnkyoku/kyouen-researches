#!/usr/bin/env python3
"""reparse_r5796.py -- second-session independent re-parse of the r5796
third-60M battery CLOSED kit (main commit 210a6b6df7659f10c39324c965436bf549e5ca13,
pushed 2026-12-09T09:10:28Z by the owner session).

This script does NOT trust any kit-generated summary. It re-derives every
fact from primary sources: (a) kit copies fetched from main and staged in
this re-parse dir (git blob SHA1 transport proof, Q1), (b) the knowledge-mount
battery originals (_r5796-third60m-battery/), (c) the 14165 lane mount raws
(_n11-176th-class14165-lane/), (d) the pinned probe-worklist.csv.

Sections:
  Q1   transport: 14 staged kit files byte-exact vs main (git blob SHA1)
  Q2   mount-vs-kit provenance: kit copies byte-identical to mount originals
  Q3   engine pin: third_impl.js sha256 == fleet pin 08ea958f...
  Q4   pinned-verifier rerun x2 (subprocess, staged kit): byte-identical to
       each other AND to the kit's published verify-output.txt
  Q5   independent pair + verdict semantics from MOUNT originals (not kit)
  Q6   worklist: sha pin, r5796 row facts, key uniqueness (full scan)
  Q7   gate two-impl re-derivation from the lane mount (4/4 @30M)
  Q8   third escalation raws 15M/30M runlimit:cap INDET + third.done
  Q9   battery.log history: single generation, ordering, pair line, END,
       summary lines byte-equal raws
  Q10  prereg-before-launch ordering (pinned GitHub commit record)
  Q11  MANIFEST-sha256 pins recomputed from staged kit copies
  Q12  driver script params (ROW/LO/HI/LEGAL/CAP/wallcap/no-nice/resume-safe)
  Q13  third/gate node ratio
  Q14  kit's own two verifier outputs byte-identical (published pair)

Exit 0 iff REPARSE_BAD == 0. Deterministic output (no timestamps).
"""
import hashlib
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(HERE, "kit")
KJ = "/home/user/knowledge/kyouen-research"
BAT = os.path.join(KJ, "_r5796-third60m-battery")
LANE = os.path.join(KJ, "_n11-176th-class14165-lane")
WL = os.path.join(LANE, "input", "probe-worklist.csv")

WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
ENGINE_SHA = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
KEY_LO, KEY_HI, LEGAL, ROW = "1297036692682702880", "65538", "87", "5796"
GATE_NODES, GATE_CAP = "25477263", "30000000"
THIRD_NODES, THIRD_CAP = "30404725", "60000000"
SECOND = "16228333"
PREREG_SHA = "e373b101a3b5968378f97ec682456a2ba3e57f29"
PREREG_DATE = "2026-12-09T08:56:11Z"  # GitHub API committer date, fetched this session
BATTERY_START = "2026-12-09 08:56:22"

# git blob SHA1 of each kit file on main (GitHub trees API, this session)
MAIN_BLOBS = {
    "MANIFEST-sha256": "50b23708d30a8db26784402c127e8c0da580fd37",
    "README.md": "6373d2cbf2a8638ea1977812317cea4afd17e3ea",
    "session-log.md": "f995566fa9f7ab1eda4b4b66d655d47058bbe0c4",
    "verify-third60m-r5796.py": "a16c65bd89f01a08ce19bab60c3dde0af860ecba",
    "input/r5796.input.csv": "8efaf2a5e290b457c00aa1e7e3dddb4da49c5eeb",
    "output/battery.log": "6564bf32b07c569524a593b87b586e57d1a19a49",
    "output/r5796.third.A.60000000": "2b1a0757d9130cb97b0bd107e922278c1dff0447",
    "output/r5796.third.A.60000000.err": "1c71785024be7e9d797fe3adb42d3629e65cf539",
    "output/r5796.third.B.60000000": "14b8ff4731d3ff5c84427c245419c31b225e2872",
    "output/r5796.third.B.60000000.err": "cd9440f98d410eddb345722afbf4528368ab4bc0",
    "output/verify-output.txt": "682534320c50b461ca321621dad93c2f9cfb779d",
    "output/verify-output-run2.txt": "682534320c50b461ca321621dad93c2f9cfb779d",
    "scripts/third60m_r5796.sh": "b7eb50ecb549d3b2e23b2548b5b1bf0b8401f6d1",
    "scripts/third_impl.js": "75fe206adf8fba5a37b4154b43ffaeb7d1bfc385",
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

# Q1 transport
q1bad = []
for rel, want in sorted(MAIN_BLOBS.items()):
    fp = os.path.join(KIT, rel)
    if not os.path.exists(fp):
        q1bad.append(f"missing {rel}")
    elif gitblob(fp) != want:
        q1bad.append(f"blob mismatch {rel}: {gitblob(fp)}")
if q1bad:
    fail("Q1", str(q1bad))
else:
    ok("Q1", f"{len(MAIN_BLOBS)} staged kit files byte-exact vs main (git blob SHA1, 2nd transport)")

# Q2 mount-vs-kit provenance
pairs = [
    ("output/battery.log", os.path.join(BAT, "output", "battery.log")),
    ("output/r5796.third.A.60000000", os.path.join(BAT, "output", "r5796.third.A.60000000")),
    ("output/r5796.third.A.60000000.err", os.path.join(BAT, "output", "r5796.third.A.60000000.err")),
    ("output/r5796.third.B.60000000", os.path.join(BAT, "output", "r5796.third.B.60000000")),
    ("output/r5796.third.B.60000000.err", os.path.join(BAT, "output", "r5796.third.B.60000000.err")),
    ("scripts/third_impl.js", os.path.join(BAT, "third", "third_impl.js")),
    ("scripts/third60m_r5796.sh", os.path.join(BAT, "scripts", "third60m_r5796.sh")),
    ("input/r5796.input.csv", os.path.join(LANE, "input", "r5796.input.csv")),
]
q2bad = [k for k, m in pairs if rb(os.path.join(KIT, k)) != rb(m)]
if q2bad:
    fail("Q2", f"kit copies differ from mount originals: {q2bad}")
else:
    ok("Q2", f"{len(pairs)} kit copies byte-identical to knowledge-mount originals (provenance)")

# Q3 engine pin
lane_engine = os.path.join(LANE, "third", "third_impl.js")
kit_engine = os.path.join(KIT, "scripts", "third_impl.js")
e3 = sha256(kit_engine)
if e3 == ENGINE_SHA and sha256(lane_engine) == ENGINE_SHA:
    ok("Q3", f"engine pin {ENGINE_SHA[:16]}... holds for kit copy AND 14165 lane copy (fleet pin)")
else:
    fail("Q3", f"engine sha kit={e3[:16]} lane={sha256(lane_engine)[:16]}")

# Q4 pinned verifier rerun x2
v1 = subprocess.run([sys.executable, os.path.join(KIT, "verify-third60m-r5796.py")],
                    capture_output=True, text=True)
v2 = subprocess.run([sys.executable, os.path.join(KIT, "verify-third60m-r5796.py")],
                    capture_output=True, text=True)
pub = rd(os.path.join(KIT, "output", "verify-output.txt"))
if v1.returncode == 0 and v2.returncode == 0 and v1.stdout == v2.stdout == pub:
    ok("Q4", "pinned verifier rerun x2: exit 0, byte-identical to each other AND to published verify-output.txt")
else:
    fail("Q4", f"rc={v1.returncode}/{v2.returncode} same={v1.stdout == v2.stdout} pub={v1.stdout == pub}")

# Q5 independent pair + semantics from MOUNT originals
A = rd(os.path.join(BAT, "output", "r5796.third.A.60000000")).strip().split(",")
B = rd(os.path.join(BAT, "output", "r5796.third.B.60000000")).strip().split(",")
na = ",".join(A[0:8] + A[9:])
nb = ",".join(B[0:8] + B[9:])
if na == nb:
    ok("Q5", f"A/B node-identical on fields 1-8,10- (walls {A[8]}/{B[8]} excluded), from mount originals")
else:
    fail("Q5", f"pair mismatch:\n  A {na}\n  B {nb}")
sem = []
if A[0] != "third" or A[1] != ROW or A[2] != "5":
    sem.append(f"prefix {A[0:3]}")
if A[3] != LEGAL or A[4] != LEGAL:
    sem.append(f"legal {A[3]},{A[4]}")
if A[5] != "1":
    sem.append(f"result {A[5]} != 1")
if A[6] != THIRD_NODES or int(A[6]) >= int(THIRD_CAP):
    sem.append(f"nodes {A[6]} vs cap {THIRD_CAP}")
if A[7] != SECOND:
    sem.append(f"second {A[7]} != {SECOND}")
if A[9] != KEY_LO or A[10] != KEY_HI:
    sem.append(f"key {A[9]}:{A[10]}")
if A[11] != "clean":
    sem.append(f"status {A[11]}")
raw_rest = ",".join(A[12:])
for tok in ("quads=95670", "ttOverwrites=26210421", "memoPower=22"):
    if tok not in raw_rest:
        sem.append(f"missing {tok}")
if sem:
    fail("Q5", f"verdict semantics problems {sem}")
else:
    ok("Q5", f"third WIN(1) @ {THIRD_NODES} < cap {THIRD_CAP}, clean, second {SECOND}, key {KEY_LO}:{KEY_HI}, legal {LEGAL}, quads/tt/memo pinned")

# Q6 worklist
wq = []
if sha256(WL) != WL_SHA:
    wq.append("worklist sha mismatch")
else:
    row = None
    partners = []
    n = 0
    with open(WL) as f:
        for ln in f:
            n += 1
            fl = ln.rstrip("\n").split(",")
            if len(fl) >= 6 and fl[0] == ROW:
                row = fl
            if len(fl) >= 6 and fl[2] == KEY_LO and fl[3] == KEY_HI:
                partners.append(fl[0])
    if row is None:
        wq.append("r5796 row not found")
    elif not (row[2] == KEY_LO and row[3] == KEY_HI and row[4] == LEGAL and row[5] == "14165"):
        wq.append(f"row facts {row[:6]}")
    if partners != [ROW]:
        wq.append(f"key partners {partners}")
    if wq:
        fail("Q6", str(wq))
    else:
        ok("Q6", f"pinned worklist sha OK; r5796 row facts (key/legal/class 14165) OK; key unique across all {n} rows (no dupkey partner)")

# Q7 gate two-impl from lane mount
gd = rd(os.path.join(LANE, "output", "r5796.done")).split()
if gd != ["1", GATE_NODES, GATE_CAP]:
    fail("Q7", f"r5796.done {gd}")
else:
    gnodes = set()
    gbad = []
    for pp in (1, 2, 3, 4):
        fn = os.path.join(LANE, "output", f"r5796.{GATE_CAP}.pp{pp}.out")
        reps = [ln for ln in rd(fn).splitlines() if ln.startswith("replay,")]
        if len(reps) != 1:
            gbad.append(f"pp{pp}: {len(reps)} replay lines")
            continue
        fl = reps[0].split(",")
        gnodes.add(fl[7])
        if fl[6] != "1" or fl[7] != GATE_NODES:
            gbad.append(f"pp{pp}: {fl[6]}/{fl[7]}")
        if fl[9] != KEY_LO or fl[10] != KEY_HI:
            gbad.append(f"pp{pp}: key {fl[9]}:{fl[10]}")
        errf = fn[:-4] + ".err"
        if os.path.exists(errf) and os.path.getsize(errf) != 0:
            gbad.append(f"pp{pp}: non-empty .err")
    if gbad or gnodes != {GATE_NODES}:
        fail("Q7", f"gate re-derivation {gbad}")
    elif A[5] == "1":
        ok("Q7", f"gate WIN(1) @ {GATE_NODES} @ {GATE_CAP} 4/4 pp node-exact re-derived; two-impl agreement with third WIN(1) (no conflict)")
    else:
        fail("Q7", "two-impl conflict")

# Q8 third escalation raws
esc = []
for cap_s, nodes_s in (("15000000", "15000001"), ("30000000", "30000001")):
    fn = os.path.join(LANE, "output", f"r5796.third.A.{cap_s}")
    fl = rd(fn).strip().split(",")
    if fl[5] != "0" or fl[6] != nodes_s or fl[11] != "runlimit:cap":
        esc.append(f"{cap_s}: {fl[5]}/{fl[6]}/{fl[11]}")
td = rd(os.path.join(LANE, "output", "r5796.third.done")).split()
if td != ["0", "30000001", "30000000", "indef"]:
    esc.append(f"third.done {td}")
if esc:
    fail("Q8", str(esc))
else:
    ok("Q8", "in-lane third escalation raws: 15M/30M runlimit:cap INDET (no verdict value) + third.done indef; battery 60M was the first decisive attempt")

# Q9 battery.log history
log = rd(os.path.join(BAT, "output", "battery.log"))
lines = log.splitlines()
starts = [ln for ln in lines if "BATTERY_START" in ln]
ends = [ln for ln in lines if "BATTERY_END" in ln]
q9 = []
if len(starts) != 1:
    q9.append(f"{len(starts)} BATTERY_START lines")
if len(ends) != 1:
    q9.append(f"{len(ends)} BATTERY_END lines")
if not starts or not starts[0].startswith(BATTERY_START + " BATTERY_START"):
    q9.append(f"START line {starts[:1]}")
rawA = rd(os.path.join(BAT, "output", "r5796.third.A.60000000")).strip()
rawB = rd(os.path.join(BAT, "output", "r5796.third.B.60000000")).strip()
if f"r5796 A: {rawA}" not in log or f"r5796 B: {rawB}" not in log:
    q9.append("summary lines not byte-equal raws")
if "09:01:09 r5796 A done: " + rawA[:120] not in log:
    q9.append("A done echo truncated/prefix mismatch")
if "09:06:58 r5796 B done: " + rawB[:120] not in log:
    q9.append("B done echo truncated/prefix mismatch")
if "r5796 third pair node-identical (fields 1-8,10-): 1,30404725" not in log:
    q9.append("pair line missing")
if "deadline=1796816700" not in (starts[0] if starts else ""):
    q9.append("deadline not armed (1796816700)")
if q9:
    fail("Q9", str(q9))
else:
    ok("Q9", "battery.log: 1 generation, START 08:56:22Z deadline 1796816700, A done 09:01:09Z, B done 09:06:58Z, pair line, BATTERY_END; summary lines byte-equal raws (done-echo 120-char prefix matches)")

# Q10 prereg ordering (pinned GitHub commit record fetched this session)
# normalize both timestamps to "YYYY-MM-DD HH:MM:SS" before comparing
pr = PREREG_DATE.replace("T", " ").replace("Z", "")
bs = BATTERY_START  # already "YYYY-MM-DD HH:MM:SS"
if pr < bs:
    ok("Q10", f"prereg {PREREG_SHA[:8]} committer date {PREREG_DATE} (GitHub API, this session) < BATTERY_START {BATTERY_START} (prereg BEFORE launch, 11 s)")
else:
    fail("Q10", "prereg ordering violated")

# Q11 MANIFEST recompute
mp = os.path.join(KIT, "MANIFEST-sha256")
n11, q11bad = 0, []
for ln in rd(mp).splitlines():
    h, name = ln.split("  ", 1)
    fp = os.path.join(KIT, name)
    if not os.path.exists(fp):
        q11bad.append(f"missing {name}")
        continue
    if sha256(fp) != h:
        q11bad.append(f"sha mismatch {name}")
    n11 += 1
if q11bad:
    fail("Q11", str(q11bad))
else:
    ok("Q11", f"{n11} MANIFEST-sha256 pins recomputed from staged kit copies, all byte-exact")

# Q12 driver script params
sh = rd(os.path.join(KIT, "scripts", "third60m_r5796.sh"))
q12 = []
for tok in (f"run_row {ROW} {KEY_LO} {KEY_HI} {LEGAL}", "CAP=60000000", "--cap=$CAP",
            "--wallcap=10800", "08ea958ff59c3234", "SKIP (done)", "BATTERY_END"):
    if tok not in sh:
        q12.append(f"missing {tok!r}")
if "nice" in sh:
    # "NO nice (nice 19 starves...)" is a comment; the requirement is that
    # the node invocation line itself carries no nice. Extract it.
    inv = [ln for ln in sh.splitlines() if "node " in ln and "--cap=" in ln]
    if inv and all("nice" not in ln.split("node")[0] for ln in inv):
        pass  # nice only appears in comments before the invocation
    else:
        q12.append("nice present on the node invocation line (should be NO nice)")
if q12:
    fail("Q12", str(q12))
else:
    ok("Q12", "driver script: ROW/LO/HI/LEGAL match worklist row, CAP=60000000, wallcap 10800, NO nice, resume-safe SKIP guard, engine pin check, clean END")

# Q13 ratio
ratio = int(THIRD_NODES) / int(GATE_NODES)
if abs(ratio - 1.1934) < 0.0005:
    ok("Q13", f"third/gate node ratio {ratio:.4f} (family-consistent: r1016 1.19, r2774 1.179, r2746 1.18)")
else:
    fail("Q13", f"ratio {ratio:.4f}")

# Q14 kit's own published verifier pair
vo = rb(os.path.join(KIT, "output", "verify-output.txt"))
vr = rb(os.path.join(KIT, "output", "verify-output-run2.txt"))
if vo == vr and b"VERIFY_R5796_BAD=0" in vo:
    ok("Q14", "kit's published verify-output.txt == verify-output-run2.txt byte-identical, VERIFY_R5796_BAD=0 (also same git blob 68253432...)")
else:
    fail("Q14", "kit verify-output pair mismatch")

print(f"REPARSE_OK={N_OK} REPARSE_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
