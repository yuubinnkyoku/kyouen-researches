# n11 70th host: k579..k606 28 scratch rows (class-1518 worklist segment complete, k589 WIN + class-8106 lane opened, k600 WIN via 30M third reescalation + k601 WIN; gate 4/4 + third pairs, two-impl agree) (2026-12-02)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (16930, 23964, 8811, 2634, 8785, 1518, 8106 included)
remain UNKNOWN. Nothing in this log adopts a verdict, flips a class
status, or claims a board outcome. All rows are adoption-pending
pre-adoption scratch.

## 1. Environment rebuild (all pins verified before any measurement)

- zig 0.13.0 tarball sha256 d45312e6... (zig c++ used as the C++
  compiler, -std=c++20 -O2).
- Trio sources fetched raw and sha-verified: root kyouen_dfpn_root.cpp
  9193f5b6... (189,384 B, eleventhcost-k01 kit canonical), micro
  kyouen_residual_micro.hpp 5976935d..., quarantine n11_s5_quarantine.hpp
  2e36d694...
- gate_runner.sh 9e483210... (k08 kit), third_impl.js 08ea958f...
  (k07 kit).
- k18 calibration: input csv rebuilt as
  `target,0,5,1152921504606848033,268435456,88,0,0,0,0,0` (csv sha
  40a6aa78, matches the published pin), gate 4 fresh-cold passes all
  node-exact 2,794,769 result 2 (raw shas de5c4ec8 + 04975a19 x3,
  exactly the published straddle set), third pair 3,206,199 / 3,206,199
  clean, legal derived == declared 88.
- No sandbox reset occurred during this host's batteries (rows were
  executed one battery per invocation).

## 2. Chain rebuild (14th independent logs-only rebuild)

- k314-end cache rebuilt byte-exact from the k20 head
  (a6dfdd15..., 6,928 data rows) + the 294 published k21..k314 rows
  (scen/chain-k314-end-increment-rows.json): sha256
  **81bd431e9f74403fe8847dd038274678a7657e937ada4638d4e42b745cd03a26**
  (7,222 data rows).
- Ladder rows k315..k578 (264 rows) machine-extracted from the 48
  published long-lane host logs (53rd..69th hosts; annotated
  s5verdict lines plus the 54th-host measurement tables for
  k315..k321). Cross-log duplicate rows (56th/57th, 54th/53rd
  overlaps) all agreed: **zero value conflicts**.
- Checkpoint pins reproduced byte-exact on the full sorted-insert
  ladder: k540-end 855b680a... (7,448 rows), k552-end 307b3bf0...
  (7,460), k576-end 30a4f53a... (7,484), **k578-end
  eebd625893bfc5692b07e03cdb84757477c7d6dbc51acaa577cd172ba578fb11**
  (7,486 rows, head of record, owner-pending).

## 3. Worklist regeneration (13th host)

refresh-k314-end-fifty-fifth.py re-run from a rebuilt repo layout:
all five input pins matched (graph 54f9c364 / cache 81bd431e /
update8 b658290a / board 954d3a10 / policy 78655e94 / quarantine
81d23160) and all four outputs were byte-exact: probe-worklist.csv
202992f5... (63,758 rows), closure-classes.csv 96140035...,
per-root-coverage.csv b7ba6fc1..., refresh-summary.json 377f7600...
(~64 s). Next keys machine-extracted from the worklist (no manual
transcription; 68th-host lesson).

## 4. New measurements: worklist probe_order 265..292 (k579..k606)

Battery protocol: gate 4 fresh-cold passes at budget 15M
(one process per pass) + third_impl pair (cap 15M, wallcap 260,
memo-power 22). Every row: gate 4/4 node-exact, third pair
node-identical, legal derived == advisory from the worklist, third tt
clean, quads=95670, no gate truncation within budget. No sandbox
reset during any battery.

