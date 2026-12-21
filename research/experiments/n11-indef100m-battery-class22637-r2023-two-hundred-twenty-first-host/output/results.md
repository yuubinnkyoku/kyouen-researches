# Pinned-protocol 100M battery results (r2023, class-22637 segment rows 2001-2055)

Measurement records only. Verdicts NOT consumed; the row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner. The pinned 15M/30M lane battery records (gate-indef-30m) are
unchanged. Standard 11x11 empty board: UNKNOWN.

## Calibration (before any row, on the executing host)

- gate k18cal pp1/pp2 replay fields 4-8: `88,0,15000000,2,2794769`
  (both passes, exact)
- third k18cal: `third,k18cal,5,88,88,2,3206199,1825665,...`
  (prefix exact; full line in output/calibration/k18cal.third.txt)

## Gate (4 fresh-cold passes @100M, node-exact on replay fields 4-8)

| row | legal,is_or,budget,result,nodes (pp1-pp4, all identical) |
|-----|-----------------------------------------------------------|
| r2023 | 101,0,100000000,2,38096570 |

4/4 node-exact. Full replay line (all four passes, wall_s excluded
from the exactness claim):
`replay,0,5,101,0,100000000,2,38096570,<wall_s>,1152921504876335104,16`
(wall_s 195/189/177/174; per-pass wall_s in output/gate/).

## Third (pinned third_impl.js A/B pair @100M cap, node-identical on fields 1-8,10-)

| row | result,nodes (A==B) | wallS A / B (excluded from identity) |
|------|--------------------|---------------------------------------|
| r2023 | 2,45180875 | 295.23 / 250.25 |

A/B node-identical (fields 1-8,10-). Full third line:
`third,2023,5,101,101,2,45180875,23115619,<wallS>,1152921504876335104,16,clean,quads=95670,ttOverwrites=40986571,memoPower=22`.

## Two-implementation agreement

Gate result=2 @ 38,096,570 nodes; third-impl result=2 @ 45,180,875
nodes. Both implementations resolve the row to result=2 within the
100M budget (node counts differ across implementations as expected;
the agreement claim is on the result).

## Summary

r2023 (key 1152921504876335104:16, legal 101, serving class 22637),
the class-22637 lane's first fully-INDET row (gate 15M 4/4 INDET ->
30M 4/4 node-exact INDET + third A INDET at 30M) and — at this
battery's ~02:2xZ staging time — the only known gate-indef-30m row
of the measured frontier without a staged or completed 100M
escalation, RESOLVES at the 100M budget: gate 4/4 node-exact
result=2, third pair node-identical result=2, two-implementation
agreement.

Verdicts NOT consumed; adoption-pending scratch; 11x11 UNKNOWN.
