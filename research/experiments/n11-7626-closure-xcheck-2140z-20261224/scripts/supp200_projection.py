#!/usr/bin/env python3
"""supp200_projection.py -- extended-escalation verdict-row projection for
key 274934 (7626 battery) from the 200M supplementary third pair.

The published build_verdict_7626.py escalation chain stops at the 60M
supplementary pair (gate cap -> 30M A30/B30 -> 60M A60/B60). This script
does NOT modify it; it re-implements the same extraction rules with one
more disclosed step (200M A200/B200, recorded in
output/supp/third-274934-200m.txt) and prints the projected verdict row
for 274934 only.

Extraction rules (same field conventions as build_verdict_7626.py):
- third row prefix: kid, cap, tag; payload fields (0-based within tA):
  0=third, 1=row, 2=stones, 3=legal, 4=legalDerived, 5=result,
  6=nodes, 7=ttHits, 8=wall, 9=lo, 10=hi, 11=reason, ...
- pair-identical iff A and B match on all payload fields except wall.
- verdict (gate) and its nodes come from the published battery CSV row
  for 274934 (gate INDET@30M stands; this projection changes nothing
  in the published CSV).

Output is a projection only: adoption-pending scratch, NOT a verdict;
adjudication is the chain owner's alone.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUPP = os.path.join(ROOT, "output", "supp", "third-274934-200m.txt")

KID = "274934"
KEY = "1152921504606847008:17196908544"
LEGAL = "106"
GATE_CAP = "30000000"
GATE_VERDICT = "0"   # published battery CSV: gate INDET at the 30M cap
GATE_NODES = "30000000"

rows = []
with open(SUPP) as f:
    for line in f:
        line = line.rstrip("\n")
        if not line:
            continue
        parts = line.split(",")
        if len(parts) > 12 and parts[3] == "third":
            rows.append(parts)
if len(rows) != 2:
    print("ERROR: expected exactly 2 third rows (A200/B200)", file=sys.stderr)
    sys.exit(1)

a = next(r for r in rows if r[2] == "A200")
b = next(r for r in rows if r[2] == "B200")
ta, tb = a[3:], b[3:]


def strip_wall(fields):
    return fields[:8] + fields[9:]


pair = "identical" if strip_wall(ta) == strip_wall(tb) else "MISMATCH"
if ta[5] == "0":
    note = "third-INDET-at-60M-still-INDET-at-200M-supp"
else:
    note = "third-INDET-at-60M-escalated-200M-supp"

print("row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair")
print(",".join([KID, KEY, LEGAL, GATE_CAP, GATE_VERDICT, GATE_NODES,
                ta[5], ta[6], a[1], pair]))
print(f"NOTE {KID}: {note}")
print("supplement raws: output/supp/third-274934-200m.txt "
      "(A200/B200, cap 200000000)")
print("projection only: adoption-pending scratch, NOT a verdict; "
      "published costchild-verdict-7626.csv row INDET@30M unchanged; "
      "adjudication is the chain owner's alone.")
if pair != "identical":
    sys.exit(1)
