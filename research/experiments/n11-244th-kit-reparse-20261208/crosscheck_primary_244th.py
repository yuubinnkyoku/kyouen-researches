#!/usr/bin/env python3
"""Primary-transcript cross-check for the 244th host kit
(class-15453 segment 1561-1615).

The 15453 lane's output directory survives on the persistent lane
mount (_n11-170th-class15453-lane/output), a transport path
independent of the GitHub kit. This script compares the kit's
gathered raws against the mount and rebuilds them from the primary
per-pass / per-side transcripts, verifying the evidence chain
primary transcripts -> gathered raws -> kit at byte granularity.

Local snapshot: /home/user/kwork244/lane/output (cp -r ~22:4xZ from
the persistent knowledge mount; targeted copy of this lane's output
dir only). Kit copy: /home/user/kwork244/kit (fetched from main).
Exit code 0 iff CROSSCHECK_BAD == 0.
"""
import hashlib
import re
import sys
from collections import defaultdict

KIT = "/home/user/kwork244/kit"
LANE = "/home/user/kwork244/lane/output"
ROWS = list(range(1561, 1616))
CAP15, CAP30 = 15000000, 30000000
ESC = [1564, 1571, 1572, 1585, 1590, 1593, 1594, 1596, 1597, 1604, 1606]

fails = []


def check(name, cond, detail=""):
    if cond:
        print(f"PASS {name} {detail}")
    else:
        print(f"FAIL {name} {detail}")
        fails.append(f"{name}: {detail}")


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def rb(path):
    with open(path, "rb") as f:
        return f.read()


# ------------------------------------------------------------- L1 gathered
l1_files = [
    ("lane15453.log", "output/lane15453.log"),
    ("raw-k18cal.txt", "output/raw-k18cal.txt"),
    ("raw-third.txt", "output/raw-third.txt"),
    ("results-gate-15453.csv", "output/results-gate-15453.csv"),
    ("verify-report-15453.txt", "output/verify-report-15453.txt"),
]
l1_bad = []
for mount_name, kit_rel in l1_files:
    if rb(f"{LANE}/{mount_name}") != rb(f"{KIT}/{kit_rel}"):
        l1_bad.append(mount_name)
gate_parts = b"".join(rb(f"{KIT}/output/raw-gate-passes.txt.part{i}of3")
                     for i in (1, 2, 3))
if gate_parts != rb(f"{LANE}/raw-gate-passes.txt"):
    l1_bad.append("raw-gate-passes.txt (3-part concat vs mount)")
check("L1.gathered-byte-exact", not l1_bad,
      "6/6 gathered files byte-exact kit vs mount (incl. 3-part "
      "line-aligned split reconstruction)" + (f" bad={l1_bad}" if l1_bad else ""))

# --------------------------------------- L2 rebuild gate raws from primary
expected_lines = []
for r in ROWS:
    caps = [CAP15] + ([CAP30] if r in ESC else [])
    for cap in caps:
        for pp in (1, 2, 3, 4):
            p = f"{LANE}/r{r}.{cap}.pp{pp}.out"
            prefix = f"r{r},{cap},pp{pp},"
            for ln in rb(p).decode().splitlines():
                expected_lines.append(prefix + ln)
rebuilt = "\n".join(expected_lines) + "\n"
check("L2.gate-rebuild", rebuilt.encode() == rb(f"{LANE}/raw-gate-passes.txt"),
      f"raw-gate-passes.txt rebuilt byte-exactly from {len(expected_lines)//4} "
      f"primary per-pass .out transcripts (264 passes = 55x4 @15M + 11x4 @30M)")

# -------------------------------------- L3 rebuild third raws from primary
third_lines = []
for r in ROWS:
    sides = [("A", CAP15)]
    if r in ESC or r == 1610:
        sides.append(("A", CAP30))
    if r in (1564, 1572):
        pass  # no B side (gate-INDET / third runlimit at resolving cap)
    elif r in ESC or r == 1610:
        sides.append(("B", CAP30))
    else:
        sides.append(("B", CAP15))
    for side, cap in sides:
        p = f"{LANE}/r{r}.third.{side}.{cap}"
        content = rb(p).decode().strip()
        third_lines.append(f"r{r},{cap},{side},{content}")
rebuilt3 = "\n".join(third_lines) + "\n"
check("L3.third-rebuild", rebuilt3.encode() == rb(f"{LANE}/raw-third.txt"),
      f"raw-third.txt rebuilt byte-exactly from {len(third_lines)} primary "
      f"per-side third files (55 A@15M + 12 A@30M + 43 B@15M + 10 B@30M)")