| row | wl | key lo:hi | legal | verdict | gate nodes | third pair expansion | ttOverwrites | csv sha |
|-----|----|-----------|-------|---------|------------|----------------------|--------------|---------|
| k579 | 265 | 1224979099114536960:0 (s5 69349) | 78 | LOSS(2) | 3,019,576 | 3,383,100 / 3,383,100 | 97,690 | 12c09cdc |
| k580 | 266 | 1297036693152464896:0 (s5 69350) | 85 | LOSS(2) | 2,331,899 | 2,613,631 / 2,613,631 | 13,174 | 038c0daf |
| k581 | 267 | 1441151881228320768:0 (s5 69351) | 88 | LOSS(2) | 2,093,590 | 2,357,685 / 2,357,685 | 4,684 | 83288cd1 |
| k582 | 268 | 1152921505076609024:4 (s5 69352) | 90 | LOSS(2) | 3,474,037 | 3,934,233 / 3,934,233 | 264,456 | 0cdb7adc |
| k583 | 269 | 1297107061427929088:16 (s5 69353) | 92 | LOSS(2) | 5,757,693 | 6,616,084 / 6,616,084 | 2,427,485 | 30ac4e4c |
| k584 | 270 | 1297107061426881536:16 (s5 69354) | 90 | LOSS(2) | 3,885,393 | 4,421,224 / 4,421,224 | 522,917 | 19ed6f3b |
| k585 | 271 | 1152921505076609024:8 (s5 69355) | 82 | LOSS(2) | 2,743,785 | 3,096,060 / 3,096,060 | 52,496 | dc343f09 |
| k586 | 272 | 1297107061428977664:16 (s5 69356) | 95 | LOSS(2) | 3,681,040 | 4,213,746 / 4,213,746 | 386,375 | dd68bb74 |
| k587 | 273 | 1301610661054251008:16 (s5 69357) | 87 | LOSS(2) | 4,561,170 | 5,190,191 / 5,190,191 | 1,093,021 | 4fd63d58 |
| k588 | 274 | 1297111459473391616:16 (s5 69358) | 91 | LOSS(2) | 3,865,760 | 4,407,826 / 4,407,826 | 509,355 | 7127f72c |
| **k589** | 275 | 1306114260681621504:16 (s5 69359) | 86 | **WIN(1)** | 9,270,034 | 11,013,188 / 11,013,188 | 6,818,884 | 966059bd |
| k590 | 276 | 1297107065721847808:16 (s5 69360) | 93 | LOSS(2) | 2,436,285 | 2,738,292 / 2,738,292 | 17,403 | 7d2890ad |
| k591 | 277 | 1297115857519902720:16 (s5 69361) | 95 | LOSS(2) | 4,425,072 | 5,062,646 / 5,062,646 | 979,374 | 6f16c348 |
| k592 | 278 | 1315121459936362496:16 (s5 69362) | 86 | LOSS(2) | 8,449,580 | 9,791,014 / 9,791,014 | 5,596,715 | 04435402 |
| k593 | 279 | 1297107061426880512:18 (s5 69363) | 80 | LOSS(2) | 4,663,142 | 5,509,433 / 5,509,433 | 1,370,433 | dad1cbbc |
| k594 | 280 | 1297107063574364160:16 (s5 69364) | 94 | LOSS(2) | 3,516,796 | 4,008,826 / 4,008,826 | 292,759 | 1acd3b17 |
| k595 | 281 | 1297107061426881024:16 (s5 69365) | 96 | LOSS(2) | 2,537,178 | 2,877,950 / 2,877,950 | 26,403 | 7b4b1920 |
| k596 | 282 | 1297041382786990080:0 (s5 48210) | 90 | LOSS(2) | 6,471,615 | 7,693,366 / 7,693,366 | 3,499,702 | ce290f89 |
| k597 | 283 | 1152926194845351936:0 (s5 75387) | 82 | LOSS(2) | 3,083,301 | 3,554,378 / 3,554,378 | 154,717 | 5714c7ad |
| k598 | 284 | 1152921504741064704:4472832 (s5 110810) | 82 | LOSS(2) | 4,560,719 | 5,243,307 / 5,243,307 | 1,142,519 | c9c8f43a |
| k599 | 285 | 1729386947014557696:0 (s5 161205) | 91 | LOSS(2) | 3,710,926 | 4,271,858 / 4,271,858 | 444,367 | b3dc9a5b |
| **k600** | 286 | 1153489144664555520:0 (s5 188395) | 82 | **WIN(1)** | 12,863,268 | 15,280,890 / 15,280,890 (30M) | 11,086,586 | 1bc38219 |
| **k601** | 287 | 1152926194711134208:128 (s5 219608) | 78 | **WIN(1)** | 3,695,373 | 4,233,764 / 4,233,764 | 415,708 | 1cb78b92 |
| k602 | 288 | 1152926194711134210:0 (s5 232022) | 90 | LOSS(2) | 2,905,330 | 3,359,814 / 3,359,814 | 99,405 | fa66a785 |
| k603 | 289 | 1152926194711134212:0 (s5 237227) | 87 | LOSS(2) | 3,442,689 | 3,976,246 / 3,976,246 | 286,186 | b8ed1a82 |
| k604 | 290 | 1152926194711134216:0 (s5 242240) | 88 | LOSS(2) | 3,181,285 | 3,667,514 / 3,667,514 | 184,146 | b9202f28 |
| k605 | 291 | 1152926194711134224:0 (s5 247139) | 86 | LOSS(2) | 4,499,946 | 5,216,298 / 5,216,298 | 1,122,186 | 607ebc0d |
| k606 | 292 | 1152926194711134240:0 (s5 250781) | 80 | LOSS(2) | 9,366,735 | 11,085,011 / 11,085,011 | 6,890,707 | 879169f0 |

