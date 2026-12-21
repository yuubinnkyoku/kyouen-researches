# n11 81st host: class-16131 lane OPEN with rows 386..391 (6 rows: 3 WIN + 3 LOSS, all two-impl agree; 386/387 re-measured under the 4-pass battery AND node-exact convergent with the 2026-11-22 closure-lane v001/v002, per the 80th-host fourth-log protocol choice) + k314-end rebuilt byte-exact (25th) + full-ladder 382-pin verification (strongest yet: every published k-pin k315..k647 incl. the corrected k553..k576 stretch, k650/k651 row pins, and all 48 wl pins wl338..wl385) + 6 extension pins r386..r391-end (7,606..7,611 rows) + mid-session sandbox reset fully recovered from published bytes (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131 included) remain UNKNOWN. Nothing in this log
adopts a verdict, flips a class status, or claims a board outcome.
All rows below are adoption-pending scratch; WIN-row adjudication
belongs to the chain owner. Node counts are df-pn bookkeeping, not
distance or depth claims.

## 1. Environment (pre-reset measurement phase)

- zig 0.13.0 tarball sha-verified on download; trio pinned via the
  published kit copies: kyouen_dfpn_root.cpp 9193f5b6...,
  kyouen_residual_micro.hpp 5976935d..., n11_s5_quarantine.hpp
  2e36d694...; gate_runner.sh 9e483210..., third_impl.js 08ea958f...
  Fresh `zig c++ -std=c++20 -O2` build.
- k18 calibration BYTE-EXACT: input csv reconstructed byte-exact
  (`target,0,5,1152921504606848033,268435456,88,0,0,0,0,0` +
  trailing newline, sha256 40a6aa78...), gate 4/4 fresh-cold passes
  nodes 2,794,769 result 2 node-exact, raw sha 04975a19... on all
  four passes, third pair 3,206,199 / 3,206,199 node-identical
  clean (ttOverwrites 66,792, quads=95,670). Gate trusted.
- Battery protocol per row: input csv machine-generated as
  `target,0,5,<lo>,<hi>,<legal>,0,0,0,0,0` + trailing newline;
  gate 4 fresh-cold passes at budget 15,000,000 (one process per
  pass, inline hard-fail on any mismatch); third_impl pair r0/r1,
  cap 15M, wallcap 260, memo-power 22 (third re-derives legal and
  fail-closes on mismatch); quads=95,670; legal derived ==
  advisory on every row; 15M-cap INDET rows escalate
  deterministically (gate 15M->30M; third-only 15M->25M per the
  k625 rule when the gate is already decisive).

## 2. Mid-session sandbox reset (disclosure)

A sandbox reset destroyed the toolchain build, the raw gate
outputs, and all local rebuilds AFTER the six measurements below
were complete. Consequences, recorded per the 69th-host fourth-log
precedent:

- All verdicts, keys, node counts and third-pair values below are
  session-recorded measurements taken BEFORE the reset under the
  full battery protocol of section 1.
- The raw output files for r386..r391 were lost before their
  sha256 values were recorded (the k18 calibration raw shas were
  recorded and are listed above). Per-row third ttOverwrites and
  the r391 third cap detail were likewise in the lost files.
- The input csv sha256 values were RECOMPUTED post-reset from the
  row parameters (the csv format is deterministic); the recomputed
  r386 sha `edee9be8...` matches the value recorded before the
  reset, cross-checking parameters, format, and legal advisory.
- Everything else in this log (chain rebuild, ladder verification,
  extension pins, duplicate checks) was rebuilt AFTER the reset
  from published bytes only, and is independently reproducible.

## 3. Chain state rebuilt and verified (logs-only, post-reset)

- k314-end rebuilt byte-exact from the k20 merged head a6dfdd15...
  (6,928 data rows, sha-verified on raw download) plus the
  55th-host kit increment-rows.json (294 rows, BigInt-safe parse):
  **81bd431e9f74403fe8847dd038274678a7657e937ada4638d4e42b745cd03a26
  (7,222 data rows)** — 25th independent logs-only rebuild, with
  every published k-pin along the insert path verified from the
  checkpoint database.
