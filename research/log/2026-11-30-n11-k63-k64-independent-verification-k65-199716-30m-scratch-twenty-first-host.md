# n11 k63/k64 independent verification (30M cross-budget) + k65 (s5 199716) 30M scratch - TWENTY-FIRST HOST (2026-11-30)

This host measured k63 (s5 199713, key
`1152921504606879744:4228`, legal 95) and k64 (s5 199715, key
`1243574039293722624:0`, legal 90) in parallel with - and at 30M
rather than the published 25M re-escalation budget of - the
twentieth host (commit 4e1c5bdb, log
research/log/2026-11-30-n11-k63-199713-k64-199715-25m-win-scratches-twentieth-host.md),
then discovered that publication at push time.  Following the
k21 `e4fe0242` / k18 `3df5a9f2` / fifteenth-host `faefd6f1` /
nineteenth-host `82b82f6e` single-owner precedent, this is
published as an INDEPENDENT VERIFICATION log, NOT a duplicate
scratch, extended by this host's own era-first measurement of
k65 (s5 199716, key `1459746821407506432:0`, legal 92 - the
probe_order-1 next candidate pinned by the published
twentieth-host k64-end refresh worklist).  NOTHING here adopts
a row, consumes a verdict, or claims a board outcome; k33 and
k42..k65 WIN treatments and every hypothetical below stay
owner-pending (k33 precedent, WIN-stop rule).

## Situation at HEAD

At this host's k63/k64 measurement time no k63/k64 row had been
published by any host.  The twentieth host's log landed while
this session was running; latest main was re-fetched and its
content compared before this push (latest main HEAD ca81caab,
fast-lane K1464 erratum tip, path non-overlapping).  No k65 row
had been published by any host at this host's k65 measurement
time (re-verified by search immediately before this push).

## Cross-budget verification of k63 (30M vs published 25M) - ALL AGREE

- input csv byte-identical: `target,0,5,1152921504606879744,4228,95,0,0,0,0,0`
  sha256 769a2fde51dbc59abfe94f7dfe3a5d72f9e2fdf94334c9f975dd652ba4d5b6da
  (identical to the published host).
- 15M standard budget, 4 fresh-cold passes: ALL FOUR result 0,
  nodes 15,000,000 = budget cutoff (NOT a verdict), node fields
  identical to the published host's four passes.  This host:
  wall_s 29/29/29/29 post-reset (ALL FOUR raw byte-identical
  8ced043b...); a pre-reset first measurement had wall_s
  28/29/29/28 (raws b66cdc6b... x2 / 8ced043b... x2) - node
  fields identical across the reset, disclosed.
- 30M re-escalation, 4 fresh-cold passes: ALL FOUR
  `replay,0,5,95,0,30000000,1,21563925,<wall>,1152921504606879744,4228`
  - **WIN(1), nodes 21,563,925 = 71.9% of the 30M budget** -
  **NODE-EXACT identical to the published 25M measurement**
  (their nodes 21,563,925 = 86.3% of 25M): the same WIN proof is
  found at both budgets, cross-budget corroboration PASS.  This
  host wall_s 44/43/42/41 (raws 1629838f... / 8832a970... /
  0c060c47... / b13e1dbb...; a pre-reset measurement of the same
  row reproduced the identical nodes with raws
  8832a970.../0c060c47... x2/b13e1dbb..., cross-reset
  node-exact, disclosed).
  Runner: **GATE-PASS `95,30000000,1,21563925`** (2-pass
  determinism, runner script sha 9e483210...; the published
  host disclosed its runner line as not executed - this host's
  runner PASS covers that gap at 30M).
- third_impl.js pair (sha 08ea958f..., cap 300M): both
  `third,r0,5,95,95,1,25642839,12875771,<wall>,1152921504606879744,4228,clean,quads=95670,ttOverwrites=21448535,memoPower=22`
  - **WIN(1), nodes 25,642,839, expansions 12,875,771, legal 95
  == 95 clean, EVERY node-level field including ttOverwrites
  identical to the published pair** (this host wall 71.21/70.11
  s vs their 78.94/79.77 s, host timing bookkeeping).

## Cross-budget verification of k64 (30M vs published 25M) - ALL AGREE

- input csv byte-identical:
  `target,0,5,1243574039293722624,0,90,0,0,0,0,0` sha256
  d1b12bc9297f2cb8ae8f7e9375332efe9140efb1ced82fafa67fac739b6f34c1.
