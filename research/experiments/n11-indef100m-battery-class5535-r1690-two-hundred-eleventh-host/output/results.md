# Pinned-protocol 100M battery results (r1690, class-5535 segment 1671-1725)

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
| r1690 | 94,0,100000000,2,30363350 |

4/4 node-exact. Full replay line (all four passes, wall_s excluded
from the exactness claim):
`replay,0,5,94,0,100000000,2,30363350,<wall_s>,1155877026222047232,0`
(pp1 wall_s 207; per-pass wall_s in output/gate/).

## Third (pinned third_impl.js A/B pair @100M cap, node-identical on fields 1-8,10-)

| row | result,nodes (A==B) | wallS A / B (excluded from identity) |
|------|--------------------|---------------------------------------|
| r1690 | 2,36124445 | 378.18 / (in output/third/) |

A/B node-identical (fields 1-8,10-). Full third line:
`third,1690,5,94,94,2,36124445,18938920,<wallS>,1155877026222047232,0,clean,quads=95670,ttOverwrites=31930141,memoPower=22`.

## Two-implementation agreement

Gate result=2 @ 30,363,350 nodes; third-impl result=2 @ 36,124,445
nodes. Both implementations resolve the row to result=2 within the
100M budget (node counts differ across implementations as expected;
the agreement claim is on the result).

## Summary

r1690 (key 1155877026222047232:0, legal 94), the only fully-INDET row
(gate-indef-30m + third INDET at 30M) of the class-5535 segment
1671-1725 lane battery, and — at this battery's 18:2xZ staging time —
the only published gate-indef-30m row of the entire measured frontier
without a staged or completed 100M escalation, RESOLVES at the 100M
budget: gate 4/4 node-exact result=2, third pair node-identical
result=2, two-implementation agreement.

With this battery, all ten INDET@30M rows of the measured frontier
(rows 735, 750, 818, 847, 985, 1079, 1112, 1119, 1254, 1690) have
decisive pinned-protocol 100M batteries: r735/r750/r985 result=1
(170th), r1079/r1112/r1119 result=2 (177th), r818 result=2 / r847
result=1 (197th), r1254 result=1 (194th), r1690 result=2 (this
kit). In-flight lanes may still produce NEW gate-indef-30m rows; this
claim is scoped to the rows measured and published as of 2026-12-07.

Verdicts NOT consumed; adoption-pending scratch; 11x11 UNKNOWN.
