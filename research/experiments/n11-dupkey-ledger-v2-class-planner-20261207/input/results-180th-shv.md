# Exploratory 100M battery results (r1079, r1112, r1119)

Measurement records only. Verdicts NOT consumed; rows remain
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner. The pinned 15M/30M battery records (gate-indef-30m) are
unchanged. Standard 11x11: UNKNOWN.

## Calibration (before any row)

- gate k18cal pp1/pp2 replay fields 4-8: `88,0,15000000,2,2794769` (both passes, exact)
- third k18cal: `third,k18cal,5,88,88,2,3206199,1825665,...` (prefix exact)

## Gate (4 fresh-cold passes @100M, node-exact on fields 4-8)

| row | legal,is_or,budget,result,nodes (pp1-pp4, all identical) |
|-----|-----------------------------------------------------------|
| r1079 | 95,0,100000000,2,38396204 |
| r1112 | 89,0,100000000,2,31866257 |
| r1119 | 95,0,100000000,2,34012801 |

4/4 node-exact on all three rows.

## Third (pinned third_impl.js A/B pair @100M cap, node-identical on fields 1-8,10-)

| row | result,nodes (A==B) | wallS A / B (excluded from identity) |
|------|--------------------|---------------------------------------|
| r1079 | 2,45704905 | 398.18 / 333.43 |
| r1112 | 2,38062933 | 396.52 / 356.00 |
| r1119 | 2,40873188 | 494.33 / 458.08 |

A/B node-identical on all three rows (fields 1-8,10-).

## Summary

All three gate-indef-30m rows of the class-5690 segment 1075-1127
battery resolve to result=2 within the 100M budget, with
two-implementation agreement. r1079 needed 38.4M gate nodes (30M
battery was INDET), r1112 31.9M, r1119 34.0M.
