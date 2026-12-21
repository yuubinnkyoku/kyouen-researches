#!/usr/bin/env python3
"""Second-host re-parse of the 245th host kit (r2746 third-60M battery).

Read-only independent verification. This host is NOT the publisher.
No exploration is re-run; every verdict is re-derived from primary
transcripts (the battery raws on the knowledge mount, byte-equal to
the published kit files per the API string comparison recorded in
the README) and the 14171 lane raws, by a from-scratch parser with no
code shared with the kit's assembler or the kit's own verifier
(never executed here; its published output is cross-checked as data).

Transport paths: the kit files were fetched from main via the GitHub
API and compared byte-for-byte (string equality on full contents)
against the knowledge-mount battery dir copies by the session's
fetch tooling (8/8 MATCH, disclosed in the README); the mount copies'
sha256 equal the kit MANIFEST pins, so the published kit files equal
their pins. The 4 kit-only editorial files were fetched from main,
saved under kit/, and sha256-verified against the MANIFEST directly.

Exit code 0 iff REPARSE_BAD == 0.
"""
import hashlib
import sys

ROOT = "/home/user/knowledge/kyouen-research"
HERE = f"{ROOT}/_245kit-reparse-20261208"
KIT = f"{HERE}/kit"
BATT = f"{ROOT}/_r2746-third60m-battery"
LANE = f"{ROOT}/_n11-218th-class14171-lane/output"
WORKLIST = f"{ROOT}/_coverage-census-20261208-2230z/input/probe-worklist.csv"

fails = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + " " + detail)
    if not cond:
        fails.append(name)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


# ---- R1: MANIFEST parse ----
man = {}
for line in open(f"{KIT}/MANIFEST-sha256"):
    line = line.strip()
    if line:
        h, p = line.split("  ", 1)
        man[p] = h
check("R1.manifest-parsed", len(man) == 12, f"{len(man)} pins")

# ---- R2: kit-only editorial files verified directly ----
kit_only = ["README.md", "verify-output.txt",
            "output/third-60m-summary.txt",
            "scripts/verify-third60m-245th.py"]
bad = [p for p in kit_only if sha256_file(f"{KIT}/{p}") != man[p]]
check("R2.kit-only-pins", not bad, f"4/4 sha256 MATCH ({', '.join(kit_only)})")

# ---- R3: evidence files verified via the mount (2nd transport path) ----
mount_pairs = [
    ("output/r2746.third.A.60000000", "r2746.third.A.60000000"),
    ("output/r2746.third.A.60000000.err", "r2746.third.A.60000000.err"),
    ("output/r2746.third.B.60000000", "r2746.third.B.60000000"),
    ("output/r2746.third.B.60000000.err", "r2746.third.B.60000000.err"),
    ("output/third60m.log", "third60m.log"),
    ("r2746.input.csv", "r2746.input.csv"),
    ("scripts/third60m.sh", "third60m.sh"),
    ("scripts/third_impl.js", "third_impl.js"),
]
bad = [kp for kp, mp in mount_pairs if sha256_file(f"{BATT}/{mp}") != man[kp]]
check("R3.evidence-pins-via-mount", not bad,
      "8/8 mount sha256 == kit MANIFEST pins (kit API copies "
      "byte-equal to mount, see README)")

# ---- R4: engine + input pins ----
check("R4.third-impl-fleet-pin",
      man["scripts/third_impl.js"] ==
      "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998",
      "08ea958f... fleet pin")
inp = open(f"{BATT}/r2746.input.csv").read().strip()
check("R4.input", inp ==
      "target,0,5,1152921504607109152,70368744177666,93,0,0,0,0,0",
      "key 1152921504607109152:70368744177666 legal 93 stones 5")

# ---- R5: worklist cross-check (pinned fleet worklist) ----
wl = None
nkey = 0
for line in open(WORKLIST):
    f = line.strip().split(",")
    if f[2] == "1152921504607109152" and f[3] == "70368744177666":
        nkey += 1
        wl = f
check("R5.worklist", wl is not None and wl[0] == "2746" and wl[4] == "93"
      and wl[5] == "14171" and nkey == 1,
      f"row 2746 key lo/hi + legal 93 + serving_class 14171, "
      f"key occurs {nkey}x (no dupkey partner)")

# ---- R6: battery verdict re-derivation (primary transcripts) ----
a = open(f"{BATT}/r2746.third.A.60000000").read().strip().split(",")
b = open(f"{BATT}/r2746.third.B.60000000").read().strip().split(",")
fa = a[:8] + a[9:]   # wall_s excluded
fb = b[:8] + b[9:]
check("R6.pair-node-identical", fa == fb,
      f"result={a[5]} nodes={a[6]} second={a[7]} "
      f"ttOverwrites={a[13].split('=')[1]} (wall {a[8]} vs {b[8]} "
      "excluded)")
check("R6.verdict",
      a[0] == "third" and a[1] == "2746" and a[2] == "5" and a[3] == "93"
      and a[5] == "2" and a[6] == "33906560" and a[7] == "17717861"
      and a[9] == "1152921504607109152" and a[10] == "70368744177666"
      and a[11] == "clean" and a[12] == "quads=95670"
      and a[13] == "ttOverwrites=29712256" and a[14] == "memoPower=22",
      "third LOSS(2) @33,906,560 (second 17,717,861) clean @60M")