# ------------------------------------------------- L4 done markers vs kit
gate = {}   # re-derive gate verdicts from primary .done markers
third = {}
m4_bad = []
for r in ROWS:
    d = open(f"{LANE}/r{r}.done").read().split()
    verdict, nodes, cap = int(d[0]), int(d[1]), int(d[2])
    gate[r] = (cap, verdict, nodes)
    t = open(f"{LANE}/r{r}.third.done").read().split()
    tv, tn, tcap = int(t[0]), int(t[1]), int(t[2])
    tag = t[3] if len(t) > 3 else ""
    if r in (1564, 1572):
        if tag != "indef" or tv != 0:
            m4_bad.append((r, f"expected indef marker, got {t}"))
    else:
        if tag != "pair-identical":
            m4_bad.append((r, f"expected pair-identical, got {t}"))
        third[r] = (tcap, tv, tn)
check("L4.done-markers", not m4_bad,
      "55 gate .done + 55 .third.done markers consistent (53 "
      "pair-identical, r1564/r1572 indef)" + (f" bad={m4_bad[:4]}" if m4_bad else ""))

# cross-check markers against the kit's consolidated CSV
csv = {}
with open(f"{KIT}/output/results-gate-15453.csv") as f:
    next(f)
    for line in f:
        p = line.strip().split(",")
        if p and p[0]:
            csv[int(p[0])] = p
m4c_bad = []
for r in ROWS:
    p = csv[r]
    if (int(p[3]), int(p[4]), int(p[5])) != gate[r]:
        m4c_bad.append((r, "gate vs .done marker"))
    if r in third:
        if (int(p[8]), int(p[6]), int(p[7])) != third[r]:
            m4c_bad.append((r, "third vs .third.done marker"))
    else:
        if (p[6], p[7], p[8]) != ("None", "None", "None"):
            m4c_bad.append((r, "expected None third fields"))
check("L4.markers-vs-csv", not m4c_bad,
      "primary .done markers == kit results CSV on all 55 rows"
      + (f" bad={m4c_bad[:4]}" if m4c_bad else ""))

# ----------------------------------------------------- L5 err files 0-byte
import os
err_files = [f for f in os.listdir(LANE) if f.endswith(".err")]
err_nonempty = [f for f in err_files if os.path.getsize(f"{LANE}/{f}") != 0]
check("L5.err-files", len(err_files) == 266 and not err_nonempty,
      f"{len(err_files)} .err files (264 gate passes + 2 k18cal), all "
      f"0 bytes" + (f" nonempty={err_nonempty[:4]}" if err_nonempty else ""))

# ------------------------------------------------ L6 full file inventory
inv = defaultdict(int)
pat_pp = re.compile(r"^r(\d+)\.(15000000|30000000)\.pp[1-4]\.(out|err)$")
pat_done = re.compile(r"^r(\d+)\.done$")
pat_third = re.compile(r"^r(\d+)\.third\.[AB]\.(15000000|30000000)$")
pat_tdone = re.compile(r"^r(\d+)\.third\.done$")
unaccounted = []
for f in sorted(os.listdir(LANE)):
    if pat_pp.match(f) or pat_done.match(f) or pat_third.match(f) \
            or pat_tdone.match(f) or f in (
                "k18cal.pp1.out", "k18cal.pp1.err", "k18cal.pp2.out",
                "k18cal.pp2.err", "k18cal.gate.ok", "k18cal.third.txt",
                "lane15453.log", "raw-gate-passes.txt", "raw-k18cal.txt",
                "raw-third.txt", "results-gate-15453.csv",
                "verify-report-15453.txt"):
        inv[f.split(".")[0] if f.startswith("r") else f] += 0
        continue
    unaccounted.append(f)
n = len(os.listdir(LANE))
check("L6.inventory", n == 770 and not unaccounted,
      f"{n} files, all accounted for (264 pp .out + 264 pp .err + 120 "
      f"third + 55 .done + 55 .third.done + 6 k18cal + 1 lane log + 5 "
      f"gathered)" + (f" unaccounted={unaccounted[:5]}" if unaccounted else ""))

# ------------------------------------------------------------------ summary
print()
print(f"CROSSCHECK_BAD={len(fails)}")
print("Epistemic state: 11x11 empty board UNKNOWN; all closure classes "
      "(incl. 15453) UNKNOWN; verdicts NOT consumed; rows adoption-pending "
      "scratch; WIN/LOSS adjudication chain-owner only.")
sys.exit(1 if fails else 0)
