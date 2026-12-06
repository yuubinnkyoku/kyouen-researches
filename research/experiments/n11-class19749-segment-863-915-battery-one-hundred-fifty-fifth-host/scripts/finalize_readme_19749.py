#!/usr/bin/env python3
"""finalize_readme_19749.py -- patch README-draft.md into the final kit README
by substituting the <TBD> results block from the assembler outputs.

Usage: python3 scripts/finalize_readme_19749.py <host-number>
Requires: assemble_lane19749.py has been run with BAD=0 and pending=0
(all 53 rows measured). Writes kit19749/README.md; the caller still owns
host numbering (check list_commits first), the log file, push and
fetch-back verification.
"""
import os, sys, re

LANE = "/home/user/knowledge/kyouen-research/_n11-153rd-class19749-lane"
OUT = os.path.join(LANE, "output")
KIT = os.path.join(LANE, "kit19749")

host = sys.argv[1] if len(sys.argv) > 1 else "HOST-TBD"

# --- parse verify report ---
text = open(os.path.join(OUT, "verify-report-19749.txt")).read()
def grab(pat):
    m = re.search(pat, text)
    assert m, f"pattern not found in verify report: {pat}"
    return m
bad = int(grab(r"BAD=(\d+)").group(1))
assert bad == 0, f"BAD != 0: {bad}"
pending = int(grab(r"pending=(\d+)").group(1))
assert pending == 0, f"pending != 0: {pending}"
measured = int(grab(r"measured=(\d+)").group(1))
win = int(grab(r"win=(\d+) ").group(1))
loss = int(grab(r"loss=(\d+) ").group(1))
indef = int(grab(r"indef=(\d+)").group(1))

# two_impl line looks like: two_impl_measured=<n> agree=<m>
m2 = grab(r"two_impl_measured=(\d+) agree=(\d+)")
two_impl, agree = int(m2.group(1)), int(m2.group(2))

# --- per-row CSV for node sums and escalations ---
import csv
rows = list(csv.DictReader(open(os.path.join(OUT, "results-gate-19749.csv"))))
assert len(rows) == 53
gate_sum = sum(int(r["nodes"]) for r in rows if r["nodes"])
third_sum = sum(int(r["third_nodes"]) for r in rows if r["third_nodes"])
esc = [r["row"] for r in rows if r["cap"] == "30000000" and r["verdict"] != "0"]
indef_rows = [r["row"] for r in rows if r["verdict"] == "0"]

# --- patch the draft ---
src = open(os.path.join(LANE, "README-draft.md")).read()
src = src.replace("(host number TBD at publish,", f"({host} host,")
src = src.replace("DRAFT — results filled at completion time from\n`output/results-gate-19749.csv` / `output/verify-report-19749.txt`.\nDo not publish while rows are PENDING. ", "")
src = re.sub(r"rows_total=53, measured=<TBD>, pending=0 required at publish",
             f"rows_total=53, measured={measured}, pending=0", src)
src = re.sub(r"win=<TBD> loss=<TBD> indef=<TBD>",
             f"win={win} loss={loss} indef={indef}", src)
src = re.sub(r"two-implementation agreement <TBD>/<TBD>",
             f"two-implementation agreement {agree}/{two_impl}", src)
src = re.sub(r"escalations: <TBD list>",
             f"escalations (gate resolved at 30M): {', '.join(esc) if esc else 'none'}; "
             f"gate-indef at 30M: {', '.join(indef_rows) if indef_rows else 'none'}", src)
src = re.sub(r"gate resolving node sum <TBD>; third node sum <TBD>",
             f"gate resolving node sum {gate_sum}; third node sum {third_sum}", src)
assert "<TBD>" not in src, "unfilled TBD remains"
open(os.path.join(KIT, "README.md"), "w").write(src)
print(f"README written: measured={measured} win={win} loss={loss} indef={indef} "
      f"agree={agree}/{two_impl} gate_sum={gate_sum} third_sum={third_sum} esc={esc} indef_rows={indef_rows}")
