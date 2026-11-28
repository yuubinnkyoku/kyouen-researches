# n11 twenty-third remainder k04 15M re-escalation COMPLETE (2026-11-28)

Completion log of the 15M WIN-stop re-escalation of the five
still-parked twenty-third ladder-top (class 34269) keys k04-k08.

- Declaration: publish-then-execute, single-owner, commit `6c00e863`
  (research/log/2026-11-28-n11-twentythird-remainder-k04-reescalation-declaration.md),
  HEAD pin `a5f4ef4d`, head basis `251b04c8` (6,911/229/6,682,
  k03 900687 15M adoption `b96cf050` + amendment `0fe1369f`).
- Kit: research/experiments/n11-twentythird-remainder-k04-15m-reescalation-20261128/
  commit `83af80a8`, fetch-back 13/13 byte-identical (MANIFEST
  verified, k04/k05/k06/k07/k08/cal-u01 input shas byte-match the
  published twenty-third escalation kit: 6ad97f89 / cda90fe6 /
  c852ac2a / 6ab85ee0 / 9413c81e / 52d79efc).
- Runner: jsreplay replica sha256 `84585617...` fetched fresh from
  main (n11-s4bd-fresh-corpus-regen-20261121/scripts/jsreplay.js),
  sha-verified on this host; fresh cold solver per row,
  budget-pinned `--only=5 --memo=22`; node v22 on this host.
- Pre-declaration scratch calibration (disclosed in the
  declaration): u01 `1153485622925590528:0` @2M, result 0,
  nodes 2,000,000, forbidden quadruples 95,670 - VALUES identical to
  the published twenty-third remainder kit calibration; wall_s 9 on
  this host vs 10 (host-dependent bookkeeping; raw differs only in
  the wall_s fields).
- Result: **k04 `1152921504624689152:68719476736` (s5 941211,
  legal 83) is WIN(1) at nodes 14,853,857 (99.0% of the 15M budget),
  cold pair node-identical (wall_s 85/86)** - the WIN-stop fired at
  the first key of the batch; k05-k08 stay parked at the published
  twentieth escalation kit `44290797` stage-1 2M UNKNOWN record.
  14,853,857/15,000,000 = 99.0% is the closest 15M resolution in
  this chain so far (k01 36.4% @50M, k02 53.6%, k03 17.3%);
  recorded as an experiment fact, not a prediction about k05-k08.
- Owner unions inherited from the published twenty-third remainder
  batch-summary (graph-invariant from the frozen graph `54f9c364`,
  not recomputed on this host): k04 [32720, 32748, 32861, 34269] /
  k05 [34080, 34081, 34269, 34903] / k06 [34207, 34269, 34912] /
  k07 [34255, 34266, 34269] / k08 [34269, 34912].  Serving class
  34269; shared-owner pre-exclusion caveat applies to the future
  adoption-side flip census.
- Next (registered in the kit README): the k04 WIN 3-pillars Part
  (fresh declaration; C++ gate expected row `83,15000000,1,14853857`
  @15M fresh cold pair + anchors + tamper battery; third_impl
  `08ea958f` `--row=k04 --legal=83 --lo=1152921504624689152
  --hi=68719476736 --cap=400000000 --wallcap=260` x2 identical),
  then k04-only canonical adoption, then the flip-census/reaudit.
  After that k05-k08 remain parked (15M under a fresh declaration,
  WIN-stop order k05 -> k08).
- Claim status: escalation bookkeeping only.  NO verdict claimed or
  consumed.  The k04 WIN(1) row is single-implementation and
  requires the C++ second-implementation scrutiny gate plus a
  third-implementation corroboration before any adoption Part.
  **The standard 11x11 empty board, all 19 central-reply roots, the
  two-stone root {60,27}, the third-move pair {100,108} and every
  closure class (including 34269) remain UNKNOWN.**  Nodes and
  wall_s are bookkeeping, never verdicts.
