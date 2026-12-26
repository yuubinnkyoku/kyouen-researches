# n11-14846 battery (1110z, 2026-12-26)

Class-14846 costchild battery, staked by the 1110z long-term-lane
session (0915z lineage; 14788 STOP_AT_WIN closure publisher line).
Kit lost to an env reset before publication (claim-only stake,
6fe4cd52); rebuilt from main by the 1230z takeover #2 session
(this kit). Same n11 lane protocol as the 10502/11038/12225/
12741/14497/14693/14767/14788 lineage kits.

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All measurements are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone.
- check.py / build.py not run (no repo checkout; n11-lane convention).

## Queue state at stake (1110z claim)

- per-class-summary-r6-u62.csv (band-scan u62, 0900z-20261222 kit):
  viable_rank 176 = 14846@62 (62 unknown, 0 winchild).
- Ranks 155-175 all claimed or closed at the ~11:0xZ pre-push
  re-check (173 = 14767 active; 174 = 14788 CLOSED via STOP_AT_WIN
  terminal 13/62, WIN child 145020, closure 1983a798; 175 = 14791
  1030z takeover #2 active).

## Keys extraction (43rd consecutive extraction, 1230z re-derivation)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit; git blob sha1 121584c039ce3b9c59ef7c7f2942ebcf4
  587347 verified on fetch, 663,972 bytes, CRLF). Filter:
  serves_classes word match on class 14846, published priority
  order (same filter as the 38th-42nd consecutive extractions).
- Filter verification (1230z): the same filter reproduces
  keys-14788.txt byte-exact (direct string compare, 2,476 bytes).
- keys-14846.txt: 62 keys, sha256
  95da22d8f4ec5fe664b541c42734db615fad807bb77ae8ef2e56116e1ff2bad1
  (matches the 1110z claim pin), legal mean 105.339 (min 90 max
  113), 0 dup s5_index, 0 dup key, 0 is_1500z_winchild keys.
- Serves-classes closure {14846, 29762, 34070, 34885, 34922}: 4
  dual-service keys (493434/34922, 496068/34885, 496085/34070,
  496101/29762). **A WIN on any of them would close a second
  class.**

## Registry cross-check (targeted dual-service intersection)

- published-winchild-registry.csv (0900z-20261222 registry): 0 WIN
  rows on all 62 keys -> not citation-closable, no WIN conflict.
- 493434: 34922 kit (2015z-20261220) measured - LOSS(2) @15M done
  04:04:28Z, gate pp1-pp4 node-exact 4,559,319, third A/B
  pair-identical 5,339,399 clean, legal 90 = expected. Per-key raws
  (5-file set) copied byte-exact, all git blob sha1 verified.
- 496068 (34885 kit 2015z-20261221 exists but has no done-496068
  raws), 496085 (no 34070 kit), 496101 (no 29762 kit) -> first
  cold starts. -> 1 pre-measured (reused raws) + 61 cold-starts,
  no WIN conflict.

## Kit (1230z takeover #2 rebuild)

- sed 14788 -> 14846 from the published 0210z 14788 kit (inverse
  roundtrip 6/6 byte-exact, 0 natural 14846 tokens in the
  originals; engine pins unchanged: jsreplay sha256 845856175d... /
  third_impl 08ea958ff59c... / k18.csv ece228430fce...).
- k18cal START PASS 13:02:09Z on the takeover #2 host (gate
  pp1/pp2 node-exact 2,794,769, third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean). The 1110z host's own
  k18cal START PASS 11:08:18Z was reset-lost (claim-only).
- Fixed audit 1/1 PASS on the pre-measured key 493434 (nodes
  4,559,319 / third 5,339,399 pair-identical, matching the
  published 34922 raws).

## Protocol

- measure_one_14846.sh: gate pp1-pp4 @15M exact replay (node-exact
  4/4 required), third A/B pair, legal; INDET at cap -> A30/B30
  @30M; STOP_AT_WIN honored by the launcher. Per-key 5-file
  immediate publication ("n11-14846 battery (1110z) ckN: keys M/62
  complete raws - +KID ..."), pre-push per-key done-marker
  re-fetch, first-claim precedent on parallel publish.
- parallel_slice_14846.sh 100000 2: maxpar 2, done-marker skip,
  STOP_AT_WIN. Launch after the 14767 runner drains (2-core host;
  no oversubscription).
- On 62/62 or STOP_AT_WIN terminal: verdict CSV
  (build_verdict_14846.py + merge_raw_14846.sh priority-order full
  rebuild), fixed audit over the full done set, k18cal END,
  closure docs; registry addendum for the closure delta is the
  chain owner's call.
- Env reset: rebuild kit from main (stake + takeover #2 claim +
  this README + published per-key raws), k18cal START, fixed
  audit, runner resume.

## Next (resume plan)

- Launch runner after the 14767 runner drains -> verify (gate 4/4
  node-exact, third A/B pair-identical, 30M battery structure on
  INDET) -> per-key 5-file immediate publication.
- 62/62 or STOP_AT_WIN terminal: k18cal END -> merge_raw ->
  build_verdict -> fixed audit (WIN keys WIN-flags only) ->
  closure docs (10583 full-LOSS closure template or 10502/14497/
  14788 STOP_AT_WIN template).
