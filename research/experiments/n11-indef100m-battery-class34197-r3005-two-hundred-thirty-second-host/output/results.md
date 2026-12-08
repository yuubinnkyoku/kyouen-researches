# r3005 indef-100m battery results (class-34197, key 10376293542535364609:67108864, legal=99)

Row: r3005, class-34197 segment (probe worklist rows 3004-3059), the
segment's first gate-indef-30m row. Lane protocol left it fully INDET
(gate 15M 4/4 INDET -> 30M 4/4 node-exact INDET cap-exhausted; third A
INDET at 30M runlimit:cap). This battery is the first 100M escalation;
no exploratory 100M evidence existed beforehand.

## Calibration (executing host, before any row)

- gate k18cal 2 passes: replay fields 4-8 = `88,0,15000000,2,2794769` (exact, both)
- third k18cal: `third,k18cal,5,88,88,2,3206199,1825665` (exact)
- k18cal.gate.ok written

## Gate @100M (4 fresh-cold passes, node-exact on replay fields 4-8)

| pass | result line (fields: legal,is_or,budget,result,nodes,wall_s) |
|------|--------------------------------------------------------------|
| pp1  | `99,0,100000000,2,41580593,266` |
| pp2  | `99,0,100000000,2,41580593,302` |
| pp3  | `99,0,100000000,2,41580593,302` |
| pp4  | `99,0,100000000,2,41580593,334` |

4/4 node-exact, **result=2 @ 41,580,593 nodes** (decisive within the
100M budget; wall_s varies as expected). r3005.done: `99,0,100000000,2,41580593`.

## Third @100M (pinned third_impl.js, A/B pair)

- A: `third,r3005x100m,5,99,99,2,49313183,25717582,519.88,10376293542535364609,67108864,clean,quads=95670,ttOverwrites=45118879,memoPower=22`
- B: `third,r3005x100m,5,99,99,2,49313183,25717582,545.30,10376293542535364609,67108864,clean,quads=95670,ttOverwrites=45118879,memoPower=22`

A/B node-identical on fields 1-8,10- (wallS excluded): **result=2 @
49,313,183 nodes**, status clean, within the 100M budget.
r3005.third.done: `2 49313183 100000000 pair-identical`.

## Verdict (battery scope, verdict-neutral bookkeeping)

Both implementations resolve r3005 to **result=2 within the 100M
budget** (gate @41,580,593 nodes; third @49,313,183 nodes; node counts
differ across implementations as expected; the agreement claim is on
the result). The lane's pinned records (gate-indef-30m) are
superseded by this battery for escalation purposes; the row remains
adoption-pending scratch, no verdict consumed, WIN/LOSS adjudication
is chain-owner only.

Driver log: `output/battery100m_r3005.log` (complete single driver
window 15:33:56Z - 16:13:18Z, BATTERY100M_R3005_START ->
BATTERY100M_R3005_ALL_COMPLETE, no environment reset during
execution; the log's gate line prints the bracketed form
`[99,0,100000000,2,41580593]`).

Standard 11x11 empty board: UNKNOWN at all times.
