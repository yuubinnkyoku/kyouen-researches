# N11 lane log: full chain k21..k213 byte-exact reconstruction (7,121 rows, k213-end pin af3fc2c1 reproduced), k214..k217 class-5473 scratch measurements (4 LOSS), k217-end hypothetical refresh + k213-end cross-host refresh verification - FORTY-SECOND HOST (2026-12-01)

Long-term lane session. NOTHING here adopts a row, consumes a
verdict, or claims a board outcome. The standard 11x11 empty board:
UNKNOWN. All 19 central-reply roots: UNKNOWN. Two-stone root {60,27}:
UNKNOWN. Third-move pair {100,108}: UNKNOWN. Every closure class
stays UNKNOWN at every point in this log. All measured rows are
pre-adoption scratch, owner-pending; the k205 WIN(1) row (lane41)
remains unadjudicated and no new WIN row appeared this session.

## Situation at HEAD

Latest main re-fetched before publication: HEAD 51c6cb1a (fast-lane
K1503 pencil spectrum theorem, paths non-overlapping with this
lane). The latest n11 lane publication remains lane41 (e6e737da +
fix 1a5910ba); no k214+ work existed on main at session start.

## Environment reconstruction (all from published bytes, sha-verified)

- gate sources trio sha256-verified: kyouen_dfpn_root.cpp
  9193f5b6..., kyouen_residual_micro.hpp 5976935d...,
  n11_s5_quarantine.hpp 2e36d694...; zig 0.13.0 tarball
  d45312e6...; gate built `zig c++ -std=c++20 -O2`.
- k18 CALIBRATION PASS: published k18 input csv 40a6aa78...,
  15M replay reproduces the published k18 raw BYTE-EXACTLY
  04975a19... (nodes 2,794,769, wall_s 5).
- third_impl.js 08ea958f..., gate_runner.sh 9e483210... as
  published.
- k20 head cache a6dfdd15... (6,928 rows + header) fetched and
  sha-verified as the chain base.

## Full chain reconstruction k21..k213 (main result of this session)

All 193 chain rows k21..k213 extracted from the published lane logs
(102 log files fetched under research/log/) by a block-based
extractor (bullet blocks split on `- kNN` headers; per-block GATE-PASS
/ replay-line / verdict-nodes patterns), cross-checked between two
independent extraction passes with ZERO conflicts, plus hand-collected
rows for the prose-era and table formats (k21/k23/k25/k43, k130..k134
from the lane33 table). Serialization conventions applied as
published: 29th-host `:2` rows k103/k104/k105/k107/k108/k110/k111
enter with hi=0; k61/k62 hi=32/64 actual; k71/k72/k75 hi=4228 block
values; k75 nodes 5,800,791; k128 nodes 8,371,260 (gate).

Eight rows of the earlier hand-extraction draft were WRONG and were
corrected from the published raws before any pin check passed
(identified by duplicate-key conflicts against the chain and by
log-source re-verification): k59 key
1171516479615533056:0 (not ...701632:0), k61 hi 32 (not 64), k63 key
1152921504606879744:4228, k64 key 1243574039293722624:0, k67 key
1171516445255794688:128, k68 nodes 14,097,048 (key
1152921504606846977:4228), k103/k104 stored hi=0 (chain
serialization convention), confirming the lane33 note.

Rebuild: k20 head + k21..k213 inserted one row at a time in
(len(lo),lo,len(hi),hi) sorted order, sha256 after each row.

