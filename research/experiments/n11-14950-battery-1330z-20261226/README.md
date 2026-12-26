# n11-14950 battery (1330z, 2026-12-26)

Class-14950 costchild battery, staked by the 1330z long-term-lane
session (fresh lane host; 14788/14846 kit lineage). Built from the
published 14846 kit (1230z takeover #2 rebuild, commit 22a88623).
Same n11 lane protocol as the 10502/11038/12225/12741/14497/14693/
14767/14788/14846 lineage kits.

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- check.py / build.py not run (no repo checkout; n11-lane convention).

## Queue state at stake (1330z claim)

- per-class-summary-r6-u62.csv (band-scan u62, 0900z-20261222 kit):
  viable_rank 177 = 14950@62 (62 unknown, 0 winchild).
- Ranks 155-176 all claimed or closed at the ~13:3xZ pre-push
  re-check (173 = 14767 1230z takeover #3 active ck32 55/62; 174 =
  14788 CLOSED via STOP_AT_WIN terminal 13/62, WIN child 145020,
  closure 1983a798; 175 = 14791 1030z takeover #3 active ck28 47/62;
  176 = 14846 1230z takeover #2 active, evidence 22a88623).

## Keys extraction (44th consecutive extraction, 1330z derivation)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit; git blob sha1 121584c039ce3b9c59ef7c7f2942ebcf4
  587347 verified on fetch, 663,972 bytes, CRLF). Filter:
  serves_classes word match on class 14950, published priority
  order (same filter as the 38th-43rd consecutive extractions).
- Filter verification (1330z): the same filter reproduces
  keys-14846.txt AND keys-14788.txt byte-exact (direct string
  compare, 2/2).
- keys-14950.txt: 62 keys, sha256
  7667cc5ae324b6bdb8ba36975f4f024be2ebe316cc5e4fe92476987f80261508
  (matches the 1330z claim pin), legal mean 104.887 (min 86 max
  113), 0 dup s5_index, 0 dup key, 0 is_1500z_winchild keys.
- Serves-classes closure {14950, 29828, 34106, 34700, 34796,
  34839}: 5 dual-service keys (493545/34700, 500383/34796,
  501056/34106, 501081/29828, 501066/34839). **A WIN on any of
  them would close a second class.**

## Registry cross-check (targeted dual-service intersection)

- published-winchild-registry.csv (0900z-20261222 registry): 0 WIN
  rows on all 62 keys -> not citation-closable, no WIN conflict.
- Dual-class kits exist (34700 1905z-20261221, 34796
  0600z-20261220, 34106 1725z-20261221, 29828 1830z-20261222) but
  none has done raws for the shared key (dir listing checked: 0
  done-<kid> / 0 gate-<kid> per kit); no 34839 kit. -> 62
  cold-starts, 0 pre-measured.

## Kit (1330z build)

- sed 14846 -> 14950 from the published 14846 kit (1230z takeover
  #2 rebuild; inverse roundtrip 9/9 byte-exact, 0 natural 14950
  tokens in the originals, engine pins unchanged: jsreplay
  sha256 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...; all 13 source files git blob sha1 verified
  against main before the sed).
- k18cal START on this host: see output/raw/k18cal-start-1330z.log
  (gate pp1/pp2 node-exact pins, third pins, clean ttOverwrites).
- Fixed audit: 0 pre-measured keys -> nothing to audit beyond the
  k18cal calibration at stake time.

## Protocol

- measure_one_14950.sh: gate pp1-pp4 @15M exact replay (node-exact
  4/4 required), third A/B pair, legal; INDET at cap -> A30/B30
  @30M; STOP_AT_WIN honored by the launcher. Per-key 5-file
  immediate publication ("n11-14950 battery (1330z) ckN: keys M/62
  complete raws - +KID ..."), pre-push per-key done-marker
  re-fetch, first-claim precedent on parallel publish.
- parallel_slice_14950.sh 100000 2: maxpar 2, done-marker skip,
  STOP_AT_WIN. 2-core host; no oversubscription.
- On 62/62 or STOP_AT_WIN terminal: verdict CSV
  (build_verdict_14950.py + merge_raw_14950.sh priority-order full
  rebuild), fixed audit over the full done set, k18cal END,
  closure docs; registry addendum for the closure delta is the
  chain owner's call.
- Env reset: rebuild kit from main (stake + this README +
  published per-key raws), k18cal START, runner resume.

## Next (resume plan)

- Runner per parallel_slice_14950.sh (maxpar 2, STOP_AT_WIN) ->
  verify (gate 4/4 node-exact, third A/B pair-identical, 30M
  battery structure on INDET) -> per-key 5-file immediate
  publication.
- 62/62 or STOP_AT_WIN terminal: k18cal END -> merge_raw ->
  build_verdict -> fixed audit (WIN keys WIN-flags only) ->
  closure docs (10583 full-LOSS closure template or 10502/14497/
  14788 STOP_AT_WIN template).

## Closure (1330z, STOP_AT_WIN terminal 4/62)

- P14950_SLICE_END 13:53:08Z done=4/62 elapsed=643; runner r1
  (maxpar 2, budget 100000s) stopped at STOP_FIRST_WIN 500383
  13:48:17Z; 501056/501081 already in flight ran to completion;
  58 keys unmeasured, moot per stop-first-win.
- Verdicts (adoption-pending scratch, NOT consumed): 3 LOSS(2)
  @15M standard clean (493545 / 501056 / 501081) + 500383
  WIN(1) @15M two-impl (gate 4/4 node-exact 5,592,677, third
  A/B pair-identical 6,576,564, legal 86=86). 0 INDET rows.
- merge_raw: 16 gate rows / 8 third rows; build_verdict 4 rows,
  0 gate-vs-third mismatches, all third_pair identical.
- Fixed audit: 3 PASS + 1 known-limit FAIL (500383
  WIN-gate-row; WIN-third-row - the audit's by-design 0-WIN-row
  invariant, 145020/14788 and 436506/12741 precedent; manually
  verified: node-exact 4/4, pair-identical, legal match).
- k18cal START 13:41:28Z + END 13:55:12Z both PASS (gate
  node-exact 2,794,769, third 3,206,199/1,825,665/ttOv 66,792).
- Dual-service record: 500383 serves {14950, 34796}; the WIN(1)
  is recorded as raw fact, class-closure adjudication is the
  chain owner's alone. 11x11 empty board UNKNOWN.