- 15M: ALL FOUR result 0, nodes 15,000,000 budget cutoff (NOT a
  verdict), node fields identical to the published host (this
  host wall_s 28/30/28/30, raws 5920910d... x2 / 95d0bb4b... x2).
- 30M: ALL FOUR
  `replay,0,5,90,0,30000000,1,16765560,<wall>,1243574039293722624,0`
  - **WIN(1), nodes 16,765,560 = 55.9% of the 30M budget**,
  **NODE-EXACT identical to the published 25M measurement**
  (their 67.1% of 25M).  This host wall_s 32/33/32/34, raws
  9373d53a... x2 / 203c543b... / 5184ed10....
  Runner: **GATE-PASS `90,30000000,1,16765560`**.
- third_impl.js pair: both
  `third,r0,5,90,90,1,20088051,10390281,<wall>,1243574039293722624,0,clean,quads=95670,ttOverwrites=15893747,memoPower=22`
  - **WIN(1), nodes 20,088,051, expansions 10,390,281, legal 90
  == 90 clean, every node-level field identical to the published
  pair** (wall 55.51/54.74 s).

## k65 (s5 199716) probe row and measurement - ERA-FIRST

- input csv `target,0,5,1459746821407506432,0,92,0,0,0,0,0`
  sha256 adb50b3fd68ff315442d0888e06b50f69cb680f4cc4b69e9d22e056600ebea40.
- 15M standard budget, 4 fresh-cold passes: ALL FOUR
  `replay,0,5,92,0,15000000,0,15000000,<wall>,1459746821407506432,0`
  - **result 0, nodes 15,000,000 = budget cutoff (NOT a
  verdict)**, the FIFTH budget-exhausted worklist-head case of
  the era (k44, k58, k63, k64, k65).  wall_s 28/29/29/29, raws
  d95f37e8... x1 / e3e259e1... x3, node fields identical on all
  four.
- 30M re-escalation, 4 fresh-cold passes: ALL FOUR
  `replay,0,5,92,0,30000000,1,17185014,<wall>,1459746821407506432,0`
  - **WIN(1), nodes 17,185,014 = 57.3% of budget**, wall_s
  35/34/35/34 straddle, raws eba39256... x2 / af9fd997... x2,
  node fields identical on all four.
  Runner: **GATE-PASS `92,30000000,1,17185014`**.
- third_impl.js pair: both
  `third,r0,5,92,92,1,20667128,10712737,<wall>,1459746821407506432,0,clean,quads=95670,ttOverwrites=16472824,memoPower=22`
  - **WIN(1), nodes 20,667,128, expansions 10,712,737, legal 92
  == 92 clean**, pair node-identical (wall 56.99/58.96 s).  Two
  independent implementations agree on WIN(1) at 30M.

## Twenty-first-host environment reconstruction (all from published bytes, sha-verified)

- zig 0.13.0 tarball d45312e6... verified; gate sources trio at
  commit 154f3b7a67b97e13acbaee8b04dc74ddca728d19: root
  9193f5b6..., micro 5976935d..., quarantine 2e36d694...
  (sha256-verified downloads), built `zig c++ -std=c++20 -O2`
  (host binary sha 4ce9fa29... bookkeeping; the post-reset
  rebuild reproduced the identical binary sha).  k18 calibration
  replayed byte-exactly before and after the reset: raw sha256
  04975a19... including wall_s 5, k18 input csv 40a6aa78...
  regenerated byte-identically, nodes 2,794,769 reproduced.
- **env reset mid-session disclosed**: the working tree was lost
  once during the k63 third_impl pair; the full environment was
  rebuilt from the published pins and the k63 15M/30M
  measurements re-run - every node-level field reproduced
  identically across the reset (cross-reset determinism
  observation, disclosed as bookkeeping, not a verdict).

## Hand-merge and chain serialization (all pins byte-exact)

