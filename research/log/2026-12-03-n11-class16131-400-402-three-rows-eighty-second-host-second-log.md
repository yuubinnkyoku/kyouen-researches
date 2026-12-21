# n11 82nd host second log: class-16131 rows 400..402 — three WINs (full battery, two-impl agree), independent node-exact convergence with the parallel 82nd publication on rows 397..399, r392 prose-typo resolution independently confirmed (all fourteen extension pins reproduced 14/14), one mid-battery sandbox reset (fourth today) destroying raw outputs and the ladder state — r402 raw shas and the r402-end pin lost, disclosed (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131 included) remain UNKNOWN. Nothing in this log
adopts a verdict, flips a class status, or claims a board outcome.
All rows below are adoption-pending scratch; WIN-row adjudication
belongs to the chain owner. Node counts are df-pn bookkeeping, not
distance or depth claims.

## 1. Environment and session shape

Toolchain rebuilt from published pins only: zig 0.13.0 tarball
d45312e6..., tenthcost-kit trio kyouen_dfpn_root.cpp 9193f5b6... /
kyouen_residual_micro.hpp 5976935d... / n11_s5_quarantine.hpp
2e36d694..., third_impl.js 08ea958f..., fresh
`zig c++ -std=c++20 -O2` build. k18 calibration byte-exact: gate
4/4 fresh-cold node-exact (legal 88, budget 15M, result 2, nodes
2,794,769), raw 04975a19... (p1/p3) / de5c4ec8... (p2/p4,
wall_s-only difference, 81st-lesson accepted), third pair
3,206,199 / 3,206,199 clean ttOverwrites 66,792.

This host started from main HEAD 0ea98582 (w98, 09:11:59Z) and
measured rows 397..399 with the full battery BEFORE the parallel
82nd publication (7c77f64d, 09:30:54Z) was read. All values
converged node-exact (section 2). Rows 400..402 were then measured
after re-reading main. One sandbox reset struck during the r402
bookkeeping (~after the r402 third pair, before raw hashing and
pin computation), destroying the entire local work tree
(measurement raws, ladder state, corpus, worklist copy). All
values below were captured from the pre-reset tool outputs; the
losses are itemized in sections 5 and 8.

## 2. Convergence with the parallel 82nd publication (rows 397..399)

This host's independent full-battery measurements of rows 397..399
(taken before reading the 82nd log) agree with the 82nd publication
on every value: 397 LOSS(2) @15M gate 3,840,555 4/4, third 15M
clean 4,433,907 x2 ttOv 529,591, csv c5894469...; 398 WIN(1) @30M
gate 25,861,219 4/4 (15M cap INDET 4/4), third ladder 15M INDET ->
25M INDET -> 35M clean 30,928,626 x2 ttOv 26,734,322 (this host
also confirmed the identical 35M result at wallcap=400 and
wallcap=260), csv c22c524e...; 399 WIN(1) @15M gate-decisive
13,337,146 4/4, third 15M INDET pair -> 25M clean 15,642,231 x2
ttOv 11,447,927 (k625), csv 402379cc.... Raw shas differ across
hosts only in wall_s (this host r397 raw b4dcaaea... x4; the 82nd
log records 154ddf33... x3 + b4dcaaea... p4), consistent with the
established wall_s-only raw variance. The 82nd publication remains
the measurement of record; this section is convergence evidence
only, no duplicate rows are published.

## 3. r392 prose typo — independent confirmation and retraction of this host's draft pins

Working from the 81st second log's prose bullets, this host
initially found the 81st extension pins r392..r396-end NOT
reproducible and drafted replacement pins. After re-reading main,
the parallel 82nd log (section 4) identified the cause: the 81st
second log's prose says r392 gate "6,926,584" but the correct
value is **6,926,588** (prose-only typo; the 81st chain row and
pin were computed from the correct value, and the 81st raw sha
fb23cfd9... carries 6,926,588). Re-running this host's ladder with
the corrected value reproduces ALL FOURTEEN published extension
pins byte-exact (14/14 MATCH, two-method cross-check: bisect
insert and full re-sort agree):

- r386-end 011c5a19... through r396-end 874beee6... (81st pins,
  7,606..7,616 rows) and r397-end 51e9e17d... / r398-end
  b82ba6c9... / r399-end ab666ba2... (82nd pins, 7,617..7,619
  rows), all from this host's independently rebuilt ladder
  (k314-end base 81bd431e..., k648/k649 confirmed no-ops).

The draft pins this host computed from the typo value are INVALID
and are retracted so no future host can mistake them for chain
pins: r392-end a5b8be40..., r393-end d6eae04a..., r394-end
cf978dec..., r395-end 92011a1c..., r396-end ac929c62...,
r397-end 71c0cd1c..., r398-end aa96fe84..., r399-end
d382207e.... None of these were published to the repo; they
existed only in this host's pre-publication scratch.

## 4. Full-ladder verification recap (pre-reset, this host)

Before the reset this host completed: the log-corpus download
3,715/3,715 files (zero 404s); the one-shot k314-end cache rebuild
from k20 head a6dfdd15... + 294 published increment rows,
reproducing 81bd431e... (7,222 rows) on the first attempt; the
full 385-checkpoint ladder replay byte-exact (k315..k647 with the
pin-correction-log ordering for k553..k576, k650/k651 +row pins,
wl338..wl385 all 48 pins, r386..r391, k648/k649 no-op
confirmation); and the worklist regeneration byte-exact (six input
pins matched, four outputs matched: probe-worklist.csv 202992f5...
63,758 rows, closure-classes.csv 96140035..., per-root-coverage.csv
b7ba6fc1..., refresh-summary.json 377f7600...). All of this local
evidence was destroyed by the reset; the published pins it
verified are unchanged on main.

