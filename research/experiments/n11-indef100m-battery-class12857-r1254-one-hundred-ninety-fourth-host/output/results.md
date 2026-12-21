# Exploratory 100M battery results (r1254, class-12857 segment 1234-1287)

Measurement records only. Verdicts NOT consumed; the row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner. The pinned 15M/30M lane battery records (gate-indef-30m) are
unchanged. Standard 11x11 empty board: UNKNOWN.

## Calibration (before any row, on the executing host)

- gate k18cal pp1/pp2 replay fields 4-8: `88,0,15000000,2,2794769` (both passes, exact)
- third k18cal: `third,k18cal,5,88,88,2,3206199,1825665,...` (prefix exact)

## Gate (4 fresh-cold passes @100M, node-exact on replay fields 4-8)

| row | legal,is_or,budget,result,nodes (pp1-pp4, all identical) |
|-----|-----------------------------------------------------------|
| r1254 | 95,0,100000000,1,40839599 |

4/4 node-exact. Full replay line (all four passes, wall_s excluded from
the exactness claim): `replay,0,5,95,0,100000000,1,40839599,<wall_s>,1188950301626863648,0`.

## Third (pinned third_impl.js A/B pair @100M cap, node-identical on fields 1-8,10-)

| row | result,nodes (A==B) | wallS A / B (excluded from identity) |
|------|--------------------|---------------------------------------|
| r1254 | 1,48950725 | 317.18 / 323.87 |

A/B node-identical (fields 1-8,10-). Full third line:
`third,1254,5,95,95,1,48950725,25148060,<wallS>,1188950301626863648,0,clean,quads=95670,ttOverwrites=44756421,memoPower=22`.

## Two-implementation agreement

Gate result=1 @ 40,839,599 nodes; third-impl result=1 @ 48,950,725
nodes. Both implementations resolve the row to result=1 within the
100M budget (node counts differ across implementations as expected;
the agreement claim is on the result).

## Summary

r1254 (key 1188950301626863648:0, legal 95), the only fully-INDET row
(gate-indef-30m + third INDET at 30M) of the class-12857 segment
1234-1287 lane battery, resolves to **result=1** within the 100M
budget, with two-implementation agreement. The 30M lane records are
unchanged; this is an exploratory escalation measurement, not a
verdict.
