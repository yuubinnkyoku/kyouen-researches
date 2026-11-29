# 2026-11-29 n11 k22 415110 15M adoption reaudit PRE-DECLARATION scratch (refresh clone + measurer + battery, second host)

The k22 415110 15M adoption Part (declaration -> kit -> completion
log) is this lane's own responsibility and remains sequenced AFTER
the k21 415109 adoption Part by its owner (751f6449 lineage); at the
latest main re-fetch (HEAD 2a99c0bd, 2026-11-29T20:40Z, re-confirmed
before this push) the k21 adoption Part is still unpublished, so
nothing is adopted here, nothing is re-audited as a Part, and no
verdict is consumed.  This scratch completes the one remaining
pre-declaration gap of this lane's k22 chain: the k22 adoption
REAUDIT kit artifacts (reaudit refresh clone, measurer, external
tamper battery), pre-built and pre-validated end-to-end on this
second host from published bytes, so that at k22 adoption declaration
time only the live re-runs and re-pins remain.

## Reaudit refresh clone (SCEN side, k22)

- `refresh-adoption-k22-415110.py` (scratch sha256
  40b0c07a3df4342f3d8eb36bd503f73b4203b9fe58abeb79fa69cec1bcb1ddc8):
  a byte-clone of the published k22 415110 15M adoption-premeasure
  refresh (script sha256 f306885e..., commit adb40c36) differing in
  EXACTLY the two regions (the docstring, the CACHE path) per the
  published k20 reaudit precedent (k20 clone e34952e2 vs premeasure
  22231609); the expected cache sha stays byte-identical
  f8691176... (the adopted head of record equals the premeasure SCEN
  cache byte-for-byte), every computation byte is identical.
- Run x3 fresh against the k22 adoption kit scratch cache
  (f8691176..., 290,524 bytes, 6,930 rows WIN 234 / LOSS 6,696):
  all three output sets byte-identical.
  - refresh-summary.json c368a448762ba5fe8a32da6895f1baf3e64887e2ff590354282bd3d4b8c7227b
    (differs from the published k22 premeasure summary d3f05554... in
    EXACTLY the one cache-path pin field, diff-verified)
  - closure-classes.csv 647b790dadb628face17d0f111c4bae3215933c2a37000d9a8c3bfe8dbdcaa18
    (byte-identical to the published k22 premeasure pin)
  - per-root-coverage.csv be1b75cf8d8d36ca682c9df0b91db73b6e361309dca02e893a0a24c1cc8f332e
    (byte-identical to the published k22 premeasure pin)
  - probe-worklist.csv d2698a1ffaf9cd647410f410b5a0816a5c0906e119a8ee80e3c76a22a33fe7d3,
    3,712,907 bytes (byte-identical to the published k22 premeasure
    pin; unpublished per size policy, pinned by sha)

## BASE side (k21 reaudit refresh clone, pre-built reconstruction)

- `refresh-adoption-k21-415109.py` (scratch sha256
  3f431a4e03782f1f3f2fd0dd69c9c214ee877f12488be1d5d2e300d99397fec3):
  the same two-region byte-clone of the published k21 premeasure
  refresh (b454c244...) pointing at the future k21 adoption kit cache
  path; run x3 fresh against the k21 head 30db3ff3... (6,929/234/6,695),
  all three output sets byte-identical:
  summary 3a49291160d4cf993476c7aa8020e82e80e701105d1774d36c29b9fc53bf8ca1
  (the published k21 premeasure summary 934a4a8c... with EXACTLY the
  one cache-path pin field adapted, diff-verified), closure
  2b0b65ea4779b41744a2d066fa9203eb09c08974de989ead234bd41313025529,
  per-root 804b1b3099b1caadabf4f802bbc5883d3dd8442c4a55e486a4f4b3baecd5c54f,
  worklist 5ed98a5923bf566f90e5dabafd52a36d2cc7a660ba7a40b46d7be54984603161
  (3,713,014 bytes) - closure/per-root/worklist byte-identical to the
  published k21 premeasure pins.
- DISCLOSURE: the k21 adoption reaudit kit does not exist yet (the
  k21 adoption Part is unpublished); these BASE-side bytes are a
  reconstruction from published bytes.  At k22 reaudit declaration
  time every BASE-side pin must be re-pinned to the published k21
  adoption reaudit kit bytes; if the owner's published k21 reaudit
  outputs differ from this reconstruction, this scratch is VOID.