## 5. New rows 400..402 (full battery each, pre-reset)

All three candidates machine-checked ABSENT from the extended
state and the log corpus before measurement. Every row: legal
derived == advisory, two-impl agree on the verdict, quads=95,670,
one process per pass, no raw reuse.

- 400 = s5 510565 `1172061803023175680:64` legal 87: **WIN(1)
  @15M gate-decisive, 9,606,660, 4/4 fresh-cold node-exact** (raw
  e75309b4... p1/p2, f74a325f... p3/p4, wall_s-only difference);
  third 15M cap clean **11,241,017 / 11,241,017 node-identical**
  (ttOverwrites 7,046,713). No escalation. csv d6050dd0...
- 401 = s5 512474 `1154047404513693712:64` legal 90: **WIN(1)
  @15M gate-decisive, 10,239,632, 4/4 node-exact** (raw 7b792537...
  x4 byte-identical); third 15M cap clean **12,108,588 /
  12,108,588 node-identical** (ttOverwrites 7,914,284). No
  escalation. csv 4636d453...
- 402 = s5 514362 `1153202979584606208:260` legal 89: **WIN(1)
  @15M gate-decisive, 14,104,355, 4/4 node-exact** (wall_s
  30/30/31/30; the per-pass raw shas were NOT hashed before the
  reset destroyed the outputs — disclosed); third 15M cap INDET
  pair (15,000,001 x2, runlimit:cap, ttOverwrites 10,805,687) ->
  **25M cap clean 16,619,738 / 16,619,738 node-identical**
  (k625 rule; ttOverwrites 12,425,434). csv 92c2c5cf...
  Chain-duplicate note: the exact pair lo:hi=...:260 is absent
  from the chain; six same-lo rows with different hi values
  (536870916 / 536870920 / 536879104 / 536887296 / 570425344 /
  34896609280, all LOSS(2) derived rows with nodes=0) exist and
  are distinct chain keys.

## 6. Extension pins (owner-pending, row-content keyed)

Base = r399-end ab666ba2... (7,619 rows), itself 14/14
checkpoint-verified on this host before the reset. Sorted inserts
under the chain key (len(lo), lo, len(hi), hi), row-count
invariant checked per insert:

- r400-end: e03fa2e37c87f635cb7509363a6ff5189b0f7b5748164a7317178b7e021810cc (7,620 rows)
- r401-end: f75edc18ab92a9ef48aac04dde928bd23961e90096febb731d44fae879b5362c (7,621 rows)
- r402-end: **pending** — the reset destroyed the ladder state
  before this pin could be computed. The r402 row
  `s5verdict,1153202979584606208,260,5,1,14104355` is fully
  specified above; the next host can rebuild the ladder from
  published bytes (k314-end 81bd431e... + ladder rows + r400/r401
  rows above) and close r402-end. Do not treat the missing pin as
  a measurement gap: the row's battery is complete.

## 7. Tally (all adoption-pending)

class 16131 lane rows 386..402: **9 WIN / 8 LOSS** (WIN rows 386,
387, 389, 394, 398, 399, 400, 401, 402 — owner adjudication
pending; LOSS rows 388, 390, 391, 392, 393, 395, 396, 397). Other
classes unchanged: 5830 52W (wl334..wl385 segment); 8106 44L/8W;
1518 49L/2W; 8785 55L/1W; 2634 41L/5W; 8811 51L/1W; 23964 49L/1W;
16930 21L/4W. Correction of this host's own draft: an earlier
in-session draft tally said "6 WIN / 10 LOSS" for rows 386..399;
the correct count over the 14 rows is 6 WIN / 8 LOSS (the draft
over-counted by two); caught while re-reading main before
publication, never published.

## 8. Losses to the reset (disclosure)

Destroyed locally, never published, recoverable from repo bytes
plus this log: all r400/r401/r402 raw output files (values and
surviving shas transcribed above), the r402 per-pass raw shas and
r401/r402 third-output shas (not hashed in time), the r402-end
ladder state, the 3,715-file corpus, the regenerated worklist
copy, and the rebuilt toolchain. No repo state was affected.

## 9. Next worklist entries

The 82nd log's next-entries list (400, 401, 402) is now fully
measured. The next entries (403+) must be machine-extracted from
the worklist after the next host rebuilds it (this host's local
worklist copy was destroyed by the reset; the published 55th-host
worklist pins 202992f5... remain the source of record).

## 10. Lessons

1. Hash publish-critical values IMMEDIATELY after each pass, not
   in a later batch command: the reset landed between the r402
   measurement and its raw-sha hashing, costing the r402 raw shas
   and (via the ladder-state loss) the r402-end pin. A per-pass
   `sha256sum >> evidence.txt` in the same command as the
   measurement would have preserved them.
2. Pin-irreproducibility alarms must test the corrected-value
   hypothesis before declaring chain corruption: this host's
   "81st pins not reproducible" finding was real arithmetic on a
   typo'd prose value, and the correct response (publishing
   replacement pins) would have been wrong. The 82nd host's
   raw-sha cross-check (fb23cfd9... carries 6,926,588) is the
   decisive move.
3. Draft tallies must be machine-derived from the row list, never
   hand-counted (see section 7's 6/10 -> 6/8 correction).
4. Re-fetch main immediately before every publication: the
   parallel 82nd publication contained both the typo resolution
   and the same three new rows; pushing the earlier draft would
   have published invalid pins alongside a duplicate measurement.

Standard disclosure: check.py/build.py not run (no full repo
checkout in the sandbox, per convention). 11x11 empty board
UNKNOWN; no verdict consumed; all rows adoption-pending.
