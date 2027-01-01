# n11-33003 943172 third-party xcheck (0545z, 2027-01-01) - cross-lane independent re-measurement

Third-party (cross-lane) REMEASURE-type xcheck of the n11-33003 battery
ck5 WIN(1) CANDIDATE 943172 {32858,33003} p485 rank-255 legal 86
(published 42102977, 0245z long-term lane; same-lane xcheck remeasure
0350z 711eff1c 6/6 node-exact + machine verifier 2ec04120). This 0515z
long-term lane session re-measures the key fresh-cold in a new
independent process tree (7 engine runs) and compares node-exact
against the published canonical rows fetched from main this session.
Companion to this session's n11-23769-760030-xcheck-0515z-20270101
(the other adjudication-pending WIN(1) candidate): together they give
BOTH pending u63 WIN candidates a cross-lane independent re-measurement.

## Key

- 943172 (key 1152925903727362048:67108864, legal 86, quads 95,670).
  Battery halted at 9/63 since ck5 (STOP_FIRST_WIN 03:39:26Z),
  adjudication pending, 54 keys unmeasured. Resolution structure:
  res15=1 (decides at the 15M gate tier; no 30M battery in the
  published chain).

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), byte-copied from this session's 760030 xcheck kit
  (originally the in-sandbox 31764 kit), sha-verified against the
  published pins (identical to the 33003 battery stake pins) by the
  sha_pin gate inside scripts/xcheck_one_33003.sh before every stage.
- k18cal START bracket (05:44:27Z) and END bracket (05:47:51Z): all
  pins reproduced (gate pp1/pp2 2,794,769 result=2 in both brackets;
  third 3,206,199/1,825,665 ttOverwrites=66,792 clean). Engine
  calibration PASS.
- Full evidence chain re-measured fresh-cold, one independent node
  process per run: legal probe (cap=1); gate x1-x4 @15M; third X/Y @15M.
  x*/X/Y tags distinguish this lane's rows from the battery's
  pp*/A/B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows
  (research/experiments/n11-33003-battery-0245z-20270101/output/raw/
  {gate,third,legal,done}-943172.txt) fetched from main this session.
- Staged execution as in the 760030 xcheck (one engine run per bash
  call; pairs in parallel on 2 CPUs).

## Result - ALL GATES PASS (scripts/xcheck_verify_33003.py, G1-G7 + N1-N6, exit 0)

- G1 legal: derived 86 == expected 86, quads 95,670 == published.
- G2 gate x1-x4 @15M: 4/4 node-exact 5,158,881 result=1 - identical
  to the published pp1-pp4 rows.
- G3 no 30M battery rows (res15=1 chain, as published).
- G4/G5 third X/Y @15M: pair-identical WIN(1) 5,975,324/3,220,477
  clean, ttOverwrites=1,800,697, memoPower=22, quads=95,670 -
  identical to the published A/B rows (walls 38.20/38.45s this host
  vs 40.18/39.11s published; wall_s excluded from comparison).
- G6 k18cal pins reproduced in both brackets.
- G7 WIN(1) reproduced on all 6 resolving rows (x1-x4 + X/Y).
- N1-N6 negative self-tests: tamper-detection evidence (fail-closed).

7 fresh-cold independent node processes reproduce the published 33003
ck5 evidence chain for 943172 node-for-node, in a third lane, on a
third sandbox instance, k18cal-bracketed.

## Epistemic state

- 11x11 empty board: UNKNOWN. Nothing here changes that.
- The WIN(1) verdict is NOT consumed. This cross-lane xcheck
  strengthens the candidate's evidential standing but does NOT
  adjudicate it: WIN/LOSS adjudication remains the chain owner's
  exclusive right.
- The 33003 battery remains halted (STOP_FIRST_WIN, adjudication
  pending); the runner must not be restarted while stop-first-win.txt
  stands. 54 keys remain unmeasured.
- All rows are adoption-pending scratch.
