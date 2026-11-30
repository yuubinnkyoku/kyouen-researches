# n11 k57 (s5 185891) 15M pre-adoption scratch - EIGHTEENTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurement of s5 185891, key
`1171516453845729280:0`, legal 90 - the hypothetical post-k56
worklist probe_order-1 candidate pinned by this host's k56
scratch (same session, same push sequence).  NOTHING here adopts
a row, consumes a verdict, or claims a board outcome; k42..k56
WIN treatments and every hypothetical below stay owner-pending
(k33 precedent, WIN-stop rule).

## Situation at HEAD

Measured in the same eighteenth-host session as the k56 scratch,
immediately before this push.  At measurement time no k57 row
had been published by any host.  Latest main re-fetched before
this push.

## Probe row and input

- probe row: s5 185891 key `1171516453845729280:0` legal 90.
- input csv `target,0,5,1171516453845729280,0,90,0,0,0,0,0`
  sha256 415df65147d625fbc3013cc538c027e527f3c8ca94489c2c45a1976a6c1443df.

## Gate measurement (eighteenth-host binary 19510cf6...)

4 fresh-cold passes at 15M: ALL FOUR
`replay,0,5,90,0,15000000,1,8432253,<wall>,1171516453845729280,0`
- **WIN(1), nodes 8,432,253 = 56.2% of budget**, wall_s 17/17/19/19,
  **2/4 raw byte-identical 9b3a6b16... (wall_s 17) + 2/4 raw
  byte-identical 5fb5e5e5... (wall_s 19) - wall straddle
  disclosed** (k16 precedent; node fields identical on all four).
  Runner: **GATE-PASS `90,15000000,1,8432253`** (2-pass
  determinism, expected pinned from this host's own 4-pass
  measurement; runner script sha 9e483210..., the published
  generic k08-kit gate runner; runner pair raws byte-identical
  9b3a6b16...).

## third_impl.js pair (independent implementation)

Both `third,r0,5,90,90,1,9959614,5169184,<wall>,1171516453845729280,0,clean,quads=95670,ttOverwrites=5765311,memoPower=22`
- **WIN(1), nodes 9,959,614, expansions 5,169,184, legal 90 == 90
  clean**, pair node-identical (wall 28.79/28.93 s; third_impl
  sha 08ea958f...).  Two independent implementations agree on
  WIN(1).

## Hypothetical closure implications (owner-pending; NOT adopted)

Hypothetical chain = k41 SCEN (c49c0eb1..., byte-exact 25-row
hand-merge, see the same-session k56 log) + hypothetical WIN rows
k42..k56 (owner-pending) + this row; measured with this host's
calibrated offline measurer (k52/k53 step calibration 2/2 PASS,
see the k56 log).  For this row:

- **owner union of s5 185891 = [4934, 4935, 5343, 27736]**
  (co-owners all graph-status unknown; ladder determination not
  re-derived this session, disclosed).
- class 4934: cost 105 -> 104, direct 49 -> 48.
- class 4935: cost 111 -> 110, direct 60 -> 60 non-drop.
- class 27736: cost 115 -> 114, direct 58 -> 57.
- **class 5343: cost 31 -> 30, direct 11 -> 10** - would be the
  SIXTEENTH consecutive hypothetical class-5343 WIN (k42..k57),
  all owner-pending.
- hypothetical cache (this host's serialization, chain end at
  k57) cdbac394... (6,965 rows).

## Hypothetical chain-end refresh run (owner-pending; NOT adopted)

The same three-region byte-clone of the published k22 refresh
script f306885e... (same-session k56 log; clone pointed at the
hypothetical k57 chain-end cache cdbac394...), 2 runs
byte-identical.  Outputs: refresh-summary fbf38e0d...,
closure-classes 1b55a4cf..., per-root-coverage b11f8c3d...,
probe-worklist ac5dfdc8... (64,179 data rows).  Predicted
hypothetical bookkeeping (all owner-pending):

- census: unknown 34,286 / excluded_now 234 / free_now 39 /
  excluded 390 (three more classes would win-hit flip vs the k56
  hypothetical).
- cache_rows 6,965 WIN 251 / LOSS 6,714; closure ladder 795
  unchanged; class 5343 class_unknown_now 30, still the worklist
  head class.
- update8 resolved 350 -> 351, remaining_now 31,275 unchanged
  (disclosed), groups_free_now 131 unchanged.
- joint greedy 41,221 -> 41,220 (cumulative -16); 
  group_best_options_nonfree 2,070 unchanged.
- worklist 64,180 -> 64,179.  Hypothetical next candidates:
  k58 = s5 188751 `1171516462435663872:0` legal 90, k59 =
  s5 191399 `1171516479615533056:0` legal 87, k60 = s5 198223
  `1171516720133701632:0` legal 80, then the first hi!=0 rows of
  the class-5343 worklist block: s5 199711
  `1171516445255794688:32` legal 88 and s5 199712
  `1171516445255794688:64` legal 81 (probe_order 4/5).

## Claim status

NO verdict claimed or consumed.  Standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (5343, 4934, 4935, 27736 and all others):
UNKNOWN.  Nodes and wall_s are bookkeeping, never verdicts.  The
WIN rows must NOT be folded into SCEN candidates before the
chain owner's WIN-stop ruling.

## Reproducibility

Environment reconstruction, hand-merge, measurer calibration and
all planning-input pins: see the same-session k56 scratch log.
Gate invocation `--exact-replay=<csv>` with
`--exact-replay-budget=<N>`.  Working tree /home/user/lane78/
may be lost to env reset; all pins needed are in the published
logs and this one.
