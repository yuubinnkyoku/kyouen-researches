# n11 k63 (s5 199713, hi=4228) + k64 (s5 199715) 15M-exhausted then 25M WIN pre-adoption scratches - TWENTIETH HOST (2026-11-30)

Non-commit pre-adoption scratch measurements of the first two
post-k62 worklist candidates pinned by the published eighteenth-host
k62 hypothetical refresh (probe-worklist d5be5655...): k63 = s5 199713,
key `1152921504606879744:4228`, legal 95, and k64 = s5 199715, key
`1243574039293722624:0`, legal 90.  NOTHING here adopts a row,
consumes a verdict, or claims a board outcome; k33 and k42..k64 WIN
treatments and every hypothetical below stay owner-pending (k33
precedent, WIN-stop rule).

## Situation at HEAD

At measurement time no k63 or k64 row had been published by any host
(latest main re-fetched immediately before this push; the newest
commits are fast-lane K1461+ doily/GQ items, path-non-overlapping).
Latest main at push time is b54636af.

## k63 probe row and measurement

- input csv `target,0,5,1152921504606879744,4228,95,0,0,0,0,0`
  sha256 769a2fde51dbc59abfe94f7dfe3a5d72f9e2fdf94334c9f975dd652ba4d5b6da.
- 4 fresh-cold passes at 15M: ALL FOUR result 0 (budget cutoff),
  nodes 15,000,000 = budget exhausted (`replay,0,5,95,0,15000000,0,15000000,<wall>,1152921504606879744,4228`),
  wall_s 34/34/34/33, raws 43363d0a... x3 / 1986164e... (wall
  straddle disclosed, node fields identical on all four).  Result 0
  at budget is NOT a verdict of any kind (k44/k58 precedent).
- Re-escalated to 25M: 4 fresh-cold passes ALL
  `replay,0,5,95,0,25000000,1,21563925,<wall>,1152921504606879744,4228`
  - **WIN(1), nodes 21,563,925 = 86.3% of budget**, wall_s 48/49/49/49,
  raws 098f7704... x1 / 1e8f36c2... x3 (wall straddle disclosed, node
  fields identical on all four).  The runner GATE-PASS line was not
  executed this session (environment resets, disclosed); the 4-pass
  gate determinism above is node-exact instead.
- third_impl.js pair (sha 08ea958f..., cap 300M): both
  `third,r0,5,95,95,1,25642839,12875771,<wall>,1152921504606879744,4228,clean,quads=95670,ttOverwrites=21448535,memoPower=22`
  - **WIN(1), nodes 25,642,839, expansions 12,875,771, legal 95 == 95
  clean**, pair node-identical (wall 78.94/79.77 s).  Two independent
  implementations agree on WIN(1).

## k64 probe row and measurement

- input csv `target,0,5,1243574039293722624,0,90,0,0,0,0,0`
  sha256 d1b12bc9297f2cb8ae8f7e9375332efe9140efb1ced82fafa67fac739b6f34c1.
- 4 fresh-cold passes at 15M: ALL FOUR result 0 (budget cutoff),
  nodes 15,000,000 (`replay,0,5,90,0,15000000,0,15000000,<wall>,1243574039293722624,0`),
  wall_s 34/34/34/33, raws 230ee0ba... x3 / 91f9c0b5... (straddle
  disclosed; result 0 is budget exhaustion, never a verdict).
- Re-escalated to 25M: 4 fresh-cold passes ALL
  `replay,0,5,90,0,25000000,1,16765560,<wall>,1243574039293722624,0`
  - **WIN(1), nodes 16,765,560 = 67.1% of budget**, wall_s 35/36/37/38
  (all four wall_s-variant raws 42e227a0... / df0e3d0b... /
  77f332d5... / e4b51a97..., node fields identical on all four).
- third_impl.js pair: both
  `third,r0,5,90,90,1,20088051,10390281,<wall>,1243574039293722624,0,clean,quads=95670,ttOverwrites=15893747,memoPower=22`
  - **WIN(1), nodes 20,088,051, expansions 10,390,281, legal 90 == 90
  clean**, pair node-identical (wall 62.73/62.94 s).