WIN-row notes:

- **k589 (class 1518, lane row 31): second WIN row of the class-1518
  lane** (after k577). Gate 4/4 fresh-cold WIN(1) node-exact at
  9,270,034; third pair independently WIN(1) node-identical clean,
  both implementations finishing inside the 15M cap (no 30M
  escalation needed). Two-implementation agreement; adjudication
  remains with the chain owner.
- **k600 (class 8106, lane row 5): first WIN row of the class-8106
  lane.** Gate 4/4 fresh-cold WIN(1) node-exact at 12,863,268 inside
  15M. The third pair at cap 15M returned INDET
  (result 0, runlimit:cap, expansion 15,000,001/15,000,001
  node-identical); the standard 30M reescalation returned **WIN(1)
  15,280,890 / 15,280,890 node-identical clean** (ttOverwrites
  11,086,586). Two-implementation agreement at 30M; adjudication
  remains with the chain owner.
- **k601 (class 8106, lane row 6): second WIN row of the class-8106
  lane.** Gate 4/4 WIN(1) at 3,695,373; third pair WIN(1)
  4,233,764/4,233,764 node-identical clean, both inside 15M.

Measured scratch tally after this log (all adoption-pending):

- class 1518: **49 LOSS vs 2 WIN** (k545..k595; WIN rows k577, k589,
  both owner-adjudication pending). The class-1518 worklist segment
  (wl265..281) is fully consumed; the lane continues at wl282's class.
- class 8106: **9 LOSS vs 2 WIN** (k596..k606; WIN rows k600, k601,
  both owner-adjudication pending). First class-8106 rows measured.
- Unchanged from prior logs: class 8785 55L/1W (segment consumed),
  2634 41L/5W, 8811 51L/1W, 23964 49L/1W, 16930 21L/4W.

## 5. Hypothetical chain extension pins (owner-pending; k578-end is head of record)

Computed on the verified full ladder base (k314-end + k315..k578,
k578-end eebd6258... reproduced byte-exact before extension), each
pin after sorted-insert of the row, per the established convention.

