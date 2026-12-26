# n11-15052 battery (1330z, 2026-12-26)

Class-15052 costchild battery, staked by the 1330z long-term-lane
session (same host as the 14950 STOP_AT_WIN closure db555d6f).
Built from the published 14950 kit (1330z build, commit b441f1a2).
Same n11 lane protocol as the 10502/11038/12741/14497/14693/14767/
14788/14846/14950 lineage kits.

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- check.py / build.py not run (no repo checkout; n11-lane convention).

## Queue state at stake (1330z claim)

- per-class-summary-r6-u62.csv (band-scan u62, 0900z-20261222 kit):
  viable_rank 178 = 15052@62 (62 unknown, 0 winchild).
- Ranks 155-177 all claimed or closed at the ~14:0xZ pre-push
  re-check (177 = 14950 CLOSED via STOP_AT_WIN terminal 4/62,
  WIN child 500383 dual-service {14950, 34796}, closure
  db555d6f, this host).

## Keys extraction (45th consecutive extraction, 1330z derivation)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit; git blob sha1 121584c039ce3b9c59ef7c7f2942ebcf4
  587347 verified on fetch, 663,972 bytes, CRLF). Filter:
  serves_classes word match on class 15052, published priority
  order (same filter as the 38th-44th consecutive extractions).
- Filter verification (1330z): the same filter reproduces
  keys-14950.txt byte-exact (direct string compare against the
  published 14950 kit file).
- keys-15052.txt: 62 keys, sha256
  9474fb9121fe4c65a3413252c7a43250808a9ad7abbb6da1e92ce71de3e80ec5
  (matches the 1330z claim pin), legal mean 106.226 (min 92 max
  113), 0 dup s5_index, 0 dup key, 0 is_1500z_winchild keys.
- Serves-classes closure {15052, 17103, 29892, 33301, 33576,
  33779}: 5 dual-service keys (493657/33301, 504496/33576,
  505222/33779, 505780/29892, 505766/17103). **A WIN on any of
  them would close a second class.**

## Registry cross-check

- published-winchild-registry.csv (0900z-20261222 registry): 0 WIN
  rows on all 62 keys -> not citation-closable, no WIN conflict.
- No dual-class kits exist (33301/33576/33779/29892/17103: 0 kit
  directories). -> 62 cold-starts, 0 pre-measured.

## Kit (1330z build)

- sed 14950 -> 15052 from the published 14950 kit (1330z build;
  inverse roundtrip 9/9 byte-exact, 0 natural 15052 tokens in
  the originals, engine pins unchanged: jsreplay sha256
  845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- k18cal START PASS 13:58:03Z on this host (gate pp1/pp2
  node-exact 2,794,769, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean).
- Fixed audit: 0 pre-measured keys -> nothing to audit beyond the
  k18cal calibration at stake time.

## Protocol

- measure_one_15052.sh: gate pp1-pp4 @15M exact replay (node-exact
  4/4 required), third A/B pair, legal; INDET at cap -> A30/B30
  @30M; STOP_AT_WIN honored by the launcher. Per-key 5-file
  immediate publication ("n11-15052 battery (1330z) ckN: keys
  M/62 complete raws - +KID ..."), pre-push per-key done-marker
  re-fetch, first-claim precedent on parallel publish.
- parallel_slice_15052.sh 100000 2: maxpar 2, done-marker skip,
  STOP_AT_WIN. 2-core host; no oversubscription.
- On 62/62 or STOP_AT_WIN terminal: verdict CSV
  (build_verdict_15052.py + merge_raw_15052.sh priority-order full
  rebuild), fixed audit over the full done set, k18cal END,
  closure docs; registry addendum for the closure delta is the
  chain owner's call.
- Env reset: rebuild kit from main (stake + this README +
  published per-key raws), k18cal START, runner resume.

## Next (resume plan)

- Runner per parallel_slice_15052.sh (maxpar 2, STOP_AT_WIN) ->
  verify (gate 4/4 node-exact, third A/B pair-identical, 30M
  battery structure on INDET) -> per-key 5-file immediate
  publication.
- 62/62 or STOP_AT_WIN terminal: k18cal END -> merge_raw ->
  build_verdict -> fixed audit (WIN keys WIN-flags only) ->
  closure docs (10583 full-LOSS closure template or 14788/14950
  STOP_AT_WIN template).

## Closure (1330z, STOP_AT_WIN terminal 7/62)

- P15052_SLICE_END 14:16:07Z done=7/62 elapsed=1029; runner r1
  (maxpar 2, budget 100000s) stopped at STOP_FIRST_WIN 505766
  14:13:29Z; 495466/499775 already in flight ran to completion;
  55 keys unmeasured, moot per stop-first-win.
- Verdicts (adoption-pending scratch, NOT consumed): 6 LOSS(2)
  @15M standard clean (493657 / 504496 / 505222 / 505780 /
  495466 / 499775) + 505766 WIN(1) @15M two-impl (gate 4/4
  node-exact 5,878,861, third A/B pair-identical 6,904,346,
  legal 92=92). 0 INDET rows.
- merge_raw: 28 gate rows / 14 third rows; build_verdict 7
  rows, 0 gate-vs-third mismatches, all third_pair identical.
- Fixed audit: 6 PASS + 1 known-limit FAIL (505766
  WIN-gate-row; WIN-third-row - the audit's by-design
  0-WIN-row invariant, 145020/14788 + 436506/12741 + 500383/
  14950 precedent; manually verified: node-exact 4/4,
  pair-identical, legal match).
- k18cal START 13:58:03Z + END 14:20:11Z both PASS (gate
  node-exact 2,794,769, third 3,206,199/1,825,665/ttOv 66,792).
- Dual-service record: 505766 serves {15052, 17103}; the WIN(1)
  is recorded as raw fact, class-closure adjudication is the
  chain owner's alone. 11x11 empty board UNKNOWN.
