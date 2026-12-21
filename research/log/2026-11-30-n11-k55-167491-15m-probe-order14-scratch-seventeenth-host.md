# n11 k55 (probe_order 14) s5 167491 15M pre-adoption scratch - SEVENTEENTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurement of the tenth
previously-unpublished class-5343 worklist candidate:
probe_order 14, s5 index 167491, key `1171516445255860224:0`,
legal 78, row identity from the published k41 415129 premeasure
worklist (pin `a01c404a...`) as quoted verbatim in the published
k53 scratch log's reproducibility section.  Same non-commit
pre-adoption scratch format as k43..k54.  NOTHING here adopts a
row, consumes a verdict, or claims a board outcome; k42..k54 WIN
treatments and every hypothetical below stay owner-pending
(k33 precedent, WIN-stop rule).

## Situation at HEAD

Measured in the same seventeenth-host session as the k54
scratch (same push).  At measurement time no k55 row had been
published by any host.  Latest main re-fetched before this
push.

## Probe row and input

- probe row: probe_order 14 = s5 167491 key
  `1171516445255860224:0` legal 78 (k41 pm worklist pin
  `a01c404a...`; full row pinned in that worklist file).
- input csv `target,0,5,1171516445255860224,0,78,0,0,0,0,0`
  sha256 `68072c7d2b507f72954af956259d4e6d14c3b3feedb77fb387784b2f6a0ecc29`.

## Gate measurement (seventeenth-host binary `61be3a3d...`)

4 fresh-cold passes at 15M: ALL FOUR
`replay,0,5,78,0,15000000,1,2621847,<wall>,1171516445255860224,0`
- **WIN(1), nodes 2,621,847 = 17.5% of budget**, wall_s 4/5/5/4,
  **3/4 raw byte-identical `d84c63f8`, one `f2e53a38` (wall_s 5)
  - wall straddle disclosed** (k16 precedent; node fields
  identical).  Runner: **GATE-PASS `78,15000000,1,2621847`**
  (2-pass determinism, expected pinned from this host's own
  4-pass measurement; runner script sha `9e483210...`, the
  published generic k08-kit gate runner - machine-identical
  semantics to the `2f69483d...` runner, disclosed).

## third_impl.js pair (independent implementation)

Both `third,r0,5,78,78,1,3029875,1651689,<wall>,1171516445255860224,0,clean,quads=95670,ttOverwrites=37077,memoPower=22`
- **WIN(1), nodes 3,029,875, expansions 1,651,689, legal 78 == 78
  clean**, pair node-identical (wall 8.60/8.90 s).  Two
  independent implementations agree on WIN(1).

## Hypothetical closure implications (owner-pending; NOT adopted)

Hypothetical chain = k41 SCEN (`c49c0eb1...`, 6,949 rows;
25-step hand-merge all pins byte-exact, see the k54 log) +
hypothetical WIN rows k42..k54 (owner-pending) + this row;
measured with the same calibrated offline measurer as the k54
log (k53/k52 published steps 2/2 calibration PASS).  For this
row:

- **owner union of s5 167491 = [4466, 5343, 11247]** (only
  THREE owner classes; co-owners graph-status unknown).
- class 4466: cost 98->97, direct 45->44.
- class 11247: cost 62->61, direct 56->55.
- **class 5343: cost 33->32, direct 13->12** - would be the
  FOURTEENTH consecutive hypothetical class-5343 WIN
  (k42..k55), all owner-pending.
- hypothetical cache (this host's serialization, chain end at
  k55) `91b2bc3a...` (6,963 rows).

## Hypothetical chain-end refresh run (owner-pending; NOT adopted)

A three-region byte-clone of the published k22 415110 refresh
script (`f306885e...`; docstring / CACHE path / expected cache
sha only, all five planning inputs sha-verified
`54f9c364...`/`954d3a10...`/`78655e94...`/`81d23160...`/
`b658290a...`) run against the hypothetical k55 chain-end
cache `91b2bc3a...`, 2 runs byte-identical.  Outputs:
refresh-summary `35430d10...`, closure-classes `4cc2902c...`,
per-root-coverage `1488eb14...`, probe-worklist `7549baa5...`.
Predicted hypothetical bookkeeping (all owner-pending):

- census: unknown 34,292 / excluded_now 228 / free_now 39 /
  excluded 390 (k41 pm was 34,331/189/39/390: the 14
  hypothetical WIN rows k42..k55 would win-hit flip 39 classes
  to excluded_now).
- cache_rows 6,963 WIN 249 / LOSS 6,714; closure ladder 795
  unchanged; class 5343 class_unknown_now 46 -> 32, still the
  worklist head class.
- update8 resolved 335 -> 349 (+14), remaining_now 31,321 ->
  31,275, groups_free_now 131 unchanged.
- joint greedy 41,236 -> 41,222 (-14, one per WIN row);
  group_best_options_nonfree 2,070 unchanged.
- worklist 64,201 -> 64,181.  Hypothetical next candidates:
  probe_order 1 = s5 183025 `1171516445322903552:0` legal 86,
  2 = s5 185891 legal 90, 3 = s5 188751 legal 90,
  4 = s5 191399 legal 87, 5 = s5 198223
  `1171516720133701632:0` legal 80 (matches the sixteenth
  host's hypothetical s51-refresh prediction - cross-host
  consistency check PASS).

## Claim status

NO verdict claimed or consumed.  Standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (5343, 4466, 11247 and all others): UNKNOWN.
Nodes and wall_s are bookkeeping, never verdicts.  The WIN rows
must NOT be folded into SCEN candidates before the chain
owner's WIN-stop ruling; the hypothetical refresh numbers above
are what-if measurements of that mechanism, not coverage
claims.

## Reproducibility

The next real probe candidate depends on the chain owner's
WIN-stop ruling (k42..k55 hypothetical WINs, k21 adoption Part
still unpublished).  Re-fetch latest main before any further
step (hourly parallel runs).  Gate invocation
`--exact-replay=<csv>`; environment reconstruction pins in the
k54 log.  Working tree `/home/user/lane77/` may be lost to env
reset; all pins needed are in the published logs and this one.