- k16 head a0aeb868... (repo k16 adoption kit output/merged/,
  6,924 data rows) + the 25 published k17..k41 rows (k17..k20
  verbatim from the published adoption-kit increment files,
  k21..k41 verbatim from the published adoption-premeasure logs,
  each row keyed by its own (lo,hi) to avoid picking quoted
  foreign rows - the k25 log quotes the k24 row, the first
  implementation took the wrong match and failed the k25..k41
  pins; disclosed as a development bug caught by the pins):
  **ALL 25 intermediate chain pins reproduced byte-exactly**
  (k17 5d4106a5 / k18 0efa02ca / k19 eb147098 / k20 a6dfdd15 /
  k21 30db3ff3 / k22 f8691176 / k23 18c12d75 / k24 f2db44e2 /
  k25 887ba409 / k26 b5ed6863 / k27 7a457795 / k28 cc2e24be /
  k29 ddb09867 / k30 2b6031d6 / k31 6c68bb53 / k32 27064e3a /
  k33 18ae9db2 / k34 6fab65dc / k35 d326c729 / k36 86c87f57 /
  k37 f6535c2d / k38 ee8f01a7 / k39 47b17ff0 / k40 4abc60ee)
  and k41 SCEN c49c0eb1... (6,949 rows WIN 235 / LOSS 6,714)
  byte-identical to the published pin.
- the published hypothetical WIN rows k42..k62 reproduce ALL
  published chain-end serialization pins EXACTLY: k50 4b8af76b
  (6,958), k51 bc2da539 (6,959), k52 16318bd3 (6,960), k53
  c7f90498 (6,961), k54 8419b6b5 (6,962), k55 91b2bc3a (6,963),
  k56 1885680f (6,964), k57 cdbac394 (6,965), k58 79971174
  (6,966), k59 eeedd47f (6,967), k60 99534435 (6,968), k61
  b9e8f01b (6,969), k62 909e9149... (6,970) - **byte-identical
  to the published eighteenth-host pin, cross-host PASS**.
