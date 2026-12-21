# Exploratory 100M battery results (r818 + r847, class-16901 segment 810-862)

Measurement records only. Verdicts NOT consumed; both rows remain
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner. The pinned 15M/30M lane battery records (gate-indef-30m) are
unchanged. Standard 11x11 empty board: UNKNOWN.

## Calibration (before any row, on the executing host)

- gate k18cal pp1/pp2 replay fields 4-8: `88,0,15000000,2,2794769`
  (both passes, exact)
- third k18cal: `third,k18cal,5,88,88,2,3206199,1825665,...` (prefix
  exact)

## Gate (4 fresh-cold passes @100M, node-exact on replay fields 4-8)

| row  | legal,is_or,budget,result,nodes (pp1-pp4, all identical) |
|------|-----------------------------------------------------------|
| r818 | 97,0,100000000,2,31239701 |
| r847 | 91,0,100000000,1,33154651 |

4/4 node-exact per row. Full replay lines (all four passes each,
wall_s excluded from the exactness claim):

- r818: `replay,0,5,97,0,100000000,2,31239701,<wall_s>,1155454779397242882,131072`
- r847: `replay,0,5,91,0,100000000,1,33154651,<wall_s>,1152922054362923008,288`

## Third (pinned third_impl.js A/B pair @100M cap, node-identical on fields 1-8,10-)

| row  | result,nodes (A==B) | wallS A / B (excluded from identity) |
|------|---------------------|---------------------------------------|
| r818 | 2,36984239          | 413.18 / 415.31 |
| r847 | 1,38788872          | 467.89 / 418.61 |

A/B node-identical per row (fields 1-8,10-). Full third lines:

- r818 A: `third,818,5,97,97,2,36984239,19183661,413.18,1155454779397242882,131072,clean,quads=95670,ttOverwrites=32789935,memoPower=22`
- r847 A: `third,847,5,91,91,1,38788872,20908745,467.89,1152922054362923008,288,clean,quads=95670,ttOverwrites=34594568,memoPower=22`

## Two-implementation agreement

- r818: gate result=2 @ 31,239,701 nodes; third-impl result=2 @
  36,984,239 nodes.
- r847: gate result=1 @ 33,154,651 nodes; third-impl result=1 @
  38,788,872 nodes.

Both implementations resolve each row within the 100M budget (node
counts differ across implementations as expected; the agreement
claim is on the result).

## Agreement with the published 158th-host exploratory runs

The 158th-host kit
(`n11-class16901-segment-810-862-battery-one-hundred-fifty-eighth-host`,
published 2026-12-06 22:09:42Z) already records exploratory 100M
runs of both rows (`output/exploratory-100m/`, run by the 155th
session, completed and verified by the 158th host; NOT part of its
pinned battery). This battery's independent runs agree with those
published transcripts on every node field, including the
implementation-internal ttOverwrites counters:

| row  | field                     | 158th kit exploratory | this battery |
|------|---------------------------|-----------------------|--------------|
| r818 | gate result,nodes         | 2,31239701            | 2,31239701 (4/4) |
| r818 | third result,nodes,nodes2,ttOv | 2,36984239,19183661,32789935 | identical |
| r847 | gate result,nodes         | 1,33154651            | 1,33154651 (4/4) |
| r847 | third result,nodes,nodes2,ttOv | 1,38788872,20908745,34594568 | identical |

Only wall_s differs (this box ran two CPU-bound lane drivers
concurrently; wall_s is excluded from all identity claims). The
third-line id label also differs by convention (`r818x100m` vs
`818`); it is a label, not a measured field.

## Summary

r818 (key 1155454779397242882:131072, legal 97) and r847 (key
1152922054362923008:288, legal 91), the only two fully-INDET rows
(gate-indef-30m + third INDET at 30M) of the class-16901 segment
810-862 lane battery, both resolve within the 100M budget:
**r818 result=2, r847 result=1**, each with two-implementation
agreement in this battery AND node-exact agreement with the
previously published independent exploratory runs. The 30M lane
records are unchanged; these are measurement records, not verdicts.
