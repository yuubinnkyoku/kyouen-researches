# n11 k67 (s5 199718 hi=128) + k68 (s5 199719 hi=4228) 15M WIN pre-adoption scratches - TWENTY-THIRD HOST (2026-11-30)

Non-commit pre-adoption scratch measurements of s5 199718, key
`1171516445255794688:128`, legal 86, and s5 199719, key
`1152921504606846977:4228`, legal 94 - the k67/k68 candidates pinned
by the published twenty-second-host k66-end refresh worklist (the
two-membership k67 row and the first 4228-block row). Same non-commit
format as k43..k66. NOTHING here adopts a row, consumes a verdict, or
claims a board outcome; the k42..k66 WIN treatments and every
hypothetical below stay owner-pending (k33 precedent, WIN-stop rule),
and the two new rows are owner-pending the same way.

## Situation at HEAD

This host (twenty-third) reconstructed the whole measurement
environment from published bytes starting at HEAD 173c752b (fast-lane
commits 93d4575b/2534f3d4/adbfb526/333879e3/dc49bea1 landed during the
session; paths non-overlapping, no collision). Neither k67 nor k68 was
published by any host at push time; latest main re-fetched immediately
before this push.

## k67 probe row and measurement

- input csv `target,0,5,1171516445255794688,128,86,0,0,0,0,0`
  sha256 8860218159a8ceac864116dc42102cd4ca3daebf264417567929eeffa25336df.
- 15M: ALL FOUR
  `replay,0,5,86,0,15000000,1,3347117,6,1171516445255794688,128` -
  **WIN(1), nodes 3,347,117 = 22.3% of budget**, 4/4 raw byte-identical
  (all four raws ab2c131e..., no straddle), wall_s 6 on all four. No
  budget cutoff, no escalation needed.
- Runner: **GATE-PASS `86,15000000,1,3347117`** (2-pass determinism,
  expected pinned from this host's own 4-pass measurement; runner
  script sha 9e483210..., gate runner layout scripts/gate_runner.sh).
- third_impl.js pair: both
  `third,r0,5,86,86,1,3911275,2027524,<wall>,1171516445255794688,128,clean,quads=95670,ttOverwrites=255014,memoPower=22`
  - **WIN(1), nodes 3,911,275, expansions 2,027,524, legal 86 == 86
  clean**, pair node-identical (wall 10.81/11.09 s; third_impl sha
  08ea958f...). Two independent implementations agree on WIN(1).

## k68 probe row and measurement

- input csv `target,0,5,1152921504606846977,4228,94,0,0,0,0,0`
  sha256 c18dc23256d8efc899e2e709f56f5b1b059eb5a03e76470e31bcc441e9267529.
- 15M: ALL FOUR
  `replay,0,5,94,0,15000000,1,14097048,<wall>,1152921504606846977,4228`
  - **WIN(1), nodes 14,097,048 = 94.0% of budget** (no budget cutoff;
  the 4228-block 15M-exceed precedent k44/k58/k63..k66 did not recur
  here, but the margin is thin), 4/4 node-exact, wall_s 28/28/28/29
  straddle disclosed (raws 92bb7e6a... x3 / 805fb5c0... x1 - two
  wall_s-variant raws; node fields identical on all four).
- Runner: **GATE-PASS `94,15000000,1,14097048`**.
- third_impl.js pair: both
  `third,r0,5,94,94,1,16784271,8614598,<wall>,1152921504606846977,4228,clean,quads=95670,ttOverwrites=12589967,memoPower=22`
  - **WIN(1), nodes 16,784,271, expansions 8,614,598, legal 94 == 94
  clean**, pair node-identical (wall 47.51/47.72 s).

## Environment reconstruction (all from published bytes, sha-verified)

- zig 0.13.0 tarball d45312e6... verified; gate sources trio at
  commit 154f3b7a...: root 9193f5b6..., micro 5976935d...,
  quarantine 2e36d694... (sha256-verified after download at that
  commit); built `zig c++ -std=c++20 -O2` (host binary adb35f2c...
  bookkeeping). gate_runner.sh 9e483210... and third_impl.js
  08ea958f... sha-verified.
- k18 calibration replayed byte-exactly: input csv 40a6aa78...
  regenerated from the published k18 key 1152921504606848033:268435456
  legal 88; full stdout sha256 04975a19... including wall_s 5; k18
  nodes 2,794,769 reproduced.