Both rows are era-first measurements at this host of the 199713/199715
worklist block; k63 is the second-ever hi!=0 probe row (after k61/k62).

## Twentieth-host environment reconstruction (all pins sha-verified)

Three environment resets occurred during this session; every asset
was rebuilt from published bytes each time and all pins below were
re-verified after the final reset (disclosed as host bookkeeping).

- zig 0.13.0 tarball d45312e6... verified; gate sources trio at
  commit 154f3b7a...: root 9193f5b6..., micro 5976935d...,
  quarantine 2e36d694... (sha256-verified downloads), built
  `zig c++ -std=c++20 -O2` (host binary 7d5ca94a..., bookkeeping).
- k18 calibration: input csv 40a6aa78... regenerated
  byte-identically (legal 88); replayed `--exact-replay` at 15M with
  **full stdout sha256 04975a19... BYTE-EXACT including wall_s 5,
  nodes 2,794,769** (an earlier pre-reset round on the same host
  produced the identical node fields at wall_s 6, stdout de5c4ec8...,
  disclosed as host timing bookkeeping).
- third_impl.js 08ea958f... sha-verified.

## Hand-merge and chain serialization (all pins byte-exact)

- k16 head a0aeb868... (6,924 data rows, repo k16 adoption kit
  output/merged/) + the 25 published k17..k41 rows (k17..k20 verbatim
  from the published adoption-kit increment files, k21..k41 verbatim
  from the published premeasure logs, k33 is the published WIN row),
  rows inserted in (lo,hi) sorted order: ALL 25 intermediate chain
  pins reproduced byte-exactly (k17 5d4106a5 / k18 0efa02ca / k19
  eb147098 / k20 a6dfdd15 / k21 30db3ff3 / k22 f8691176 / k23 18c12d75
  / k24 f2db44e2 / k25 887ba409 / k26 b5ed6863 / k27 7a457795 / k28
  cc2e24be / k29 ddb09867 / k30 2b6031d6 / k31 6c68bb53 / k32 27064e3a
  / k33 18ae9db2 / k34 6fab65dc / k35 d326c729 / k36 86c87f57 / k37
  f6535c2d / k38 ee8f01a7 / k39 47b17ff0 / k40 4abc60ee) and k41 SCEN
  c49c0eb1... (6,949 rows WIN 235 / LOSS 6,714) byte-identical.
- The published hypothetical WIN rows k42..k62 then reproduce ALL
  published chain-end serialization pins EXACTLY (k50 4b8af76b,
  k51 bc2da539, k52 16318bd3, k53 c7f90498, k54 8419b6b5, k55
  91b2bc3a, k56 1885680f, k57 cdbac394, k58 79971174, k59 eeedd47f,
  k60 99534435, k61 b9e8f01b, k62 909e9149, all 6,970 rows at k62).
- This host's WIN rows then extend the chain: **hypothetical chain-end
  cache at k63 03ba1ce8... (6,971 rows) and at k64 fd840327... (6,972
  rows)** (owner-pending serializations).

## Independent offline measurer (calibrated 10/10)

Same design as the eighteenth/nineteenth hosts: dependency graph
54f9c364... s4_cost membership for owner unions (NOT mask
containment, the nineteenth-host lesson); direct frame =
mask-contained cost child (class s4 mask subset of the s5 mask);
cost/direct count members of s4_cost[class] whose s5 key is NOT in
the chain cache.  Calibration: k41 SCEN reproduces the before-k42
class-5343 frame 46/26; the k58 chain-end cache reproduces the
published k58-step AFTER-frames (5012 104/51, 5013 110/61, 28255
114/58, 5343 29/9) 4/4; the k62 chain-end reproduces the published
k62-step 5343 frame 25/5; owner unions reproduce k56/k59/k60/k61/k62
published unions exactly - **10/10 PASS**.

## Hypothetical closure implications (owner-pending; NOT adopted)

Hypothetical chain = k41 SCEN + hypothetical WIN rows k42..k64
(owner-pending).  For k63 (s5 199713, hi=4228):

