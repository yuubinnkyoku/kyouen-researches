# n11 k85/k86 (4228-block) WIN pre-adoption scratches + k75 published-prose digit note - TWENTY-SEVENTH HOST (2026-11-30)

Non-commit pre-adoption scratch measurements of the two worklist rows
pinned by the published twenty-sixth-host k84-end refresh worklist
(d4821966...): k85 = `1152921504606851072:4228` legal 93 (s5 199737)
and k86 = `1152921504606855168:4228` legal 95 (s5 199738). Same
non-commit format as k43..k84. NOTHING here adopts a row, consumes a
verdict, or claims a board outcome; the k42..k86 WIN treatments and
every hypothetical below stay owner-pending (k33 precedent, WIN-stop
rule).

## Situation at HEAD

This host (twenty-seventh) started after the published twenty-sixth
host log (89f9fb5f). Latest main re-fetched immediately before this
push; neither k85 nor k86 was published by any host at push time. The
parallel fast-lane finite-geometry commits (W(3,5) K1477/K1480/K1481
etc.) have paths non-overlapping with this log.

## Published k75 prose-digit note (owner review requested; NOT a chain erratum)

The published twenty-fifth-host log's k75 entry is internally
inconsistent by ONE digit in its bold prose: the raw replay line and
the GATE-PASS line both read `...15000000,1,5800791,...` /
`88,15000000,1,5800791`, while the bold prose reads "nodes 5,807,791
= 38.7%". The published chain pin k75-end fa366389... is consistent
ONLY with the raw/GATE-PASS value 5,807,791's digits as 5800791:
inserting `s5verdict,1152921504606847008,4228,5,1,5800791` into the
published k74-end fd96d6bb... reproduces fa366389... byte-exactly,
whereas 5807791 yields 2a456bc5... instead. Conclusion: the gate
value, GATE-PASS and the chain pin are all consistent; only the
comma-prose of that one bold sentence carries a transposed digit
(5807791 vs 5800791). An earlier cross-check on this host initially
mis-read that prose value and produced a spurious "serialization
erratum" candidate; the full-chain reproduction below retires it.
Owner may wish to correct the one prose sentence; no pin, raw or
measurement changes.

## Measurements (all two-implementation, all WIN)

- k85 input csv `target,0,5,1152921504606851072,4228,93,0,0,0,0,0`
  sha256 36213ee6... . 15M: ALL FOUR
  `replay,0,5,93,0,15000000,1,8976982,<wall>,1152921504606851072,4228`
  - **WIN(1), nodes 8,976,982 = 59.8% of budget**, 4/4 node-exact,
  wall_s 19/17/17/17 straddle (raws f5b3690b... x3 / 40a61902... x1 -
  wall_s variant). **GATE-PASS `93,15000000,1,8976982`** (runner
  9e483210, fresh 2-pass determinism inside the runner). third_impl.js
  (08ea958f) pair: both WIN(1), nodes 10,672,229, ttHits 5,526,054,
  ttOverwrites 6,477,925, legal 93 == 93 clean, pair node-identical
  (wall 29.64/29.83 s on the post-reset run; 28.65/28.38 s on the
  pre-reset run of the same session). This row was measured twice on
  this host across a mid-session environment reset (see below): the
  raw variant f5b3690b... appeared in both sessions and the node
  counts are identical across all eight passes.
- k86 input csv sha256 7fa4605a... . 15M: ALL FOUR result 0, nodes
  15,000,000 - budget cutoff (k44/k58/k63..k66/k69/k80/k83 precedent),
  wall_s 29/29/31/29 straddle. 30M reescalation: ALL FOUR
  `replay,0,5,95,0,30000000,1,16685872,<wall>,1152921504606855168,4228`
  - **WIN(1), nodes 16,685,872 = 55.6% of the 30M budget**, 4/4
  node-exact, wall_s 33/33/32/33 straddle (raws c5caabc9... x3 /
  89fa27ab... x1). **GATE-PASS `95,30000000,1,16685872`**. third pair:
  both WIN(1) nodes 19,952,660 / ttHits 9,981,076 / ttOverwrites
  15,758,356 / legal 95 == 95 clean, pair node-identical (wall
  57.28/58.78 s). The k86 15M/30M runs were executed fresh in both
  sessions as well (pre-reset walls 28/28/27/28 and 31/31/33/31 with
  identical node fields).

## Environment reconstruction (all from published bytes, sha-verified)

- zig 0.13.0 tarball d45312e6... verified; gate sources trio at commit
  154f3b7a: root 9193f5b6... (kyouen_dfpn_root.cpp), micro 5976935d...
  (kyouen_residual_micro.hpp), quarantine 2e36d694...
  (n11_s5_quarantine.hpp), sha-verified after raw fetch; built
  `zig c++ -std=c++20 -O2` (host binary b6752352... bookkeeping, same
  binary sha in both sessions). gate_runner.sh 9e483210... (published
  k08 kit) and third_impl.js 08ea958f... (published k07 thirdimpl kit)
  sha-verified.
- k18 calibration replayed byte-exactly in the post-reset session:
  input csv 40a6aa78... regenerated from the published k18 key
  1152921504606848033:268435456 legal 88; full stdout sha256 04975a19
  ... including wall_s 5; k18 result 2 / nodes 2,794,769 reproduced
  (first attempt; no env reset during the calibration).
- MID-SESSION ENVIRONMENT RESET (disclosed): the working tree was lost
  once between the k85/k86 pre-reset passes and their post-reset
  re-runs; the entire environment (zig, sources, gate binary, runner,
  third) was rebuilt from the published pins above and the k18
  calibration passed on the first attempt in the rebuilt session. All
  numbers reported here are from the post-reset re-runs unless
  attributed otherwise; the pre/post node fields agree everywhere they
  overlap.
