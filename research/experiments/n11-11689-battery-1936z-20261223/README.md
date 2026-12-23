# n11 class-11689 battery (1936z, 2026-12-23): u62-band queue item viable_rank 163

From-scratch cost-child battery for class 11689, staked by the 1936z
session (fresh host, no other battery owned). Same n11 lane protocol
as the 10502/11038/11309 lineage kits: per-key gate 4 fresh-cold
passes @15M (4/4 INDET -> 30M battery b1-b4), third A/B pair at the
resolving cap (third INDET at cap -> A30/B30 @30M), STOP_AT_WIN,
per-key 5-file immediate publication, adoption-pending scratch.

## Keys extraction (32nd consecutive extraction)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit). Filter: `awk -F',' '$6 ~ /(^| )11689( |$)/
  {print $2, $3, $4}'` (serves_classes word match), published
  priority order.
- Filter verification: the same filter reproduces the published
  keys-10502.txt (sha256 fb438e3d...) AND keys-9609.txt (sha256
  56720a70...) byte-exact.
- keys-11689.txt: 62 keys, sha256
  f5893e14b606d71df57db2e6175141a8e81ee9ccd85dce3fd3fc4ac4647f576c,
  legal mean 106.161 (min 86 max 113), 0 duplicates,
  0 is_1500z_winchild keys.
- serves closure {5947, 8910, 11309, 11689}; dual-service 3 keys:
  273954 -> 8910+11689, 168210 -> 5947+11689, 396890 -> 11309+11689.

## Registry cross-check

- Quick rebuild from the addendum8 kit chain inputs (base
  published-verdict-rows + addendum 1-8 + costchild 16246) plus
  the four closure CSVs (8910/9244/9463/9492), kid/verdict parse.
  Pins reproduced exactly: baseline 2,182/2,132/101/110 ->
  post-addendum8 2,244/2,194/101/111 -> +closures 2,257
  pair-unique / 2,207 kids / 105 WIN / 115 kits; 0 verdict
  conflicts (superset check per the 1649z quick-rebuild lesson).
- Intersection with the 62 keys-11689 kids: **1 row** (273954,
  8910 kit, LOSS(2) @15M, gate 4,858,079 / third 5,698,531
  pair-identical). The 8910 battery is CLOSED (STOP_AT_WIN at 4/62)
  and its per-key raws for 273954 are published: reused byte-exact
  (5-file set, git blob sha1 verified).
- In-flight sweep: 396890 is measured by the active 11309 battery
  (1819z ck3 178d81a964, LOSS(2) @15M, gate 7,754,725); its
  published per-key raws are reused byte-exact (5-file set, git
  blob sha1 verified). 168210's partner class 5947 has no battery
  -> cold start. No other viable-class battery shares any of the
  62 kids (dual-service analysis on serves_classes).
- -> 2 pre-measured (reused published raws) + 60 first
  cold-starts; no WIN conflict; not citation-closable beyond the
  reused raws.

## Kit build

- sed 11309 -> 11689 from the published 1819z 11309 kit (fetched
  from main, git blob sha1 verified on every bridged file).
  Inverse roundtrip 6/6 byte-exact on the six renamed scripts;
  engines jsreplay.js / third_impl.js copied unchanged (sha256
  pins 845856175d... / 08ea958ff59c...; 0 natural "11689" tokens
  in the engines, so the sed is a clean class rename).
- k18cal START PASS 19:47:09Z: gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean (see
  raw-k18cal-*).
- Fixed audit 2/2 PASS on the pre-measured keys (273954, 396890,
  both LOSS(2), node counts match the published raws).

## Publication convention

- Per-key 5-file immediate publication ("n11-11689 battery (1936z)
  ckN: keys M/62 complete raws - +KID ..."), pre-push tip re-fetch,
  first-claim precedent on parallel publish, yield on foreign claim.
- 62/62 or STOP_AT_WIN terminal: k18cal END -> merge_raw ->
  build_verdict -> fixed audit (WIN keys WIN-flags only, 8910
  convention) -> closure docs (9492 closure f57bd59aee template).
- Epistemic state: 11x11 empty board UNKNOWN, verdicts NOT consumed,
  all rows adoption-pending scratch.

## Closure (1936z, STOP_AT_WIN terminal 8/62)

- Terminal state: STOP_FIRST_WIN fired on 405812 at 20:38:28Z
  (published in ck5). Runner r1 stopped launching after the
  already-in-flight workers; the ~20:40Z env reset then killed the
  two in-flight workers (406140 30M-battery b-phase, 201646 gate
  partials) without done markers -> excluded from the closure,
  resume-safe (9463 closure precedent).
- Done set: 8/62 keys. WIN child 405812 (single-service 11689,
  first WIN witness for class 11689): gate pp1-4 INDET
  runlimit:cap @15M node-exact, b1-b4 WIN node-exact 21,157,387
  @30M, third A/B pair-identical WIN 25,602,350 / 12,998,670
  clean, legal 100. 7 LOSS(2) keys: 273954 (pre-measured reuse,
  8910 kit), 396890 (pre-measured reuse, 11309 kit), 168210,
  405589, 405741, 405970 (all gate 4/4 node-exact, third A/B
  pair-identical clean), 404539 (third-escalation type: third A/B
  runlimit:cap INDET @15M -> A30/B30 @30M pair-identical
  16,348,141/8,451,240 clean, result == gate).
- Merged raws: 36 gate rows / 18 third rows in published priority
  order (raw-gate-passes.txt / raw-third.txt).
- costchild-verdict-11689.csv: 8 rows, 0 gate==third verdict or
  pair mismatches (404539 carries the escalated-30M third block).
- Fixed audit: 7 PASS + 405812 WIN-flags only (WIN-gate-row;
  WIN-third-row - the 8910 closure convention; every structural
  invariant passes).
- k18cal END PASS 20:46:46Z (START 19:47:09Z; both START and END
  gate 2,794,769 node-exact and third 3,206,199 / ttOv 66,792).
- Epistemic state: 11x11 empty board UNKNOWN (unchanged);
  verdicts NOT consumed; all rows adoption-pending scratch.
