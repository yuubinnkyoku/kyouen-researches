# n11 k58 (s5 188751) 15M-exhausted then 30M WIN pre-adoption scratch - EIGHTEENTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurement of s5 188751, key
`1171516462435663872:0`, legal 90 - the hypothetical post-k57
worklist head pinned by this host's k57 scratch (same session).
NOTHING here adopts a row, consumes a verdict, or claims a board
outcome; k42..k57 WIN treatments and every hypothetical below
stay owner-pending (k33 precedent, WIN-stop rule).  The 15M
EXHAUSTED fact is recorded as an experiment fact (k44 precedent,
era-second budget-exhausted worklist candidate).

## Situation at HEAD

Measured in the same eighteenth-host session as the k56/k57
scratches, immediately before this push.  At measurement time no
k58 row had been published by any host.  Latest main re-fetched
before this push.

## Probe row and input

- probe row: s5 188751 key `1171516462435663872:0` legal 90.
- input csv `target,0,5,1171516462435663872,0,90,0,0,0,0,0`
  sha256 de5d3baa15cbd044bf4515313aa7fc344930197b901632528fe0708acd9a1882.

## Gate measurement (eighteenth-host binary 19510cf6...)

4 fresh-cold passes at the 15M budget: ALL FOUR
`replay,0,5,90,0,15000000,0,15000000,<wall>,1171516462435663872,0`
- **result 0 EXHAUSTED, nodes 15,000,000 (100% of budget)**,
  wall_s 31/30/31/32 - the era-second budget-exhausted worklist
  head (k44 precedent).  Reescalation at the 30M budget: 4
  fresh-cold passes ALL FOUR
  `replay,0,5,90,0,30000000,1,22942323,<wall>,1171516462435663872,0`
- **WIN(1), nodes 22,942,323 = 76.5% of the 30M budget**, wall_s
  49/51/50/49 straddle disclosed (node fields identical on all
  four; raws 2875629d... x2 / 2f0fa610... / 159477cb...).
  Runner: **GATE-PASS `90,30000000,1,22942323`** (2-pass
  determinism, expected pinned from this host's own 4-pass
  measurement; runner script sha 9e483210...; runner pair raws
  cd90d044.../159477cb...).

## third_impl.js pair (independent implementation)

Both `third,r0,5,90,90,1,27066530,14088577,<wall>,1171516462435663872,0,clean,quads=95670,ttOverwrites=22872226,memoPower=22`
- **WIN(1), nodes 27,066,530, expansions 14,088,577, legal 90 ==
  90 clean**, pair node-identical (wall 80.45/82.76 s; cap
  300M, third_impl sha 08ea958f...).  Two independent
  implementations agree on WIN(1) (the gate at a budget above
  its own node need, the JS impl at its own cap).

## Hypothetical closure implications (owner-pending; NOT adopted)

Hypothetical chain = k41 SCEN (c49c0eb1..., see the k56 log) +
hypothetical WIN rows k42..k57 (owner-pending) + this row;
measured with this host's calibrated offline measurer (k52/k53
step calibration 2/2 PASS).  For this row:

- **owner union of s5 188751 = [5012, 5013, 5343, 28255]**
  (co-owners all graph-status unknown; ladder determination not
  re-derived this session, disclosed).
- class 5012: cost 105 -> 104, direct 52 -> 51.
- class 5013: cost 111 -> 110, direct 61 -> 61 non-drop.
- class 28255: cost 115 -> 114, direct 59 -> 58.
- **class 5343: cost 30 -> 29, direct 10 -> 9** - would be the
  SEVENTEENTH consecutive hypothetical class-5343 WIN (k42..k58),
  all owner-pending.
- hypothetical cache (this host's serialization, chain end at
  k58) 79971174... (6,966 rows).

## Hypothetical chain-end refresh run (owner-pending; NOT adopted)

The same three-region byte-clone of the published k22 refresh
script f306885e... (see the k56 log; clone pointed at the
hypothetical k58 chain-end cache 79971174...), 2 runs
byte-identical.  Outputs: refresh-summary 445b0496...,
closure-classes a2cf09c0..., per-root-coverage aa8ecaa5...,
probe-worklist 7b33a589... (64,178 data rows).  Predicted
hypothetical bookkeeping (all owner-pending):

- census: unknown 34,283 / excluded_now 237 / free_now 39 /
  excluded 390 (three more classes would win-hit flip vs the k57
  hypothetical).
- cache_rows 6,966 WIN 252 / LOSS 6,714; closure ladder 795
  unchanged; class 5343 class_unknown_now 29, still the worklist
  head class.
- update8 resolved 351 -> 352, remaining_now 31,275 unchanged
  (disclosed), groups_free_now 131 unchanged.
- joint greedy 41,220 -> 41,219 (cumulative -17);
  group_best_options_nonfree 2,070 unchanged.
- worklist 64,179 -> 64,178.  Hypothetical next candidates:
  k59 = s5 191399 `1171516479615533056:0` legal 87, k60 =
  s5 198223 `1171516720133701632:0` legal 80, then s5 199711
  `1171516445255794688:32` legal 88 and s5 199712
  `1171516445255794688:64` legal 81 (the first hi!=0 rows of
  the class-5343 worklist block).

## Claim status

NO verdict claimed or consumed.  Standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (5343, 5012, 5013, 28255 and all others):
UNKNOWN.  Nodes and wall_s are bookkeeping, never verdicts; the
15M result 0 is a budget cutoff, NOT a verdict.  The WIN rows
must NOT be folded into SCEN candidates before the chain owner's
WIN-stop ruling.

## Reproducibility

Environment reconstruction, hand-merge, measurer calibration and
all planning-input pins: see the same-session k56 scratch log.
Gate invocation `--exact-replay=<csv>` with
`--exact-replay-budget=<N>`.  Working tree /home/user/lane78/
may be lost to env reset; all pins needed are in the published
logs and this one.