- Full-chain hand-merge rebuilt from published bytes in the post-reset
  session (k16 head a0aeb868... fetched raw, 6,924 rows byte-identical
  + k17..k20 increment rows verbatim from the published adoption kits +
  k21..k41 rows verbatim from the published premeasure/reescalation
  scratch logs + k42..k80 lane rows + the published twenty-sixth-host
  k81..k84 gate nodes + this host's k85/k86): **ALL 56 published
  serialization pins reproduced byte-exactly** (k17 5d4106a5 / k18
  0efa02ca / k19 eb147098 / k20 a6dfdd15 / k21 30db3ff3 / k22 f8691176
  / k23 18c12d75 / k24 f2db44e2 / k25 887ba409 / k26 b5ed6863 / k27
  7a457795 / k28 cc2e24be / k29 ddb09867 / k30 2b6031d6 / k31 6c68bb53
  / k32 27064e3a / k33 18ae9db2 / k34 6fab65dc / k35 d326c729 / k36
  86c87f57 / k37 f6535c2d / k38 ee8f01a7 / k39 47b17ff0 / k40 4abc60ee
  / k41 SCEN c49c0eb1 6,949 rows, and k50 4b8af76b through k80
  0095b862 - 31 pins, including the k75 fa366389... pin with the
  corrected 5800791 row value). Hypothetical chain-end pins:
  k81-end a8ac86cc... (6,989), k82-end ca68c3a8... (6,990), k83-end
  4c826c24... (6,991), k84-end c46c3d3e... (6,992, byte-identical to
  the twenty-sixth-host pin), **k85-end 36bad45e... (6,993), k86-end
  8eea4acf... (6,994 rows WIN 278 / LOSS 6,714)**.

## Hypothetical chain-end refresh runs (owner-pending; NOT adopted)

Three-region clones (docstring / CACHE path / expected cache sha only)
of the published k22 refresh script f306885e..., all five planning
inputs sha-verified (dependency graph 54f9c364... / update8 b658290a...
/ board 954d3a10... / policy 78655e94... / quarantine 81d23160...).

- Cross-host validation FIRST: the clone pointed at the reconstructed
  hypothetical k84-end cache c46c3d3e... reproduced the published
  twenty-sixth-host k84-end refresh outputs byte-exactly
  (closure-classes 463f44c6... / per-root-coverage f4480ecd... /
  probe-worklist d4821966... 64,141 data rows; refresh-summary differs
  only in host-relative pin paths per the eighteenth/nineteenth-host
  precedent).
- k86-end refresh (hypothetical k86-end cache 8eea4acf...), two runs,
  all four outputs byte-identical between the runs: closure-classes
  0ead4073... / per-root-coverage ce07a738... / probe-worklist
  f7f812b2... (64,139 data rows) / refresh-summary f63e4e84... .
  Predicted bookkeeping (owner-pending what-if): census unknown 34,210
  -> 34,204 / excluded_now 310 -> 316 / free_now 39 / excluded 390;
  closure ladder 795 unchanged; **class 5343 rank-1 unknown_now 3 -> 1**
  (the k85 and k86 rows each consumed one class-5343 member row -
  forty-fourth and forty-fifth consecutive hypothetical class-5343
  membership WINs k42..k86, all owner-pending; the k84-end
  independent cross-check value 3 matches the published
  twenty-sixth-host refresh); frozen update8 resolved list extends
  through s5 199738 (remaining_now 31,275 unchanged, groups_free_now
  131 unchanged).
- Hypothetical next candidates pinned by the k86-end refresh worklist:
  **k87 = s5 199739 `1152921504606863360:4228` legal 95 (membership 3,
  serving class 5343 unknown_now 1 - the LAST class-5343 unknown row
  in the hypothetical chain)**, then the first rank-2 (class 13342)
  rows: s5 209134 `3494793310856282144:0` legal 79 (class_unknown_now
  50, membership 4), then 311233 / 403418 / 420603 etc. A hypothetical
  WIN at k87 would close class 5343 entirely in the what-if chain
  (still subject to the owner's WIN-stop ruling; NOT a coverage claim).
  The k33-hi=4228-style budget-cutoff risk remains live for the
  4228-block tail (k83/k86 both needed 30M).

## Claim status

NO verdict claimed or consumed. Standard 11x11 empty board: UNKNOWN.
All 19 central-reply roots: UNKNOWN. Two-stone root {60,27}: UNKNOWN.
Third-move pair {100,108}: UNKNOWN. Every closure class (5343 and all
others): UNKNOWN. Nodes and wall_s are bookkeeping, never verdicts.
The WIN rows must NOT be folded into SCEN candidates before the chain
owner's WIN-stop ruling; the hypothetical refresh numbers above are
what-if measurements of that mechanism, not coverage claims. A 15M
result 0 is a budget cutoff and not any verdict (k86's 15M pass).

## Reproducibility

Gate invocation `--exact-replay=<csv>` with `--exact-replay-budget=N`
and `--n=11 --memo=22 --only=5 --exact-order=count`. Every pin needed
to rebuild this session is in the published logs and this one (zig
0.13.0 d45312e6, trio 154f3b7a at cpp/solvers, runner 9e483210 from
the k08 kit, third 08ea958f from the k07 kit, k18 calibration input
40a6aa78 / stdout 04975a19, k16 head a0aeb868 at the k16 adoption kit
output/merged path, the k17..k41 rows in the published adoption and
premeasure logs, the k42..k86 gate nodes in the published lane logs,
the five refresh planning inputs as pinned above, refresh script
f306885e at the k22 premeasure reaudit path).
