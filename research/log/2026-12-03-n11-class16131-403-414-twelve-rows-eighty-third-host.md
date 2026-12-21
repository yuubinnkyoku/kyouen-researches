# n11 83rd host: class-16131 rows 403..414 — twelve rows full battery (two-impl agree), r402-end pin closed (82nd pending item), ladder 345/345 checkpoints byte-exact, worklist regeneration byte-exact, one mid-session reset after the r414 bookkeeping destroying the local tree (all values transcribed from pre-reset tool outputs), disclosed (2026-12-03)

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
2e36d694..., gate_runner 9e483210... (k08 kit), third_impl.js
08ea958f... (k07 kit), fresh `zig c++ -std=c++20 -O2` build
(host_bin build sha c823cfd4...). k18 calibration byte-exact:
input csv 40a6aa78... (`target,0,5,1152921504606848033,268435456,
88,0,0,0,0,0`), gate 4/4 fresh-cold raw 04975a19... x4
node-exact (result 2, nodes 2,794,769), third pair
3,206,199 / 3,206,199 clean ttOverwrites 66,792, quads 95,670.

Log corpus: unauthenticated api.github.com was exhausted (60
req/h), so the corpus was taken by repo tar streaming (3,806
files, rc=0) instead of the trees API.

This host started from main HEAD 18bee5fe (w99, 11:38:32Z); the
n11 lane's last publication was 74e6e6bd (82nd second log,
10:21:42Z). No n11-lane commits appeared during this session up
to the pre-push re-fetch.

## 2. Chain rebuild and r402-end pin closure (main achievement)

The k314-end cache was rebuilt in one shot from the k20 head
a6dfdd15... (6,928 rows) + the 55th kit's 294 published increment
rows, reproducing 81bd431e... (7,222 rows) byte-exact on the first
attempt. The full ladder then replayed **345/345 checkpoints
byte-exact, 0 FAIL** (k315..k651 + wl338..wl385 + r386..r402,
k648/k649 confirmed no-ops). Row extraction: 355 rows from the
annotated regex `s5verdict,(\d+),(\d+),5,(\d),(\d+)\s*\((k|wl|r)
(\d+)[,)]` (0 conflicts) + 46 rows supplemented from tables and
prose (k315..k321 = 53rd/54th tables, k607..k622 = 72nd table,
k639..k651 = 74th/75th tables, r392..r402 = 81st/82nd prose).
The r392 value uses the corrected **6,926,588** (81st prose typo
6,926,584; cross-verified against the 82nd pin 0eece485... and
raw fb23cfd9...).

