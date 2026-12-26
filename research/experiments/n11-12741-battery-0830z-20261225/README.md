# n11 class-12741 battery (0830z, 2026-12-25): u62-band queue item viable_rank 168

From-scratch cost-child battery for class 12741, staked by the 0830z
session (same long-term lane lineage as the 2201z 12255 stake; that
session closed 12255 with the full-LOSS 62/62 closure and moved to
the next unclaimed queue item). Same n11 lane protocol as the
10502/11038/11309/11689/12225/12253/12255 lineage kits: per-key gate
4 fresh-cold passes @15M (4/4 INDET -> 30M battery b1-b4), third A/B
pair at the resolving cap (third INDET at cap -> A30/B30 @30M),
STOP_AT_WIN, per-key 5-file immediate publication, adoption-pending
scratch.

## Keys extraction (36th consecutive extraction)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit; git blob sha1 121584c039ce... verified on the
  bridged file, 663,972 bytes). Filter: `awk -F',' '$6 ~
  /(^| )12741( |$)/ {print $2, $3, $4}'` (serves_classes word
  match), published priority order.
- Filter verification: the same filter reproduces keys-9609.txt
  (sha256 56720a70...) AND keys-12225.txt (sha256 69dae591...) AND
  keys-12253.txt (sha256 6fe22bdb...) AND keys-12255.txt (sha256
  e20dcd6cc...) byte-exact.
- keys-12741.txt: 62 keys, sha256
  a55df131392c3992cc0e003b86b42590f6126b142cd9e96517fd6d2dd53bb53b,
  legal mean 106.000 (min 86 max 113), 0 duplicates,
  0 is_1500z_winchild keys.
- Dual-service 4 keys (s5_index): 223349 (6439+12741, legal 86),
  348089 (10056+12741, legal 90), 249898 (7118+12741, legal 102),
  142892 (3984+12741, legal 102).

## Registry cross-check (targeted dual-service intersection)

A key can only be measured by a class-X battery if it serves X, so
the intersection with every published battery is confined to the
partner classes {6439, 10056, 7118, 3984}:

- 249898: 7118 kit (0500z-20261223, 27/62, active but not closed)
  done/gate/third/legal/slice per-key raws published (LOSS(2)
  @15M, gate pp1-pp4 node-exact 3,810,045, third A/B
  pair-identical 4,450,488 clean, legal 102, done 05:09:30Z) ->
  reused byte-exact (5-file set, git blob sha1 verified). The 7118
  battery is active; a future re-measure of this key by 7118
  would be a cross-host consistency record, not a conflict.
- 142892: the 3984 kit has only a partial gate for this key
  (pp1/pp2, result=2, 10,179,644) with no done marker -> not
  citation-closable, cold start.
- 223349: no 6439 battery exists -> cold start.
- 348089: the 10056 kit has no output raws for 348089 -> cold
  start.
- addendum-8 registry (1,928 rows): no dual-service hits.
- -> 1 pre-measured (reused published raws) + 61 first
  cold-starts; no WIN conflict; not citation-closable beyond the
  reused raws.

## Kit

- sed 12255 -> 12741 from the 2201z 12255 kit closure state
  (scripts class-rename only; engines copied unchanged, pins
  845856175d... / 08ea958ff59c...; 0 natural 12741 tokens;
  inverse roundtrip 6/6 byte-exact).
- MANIFEST-sha256 regenerated (12/12 + placeholder self-line, kit
  convention).
- k18cal START PASS 08:43:44Z (gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean).
- Fixed audit 1/1 PASS on the pre-measured key (249898, LOSS(2),
  nodes 3,810,045 match the published raws).

## Runner

- r1 up 08:44:30Z (maxpar 2, STOP_AT_WIN, budget 100000s; 249898
  skipped via done marker; first keys 223349 / 348089, both legal
  probes PASS). Host total 2 workers, within the 4-parallel
  guideline.

## Epistemic state

- 1/62 done (pre-measured reuse, LOSS(2), WIN child 0).
  11x11 empty board **UNKNOWN** (unchanged); verdicts NOT consumed;
  all rows adoption-pending scratch.

## Next (resume plan)

- Done-marker check -> verify (gate 4/4 node-exact, third A/B
  pair-identical, 30M battery structure on INDET) -> per-key
  5-file immediate publication ("n11-12741 battery (0830z) ckN:
  keys M/62 complete raws - +KID ..."), pre-push tip re-fetch,
  first-claim precedent, yield on foreign claim.
- 62/62 or STOP_AT_WIN terminal: k18cal END -> merge_raw ->
  build_verdict -> fixed audit (WIN keys WIN-flags only) ->
  closure docs (12255 full-LOSS closure template).
- Env reset: rebuild kit from main (this stake + published per-key
  raws), k18cal START, fixed audit, runner resume.

## Closure (62/62 terminal, 1845z session, 2026-12-26)

- Takeover #11 (stake a6e97241, evidence 0202b540) closed the
  battery: kit re-bridged 305/305 output/raw files git-blob-sha1
  verified byte-exact, k18cal START PASS 18:51:53Z, fixed audit
  58 done = 57 PASS + 1 known-limit FAIL (436506), runner r23 up
  19:03:49Z (maxpar 2, STOP_AT_WIN=1, budget 100000s).
- ck37 10fc43d1 (+332673 +10151), ck38 509bf688 (+233212),
  ck39 e14abf66 (+124946): all four remaining keys LOSS(2) @15M
  standard clean, gate 4/4 node-exact, third A/B pair-identical.
- P12741_SLICE_END 19:23:04Z done=62/62 elapsed=1155 (no
  STOP_AT_WIN; WIN 0).
- Closure pipeline: merge_raw 264 gate / 134 third rows;
  build_verdict 62 rows, 0 gate-vs-third verdict mismatches, all
  third_pair identical; fixed audit 62 done = 61 PASS + 1
  known-limit FAIL (436506 A30-result-vs-gate 0 vs 2, 60M
  category, 145020/436506 precedent, manually verified in the
  0830z/0915z sessions); k18cal END PASS 19:26:16Z (gate
  2,794,769 node-exact, third 3,206,199 / ttOv 66,792 clean).
- Final verdict distribution (adoption-pending scratch, NOT
  consumed): 61 LOSS(2) (56 @15M standard + 4 @30M battery
  {419442, 435967, 436472, 436475} + 436506 resolved @60M supp)
  + 323428 INDET-at-30M battery-exhausted terminal (60M lane
  candidate); WIN 0.
- Epistemic state: 62/62 done, battery CLOSED. 11x11 empty
  board **UNKNOWN** (unchanged); verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's alone.