- k579-end 18ee50ad868fbd93594839a4b1ec3763f2ef36929db7cc94cce75f44afec84e4 (7,487 rows)
- k580-end 74df817a217c4b444e59b970d80d31a8fd3caed4bfff639512abeb1931462617 (7,488)
- k581-end 38d69c58095381d2d94fc109aeb652bfef5d9d20adefe4376960767f99b65387 (7,489)
- k582-end 05a8b54a130f953709c19b6a25d685161ca3e76d4cf9e48fe0addc25f98dd81d (7,490)
- k583-end a20607cc4e78dd2d2b674f9058f99510bb1ec74530a287ccab080cb37c12e366 (7,491)
- k584-end d0c8f4c68ce6e93b4f1fa3c040b44c35b5df55d8ab5a50fac6e06fac57551b02 (7,492)
- k585-end e1e1f328ee598bd64297a1e744c2a96bf4baa3086bb3b3bfdaf523e8d06d4038 (7,493)
- k586-end 4172b650c55d24f88e3d9c3a61965233c6ce5f14d2223265d923bebc7b7022bb (7,494)
- k587-end aacd1927494bc879162403528840ec5871eae7685a61cca87ef1e2ef36cf019a (7,495)
- k588-end 87af328236ae9d7d52bf5e20903e36a0ea0f699f1aa5e1817c515247e60f96ab (7,496)
- k589-end 0880222ef8d73cf5d25e7461e0219ad1afc9532ee006bfebccad277456426581 (7,497)
- k590-end e674e8a8a8d792b750f4883f91fd7c0c86608a52c1e0d72d56e3a637bd694b04 (7,498)
- k591-end ff0a2c6597f8966cdb132f7114bf47281a57348f13c4607f8ded87ae23a4f8f0 (7,499)
- k592-end 1bcc805c712d8446dc93bf7caf94620035b02072d4a6f2660fdba24322d4a468 (7,500)
- k593-end 8651638b2cd553016b2fe12bffbb81e4a7d2d306857f6c204bf8d9499c915055 (7,501)
- k594-end ce50e01ea4f4bd6eaf476c10ae8b9a81c19f751fdf22cce6695ce101a0c075b4 (7,502)
- k595-end 049b23296bd1555dc9218cd3c09e7e9990a45f77a3c78be56deabdabc2630d07 (7,503)
- k596-end 02788d44c64cffb28544786c2178de75984d72e6f5b2ca56b647cd4e2cd1d2f9 (7,504)
- k597-end ec9ac253dcca9e7f777aa188fc30dd51c0f6c9802232c67ecdc26ca1e3f9c591 (7,505)
- k598-end 0ecc7585152a5679b44d9381e33a871995ad39aa2aa957f3ef8a0122459916bd (7,506)
- k599-end e8a0932ee901a0389b0c9c2bf5735652c518c714f893d95fb31f43b36ceae71d (7,507)
- k600-end 8e4d2d0930a6e4dc8317c7c4ad153567dc4271f180cf7cdc078ce2ec0fbedb27 (7,508)
- k601-end a56e70a9f4fbdcae3c31dde07037370ae6de2dc3a31358c8e00256fad2d2d7fa (7,509)
- k602-end b4ec925416b7d60ea027d0f947887a0c1f36d42f26c8f689f8b60f2c6795c39f (7,510)
- k603-end 317bafd1eeebdc381eccbe67d205510cd971b8a44ddec41490c9be7b9337a36b (7,511)
- k604-end 4f44b7cc7a06b01a57c18fc250e2390bdf9d8f479a49bf3eaf80c635909e89cb (7,512)
- k605-end 6d2a017709e476a3bc742e9c7031db966dea3cd7980722e5c31ca2cc09e482df (7,513)
- **k606-end 4210f2087458503680e584cd6365c8076e0caa249b4b0f14ed75186a4a8d0c12 (7,514 rows)**

Row-count invariant checked at every step (7,487 = 7,486 + 1 etc.;
69th-host lesson applied: the extension base is the verified full
ladder, not a per-log reload).

Chain rows appended this log (all adoption-pending, gate-node counts):

