# n11 pin-horizon forward side batch 31 RECLAIM claim (2026-12-15 long-term lane session 2345z, ~23:49Z)

## Orphan evidence (45-min threshold long passed)

The 2245z session (2026-12-14) claimed batch 31
(research/log/2026-12-14-n11-pinhorizon31-side-claim-2245z.md,
claim commit 23:43:24Z, claim-before-measure) for the six far
obligations r39372==r1735, r47880==r1519, r28963+r39868==r2244
(exactly-3-member group), r23550==r1452, r7249==r1347, and launched
PINHZ31_START 23:44:22Z into the bank
`_n11-pinhorizon31-side-2245z-20261214-bank`. The hosting container
died mid-batch: measure.log ends at 23:54:50Z "START r23550" with
no completion line. No kit, no further commits for batch 31 since
23:43:24Z (the 0105z xcheck session recorded the orphan state at
01:07Z and prescribed mount-valid orphan-reclaim per the
b13/b17/b25/b26 precedent). The 45-min threshold passed at
~00:44Z; this mount-valid session reclaims at 23:49Z, 2026-12-15.

## Bank state at reclaim (machine-checked this session)

- r39372: done `1 8206532 15000000` + third.done
  `1 9609723 15000000 pair-identical` (GATE_PARTNER_MATCH +
  THIRD_PARTNER_MATCH in measure.log) -- complete.
- r47880: done `2 8305922 15000000` + third.done
  `2 9733406 15000000 pair-identical` -- complete.
- r28963: done `2 8386423 15000000` + third.done
  `2 9664757 15000000 pair-identical` -- complete.
- r39868: done `2 8386423 15000000` + third.done
  `2 9664757 15000000 pair-identical` -- complete.
- r23550: all four gate passes present with `# replay_done`, each
  `81,0,15000000,1,8522015` on replay fields 4-8 (4/4 node-exact,
  identical to the r1452 partner ledger), all four .err files
  empty; NO gate aggregation line, NO .done, NO third side
  (container died between gate pass 4 and the aggregation step).
- r7249: no raws at all (never started).
- No PINHZ31_DONE line; no conflict markers anywhere in the bank.

## Pre-measure verification (this session, machine-checked 23:45-23:49Z)

- Fleet pins re-verified from `_n11-230th-class5596-lane`:
  host_bin `36542394eb3f7ab0...`, third_impl.js `08ea958f...`,
  k18.input.csv `40a6aa78...`, probe-worklist.csv
  `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`.
- All five partner ledgers re-read from the lane raws on the
  knowledge mount this session (gate 4/4 node-exact + third A/B
  pair-identical @15M, fields 4-8 / 3-8,10-), all identical to the
  2245z claim pins:
  - r1735 (173rd-class6040 lane): gate
    `83,0,15000000,1,8206532`; third
    `5,83,83,1,9609723,5301433,1153484454560276480,544,clean,quads=95670,ttOverwrites=5415421,memoPower=22`
  - r1519 (169th-class14743 lane): gate
    `87,0,15000000,2,8305922`; third
    `5,87,87,2,9733406,5194318,1152921508910202880,33554434,clean,quads=95670,ttOverwrites=5539102,memoPower=22`
  - r2244 (173rd-class6203 lane): gate
    `83,0,15000000,2,8386423`; third
    `5,83,83,2,9664757,5484973,1152923737989840896,131200,clean,quads=95670,ttOverwrites=5470453,memoPower=22`
  - r1452 (168th-class11490 lane): gate
    `81,0,15000000,1,8522015`; third
    `5,81,81,1,9934975,5651004,3531103582835245056,0,clean,quads=95670,ttOverwrites=5740673,memoPower=22`
  - r1347 (166th-class34912 lane): gate
    `96,0,15000000,1,8879574`; third
    `5,96,96,1,10491093,5457258,1152921504607899648,68719476737,clean,quads=95670,ttOverwrites=6296789,memoPower=22`
- Dup groups re-derived from the pinned worklist by exact
  (lo,hi) match: r1735+r39372 exactly-2; r1519+r47880 exactly-2;
  r2244+r28963+r39868 exactly-3; r1452+r23550 exactly-2;
  r1347+r7249 exactly-2. All row facts (s5_index, legal) match the
  claim (157682/83, 427031/87, 197383/83 x2, 210875/81, 414090/96).
- Freshness: no r23550/r7249 done/third/esc marker anywhere under
  _n11* (bounded depth 4); no new *.done marker anywhere on the
  mount since 2026-12-15 00:00Z (the 12-15 sessions were
  census/math lanes with no lane-driver activity).
- The four completed rows re-verified: gate 4/4 node-exact per
  pass, .done/.third.done markers byte-consistent with the raws,
  all four .err sets empty, values identical to the claim-pinned
  partner ledgers.

## Reclaim plan (claim-before-measure for the remaining work)

Resume the same bank with a reconstructed resume-safe driver
(the original driver script was not staged to the mount; it is
re-derived from the published batch-30 driver
research/experiments/n11-pinhorizon30-side-2245z-20261214/scripts/measure_pinhz30.sh
with the batch-31 row table, BANK/WORK constants and PINHZ31
log-tag, disclosed as reclaim-side reconstruction per the b25/b26
precedent). The driver:

- skips the four fully-done rows (SKIP lines only),
- re-aggregates r23550's four existing gate passes (no re-run:
  replay_done guards skip completed passes; the aggregation,
  GATE_PARTNER_MATCH and .done emission happen this session),
- runs the r23550 third A/B pair fresh,
- measures r7249 fully fresh (4 gate passes + third pair),
- emits PINHZ31_DONE (6 rows).

Protocol identical to the series: gate 4 independent fresh-cold
host_bin passes @15M node-exact on replay fields 4-8; third pinned
third_impl.js A/B pair @15M node-identical on fields 1-8,10-
(wallS excluded). Caps match the partners' caps (15M/15M).
HARDENED (1215z lesson): empty/short/corrupt output is a HARD
ERROR, never INDET. Expected partner ledgers pinned verbatim in
the driver; IN-DRIVER GATE_PARTNER_MATCH / THIRD_PARTNER_MATCH
checks; PINHZ31_CONFLICT logged without aborting remaining rows.

## CPU disclosure

One single-threaded nice-19 measurement process at a time in this
container (sequential foreground invocations, 300s-capped, the
batch-30 execution-shape lesson: the sandbox kills background
jobs). No other lane driver is running in this container. Well
within the ~4-parallel fleet guideline.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no
repo checkout; standing disclosure).
