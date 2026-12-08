#!/usr/bin/env python3
"""Primary-transcript cross-check for the 243rd host kit (class-34912).

Run on the 2026-12-08 ~22:1xZ long-term-lane session host against the
persistent lane mount copy of the 34912 lane output directory
(_n11-166th-class34912-lane/output/), which is a DIFFERENT transport
path from the GitHub kit published at commit e425f9fa.

Layers verified here (on top of reparse_243rd.py, which verified the
GitHub kit end-to-end):
  L1  kit output files == lane mount copies (byte-exact cmp, 6 files)
  L2  lane mount raw-gate-passes.txt rebuilt byte-exactly from the
      220 primary per-pass .out transcripts (54 rows x 4 @15M + 4 @30M
      for r1369)
  L3  lane mount raw-third.txt rebuilt byte-exactly from the 110
      primary per-side third files (54 clean A/B pairs + 2 runlimit
      A lines: r1360/r1369 @15M)
  L4  .done / .third.done markers: 54/54 gate WIN(1), third
      pair-identical; escalation caps recorded (r1369 gate+third @30M,
      r1360 third @30M)
  L5  all 232 .err files are zero bytes

Exit code 0 iff all layers EXACT.
"""
import os
import re
import sys

LANE = "/home/user/kwork243/lane"   # local cp -r of the mount lane output
KIT = "/home/user/kwork243/kit/output"  # GitHub-fetched kit output
ROWS = list(range(1342, 1396))

fails = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + " " + detail)
    if not cond:
        fails.append(name)


# L1: kit vs mount byte-exact
cmp_files = ["raw-k18cal.txt", "raw-third.txt", "lane34912.log",
             "results-gate-34912.csv", "verify-report-34912.txt"]
l1_ok = True
for f in cmp_files:
    a = open(f"{KIT}/{f}", "rb").read()
    b = open(f"{LANE}/{f}", "rb").read()
    if a != b:
        l1_ok = False
# gate passes: kit ships as 2 line-aligned parts
a = open(f"{KIT}/raw-gate-passes.txt.part1of2", "rb").read() + \
    open(f"{KIT}/raw-gate-passes.txt.part2of2", "rb").read()
b = open(f"{LANE}/raw-gate-passes.txt", "rb").read()
check("L1.kit-vs-mount", l1_ok and a == b,
      "6/6 files byte-exact incl. 2-part gate reconstruction")

# L2: rebuild gate raws from primary transcripts
blocks = []
for r in ROWS:
    caps = [15000000] + ([30000000] if r == 1369 else [])
    for cap in caps:
        for pp in range(1, 5):
            content = open(f"{LANE}/r{r}.{cap}.pp{pp}.out").read()
            blocks.append("\n".join(
                f"r{r},{cap},pp{pp},{l}" for l in content.splitlines()))
rebuilt = ("\n".join(blocks) + "\n")
check("L2.gate-rebuild", rebuilt == open(f"{LANE}/raw-gate-passes.txt").read(),
      "220 primary .out transcripts -> raw-gate-passes.txt byte-exact")

# L3: rebuild third raws from primary per-side files
tb = []
n_files = 0
for r in ROWS:
    fns = sorted(f for f in os.listdir(LANE)
                 if re.match(rf"r{r}\.third\.[AB]\.\d+$", f))
    for fn in fns:
        m = re.match(r"r(\d+)\.third\.([AB])\.(\d+)$", fn)
        content = open(f"{LANE}/{fn}").read().strip()
        tb.append(f"r{m.group(1)},{m.group(3)},{m.group(2)},{content}")
        n_files += 1
check("L3.third-rebuild",
      "\n".join(tb) + "\n" == open(f"{LANE}/raw-third.txt").read(),
      f"{n_files} primary third files -> raw-third.txt byte-exact")

# L4: done markers
bad = []
for r in ROWS:
    d = open(f"{LANE}/r{r}.done").read().split()
    td = open(f"{LANE}/r{r}.third.done").read().split()
    if d[0] != "1":
        bad.append((r, "gate done not WIN", d))
    if td[0] != "1" or td[3] != "pair-identical":
        bad.append((r, "third done", td))
check("L4.done-markers", not bad,
      "54/54 gate WIN(1) + third pair-identical" +
      (f" bad={bad[:3]}" if bad else ""))
check("L4.escalation-caps",
      open(f"{LANE}/r1369.done").read().split() == ["1", "15167819", "30000000"]
      and open(f"{LANE}/r1369.third.done").read().split() ==
      ["1", "18185333", "30000000", "pair-identical"]
      and open(f"{LANE}/r1360.third.done").read().split() ==
      ["1", "15208491", "30000000", "pair-identical"],
      "r1369 gate+third @30M; r1360 third @30M (cap-asymmetry)")

# L5: all .err files zero bytes
errs = [f for f in os.listdir(LANE)
        if f.endswith(".err") and os.path.getsize(f"{LANE}/{f}") > 0]
check("L5.err-files", not errs,
      f"{sum(1 for f in os.listdir(LANE) if f.endswith('.err'))} .err files, all 0 bytes")

print()
print(f"CROSSCHECK_BAD={len(fails)}")
print("Epistemic state: 11x11 empty board UNKNOWN; all closure classes "
      "(incl. 34912) UNKNOWN; verdicts NOT consumed; rows adoption-pending "
      "scratch; WIN/LOSS adjudication chain-owner only.")
sys.exit(1 if fails else 0)