```
s5verdict,1224979099114536960,0,5,2,3019576 (k579)
s5verdict,1297036693152464896,0,5,2,2331899 (k580)
s5verdict,1441151881228320768,0,5,2,2093590 (k581)
s5verdict,1152921505076609024,4,5,2,3474037 (k582)
s5verdict,1297107061427929088,16,5,2,5757693 (k583)
s5verdict,1297107061426881536,16,5,2,3885393 (k584)
s5verdict,1152921505076609024,8,5,2,2743785 (k585)
s5verdict,1297107061428977664,16,5,2,3681040 (k586)
s5verdict,1301610661054251008,16,5,2,4561170 (k587)
s5verdict,1297111459473391616,16,5,2,3865760 (k588)
s5verdict,1306114260681621504,16,5,1,9270034 (k589)
s5verdict,1297107065721847808,16,5,2,2436285 (k590)
s5verdict,1297115857519902720,16,5,2,4425072 (k591)
s5verdict,1315121459936362496,16,5,2,8449580 (k592)
s5verdict,1297107061426880512,18,5,2,4663142 (k593)
s5verdict,1297107063574364160,16,5,2,3516796 (k594)
s5verdict,1297107061426881024,16,5,2,2537178 (k595)
s5verdict,1297041382786990080,0,5,2,6471615 (k596)
s5verdict,1152926194845351936,0,5,2,3083301 (k597)
s5verdict,1152921504741064704,4472832,5,2,4560719 (k598)
s5verdict,1729386947014557696,0,5,2,3710926 (k599)
s5verdict,1153489144664555520,0,5,1,12863268 (k600)
s5verdict,1152926194711134208,128,5,1,3695373 (k601)
s5verdict,1152926194711134210,0,5,2,2905330 (k602)
s5verdict,1152926194711134212,0,5,2,3442689 (k603)
s5verdict,1152926194711134216,0,5,2,3181285 (k604)
s5verdict,1152926194711134224,0,5,2,4499946 (k605)
s5verdict,1152926194711134240,0,5,2,9366735 (k606)
```

## 6. Next worklist entries (probe_order 293..296, all class 8106)

293 = s5 253887 `1152926194711136256:0` legal 91, 294 = s5 258068
`1152926194711138304:0` legal 84, 295 = s5 262121
`1152926194711142400:0` legal 89, 296 = s5 266048
`1152926194711150592:0` legal 84 (class_unknown_now 52,
closure_first 14, closure_third 58; machine-extracted from the
regenerated worklist 202992f5).

## 7. Parallel-push note

During this host's session the fast lane published w76/K1549
(commits 6f747c1f + c1675a1d) on top of the 69th-host fourth log.
No overlap with this log's files; latest main was re-fetched before
composition and this log touches only its own new file.

## 8. Lessons

1. The ladder rows k315..k578 are fully machine-extractable from the
   48 published long-lane logs (annotated s5verdict lines cover
   k322..k578; the 54th-host tables cover k315..k321). All
   cross-host duplicate rows agreed without conflict, so the
   sorted-insert ladder reproduces k540/k552/k576/k578-end pins
   directly: a fresh host no longer needs a pin-anchored DFS.
2. Unauthenticated api.github.com hits its 60 req/h limit almost
   immediately; raw.githubusercontent.com is not rate limited. Use
   the github_app tools (list_commits/get_commit) for metadata and
   raw curl only for file bytes.
3. get_commit batches must stay under the run_typescript 60 s
   program budget (~11-12 calls per batch); results of calls in a
   budget-exceeded program are lost, so batch sizes should keep a
   margin.
4. The third_impl pair cap INDET (runlimit:cap, both expansions
   node-identical at the cap) is a clean, deterministic reescalation
   trigger: at 30M the k600 pair resolved WIN(1) node-identical with
   no anomaly.

## Status guards

- 11x11 empty board: UNKNOWN (unchanged).
- k589/k600/k601 WIN rows and all 25 LOSS rows are adoption-pending
  scratch; no verdict adopted, no class flipped. WIN-row
  adjudication belongs to the chain owner, as with k444/k487/k489/
  k490/k492/k496/k577.
- Node counts are df-pn bookkeeping, not distance or depth claims.
- All hypothetical extension pins are owner-pending; the head of
  record remains k578-end until adoption.