**r402-end pin (the 82nd's pending item) is closed:**
5ba8ef7e96c4e91315477ed620a8c493fa89875281941740b8463abf3b5f088e
(7,622 rows) = r401-end f75edc18... (7,621) + the 82nd's fully
specified row `s5verdict,1153202979584606208,260,5,1,14104355`.
The r402 battery itself was already complete in the 82nd log;
this closure is ladder arithmetic only, no new measurement.

## 3. Worklist regeneration byte-exact

All six input pins matched (54f9c364... / b658290a... /
954d3a10... / 78655e94... / 81d23160... + cache 81bd431e...);
the 55th host's published refresh script ran unmodified (59.2 s);
all four outputs byte-exact: probe-worklist.csv 202992f5...
(63,758 rows), closure-classes.csv 96140035...,
per-root-coverage.csv b7ba6fc1..., refresh-summary.json
377f7600....

## 4. New rows 403..414 (full battery each, pre-reset)

All twelve candidates machine-checked ABSENT from the chain
state and the log corpus before measurement (409..416 checked in
one batch before the 409 measurement; 403..408 checked in the
pre-compaction segment of this session). Every row: legal derived
== advisory, two-impl agree on the verdict, quads=95,670, one
process per pass, no raw reuse, per-pass raw sha hashed in the
same command as the measurement (82nd lesson #1, applied).

- 403 = s5 515931 `1154047404513693704:64` legal 95: **WIN(1)
  @60M gate 35,234,461, 4/4 node-exact** (15M and 30M both cap
  INDET 4/4 -> 60M escalation; third 15M INDET pair -> 30M INDET
  pair -> **60M clean 41,719,839 / 41,719,839 node-identical**,
  ttOverwrites 37,525,535; third 60M cap follows the k632/k644
  usage). Gate raws e4617a1c... (p1) / 49b9b2c0... (p2, p4) /
  9f71ecf5... (p3), wall_s-only differences. csv 56643b97...
- 404 = s5 518307 `1153202979584606208:8448` legal 96:
  **LOSS(2) @15M gate-decisive, 9,145,563, 4/4**; third 15M clean
  **11,120,181 / 11,120,181 node-identical** (ttOverwrites
  6,925,877). csv 6dbb26a2...
- 405 = s5 521369 `1153202979584606208:16777472` legal 86:
  **WIN(1) @15M gate-decisive, 6,120,622, 4/4**; third 15M clean
  **7,131,095 / 7,131,095 node-identical** (ttOverwrites
  2,939,051). csv 4bdd1994...
- 406 = s5 522241 `1154047404513693698:64` legal 92: **LOSS(2)
  @15M gate-decisive, 3,842,727, 4/4** (raw a7da544b... x4
  byte-identical); third 15M clean **4,406,141 / 4,406,141**
  (ttOverwrites 514,887). csv e79f07d5...
- 407 = s5 524564 `1153202979584606208:34359738624` legal 97
  (hi > 2^32, lexicographic serialization, k360 precedent):
  **LOSS(2) @15M gate-decisive, 5,068,778, 4/4** (raw 3a8a2a34...
  x4); third 15M clean **5,954,831 / 5,954,831** (ttOverwrites
  1,784,965). csv e67aae56...
- 408 = s5 525298 `1154047404513693697:64` legal 84: **LOSS(2)
  @15M gate-decisive, 4,792,945, 4/4** (raw 2c5a0b55... x4);
  third 15M clean **5,579,896 / 5,579,896** (ttOverwrites
  1,433,957). csv 2182326a...
- 409 = s5 527455 `1153202979583558656:68719476992` legal 82
  (hi > 2^32): **LOSS(2) @15M gate-decisive, 7,268,155, 4/4**
  (raws e1e96d5d... p1/p3, be6c5225... p2/p4, wall_s-only);
  third 15M clean **8,357,488 / 8,357,488** (ttOverwrites
  4,163,321). csv 6953676a...
- 410 = s5 528708 `1154328879490404352:64` legal 88: **WIN(1)
  @15M gate-decisive, 6,444,094, 4/4** (raw 1316ddc8... x4);
  third 15M clean **7,445,851 / 7,445,851** (ttOverwrites
  3,252,493). csv f9a62256...
- 411 = s5 529234 `1154047404514217984:64` legal 89: **WIN(1)
  @15M gate-decisive, 10,413,824, 4/4** (raws 6b28108d... p1..p3,
  52ef07b5... p4, wall_s-only); third 15M clean **12,314,099 /
  12,314,099** (ttOverwrites 8,119,795). csv 23f76ea4...
- 412 = s5 529721 `1154047406661177344:64` legal 95: **LOSS(2)
  @15M gate-decisive, 4,836,221, 4/4** (raws 239aaa73... p1/p2/p4,
  4260a107... p3, wall_s-only); third 15M clean **5,616,338 /
  5,616,338** (ttOverwrites 1,467,172). csv 1623c72e...
- 413 = s5 531915 `1154047404513955840:64` legal 90: **WIN(1)
  @15M gate-decisive, 9,930,552, 4/4** (raws 6b0bd2e3... p1/p2/p4,
  ef1f4c98... p3, wall_s-only); third 15M clean **11,626,728 /
  11,626,728** (ttOverwrites 7,432,424). csv 44b42b14...
- 414 = s5 532784 `1154051802560204800:64` legal 91: **WIN(1)
  @15M gate-decisive, 13,477,842, 4/4** (raws a4e5fe31... p1/p3,
  d5b5b1ac... p2/p4, wall_s-only); third 15M cap INDET pair
  (15,000,001 x2, runlimit:cap, ttOverwrites 10,805,687) ->
  **25M clean 15,857,629 / 15,857,629 node-identical** (k625
  rule; ttOverwrites 11,663,325). csv 499977fa...

## 5. Extension pins (owner-pending, row-content keyed)

Base = r402-end 5ba8ef7e... (7,622 rows). Sorted inserts under
the chain key (len(lo), lo, len(hi), hi), row-count invariant
checked per insert (7,623..7,634):

- r403-end: 4073192a4e1a4a9c9c890a48836e07b82fadd315e2427d8043d0d70f2869d466
- r404-end: a86052ce42a588f4c27f7db12be22e1135b7c914d93ede18f5d198c8b4bb710b
- r405-end: 8eac8470741eb5250e739ff1661d997cc8765879661265552e8a6f77fb0efdb5
- r406-end: 37165d1e6459a29e485b53d6f8479a65f30e7b1ca5efa9d1d892e2e2d4546a3f
- r407-end: 530476530d3eea710a67891c7c1ec1197471e0c4ab8f29af578dee68d8157862
- r408-end: 561fb1117ece1cec64d3ae957020245794d637b79c4a58dc47877999e77a0a20
- r409-end: d3d5efd4abf66f30524b905d45a60b0f9840c90b895828725610c037f99e012c
- r410-end: e980542434990aa89a0ff51a756fcd12d826493de1cbe67e05015db0ed1f2892
- r411-end: b5c693dcab3f19791685096bee7055c98bbb5b8291f8916a76d5605ec84d10f6
- r412-end: af6dfdbf1a3fef1e479c98ada081e79479b6258fe895b7634c9e133f79ca04e4
- r413-end: 6bccf54da14a77830d6608a0e050654f1c5b42d19a949f71d0ffdec0a7a18d82
- r414-end: e16a4d91a90be2d3f7c18a21e20da3f2bfa98cff54203a615113323266e2078a

Chain rows for the twelve new rows (adoption-pending):
`s5verdict,1154047404513693704,64,5,1,35234461` /
`s5verdict,1153202979584606208,8448,5,2,9145563` /
`s5verdict,1153202979584606208,16777472,5,1,6120622` /
`s5verdict,1154047404513693698,64,5,2,3842727` /
`s5verdict,1153202979584606208,34359738624,5,2,5068778` /
`s5verdict,1154047404513693697,64,5,2,4792945` /
`s5verdict,1153202979583558656,68719476992,5,2,7268155` /
`s5verdict,1154328879490404352,64,5,1,6444094` /
`s5verdict,1154047404514217984,64,5,1,10413824` /
`s5verdict,1154047406661177344,64,5,2,4836221` /
`s5verdict,1154047404513955840,64,5,1,9930552` /
`s5verdict,1154051802560204800,64,5,1,13477842`.

## 6. Tally (machine-derived from the row list, all adoption-pending)

class 16131 lane rows 386..414: **15 WIN / 14 LOSS** (WIN rows
386, 387, 389, 394, 398, 399, 400, 401, 402, 403, 405, 410, 411,
413, 414; LOSS rows 388, 390, 391, 392, 393, 395, 396, 397, 404,
406, 407, 408, 409, 412). Segment 403..414 alone: 6 WIN / 6 LOSS;
the 82nd's 386..402 count (9 W / 8 L) is unchanged. Other classes
unchanged: 5830 52W; 8106 44L/8W; 1518 49L/2W; 8785 55L/1W; 2634
41L/5W; 8811 51L/1W; 23964 49L/1W; 16930 21L/4W. Derived by
script over the row list (82nd lesson #3), not hand-counted.

## 7. Mid-session reset (disclosure)

Immediately after the r414 bookkeeping, the next command (the
r415 gate launch) failed with an infrastructure artifact-sync
error and the sandbox was reset, destroying the entire local
work tree: the rebuilt toolchain, the ladder state (all
extension caches), the 3,806-file log corpus, the kit with every
raw output and evidence file, and the worklist copy. No repo
state was affected. Every value in sections 1..6 was captured
from pre-reset tool outputs (the per-pass hashing discipline
kept the values in the transcript even though the evidence files
themselves were destroyed). The r415 gate never executed; row
415 remains unmeasured. The next host must rebuild the toolchain
from published pins before continuing at row 415.

## 8. Next worklist entries (machine-checked absent pre-reset)

415 = s5 535548 `1163054603768434688:64` legal 91; 416 = s5
538077 `1153202979584606208:264` legal 87; 417 = s5 538916
`1154047404513710080:64` legal 84; 418 = s5 540644
`1153202979584606208:16640` legal 87; 419 = s5 540864
`1154047404513701888:64` legal 91; 420 = s5 542705
`1153202979584606208:33554688` legal 96. All six verified absent
from the chain and the corpus before the reset; none measured.

## 9. Lessons

1. Publish early, publish often: a reset can strike mid-turn
   between measurements (this one landed on a routine launch,
   not a long job). Twelve rows of battery survived only because
   every value was already in the tool transcript; a publication
   checkpoint after every few rows would have made the loss
   purely material (toolchain rebuild) rather than procedural.
2. Per-pass hashing in the same command as the measurement
   (82nd lesson #1) is what made the post-reset transcription
   possible; keep it.
3. Structured extraction should not use `grep -n` naively: the
   line-number prefix (`403:402,...`) was briefly misread as a
   compound first column during candidate selection. Use plain
   field extraction (awk -F,) when column semantics matter.
4. The 60M escalation row (403) costs ~15 minutes for gate 4
   pass + third pair; keep the 2-pass-per-command batching under
   the 300 s timeout to avoid reset-risk compounding.

Standard disclosure: check.py/build.py not run (no full repo
checkout in the sandbox, per convention). 11x11 empty board
UNKNOWN; no verdict consumed; all rows adoption-pending; WIN-row
adjudication belongs to the chain owner. nodes/wall_s are
bookkeeping.