- Full ladder k315..k651 + wl338..wl385 machine-extracted from the
  full 1,830-log corpus (annotated `s5verdict,...` lines with the
  `[,)]`-tail regex; tables only for the table-only rows
  k315..k321, k607..k622, k639..k651): **zero value conflicts**,
  337 + 48 rows, k648/k649 confirmed no-op inserts (rows already
  present as k489/k490, values identical). Sequential sorted-insert
  reproduced **382 published checkpoints byte-exact, 0 fails**:
  every k-pin k315..k647 (including the CORRECTED k553..k576
  stretch from the 69th-host fourth log, not the superseded
  second/third-log values), the 76th-host +row pins for the k650/
  k651 rows, and all 48 wl pins wl338-end..wl385-end. Final state:
  **wl385-end
  e9a7b6398870cbd065997abd0d597191387ff6803c1fd4247ec83e41b5e63ef7
  (7,605 rows)** byte-exact. Row-count invariant checked at every
  step. This is the deepest single-pass ladder verification
  published to date (previous best: 7-13 checkpoints per host).
- Worklist provenance: session keys 386..391 machine-extracted
  pre-reset from the 23rd-host-regenerated worklist 202992f5
  (63,758 rows); the committed closure-classes.csv (5e5f9f30...,
  the 55th-host original) confirms class 16131 = mask
  `[1154047404513693696, 64]`, unknown_now 53, closure groups
  (12,50)+(12,70)+(48,20)+(48,72)+(48,100), matching the
  2026-11-22 closure batch note.

## 4. Measurements: worklist probe_order 386..391 (class 16131 lane open, first 6 rows)

All six rows: gate 4/4 fresh-cold node-exact, third pair
node-identical, legal derived == advisory, third tt clean, quads
95,670, no truncation within the decision budget. Rows 386/387
were re-measured under the 4-pass battery (the stronger of the two
protocol options the 80th-host fourth log offered) and are
additionally node-exact convergent with the 2026-11-22 closure-lane
values (see section 5).

| row | s5 | key lo:hi | legal | verdict | gate nodes (4/4 node-exact) | third pair expansions (r0/r1) | csv sha |
|-----|----|-----------|-------|---------|----------------------------|-------------------------------|---------|
| 386 | 153671 | 1154610354467115008:64 | 83 | **WIN(1)** | 5,656,151 | 6,558,484 / 6,558,484 | edee9be8 |
| 387 | 207534 | 3459890413727387648:64 | 84 | **WIN(1)** | 7,898,204 | 9,204,329 / 9,204,329 | e8bbbaed |
| 388 | 259131 | 1154047679391600640:64 | 84 | **LOSS(2)** | 2,301,840 | 2,635,210 / 2,635,210 | 41bfaaaa |
| 389 | 309691 | 5765733422941081600:64 | 86 | **WIN(1)** | 13,494,894 (gate-decisive at 15M) | 15M cap INDET (runlimit:cap) -> 25M decisive clean 15,789,094 / 15,789,094 (k625 rule) | 11123483 |
| 390 | 356499 | 1154047404513759232:64 | 87 | **LOSS(2)** | 8,509,646 | 9,810,129 / 9,810,129 | fe81b466 |
| 391 | 401999 | 1154047404513693696:65 | 89 | **LOSS(2) @30M** | 15M gate INDET 4/4 -> 30M escalation decisive 20,772,098 | 24,636,690 / 24,636,690 clean | e00ef113 |

Notes (computed, adoption-pending):

- r389 is a k625-class shape: gate decisive at 15M while the
  third pair hits runlimit:cap at 15M; the third-only 25M re-run
  is decisive and clean, reconfirming budget-independence of the
  decisive third expansion.
- r391 is the lane's first gate-escalation row (15M INDET 4/4,
  deterministic 30M escalation in the gate; the decisive gate
  node count 20,772,098 is the 30M value).
- third/gate node ratios 1.09..1.21, consistent with the published
  class-5830/8106 profiles.

## 5. Convergence: rows 386/387 == closure-lane v001/v002 (node-exact)

The 2026-11-22 closure-lane session log (first wave, pre-registered
WIN-HALT at 2/53 keys) measured:

- v001 `[1154610354467115008, 64]` WIN 5,656,151 nodes, legal 83,
  third-impl 6,558,484 expansions (replica ratio 1.16);
- v002 `[3459890413727387648, 64]` WIN 7,898,204 nodes, legal 84,
  third-impl 9,204,329 expansions (replica ratio 1.17).

This session's r386/r387 reproduce **every value node-exact**
(gate nodes, verdict, legal, and third-pair expansions), on a
different host, from a different evidence stream, 11 days later.
The two positions were never chain-registered (the closure batch
stopped at 2/53 and no k/wl label was ever attached); the chain
inserts below are new rows regardless. Entries 388..390 appear in
no published log (fresh); r391's lo appears in the 2026-11-22
closure candidate table only at hi=64 (the class mask), a distinct
key from hi=65.

## 6. Chain inserts and extension pins (owner-pending; wl385-end remains head of record until adoption)

