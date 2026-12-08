# Pinned-protocol 100M battery results (r1764, class-6040 segment rows 1726-1780)

Measurement records only. Verdicts NOT consumed; the row remains
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner. The pinned 15M/30M lane battery records (gate-indef-30m) are
unchanged. Standard 11x11 empty board: UNKNOWN.

## Provenance (handoff, disclosed)

- Gate battery (4 fresh-cold passes @100M) and calibration were run by
  the claiming ~04:46Z session (claim commit fcef6d43) and completed
  04:57:22Z; that session died before the third A/B pair.
- Third A/B pair @100M was run by the reclaiming ~08:47Z session
  (reclaim commit 65b0a395, pushed BEFORE relaunch) on the same
  pinned binaries, 08:51:18Z relaunch, completed 09:00:18Z. The driver
  log in output/battery100m.log covers both generations in order.
- Battery done markers: r1764.done `2 32167265 100000000`;
  r1764.third.done `2 38728057 100000000 pair-identical`.

## Calibration (before any row, on the executing host, 04:47Z)

- gate k18cal pp1/pp2 replay fields 4-8: `88,0,15000000,2,2794769`
  (both passes, exact)
- third k18cal: `third,k18cal,5,88,88,2,3206199,1825665,...`
  (prefix exact; full line in output/calibration/k18cal.third.txt)

## Gate (4 fresh-cold passes @100M, node-exact on replay fields 4-8)

| row | legal,is_or,budget,result,nodes (pp1-pp4, all identical) |
|-----|-----------------------------------------------------------|
| r1764 | 96,0,100000000,2,32167265 |

4/4 node-exact. Full replay line (all four passes, wall_s excluded
from the exactness claim):
`replay,0,5,96,0,100000000,2,32167265,<wall_s>,1155314059088756736,128`
(wall_s 141/149/145/144; per-pass wall_s in output/gate/).

## Third (pinned third_impl.js A/B pair @100M cap, node-identical on fields 1-8,10-)

| row | result,nodes (A==B) | wallS A / B (excluded from identity) |
|------|--------------------|---------------------------------------|
| r1764 | 2,38728057 | 266.69 / 268.00 |

A/B node-identical (fields 1-8,10-). Full third line:
`third,1764,5,96,96,2,38728057,20058369,<wallS>,1155314059088756736,128,clean,quads=95670,ttOverwrites=34533753,memoPower=22`
(status clean, within the 100M budget).

## Two-implementation agreement

Both implementations resolve r1764 to result=2 within the 100M budget
(gate @32,167,265 nodes, third @38,728,057 nodes; node counts differ
across implementations as expected; the agreement claim is on the
result).

## Lane reference (unchanged pinned records)

The 6040 lane's own r1764 records (gate 15M/30M INDET 4/4, third A
15M/30M INDET runlimit:cap, done markers `indef`) are republished for
reference in `output/lane6040-r1764-lines.txt`. The 223rd-kit closeout
records are NOT altered by this battery.