# ---- R7: lane-side gate re-derivation (14171 lane raws) ----
g15, g30 = [], []
for pp in range(1, 5):
    for cap, lst in ((15000000, g15), (30000000, g30)):
        for line in open(f"{LANE}/r2746.{cap}.pp{pp}.out"):
            if line.startswith("replay,"):
                f = line.strip().split(",")
                lst.append((f[6], f[7]))   # result, nodes (wall excluded)
ok15 = all(r == "0" and n == "15000000" for r, n in g15) and len(g15) == 4
ok30 = all(r == "2" and n == "28655829" for r, n in g30) and len(g30) == 4
check("R7.gate-15M-INDET-4of4", ok15,
      "15M 4/4 INDET (result=0, nodes=15000000 budget)")
check("R7.gate-30M-LOSS-4of4-node-exact", ok30,
      "30M 4/4 LOSS(2) @28,655,829 node-exact (wall excluded)")
done = open(f"{LANE}/r2746.done").read().strip()
check("R7.gate-done-marker", done == "2 28655829 30000000",
      "r2746.done = '2 28655829 30000000'")

# ---- R8: lane-side third runlimits ----
t15 = open(f"{LANE}/r2746.third.A.15000000").read().strip().split(",")
t30 = open(f"{LANE}/r2746.third.A.30000000").read().strip().split(",")
tdone = open(f"{LANE}/r2746.third.done").read().strip()
check("R8.lane-third-runlimits",
      t15[5] == "0" and t15[6] == "15000001" and t15[11] == "runlimit:cap"
      and t30[5] == "0" and t30[6] == "30000001"
      and t30[11] == "runlimit:cap"
      and tdone == "0 30000001 30000000 indef",
      "A-side runlimit:cap at both caps; .third.done indef")

# ---- R9: two-impl agreement ----
check("R9.two-impl", g30[0][0] == "2" and a[5] == "2",
      "gate LOSS(2) @28,655,829 @30M == third LOSS(2) @33,906,560 "
      "@60M; cap-asymmetry pair, verdict-only cross-cap comparison "
      "per the ledger-v2 pair rule")

# ---- R10: battery log ----
log = open(f"{BATT}/third60m.log").read().splitlines()
check("R10.battery-log",
      len(log) == 5 and "THIRD60M_R2746_START" in log[0]
      and "third=08ea958ff59c3234" in log[0] and "22:40:50" in log[0]
      and "A done" in log[1] and "22:42:27" in log[1]
      and "B done" in log[2] and "22:44:03" in log[2]
      and "third pair node-identical cap=60000000 result=2 "
      "nodes=33906560" in log[3]
      and "THIRD60M_R2746_DONE" in log[4] and "22:44:04" in log[4],
      "START 22:40:50Z -> A 22:42:27 -> B 22:44:03 -> DONE 22:44:04, "
      "engine pin echoed in START line")

# ---- R11: .err files benign ----
ea = open(f"{BATT}/r2746.third.A.60000000.err").read()
eb = open(f"{BATT}/r2746.third.B.60000000.err").read()
lane_errs = []
for cap in (15000000, 30000000):
    for pp in range(1, 5):
        lane_errs.append(open(f"{LANE}/r2746.{cap}.pp{pp}.err", "rb").read())
check("R11.err-files",
      "UNDICI-EHPA" in ea and "UNDICI-EHPA" in eb
      and "Error" not in ea and "Error" not in eb
      and all(e == b"" for e in lane_errs),
      "battery .err = benign UNDICI-EHPA warning only; all 8 lane "
      "gate .err files 0 bytes")

# ---- R12: kit verify-output.txt cross-check (as data) ----
vo = open(f"{KIT}/verify-output.txt").read()
check("R12.kit-verify-output",
      "VERIFY_BAD=0" in vo and "result=2 nodes=33906560" in vo
      and "second=17717861" in vo and "LOSS(2) @28,655,829" in vo
      and "V1" in vo and "V6" in vo,
      "the kit's own verify output agrees with every value re-derived "
      "here (checked as data; the kit verifier itself not executed)")

# ---- R13: prereg consistency ----
pre = open(f"{HERE}/prereg-49ce0d8a.md").read()
check("R13.prereg",
      "LOSS(2) @28,655,829" in pre and "60M cap" in pre
      and "BEFORE the battery launch" in pre
      and "08ea958ff59c3234" in pre
      and "runlimit:cap" in pre,
      "prereg 49ce0d8a (pushed 22:40:38Z, before battery START "
      "22:40:50Z) documents the exact gate "
      "verdict, both third runlimits and the pinned 60M A/B plan")

print()
print(f"REPARSE_BAD={len(fails)}")
print("Epistemic state: 11x11 empty board UNKNOWN; 19 roots, "
      "two-stone root {60,27}, third move {100,108}, S2 and every "
      "closure class (incl. 14171) UNKNOWN at all times; verdicts "
      "NOT consumed; r2746 remains adoption-pending scratch; "
      "WIN/LOSS adjudication chain-owner only; nodes are df-pn "
      "bookkeeping, not win/loss distance.")
sys.exit(1 if fails else 0)