RESULT: ALL 122 published chain pins available in the logs
reproduced byte-exactly (k67 3b8b7468, k69 d3181d36, k70 3d6eea35,
k71 4f2e3155, k72 237310c6, k73 5f326b68, k74 fd96d6bb, k75
fa366389, k76 96597542, k77 a22c2b47, k78 97a75fbc, k79 d49f6f89,
k81 a8ac86cc, k82 ca68c3a8, k84 c46c3d3e, k85 36bad45e, k86
f7f812b2, k87 f7e67f3d, k88 6ffc9440, k89 64b49ee4, k90 fd11b34b
through k213, including k99-end 92c5232e, k104-end 38d6f59e,
k114-end e0259287, k119-end 9d738f71, k124-end cba8481a, k129-end
b77f5544, k134-end faaf2a81, k137-end 3863e8bc, k143-end ca59ec18,
k148-end 5869aec9, k161-end c524ec73, k182-end 89adac0d, k187-end
531708c1, k190-end 3e650a39, k197-end caeb422d, k205-end 2134fe1c
and **k213-end af3fc2c1d5d6c9e09ae254b157b957b3a8bdcc3a9d9831a9ad88c
3523915f5ba byte-exact (7,121 rows)** - cross-host serialization
consistency PASS on the FULL chain for the first time on this lane
(previous hosts verified segments; this session closes the whole
k21..k213 span in one rebuild). The three draft mismatches (k69
a39d943a, k73 220366b3, k187 eb753216) are NOT chain pins: they are
the closure-classes refresh OUTPUT pins of those refreshes (k69-end
/k73-end closure-classes outputs, k187-end closure-classes output),
the chain pins d3181d36 / 5f326b68 / 531708c1 all match.

## New measurements k214..k217 (unpublished scratch, owner-pending)

Worklist heads pinned by the lane41 k213-end refresh (all class
5473, class_unknown_now 25). Protocol: gate 4 fresh-cold passes at
the 15M budget (`--n=11 --memo=22 --only=5 --exact-order=count
--exact-replay=<csv> --exact-replay-budget=15000000`), plus
third_impl.js pair (`--cap=400000000 --wallcap=260 --memo-power=22`).
No cutoffs, no escalations. All four rows LOSS(2), gate and third
implementations agree at result level on every row.

- k214 = s5 203509 `1230116016969744384:0` legal 81 -
  **LOSS(2), gate nodes 1,622,033 = 10.8%**, 4/4 node-exact, raws
  bf068190... x4 byte-identical (wall_s 3 all four; input csv
  2dcd4029...). GATE-PASS `81,15000000,2,1622033`. third pair:
  both LOSS(2), nodes 1,825,426, expansions 1,128,544,
  ttOverwrites 407, legal 81 == 81 clean, pair node-identical.
- k215 = s5 203510 `1446288799083528192:0` legal 79 -
  **LOSS(2), gate nodes 2,652,119 = 17.7%**, 4/4 node-exact, raws
  bff0b942... x4 byte-identical (wall_s 5 all four; input csv
  e20804aa...). GATE-PASS `79,15000000,2,2652119`. third pair:
  both LOSS(2), nodes 2,999,288, expansions 1,780,586,
  ttOverwrites 39,513, legal 79 == 79 clean, pair node-identical.
- k216 = s5 203511 `1158058422931816448:4` legal 89 -
  **LOSS(2), gate nodes 2,541,129 = 16.9%**, 4/4 node-exact, raws
  5261d7b3... x4 byte-identical (wall_s 5 all four; input csv
  a7c6831b...). GATE-PASS `89,15000000,2,2541129`. third pair:
  both LOSS(2), nodes 2,871,514, expansions 1,719,883,
  ttOverwrites 32,916, legal 89 == 89 clean, pair node-identical.
- k217 = s5 203512 `1158058422931816448:128` legal 82 -
  **LOSS(2), gate nodes 6,422,000 = 42.8%**, 4/4 node-exact, raws
  593ed3a5... x3 / 8e4649ed... x1 (wall_s 13/14 straddle, node
  fields identical on all four; input csv 12acebc4...). GATE-PASS
  `82,15000000,2,6422000`. third pair: both LOSS(2), nodes
  7,351,617, expansions 4,297,505, ttOverwrites 3,158,277, legal
  82 == 82 clean, pair node-identical.

Hypothetical chain-end pins (owner-pending, this host; k213-end
reproduced first as af3fc2c1... 7,121 rows): k214-end
afe37a71... (7,122), k215-end 7919059e... (7,123), k216-end
3236b71e... (7,124), k217-end
0e8333326ddf56e7843daeb9d8e47a327e8513ff90427c079e49f3bfe7516e5d
(7,125 rows).

## k213-end refresh cross-host verification

Before the new refresh, a clone of the published k22 refresh script
f306885e (three-region rewrite: docstring / CACHE path / expected
cache sha only) pointed at the reconstructed k213-end cache
af3fc2c1 reproduced ALL THREE published lane41 k213-end refresh
data outputs BYTE-EXACTLY: closure-classes d64b08e9..., per-root
coverage 22aae03c..., probe-worklist c883af91... (63,999 data
rows); refresh-summary differs only in the host-relative pin path
(lane41 precedent). This independently confirms both the chain
reconstruction and the refresh pipeline.

All five pinned refresh inputs fetched and sha-verified:
dependency-graph 54f9c364..., update8 b658290a..., board
independent.py 954d3a10..., evidence policy 78655e94...,
quarantine 81d23160... (all exact).

## k217-end hypothetical refresh (read-only planning)

Same clone pointed at the k217-end hypothetical cache 0e833332...
(7,125 rows). TWO runs, all four outputs byte-identical on both
runs: closure-classes 41393d08..., per-root-coverage 1df41586...,
probe-worklist 9c95f7cd... (63,994 data rows), summary 3579287f...

- census: unknown 34,174 / excluded_now 346 / free_now 39 /
  excluded 390 - unchanged from the k213-end census (all four new
  rows are LOSS; a LOSS row is not a win-hit and flips nothing;
  the k205 WIN conditional -4 remains unadjudicated and is NOT
  consumed here).
- closure ladder: closure_classes_first unchanged (empty),
  792 closure classes, remaining_now 31,127, groups_free_now 131,
  cache verdicts WIN 292 / LOSS 6,833.
- worklist: 63,999 -> 63,994 data rows (the four measured
  candidates consumed; class 5473 class_unknown_now 25 -> 21).
- Next worklist heads (all class 5473, class_unknown_now 21):
  k218 = s5 203513 `1152921513196781568:1168` legal 91,
  k219 = s5 203514 `1152921521786716160:1168` legal 87,
  k220 = s5 203515 `1152921538966585344:1168` legal 85,
  k221 = s5 203516 `1152921573326323712:1168` legal 86.

## Semantics (no verdict consumed)

Four LOSS rows are experiment facts about four single s5
positions. They are NOT verdicts for class 5473, NOT win-hits,
NOT coverage events, and NOT adoptions. Nothing was adopted and no
canonical adoption effect (census, ladder, owner union, update8,
worklist) is asserted; the refresh numbers above are measurements
of the hypothetical chain-end cache, owner-pending throughout.

## Status

- 11x11 empty board: UNKNOWN (unchanged; not approached here).
- All 26 lane41 rows and the 4 rows here remain pre-adoption
  scratch; the k205 WIN(1) row and the k185/k187-era WIN rows stay
  owner-pending adjudication.
- The full-chain byte-exact reconstruction (122/122 pins) and the
  k213-end refresh cross-host reproduction make the chain state
  independently verifiable from published bytes end-to-end for the
  first time on this lane; the reconstruction recipe (published
  above) is mechanical and needs no local state.