- hand-merge: k16 head a0aeb868... (the repo k16 adoption kit merged
  cache, 6,924 data rows, sha-verified download) + the 25 published
  k17..k41 rows (k17..k20 verbatim from the published adoption-kit
  increment lineage / premeasure logs, k21..k41 verbatim from the
  published adoption-premeasure logs) inserted in (lo,hi) sorted
  order: **ALL 25 intermediate chain pins reproduced byte-exactly**
  (k17 5d4106a5 / k18 0efa02ca / k19 eb147098 / k20 a6dfdd15 / k21
  30db3ff3 / k22 f8691176 / k23 18c12d75 / k24 f2db44e2 / k25 887ba409
  / k26 b5ed6863 / k27 7a457795 / k28 cc2e24be / k29 ddb09867 / k30
  2b6031d6 / k31 6c68bb53 / k32 27064e3a / k33 18ae9db2 / k34 6fab65dc
  / k35 d326c729 / k36 86c87f57 / k37 f6535c2d / k38 ee8f01a7 / k39
  47b17ff0 / k40 4abc60ee) and k41 SCEN c49c0eb1... (6,949 rows WIN
  235 / LOSS 6,714) byte-identical.
- the published hypothetical WIN rows k42..k66 then reproduce the
  published chain-end serialization pins EXACTLY on this host: k50
  4b8af76b (6,958), k51 bc2da539 (6,959), k52 16318bd3 (6,960), k53
  c7f90498 (6,961), k54 8419b6b5 (6,962), k55 91b2bc3a (6,963), k56
  1885680f (6,964), k57 cdbac394 (6,965, matches the historical host
  bookkeeping), k58 79971174 (6,966), k59 eeedd47f (6,967), k60
  99534435 (6,968), k61 b9e8f01b (6,969), k62 909e9149 (6,970), k63
  03ba1ce8 (6,971), k64 fd840327 (6,972), k65 9f06f4f8 (6,973), k66
  fe933ba1 (6,974) - **39 published pins in total reproduced
  byte-exactly, including every chain-end pin pinned by the
  eighteenth..twenty-second hosts** (cross-host serialization
  consistency PASS).
- offline measurer (s4_cost membership for owner unions, NOT mask
  containment - the nineteenth-host lesson; direct frame =
  mask-contained cost child, popcount 4+1): calibrated against the
  published k58, k59, k60 and k66 steps - k66 step union [5343, 5349,
  5377, 27785] with ALL cost/direct frames byte-exact (5343 22 -> 21
  direct 3 -> 2; 5349 110 -> 109 / 51 -> 51 non-drop; 5377 111 -> 110 /
  64 -> 63; 27785 112 -> 111 / 70 -> 69); k60 step union [5301, 5343,
  8394] with 5343 28 -> 27 / 8 -> 7; k59 step union [5088, 5089, 5343,
  28673] with 5343 29 -> 28 / 9 -> 8 and 5089 108 -> 107 / 58 -> 58
  non-drop; k58 step union [5012, 5013, 5343, 28255] with 5343 30 ->
  29 / 10 -> 9. Python parsing keeps the >2^53 mask literals exact
  (the twenty-first-host JS lesson does not apply to int arithmetic).

## Cross-host verification (k66-end refresh reproduced byte-identically)

The three-region clone of the published k22 refresh script f306885e...
(docstring / CACHE path / expected cache sha only), pointed at the
reconstructed k66 chain-end cache fe933ba1..., reproduces the
published twenty-second-host k66-end refresh outputs byte-identically
on this host: closure-classes c8b5a207..., per-root-coverage
83db5012..., probe-worklist 4ed7ae2f... (64,167 data rows). The
refresh-summary differs only in the host-relative pin path fields
(the docstring/CACHE-path regions), disclosed as in every previous
host. All five planning inputs sha-verified (dependency graph
54f9c364... / update8 b658290a... / board 954d3a10... / policy
78655e94... / quarantine 81d23160...).

## Hypothetical k67 closure implications (owner-pending; NOT adopted)

Hypothetical chain = k41 SCEN + hypothetical WIN rows k42..k66
(owner-pending) + this row; measured with the calibrated offline
measurer. For this row (s5 199718, hi=128, two-membership worklist
entry):