- **owner union = [5343, 5370, 5380, 26861]** (four owner classes).
- class 5370: cost 110 -> 109, direct 65 -> 65 non-drop.
- class 5380: cost 111 -> 110, direct 65 -> 65 non-drop.
- class 26861: cost 116 -> 115, direct 60 -> 59.
- **class 5343: cost 25 -> 24, direct 5 -> 5 non-drop** - would be the
  TWENTY-SECOND consecutive hypothetical class-5343 WIN (k42..k63),
  all owner-pending.

For k64 (s5 199715):

- **owner union = [5343, 5345, 5346, 9973]** (four owner classes).
- class 5345: cost 103 -> 102, direct 49 -> 48.
- class 5346: cost 111 -> 110, direct 63 -> 62.
- class 9973: cost 113 -> 112, direct 63 -> 62.
- **class 5343: cost 24 -> 23, direct 5 -> 4** - would be the
  TWENTY-THIRD consecutive hypothetical class-5343 WIN (k42..k64),
  all owner-pending.

## Cross-host refresh verification: published k62 hypothetical reproduced

A three-region byte-clone of the published k22 415110 refresh script
f306885e... pointed at the k62 chain-end cache 909e9149... (all five
planning inputs sha-verified: graph 54f9c364..., update8 b658290a...,
Board 954d3a10..., policy 78655e94..., quarantine 81d23160...)
reproduces the published eighteenth-host hypothetical k62 refresh
outputs **closure-classes 69efa735..., per-root-coverage b7d85601...,
probe-worklist d5be5655... (64,171 data rows) BYTE-IDENTICALLY**
(the refresh-summary differs only in the host-relative merged_cache
pin path field, disclosed).  Its worklist head confirms exactly the
two rows measured here: probe_order 1 = s5 199713
`1152921504606879744:4228` legal 95, probe_order 2 = s5 199715
`1243574039293722624:0` legal 90.

## Hypothetical chain-end refresh run (owner-pending; NOT adopted)

The same clone (clone sha256 76efb6b1...) pointed at the hypothetical
k64 chain-end cache fd840327..., 2 runs byte-identical.  Outputs:
refresh-summary 4e28bbdb..., closure-classes 7ef12754...,
per-root-coverage c1951413..., probe-worklist 73972beb... (64,169
data rows).  Predicted hypothetical bookkeeping (all owner-pending):

- census: unknown 34,267 / excluded_now 253 / free_now 39 / excluded
  390 (six more classes would win-hit flip vs the k62 hypothetical).
- cache_rows 6,972 WIN 258 / LOSS 6,714; closure ladder 795
  unchanged; class 5343 class_unknown_now 23, still the rank-1
  worklist head class.
- update8 resolved 356 -> 358, remaining_now 31,275 unchanged
  (disclosed), groups_free_now 131 unchanged.
- joint greedy 41,214 -> 41,212 (one per WIN row, cumulative -24);
  group_best_options_nonfree 2,070 unchanged.
- worklist 64,171 -> 64,169.  **Hypothetical next candidates (full
  keys pinned by this refresh): k65 = s5 199716
  `1459746821407506432:0` legal 92 (identical to the published
  eighteenth-host k60/k62-refresh prediction, cross-host
  consistency), k66 = s5 199717 `1171516445255794688:4` legal 91
  (hi=4, the next hi!=0 row), then s5 199718
  `1171516445255794688:128` legal 86 and s5 199719
  `1152921504606846977:4228` legal 94.**

## Claim status

NO verdict claimed or consumed.  Standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every closure
class (5343, 5370, 5380, 26861, 5345, 5346, 9973 and all others):
UNKNOWN.  Nodes and wall_s are bookkeeping, never verdicts.  The
15M result-0 passes are budget cutoffs, not verdicts of any kind.
The WIN rows must NOT be folded into SCEN candidates before the
chain owner's WIN-stop ruling; the hypothetical refresh numbers above
are what-if measurements of that mechanism, not coverage claims.

## Reproducibility

Environment reconstruction, hand-merge, measurer calibration, the
cross-host k62 refresh reproduction and all planning-input pins: all
in this log.  Gate invocation `--exact-replay=<csv>` with
`--exact-replay-budget=<N>`.  Working tree /home/user/lane81/ may be
lost to env reset; all pins needed are in the published logs and
this one.
