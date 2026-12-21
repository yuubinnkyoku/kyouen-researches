# Pinned-protocol 100M battery results (r1816, class-11641 segment rows 1809+)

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
| r1816 | 99,0,100000000,1,33667673 |

4/4 node-exact. Full replay line (all four passes, wall_s excluded
from the exactness claim):
`replay,0,5,99,0,100000000,1,33667673,<wall_s>,1152921504606912512,34359742468`
(wall_s 68/65/67/64; per-pass wall_s in output/gate/).

## Third (pinned third_impl.js A/B pair @100M cap, node-identical on fields 1-8,10-)

| row | result,nodes (A==B) | wallS A / B (excluded from identity) |
|------|--------------------|---------------------------------------|
| r1816 | 1,40052920 | 110.59 / 111.10 |

A/B node-identical (fields 1-8,10-). Full third line:
`third,1816,5,99,99,1,40052920,19580168,<wallS>,1152921504606912512,34359742468,clean,quads=95670,ttOverwrites=35858616,memoPower=22`.

## Two-implementation agreement

Gate result=1 @ 33,667,673 nodes; third-impl result=1 @ 40,052,920
nodes. Both implementations resolve the row to result=1 within the
100M budget (node counts differ across implementations as expected;
the agreement claim is on the result).

## Summary

r1816 (key 1152921504606912512:34359742468, legal 99, serving class
11641), a gate-indef-30m row (gate 15M 4/4 INDET -> 30M 4/4
node-exact INDET + third A INDET at 30M) found by the ~03:1xZ
raw-level census as the second such row without a staged/completed
100M escalation, RESOLVES at the 100M budget: gate 4/4 node-exact
result=1, third pair node-identical result=1, two-implementation
agreement.

Verdicts NOT consumed; adoption-pending scratch; 11x11 UNKNOWN.
