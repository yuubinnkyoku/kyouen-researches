# n11 pin-horizon forward side measurement claim, batch 4 (2026-12-14 long-term lane session 1615z, ~15:53Z)

Fourth batch of the same session (1530z: claim b4e0172d, kit
2aa7bc5a, 3/3; 1540z: claim dc09f2ed, kit 23739adc, 6/6; 1600z:
claim 4452ee77, batch in flight with 1/6 rows node-exact so far).
This batch discharges five more cheap future pin obligations from
the 1515z pin-horizon decomposition (454bcc55 / 49d56e5a), the
next-cheapest after the 1600z six. Same design, same in-driver
partner comparison, same caps (15M/15M). The driver launches when
the 1600z batch completes (keeps at most 2 single-threaded processes
in this container).

## Pre-claim verification (this session, machine-checked 15:51-15:53Z)

- Pinned worklist `probe-worklist.csv` (202992f5...). Dup groups
  re-derived by python csv STRING comparison; each of the five
  target groups has EXACTLY 2 members:
  - r9629 == r759 — key `1153488869786714112:0`, s5_index
    167235, legal 86, classes 5011 / 10968
  - r15030 == r1615 — key `1153202979583557888:16777472`,
    s5_index 521381, legal 80, classes 16609 / 15453
  - r8024 == r1341 — key `1157495472978395168:262144`, s5_index
    316470, legal 78, classes 13995 / 8956
  - r16683 == r1062 — key `1152921573863194624:1081344`, s5_index
    902085, legal 78, classes 30445 / 30565
  - r54091 == r929 — key `1152921573594759680:16`, s5_index
    686823, legal 97, classes 21387 / 23482
- None of the five target rows is measured in any side bank on the
  mount (checked); their classes (5011, 16609, 13995, 30445, 21387)
  have no staged lane.
- Partner ledgers re-read from the knowledge mount this session (all
  gate 4/4 node-exact + third pair-identical @15M):
  - r759 (153rd-class10968): gate `86,0,15000000,2,2046486`; third
    2 nodes=2331121 secondary=1362264 ttOverwrites=5273
  - r1615 (170th-class15453): gate `80,0,15000000,1,2080248`; third
    1 nodes=2398693 secondary=1298218 ttOverwrites=5181
  - r1341 (165th-class8956): gate `78,0,15000000,2,2117730`; third
    2 nodes=2392238 secondary=1477250 ttOverwrites=6134
  - r1062 (160th-class30565): gate `78,0,15000000,1,2155355`; third
    1 nodes=2455709 secondary=1389280 ttOverwrites=7119
  - r929 (154th-class23482): gate `97,0,15000000,2,2186973`; third
    2 nodes=2485909 secondary=1453966 ttOverwrites=7634
- Source lane binaries re-pinned from `_n11-153rd-class10968-lane`
  (a partner lane): bin/host_bin `36542394eb3f7ab0...`,
  third/third_impl.js `08ea958f...` (fleet pins, verified).

## Measurement design (claim-before-measure)

Identical to the 1530z/1540z/1600z batches: gate 4 fresh-cold
passes @15M node-exact on replay fields 4-8; third A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded); expected partner
ledgers pinned verbatim in the driver; IN-DRIVER
GATE_PARTNER_MATCH / THIRD_PARTNER_MATCH checks; PINHZ4_CONFLICT
logged without aborting remaining rows; HARDENED; RESUME-SAFE. Bank:
`_n11-pinhorizon-side-1615z-20261214-bank`.

## CPU disclosure

A 2nd single-threaded process in this container alongside lane5596
for its duration (partner gate nodes 2.05M-2.19M, third 2.33M-2.49M;
expected ~15-20 min total, nice 19). Fleet-wide briefly 5
single-threaded drivers, back to 4 at batch end; no lane is
preempted or modified.

## Epistemic status (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; nodes are ledger
counts. All rows remain adoption-pending scratch; verdicts are NOT
consumed here; WIN/LOSS adjudication is chain-owner-only.
