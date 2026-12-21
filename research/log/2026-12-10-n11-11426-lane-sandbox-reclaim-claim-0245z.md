# n11 class-11426 lane sandbox-side RECLAIM claim (0245z, BEFORE launch)

Repo-side scheduled long-term-lane session (the 0141Z hourly run; fourth
host for the 11426 instruments this session). Claim published BEFORE any
launch, per the standing claim convention (b3532c44 precedent, 0021z).

## Why a reclaim is justified now

1. The mount driver (pid 470) has been stalled since 21:31:10Z
   (r7805 gate pp1; no pp2+, no r7806+, no DONE marker). This session
   machine-verified the frozen scope 311/311 byte-exact at ~0143-0150Z
   (fourth host: pinned closeout verifier mid-lane baseline
   CLOSEOUT11426V1_OK=270 BAD=0 x2, 8ac79588...; 0200z prereg checker
   CROSSREAD_PREREG11426_OK=35 BAD=0 x2, 9837876d...) and observed the
   synced-root lane unchanged continuously through 02:45Z (>5h14m
   unresumed). Mount unreachable (scheduled task without the desktop
   app), so no pid liveness check on the mount driver is possible; the
   e8c180ae pinned reclaim plan's evidence stand.
2. The parallel b3532c44 session claimed (00:27:19Z) a sandbox-side
   completion of the same lane (r7805 pp2 .. r7839) with completion
   expected ~01:50Z and a completion kit on main expected ~02:00-02:30Z.
   **No completion kit is on main as of 02:45Z** (45 minutes past the
   claimed completion time, 15 minutes past the claimed kit window).
   The 0200z session pre-registered the cross-read protocol for that kit
   (498c0513) and this session staged and validated every cross-read
   instrument in advance (see below). The b3532c44 sandbox may still be
   alive and merely slow (large kit assembly), or may have died (sandbox
   resets kill even setsid'd drivers; 17:19Z precedent).

## This session's reclaim action

Resume the class-11426 lane (r7805 gate pp2; pp1 carries `# replay_done`
and will be skipped) through r7839 in THIS session's own sandbox copy of
the lane directory, using the pinned lane11426.sh with LANE/WORK paths
redirected to the copy. The synced-root lane dir is NOT touched
(read-only; frozen scope stays immutable). The b3532c44 copy (wherever it
is) is NOT touched. Double-start prohibition applies per output dir;
distinct copies do not interleave writes. If the b3532c44 completion kit
appears on main while this run is in flight, this run's results will be
labeled a duplicate of the same primary data and cross-referenced (2330z
owner-proxy precedent); verdicts are NOT consumed either way and
adoption stays chain-owner-only.

Pre-launch verification (this session, machine-checked):
- fleet pins P1-P4: host_bin 36542394..., third_impl.js 08ea958f...,
  probe-worklist.csv 202992f5..., k18.input.csv 40a6aa78... (all MATCH)
- frozen outputs 311/311 byte-exact vs the 2150z freeze manifest
  (ca0ee60a...), fourth independent re-hash this session
- r7805.15000000.pp1.out carries `# replay_done` (resume point = pp2)
- lane script byte-identical to the lane dir copy; only the LANE and WORK
  path lines differ in the redirected copy (diff shown in the kit)

Runtime estimate: 35 rows x ~2.4 min ~= 85-100 min gate+third, plus any
30M escalations. Deadline set ~2h out. Resume-safe: if this sandbox dies,
a later session can re-copy and re-run (SKIP done rows, skip replay_done
passes). Results will be collected and published by a later session if
this one ends first (long-job protocol: launching is not a result).

## Cross-read readiness (already staged and validated this session)

- pinned verifier verify_closeout_ranks35.sh (c083eeb6...) staged
  byte-exact; mid-lane baseline reproduced 8ac79588... x2 (fourth host)
- synthetic-root method validated: ROOT-redirected verifier output is
  byte-identical to the real-root run except exactly the two
  path-embedding lines ("== lane:" header, S6 "found in" line) on the
  stalled state (SHV addendum MATCH(path-lines-only) convention)
- cross-read checker drafted (frozen-scope 311 pins, completed-state
  structure, obligations node-exact vs the pinned predictions, r7784
  two-impl-open form, verifier transcript checks), bring-up tested
  against the stalled lane (all failures are exactly the expected
  incomplete-state failures)

## Epistemic status

11x11 empty board: UNKNOWN. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only; nodes
are df-pn ledger values, not distances. check.py/build.py not run (no
repo checkout; convention disclosure). Mount unreachable (scheduled
task).