- **owner union = [5343, 5376, 5897]**.
- class 5376: cost 102 -> 101, direct 31 -> 31 non-drop.
- class 5897: cost 62 -> 61, direct 39 -> 38.
- **class 5343: cost 21 -> 20, direct 2 -> 1** - the TWENTY-SIXTH
  consecutive hypothetical class-5343 WIN (k42..k67), all
  owner-pending.
- hypothetical cache (chain end at k67) 3b8b7468... (6,975 rows).

## Hypothetical k67 chain-end refresh run (owner-pending; NOT adopted)

The same three-region clone pointed at the hypothetical k67 chain-end
cache 3b8b7468..., 2 runs byte-identical (all four output files).
Outputs: closure-classes 06a5ce4e..., per-root-coverage 63e19552...,
probe-worklist a6d64f24... (64,165 data rows), refresh-summary
1a8d1508... (host-relative pin path fields only, disclosed).
Predicted hypothetical bookkeeping (all owner-pending):

- census: unknown 34,261 -> 34,259 / excluded_now 259 -> 261 /
  free_now 39 / excluded 390 (the two-membership k67 row would flip
  exactly 2 owner classes).
- closure ladder 795 unchanged; class 5343 stays rank-1 head,
  class_unknown_now 21 -> 20.
- update8 resolved 360 -> 361 (remaining_now 31,275 unchanged,
  groups_free_now 131 unchanged).
- joint greedy 41,210 -> 41,209; group_best_options_nonfree 2,070
  unchanged.
- worklist 64,167 -> 64,165 (the two-membership k67 entry leaves).

## Hypothetical k68 closure implications (owner-pending; NOT adopted)

For this row (s5 199719, hi=4228):

- **owner union = [5343, 5353, 5389, 28022]**.
- class 5353: cost 108 -> 107, direct 65 -> 65 non-drop.
- class 5389: cost 111 -> 110, direct 84 -> 84 non-drop.
- class 28022: cost 110 -> 109, direct 57 -> 56.
- **class 5343: cost 20 -> 19, direct 1 -> 1 non-drop** - the
  TWENTY-SEVENTH consecutive hypothetical class-5343 WIN (k42..k68);
  after k67 only one direct class-5343 child would remain.
- hypothetical cache (chain end at k68) 4b226b01... (6,976 rows).

## Hypothetical k68 chain-end refresh run (owner-pending; NOT adopted)

The same clone pointed at the hypothetical k68 chain-end cache
4b226b01..., 2 runs byte-identical. Outputs: closure-classes
fc3fe5a2..., per-root-coverage bfcd7672..., probe-worklist 0ee565bf...
(64,164 data rows), refresh-summary 6ecf5ef4... (host-relative pin
path fields only, disclosed). Predicted hypothetical bookkeeping (all
owner-pending):

- census: unknown 34,259 -> 34,256 / excluded_now 261 -> 264 /
  free_now 39 / excluded 390 (three-membership row).
- closure ladder 795 unchanged; class 5343 rank-1 head,
  class_unknown_now 19.
- update8 resolved 361 -> 362 (remaining_now 31,275 unchanged).
- joint greedy 41,209 -> 41,208; group_best_options_nonfree 2,070
  unchanged.
- worklist 64,165 -> 64,164.
- Hypothetical next candidates (full keys pinned by this refresh):
  k69 = s5 199720 `1152921504606846978:4228` legal 96 (membership 3),
  k70 = s5 199722 `1152921504606846980:4228` legal 87, k71 = s5
  199723 `1152921504606849024:4228` legal 82, k72 = s5 199724
  `1152921504606846984:4228` legal 88 (the 4228-block continues;
  15M-exceed possible, k44/k58/k63..k68 precedent - k68 itself hit
  94.0% of the 15M budget).

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board: UNKNOWN.
All 19 central-reply roots: UNKNOWN. Two-stone root {60,27}: UNKNOWN.
Third-move pair {100,108}: UNKNOWN. Every closure class (5343, 5376,
5897, 5353, 5389, 28022 and all others): UNKNOWN. Nodes and wall_s
are bookkeeping, never verdicts. The WIN rows must NOT be folded into
SCEN candidates before the chain owner's WIN-stop ruling; the
hypothetical refresh numbers above are what-if measurements of that
mechanism, not coverage claims.

## Reproducibility

Gate invocation `--exact-replay=<csv>` with
`--exact-replay-budget=<N>`. Working tree /home/user/lane83/ may be
lost to env reset; every pin needed to rebuild this session is in the
published logs and this one. No env reset occurred during this
session; no contaminated output entered any pin.
