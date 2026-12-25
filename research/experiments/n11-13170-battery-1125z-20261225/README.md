# n11 class-13170 battery (1125z, 2026-12-25): u62-band queue item viable_rank 169

From-scratch cost-child battery for class 13170, staked by the 1125z
session (long-term lane; the 1030z/0950z hosts own 6126/9496/10583/
10502 and the 0830z host owns 12741, all untouched by this stake).
Same n11 lane protocol as the 10502/11038/11309/11689/12225/12253/
12255/12741 lineage kits: per-key gate 4 fresh-cold passes @15M
(4/4 INDET -> 30M battery b1-b4), third A/B pair at the resolving
cap (third INDET at cap -> A30/B30 @30M), STOP_AT_WIN, per-key
5-file immediate publication, adoption-pending scratch.

## Keys extraction (37th consecutive extraction)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit; git blob sha1 121584c039ce3b9c59ef7c7f2942ebcf45587347
  verified on the bridged file, 663,972 bytes). Filter: `awk -F',' '$6 ~
  /(^| )13170( |$)/ {print $2, $3, $4}'` (serves_classes word
  match), published priority order.
- Filter verification: the same filter reproduces keys-12741.txt
  (sha256 a55df131392c3992cc0e003b86b42590f6126b142cd9e96517fd6d2dd53bb53b,
  0830z kit pin) byte-exact on the same bridged CSV.
- keys-13170.txt: 62 keys, sha256
  45728c7424c3cbaf49321da91f8bb2c5cc25a1e2b6d8734de2fd12e579af6b6b,
  legal mean 106.129 (min 86 max 113), 0 duplicates,
  0 is_1500z_winchild keys.
- Dual-service 4 keys (s5_index): 321936 (9274+13170, legal 86),
  348522 (10502+13170, legal 104), 250354 (7626+13170, legal 102),
  143353 (4508+13170, legal 104).

## Registry cross-check (targeted dual-service intersection)

A key can only be measured by a class-X battery if it serves X, so
the intersection with every published battery is confined to the
partner classes {9274, 10502, 7626, 4508}:

- 348522: 10502 kit (1523z-20261223, active 39/62) done/gate/third/
  legal/slice per-key raws published (LOSS(2) @15M, gate pp1-pp4
  node-exact 5,341,875, third A/B pair-identical 6,314,624 clean,
  legal 104, done 15:38:30Z) -> reused byte-exact (5-file set).
  The 10502 battery is active; a future re-measure of this key by
  10502 would be a cross-host consistency record, not a conflict.
- 250354: 7626 kit (0510z-20261223, closed) per-key raws published
  (LOSS(2) @15M, gate pp1-pp4 node-exact 8,548,889, third A/B
  pair-identical 10,100,954 clean, legal 102, done 05:27:50Z) ->
  reused byte-exact (5-file set).
- 143353: 4508 kit (2115z-20261222) per-key raws published
  (LOSS(2) @15M, gate pp1-pp4 node-exact 6,023,787, third A/B
  pair-identical 7,193,056 clean, legal 104, done 21:35:49Z) ->
  reused byte-exact (5-file set).
- 321936: no done-321936.txt anywhere on main (code search 0 hits)
  and no raws in the 9274 kit (u58 band, first-WIN-stopped, its 5
  measured keys do not include 321936) -> cold start.
- -> 3 pre-measured (reused published raws) + 59 first
  cold-starts; no WIN conflict; not citation-closable beyond the
  reused raws.

## Kit

- sed 12741 -> 13170 from the 0830z 12741 kit (scripts class-rename
  only; engines copied unchanged, pins 845856175d... /
  08ea958ff59c...; 0 natural 13170 tokens in the engines; inverse
  roundtrip 8/8 byte-exact).
- MANIFEST-sha256 regenerated (12/12 + placeholder self-line, kit
  convention).
- k18cal START PASS 11:31:09Z (gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean).
- Fixed audit 3/3 PASS on the pre-measured keys (348522 nodes
  5,341,875 / 250354 nodes 8,548,889 / 143353 nodes 6,023,787,
  all LOSS(2) @15M, matching the published raws).

## Runner

- r1 up (maxpar 2, STOP_AT_WIN, budget 100000s; the 3 pre-measured
  keys skipped via done markers; first keys 321936 / 453633, both
  dual-service-cold / first cold-starts). Host total 2 workers,
  within the 4-parallel guideline.

## Epistemic state

- 3/62 done (pre-measured reuse, all LOSS(2), WIN child 0).
  11x11 empty board **UNKNOWN** (unchanged); verdicts NOT consumed;
  all rows adoption-pending scratch.

## Next (resume plan)

- Done-marker check -> verify (gate 4/4 node-exact, third A/B
  pair-identical, 30M battery structure on INDET) -> per-key
  5-file immediate publication ("n11-13170 battery (1125z) ckN:
  keys M/62 complete raws - +KID ..."), pre-push tip re-fetch,
  first-claim precedent, yield on foreign claim.
- 62/62 or STOP_AT_WIN terminal: k18cal END -> merge_raw ->
  build_verdict -> fixed audit (WIN keys WIN-flags only) ->
  closure docs (12255 full-LOSS closure template).
- Env reset: rebuild kit from main (this stake + published per-key
  raws), k18cal START, fixed audit, runner resume.

## Closure (1125z, 2026-12-25 12:11Z): STOP_AT_WIN terminal

- 7/62 done at terminal: 6 LOSS(2) (348522/250354/143353
  pre-measured reuse + 453633/453632 @15M + 453644 @30M
  battery) + **321936 WIN(1) @15M** (gate pp1-pp4 WIN
  node-exact 8,108,252, third A/B pair-identical WIN 9,633,110
  clean, legal 86, dual-service 9274+13170, **first WIN witness
  for class 13170**; for 9274 an additional WIN witness - its
  u58 battery already stopped at WIN children 198774/309408).
- STOP_FIRST_WIN 321936 11:41:53Z; in-flight 453644 (30M
  battery) and 453632 ran to completion (published ck2/ck3),
  runner SLICE_END 12:08:56Z done=7/62, no further launches.
- k18cal START 11:31:09Z / END 12:11:46Z both PASS (gate
  2,794,769 node-exact, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean on both brackets).
- merge_raw: 32 gate rows / 14 third rows in keys-13170.txt
  priority order. build_verdict: 7 rows, 0 gate-vs-third
  mismatches, 0 pair mismatches.
- Fixed audit at closure: 6 PASS + 321936 WIN-flags only
  (WIN-gate-row; WIN-third-row - 8910 closure convention; all
  structural invariants pass: gate 4/4 node-exact per key, third
  A/B pair-identical, legal derived == expected, 30M battery
  structure on the res15=0 key).
- **Battery CLOSED (STOP_AT_WIN terminal, 7/62).** 55 keys
  remain unmeasured (moot for this kit per the STOP marker).
- 11x11 empty board **UNKNOWN** (unchanged); verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is chain-owner-only.