- The BASE census json is consumed by the measurer ONLY through its
  worklist_regen_pins.scen field; this scratch uses a minimal
  stand-in pinned to 5ed98a59.../3,713,014 (the real k21 reaudit
  census json will be published by the owner's k21 reaudit Part).

## Measurer (scratch, fail-closed, run PASS x3)

- `measurer-adoption-k22-415110.py` (scratch sha256
  07233a5c8f36ce5bc399b92a8f4ca82ae0144cad0d0252ddbd7854db456e907f):
  machine adaptation (unique-match region replacements, every region
  verified to occur exactly once; adaptation script sha256
  31132b94595ce63d255f79fb0c6ff1db107524f47c36bc77156b4235025375d1)
  of the published k20 measurer (e4a38925..., kit a134e669), same
  fail-closed structure, k22 constants: BASE head 30db3ff3 (6,929/234/
  6,695), SCEN head f8691176 (6,930/234/6,696), increment
  87d28ab8795baed15a49f6b5544705e9a402e53523a7781e1f849d086a4c8b3f,
  manifest ba7775e6bb744be27fc33ad83c3df50b74a854f631455794d2ac92161bf30ea0
  (this host's validated k22 adoption kit scratch 2a99c0bd lineage),
  merge audits rows_in == rows_out == 6,930 re-verified x3
  (d2e492ec/437d8c4c/64b3801b), owner union
  [12264, 12290, 12291, 29734], serving class 12264 (serving ALSO
  12290), s5 index 415110, nodes 2,829,839, legal 76.
- Run x3: every pre-registered measured delta of the published k22
  premeasure (adb40c36) CONFIRMED, zero deviation, all 3 census json
  outputs byte-identical
  (e3321ab518e026a06ed209b9b786110ce853ca823211dd9d146521f00127c531):
  1. Class-status census IDENTICAL 34,334/186/39/390 both sides,
     EXPECTED_FLIPS = [] MEASURED [] (the serving class 12264 is
     pre-excluded excluded_now on both sides; the co-owners 12290,
     12291, 29734 stay unknown on both sides).
  2. Closure ladder 796 -> 796 rows, ZERO membership churn (entered
     EMPTY, left EMPTY), TWO-cell unknown churn MEASURED exactly as
     pre-registered: 12264 rank 1 unknown_now 20 -> 19 via its OWN
     row, and 12290 96 -> 95 CROSSING ITS TIE, rank 443 -> 430,
     pushing exactly 13 intermediate rows rank+1 (rank churn count
     14 = 13 plus-one + the one tie-crossing exception, fail-closed
     pinned) - the FIRST tie-crossing rank churn of the chain since
     k15's rank-471 swap; the co-owners 12291, 29734 stay off-ladder.
  3. DUAL-FRAME owner arithmetic CONFIRMED per class: full s4_cost
     frames 12264 20->19, 12290 96->95, 12291 104->103,
     29734 101->100; direct-superset frames 12264 20->19,
     12290 33->32, 12291 58->57, 29734 67->66 (the row is an
     IMMEDIATE descendant of ALL FOUR owners; both frames pinned
     fail-closed).
  4. update8: resolved 315 -> 316 (exactly {415110} newly resolved,
     inside the frozen baseline requirement), remaining_now 31,321
     unchanged, groups_free_now 131 unchanged, win-hit group set
     IDENTICAL 40 -> 40.
  5. Worklist 64,225 -> 64,223 (-2): the adopted row served BOTH
     12264 and 12290, both probe rows consumed (MEASURED; new head
     s5 415111 key 1152939096792892449:0 legal 87).
  6. Joint greedy 43,163 -> 43,163 UNCHANGED (the SEVENTH zero-change
     joint-greedy step of the chain).
  7. Per-root greedy: exactly ONE re-route, root 5
     2,852 -> 2,851 (line-level diff-verified; all 19 other roots
     byte-identical; free_now/uncovered identical on all 20 roots).
  8. group_best_options_nonfree 2,076 -> 2,076 unchanged.
  9. inputs: cache_rows 6,929 -> 6,930; verdicts WIN 234 unchanged,
     LOSS 6,695 -> 6,696.
  10. Internal tamper battery inside the measurer 4/4: verdict flip
      LOSS -> WIN win-hits ALL FOUR owners
      [12264, 12290, 12291, 29734] moving the census to exactly
      unknown 34,331 / excluded_now 189; row delete restores the
      BASE census; row append reproduces the SCEN census; tampered
      caches break the sha gate.

## External tamper battery (scratch, fail-closed, PASS)

- `battery-external-k22-415110.py` (scratch sha256
  8620501ae875906aecd192007e890daf319da48859510cd8637f90dab763eab9;
  adaptation script sha256
  71c41ac540928a112f4b51e2980270c38664f962bcdbf75ac36cd30396411b9e):
  machine adaptation of the published k20 battery (f524aff7...),
  MT1-MT4 re-based to the k22 paths and constants:
  4/4 FAIL-CLOSED + clean control PASS (clean census json
  byte-identical to the accepted 3-run pin); stdout log published
  with this log's kit scratch as output/tamper-battery-stdout.log
  (6b153e8ed0cfec00056910faaae75699de480a3a9bdb9c5eda794243479db420).

## Dev bugs disclosed

1. First measurer adaptation wrote the replaced verdict block
   without its main()-body indentation (IndentationError), caught by
   ast.parse before any run; fixed in the adaptation script.
2. First battery adaptation missed the BASE census json file name
   region (census-deltas-k19-415107-adoption.json), caught by the
   battery's own FileNotFoundError on its first run (fail-closed:
   no case ran against a wrong input); fixed and re-verified.

## Resume

- When the k21 adoption Part (and then the k22 adoption Part) lands:
  re-fetch latest main first, re-pin every BASE-side sha to the
  published k21 adoption reaudit kit bytes, re-run the reaudit
  refresh clone / measurer / battery live per the publish-then-
  execute procedure, and declare the k22 adoption reaudit with these
  pre-validated artifacts.  If the owner's published k21 reaudit
  outputs differ from this scratch's reconstruction, this scratch is
  VOID and the reaudit is rebuilt from the published bytes.
- The k22 adoption kit scratch itself (maker 33314949, battery
  1e4c0efd, log 2a99c0bd) is unchanged and remains this lane's
  declaration-time asset.

Nothing adopted, no verdict consumed, no coverage claim made or
changed.  The standard 11x11 empty board and every one of the 19
central-reply roots stay UNKNOWN; two-stone root {60,27} UNKNOWN;
nodes and wall-times are bookkeeping.  11x11 UNKNOWN.