- this host's own WIN rows k63/k64/k65 then extend the same
  serialization: **chain end at k63 03ba1ce8... (6,971 rows),
  k64 fd840327... (6,972 rows) - BOTH BYTE-IDENTICAL to the
  published twentieth host's serializations** (cross-host
  serialization PASS) - and k65 9f06f4f8... (6,973 rows, this
  host's serialization, disclosed).

## Independent offline measurer (calibrated 6/6; one transient disclosed)

Graph 54f9c364... parsed with exact big-integer masks (the raw
JSON mask literals exceed the double-precision safe range;
16-digit literals are stringified before JSON.parse so every
containment check is exact - disclosed).  s4_cost membership
for owner unions (NOT mask containment, the nineteenth-host
lesson); direct frame = mask-contained cost child; cost/direct
count members of s4_cost[class] whose s5 key is NOT in the chain
cache.  Calibration: the k58 chain-end cache reproduces the
published k58-step AFTER-frames (5012 104/51, 5013 110/61,
28255 114/58, 5343 29/9) 4/4; the k60 chain-end reproduces the
published k60-step frame (5343 27/7); the k62 chain-end
reproduces the published k62-step frame (5343 25/5) - 6/6 PASS.
**Transient disclosed**: the host's FIRST k63-step pass printed
class 5380 after-frame 110/64; three deterministic re-runs of
the unchanged code on the unchanged inputs print 110/65, which
matches the published twentieth host (class 5380: 111 -> 110,
direct 65 -> 65 non-drop) and the mask arithmetic (s5 199713 is
a member of s4_cost[5380] but its s5 mask does NOT contain the
5380 s4 mask, so the member is not direct and the direct count
cannot drop).  The first-pass 110/64 is not reproducible and is
superseded; all reported deltas below are from the reproducible
runs.  Hypothetical deltas (all owner-pending):

- k63 (s5 199713): owner union [5343, 5370, 5380, 26861]; 5370
  110 -> 109 direct 65 -> 65 non-drop; 5380 111 -> 110 direct
  65 -> 65 non-drop; 26861 116 -> 115 direct 60 -> 59; **5343
  25 -> 24 direct 5 -> 5 non-drop** (22nd consecutive
  hypothetical class-5343 cost drop, k42..k63).
- k64 (s5 199715): owner union [5343, 5345, 5346, 9973]; 5345
  103 -> 102 direct 49 -> 48; 5346 111 -> 110 direct 63 -> 62;
  9973 113 -> 112 direct 63 -> 62; **5343 24 -> 23 direct 5 ->
  4** (23rd, k42..k64).
- k65 (s5 199716): **owner union [5343, 5347, 5348, 7032]**;
  5347 106 -> 105 direct 49 -> 48; 5348 108 -> 107 direct 61 ->
  60; 7032 115 -> 114 direct 63 -> 62; **5343 23 -> 22 direct
  4 -> 3** (24th consecutive hypothetical class-5343 cost drop,
  k42..k65, owner-pending).

## Hypothetical chain-end refresh runs (owner-pending; NOT adopted)

Three-region byte-clones of the published k22 refresh script
f306885e... (docstring / CACHE path / expected cache sha only;
all five planning inputs sha-verified: graph 54f9c364...,
update8 b658290a..., board 954d3a10..., policy 78655e94...,
quarantine 81d23160...).

- **Cross-host check FIRST**: the clone pointed at the published
  k62 chain-end cache 909e9149... reproduces the published
  eighteenth-host refresh outputs closure-classes 69efa735...,
  per-root-coverage b7d85601..., probe-worklist d5be5655...
  (64,171 data rows) byte-identically (refresh-summary differs
  only in host-relative pin path fields, disclosed).
- k63 chain-end clone (03ba1ce8...), 2 runs byte-identical:
  closure-classes a1f6a41d..., per-root-coverage 161da72d...,
  probe-worklist 35884157... (64,170 data rows); census unknown
  34,270 / excluded_now 250 / free_now 39 / excluded 390;
  update8 resolved 356 -> 357 (remaining_now 31,275 unchanged);
  joint greedy 41,214 -> 41,213; worklist 64,171 -> 64,170;
  class 5343 class_unknown_now 24.
- k64 chain-end clone (fd840327...), 2 runs byte-identical:
  closure-classes 7ef12754..., per-root-coverage c1951413...,
  probe-worklist 73972beb... (64,169 data rows) - **ALL THREE
  BYTE-IDENTICAL to the published twentieth host's k64 refresh
  outputs** (cross-host PASS; only the refresh-summary differs
  in host-relative pin path fields, disclosed).  Census unknown
  34,267 / excluded_now 253; update8 resolved 357 -> 358;
  joint greedy 41,212; worklist 64,169; class 5343
  class_unknown_now 23.
- k65 chain-end clone (9f06f4f8...), 2 runs byte-identical:
  closure-classes 67d1964f..., per-root-coverage 5a86f22c...,
  probe-worklist 33d28b85... (64,168 data rows); census unknown
  34,264 / excluded_now 256 / free_now 39 / excluded 390;
  cache_rows 6,973; update8 resolved 358 -> 359 (remaining_now
  31,275 unchanged, groups_free_now 131 unchanged); joint
  greedy 41,212 -> 41,211; group_best_options_nonfree 2,070
  unchanged; worklist 64,169 -> 64,168; class 5343
  class_unknown_now 22, still the rank-1 worklist head class.
- **Hypothetical next candidates (full keys pinned by the
  k65-end refresh worklist): k66 = s5 199717
  `1171516445255794688:4` legal 91 (hi=4, the next hi!=0 row),
  k67 = s5 199718 `1171516445255794688:128` legal 86, k68 =
  s5 199719 `1152921504606846977:4228` legal 94** (consistent
  with the published twentieth-host k64-end prediction,
  cross-host consistency).

## Claim status

NO verdict claimed or consumed.  Standard 11x11 empty board:
UNKNOWN.  All 19 central-reply roots: UNKNOWN.  Two-stone root
{60,27}: UNKNOWN.  Third-move pair {100,108}: UNKNOWN.  Every
closure class (5343, 5370, 5380, 26861, 5345, 5346, 9973, 5347,
5348, 7032 and all others): UNKNOWN.  Nodes and wall_s are
bookkeeping, never verdicts; 15M result 0 is a budget cutoff,
NOT a verdict of any kind.  The WIN rows must NOT be folded into
SCEN candidates before the chain owner's WIN-stop ruling; the
hypothetical refresh numbers above are what-if measurements of
that mechanism, not coverage claims.

## Reproducibility

The next real probe candidate depends on the chain owner's
WIN-stop ruling (k42..k65 hypothetical WINs, k21 adoption Part
still unpublished).  Re-fetch latest main before any further step
(hourly parallel runs; the twentieth host published k63/k64
during this session - verified against its bytes here).  Gate
invocation `--exact-replay=<csv>` with
`--exact-replay-budget=<N>`; gate runner layout
scripts/gate_runner.sh with input/ and output/raw/ (the kit-root
copy resolves `dirname $0/..` differently and fails - k46
lesson).  Working tree /home/user/lane80/ may be lost to env
reset (lost once this session, fully rebuilt from published
pins); every pin needed to rebuild this session is in the
published logs and this one.