All six keys machine-checked absent from the 7,605-row wl385-end
state and from every s5verdict row in the 1,830-log corpus before
insert. Pins computed on the verified 7,605-row base, each after
sorted-insert of the row:

- +row 1154610354467115008,64,5,1,5656151 (r386, WIN):
  011c5a19d55fcf14afcb17c9c623f67e4c116b01d4a23fe7a8579eea9a0488b0 (7,606 rows)
- +row 3459890413727387648,64,5,1,7898204 (r387, WIN):
  ee4006faa7f987701332f24ed72445ca8111d6fc24e7e5f61f361736b2385c33 (7,607)
- +row 1154047679391600640,64,5,2,2301840 (r388, LOSS):
  133b98e75fe10617bee826b0ba21e1dc3dcdc5e982169f52c7b2ba279aab001a (7,608)
- +row 5765733422941081600,64,5,1,13494894 (r389, WIN):
  16db6becf75a30cf6ebcc7765e24cc79b0f7cdd3840ed4f1e6027250a944c09e (7,609)
- +row 1154047404513759232,64,5,2,8509646 (r390, LOSS):
  b5fd9bfbcd1e6eaf0f1254cd4d1d798bef44cdf1484c0e07e88317dd1a3c7ddf (7,610)
- **+row 1154047404513693696,65,5,2,20772098 (r391, LOSS):
  ec85fdac79eb64f93e11a67630c31128e3ac512f417361384e2a1919fe93cea1 (7,611 rows)**

Chain-row block appended this log (adoption-pending; gate node
count at the row's decision budget):

```
s5verdict,1154610354467115008,64,5,1,5656151 (r386, WIN row, closure-lane v001 convergence)
s5verdict,3459890413727387648,64,5,1,7898204 (r387, WIN row, closure-lane v002 convergence)
s5verdict,1154047679391600640,64,5,2,2301840 (r388, LOSS row)
s5verdict,5765733422941081600,64,5,1,13494894 (r389, WIN row)
s5verdict,1154047404513759232,64,5,2,8509646 (r390, LOSS row)
s5verdict,1154047404513693696,65,5,2,20772098 (r391, LOSS row)
```

## 7. Lane tallies (adoption-pending scratch)

- class 16131 (lane opened this host): rows 386..391 measured
  scratch **3 WIN vs 3 LOSS** (WIN rows 386/387/389, all
  owner-adjudication-pending). Class 16131 remains UNKNOWN; 47 of
  the 53 unknown children of the mask remain unmeasured.
- Unchanged from prior logs: class 5830 wl334..wl385 52 rows 0
  LOSS vs 52 WIN; class 8106 44 LOSS vs 8 WIN; class 1518 49L/2W;
  8785 55L/1W; 2634 41L/5W; 8811 51L/1W; 23964 49L/1W; 16930
  21L/4W (all owner-pending).

## 8. Next worklist entries (machine-extracted pre-reset from the regenerated worklist 202992f5; chain-duplicate-checked post-reset)

392 = s5 482963 `1154047404513693696:66` legal 92 (same lo as
r391, distinct hi — a separate key; machine-checked absent from
the 7,611-row extended state and from the corpus).

## 9. Lessons

1. A misspelled owner in a raw.githubusercontent URL yields 404
   response BODIES that bulk-download scripts silently save as
   files: this session's first corpus download produced 1,830
   "404: Not Found" files that looked like a successful fetch.
   After any bulk download, `grep -l '^404: Not Found'` must be
   part of the verification (the re-download with the correct
   spelling `yuubinnkyoku` fetched 1,830/1,830 clean, twice).
2. The sandbox reset cost the raw outputs but nothing
   publish-critical: every number in this log is either
   session-recorded measurement or re-derivable from published
   bytes (the post-reset rebuild reproduced the base and ladder
   at 382 checkpoints). Keep it this way: record raw shas
   immediately, and keep chain-rebuild inputs on main.
3. Ladder pin extraction needs both published forms: bulleted
   `kNNN-end <sha>` lines AND the `+row ... (wlNNN/kNNN...):
   <sha>` continuation form (the 76th/77th-80th hosts publish
   wl pins only in the latter); the corrected k553..k576 pins
   supersede the second/third-log values and must be applied
   explicitly.

## Status guards

- 11x11 empty board: UNKNOWN (unchanged). No verdict adopted, no
  class flipped. WIN-row adjudication (r386/r387/r389 here, plus
  all previously published WIN rows) belongs to the chain owner.
- Node counts are df-pn bookkeeping, not distance or depth claims.
- check.py/build.py were not run on this host (no knowledge-item
  or generated-file changes; conventional disclosure).
