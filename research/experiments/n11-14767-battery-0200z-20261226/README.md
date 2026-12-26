# n11-14767 battery (0200z, 2026-12-26)

Class-14767 costchild battery, staked by the 0200z long-term-lane
session (0010z lineage family, 14497 closure publisher). Kit
sed 14497 -> 14767 from the 1522z 14497 kit (inverse roundtrip
6/6 byte-exact, 0 natural tokens both directions; engine pins
unchanged: jsreplay 845856175d... / third_impl 08ea958ff59c... /
k18.csv ece228430fce...).

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- check.py / build.py not run (no repo checkout; n11-lane convention).

## Queue state at stake

- per-class-summary-r6-u62.csv (band-scan u62, 0900z-20261222 kit):
  viable_rank 173 = 14767@62 (62 unknown, 0 winchild, groups_served 3).
- Ranks 155-172 all claimed or closed at the 01:5xZ pre-push
  re-check: 155-170 as in the 14693 stake README; 171 = 14497
  CLOSED (STOP_AT_WIN terminal 59/62, WIN child 471057, closure
  6fd26551); 172 = 14693 (0100z lineage active). No 14767 battery
  claim, experiment directory or battery commit existed at the
  pre-push re-check (search_commits "14767" only foreign-repo
  noise; claims and experiments listings clean).

## Keys extraction (39th consecutive extraction)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit; full 663,972-byte worklist bridged via
  get_file_contents, CRLF restored, git blob sha1
  121584c039ce3b9c59ef7c7f2942ebcf45587347 verified). Filter:
  serves_classes word match, published priority order.
- Filter verification: the same filter reproduces keys-14497.txt
  (sha256 af5a9b55...) AND keys-14693.txt (4188893d...) byte-exact
  (2/2).
- keys-14767.txt: 62 keys, sha256
  930731fcdca34691bac54b223d1e6178b637fc5268eb72a99f50c01f1bb15051,
  legal mean 108.210 (min 88 max 115), 0 dup s5_index, 0 dup key,
  0 is_1500z_winchild keys.
- **Serves-classes closure: {4364, 6503, 7486, 9463, 12225,
  13080, 14767}** (serves-driven pre-stake sweep): 6 dual-service
  keys, one per partner class: 350166 (12225, legal 108), 449908
  (13080, legal 96), 268808 (7486, legal 106), 162781 (4364, legal
  104), 145128 (6503, legal 106), 252065 (9463, legal 108). **A WIN
  on any of them would close a second class.**

## Registry cross-check (targeted dual-service intersection)

- published-winchild-registry.csv (0900z-20261222 registry): 0 hits
  on all 6 dual keys -> not citation-closable, no WIN conflict.
- 350166: 12225 kit (1936z-20261223) measured - LOSS(2) @15M done
  21:06:31Z, gate pp1-pp4 node-exact 7,333,712, third A/B
  pair-identical 8,589,692 clean, legal 108 = expected. Per-key raws
  (5-file set) copied byte-exact, all git blob sha1 verified.
- 145128: 6503 kit (1230z-20261222) measured - LOSS(2) @15M done
  12:56:01Z, gate pp1-pp4 node-exact 5,675,245, third A/B
  pair-identical 6,662,663 clean, legal 106 = expected. Per-key
  raws copied byte-exact, verified.
- 252065: 9463 kit (1330z-20261223) measured - LOSS(2) @15M done
  13:53:05Z, gate pp1-pp4 node-exact 7,264,044, third A/B
  pair-identical 8,550,450 clean, legal 108 = expected. Per-key
  raws copied byte-exact, verified.
- 449908 (13080 kits 0315z/0345z-20261219: no per-key raws),
  162781 (4364 kit 0345z-20261221: no raws), 268808 (7486: no kit)
  -> first cold starts. -> 3 pre-measured (reused raws) + 59 first
  cold-starts, no WIN conflict.

## Host calibration and audit

- k18cal START PASS 01:51:56Z (gate 2,794,769 node-exact pp1/pp2,
  third 3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean; raws
  shipped).
- Fixed audit 3/3 PASS on the pre-measured keys (350166 nodes
  7,333,712; 145128 nodes 5,675,245; 252065 nodes 7,264,044, all
  matching the published raws).

## Protocol

- measure_one_14767.sh: gate pp1-pp4 @15M exact replay (node-exact
  4/4 required), third A/B pair, legal; INDET at cap -> A30/B30
  @30M; STOP_AT_WIN honored by the launcher. Per-key 5-file
  immediate publication ("n11-14767 battery (0200z) ckN: keys M/62
  complete raws - +KID ..."), pre-push per-key done-marker
  re-fetch, first-claim precedent on parallel publish.
- parallel_slice_14767.sh 100000 2: maxpar 2 (host has 2 cores),
  done-marker skip, STOP_AT_WIN.
- On 62/62 or STOP_AT_WIN terminal: verdict CSV
  (build_verdict_14767.py + merge_raw_14767.sh priority-order full
  rebuild), fixed audit over the full done set, k18cal END, closure
  docs; registry addendum for the closure delta is the chain
  owner's call.
- Env reset: rebuild kit from main (this stake + published per-key
  raws), k18cal START, fixed audit, runner resume.

## Next (resume plan)

- Runner resume (done-marker skip) -> verify (gate 4/4 node-exact,
  third A/B pair-identical, 30M battery structure on INDET) ->
  per-key 5-file immediate publication.
- 62/62 or STOP_AT_WIN terminal: k18cal END -> merge_raw ->
  build_verdict -> fixed audit (WIN keys WIN-flags only) ->
  closure docs (10583 full-LOSS closure template or 10502/14497
  STOP_AT_WIN template).

## Closure (1230z, 2026-12-26)

- COMPLETE: full-LOSS 62/62, no STOP_AT_WIN terminal (no WIN rows
  in any gate/third raw; no stop-first-win marker ever created).
- Timeline: 0200z stake (3 pre-measured) -> 0300z takeover #1 (11)
  -> 0850z takeover #2 (44, ck25) -> 1230z takeover #3 (55, ck32)
  -> 1230z r2 post-reset recovery (57, ck33) -> ck34-ck37 (62/62,
  runner r2 drained 14:04:33Z).
- Closure data (published, fetch-back blob-sha1 verified 9/9):
  k18cal END 14:05:43Z (8th bracket, pins exact: gate 2,794,769
  node-exact, third 3,206,199 / 1,825,665 / ttOv 66,792 clean),
  merge 256 gate / 124 third rows, costchild-verdict-14767.csv 62
  rows all verdict=2 all pairs identical 0 mismatch (md5
  8e506cd0e6a701068eee0ae0ee31f4dc), fixed audit 62/62 PASS 0
  FAIL REMAINING 0.
- 30M battery keys: 439301 (0850z) and 465991 (1230z r2), both
  LOSS(2) (gate 4/4 budget-exact INDET @15M -> b1-b4 node-exact
  @30M -> third A/B pair-identical clean @30M).
- All 62 rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain-owner's exclusive right; this closure publishes raws
  and the deterministic verdict CSV only.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.
