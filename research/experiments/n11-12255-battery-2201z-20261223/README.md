# n11 class-12255 battery (2201z, 2026-12-23): u62-band queue item viable_rank 167

From-scratch cost-child battery for class 12255, staked by the 2201z
session (same long-term lane lineage as the 1936z 12253 stake; this
session closed 12253 with the STOP_AT_WIN terminal 84c94bf0 and moved
to the next unclaimed queue item). Same n11 lane protocol as the
10502/11038/11309/11689/12225/12253 lineage kits: per-key gate 4
fresh-cold passes @15M (4/4 INDET -> 30M battery b1-b4), third A/B
pair at the resolving cap (third INDET at cap -> A30/B30 @30M),
STOP_AT_WIN, per-key 5-file immediate publication, adoption-pending
scratch.

## Keys extraction (35th consecutive extraction)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit; git blob sha1 121584c039ce... verified on the
  bridged file, 663,972 bytes). Filter: `awk -F',' '$6 ~
  /(^| )12255( |$)/ {print $2, $3, $4}'` (serves_classes word
  match), published priority order.
- Filter verification: the same filter reproduces keys-9609.txt
  (sha256 56720a70...) AND keys-12225.txt (sha256 69dae591...) AND
  keys-12253.txt (sha256 6fe22bdb...) byte-exact.
- keys-12255.txt: 62 keys, sha256
  e20dcd6cc771854b0ccf072c59fbf8be5b6cf349181b7cebb3c7d8fefafca9ad,
  legal mean 108.984 (min 100 max 115), 0 duplicates,
  0 is_1500z_winchild keys.
- Dual-service 5 keys (s5_index): 343776 (9906+12255, legal 100),
  245141 (6961+12255, legal 106), 137775 (3822+12255, legal 106),
  168564 (6538+12255, legal 108), 274316 (9498+12255, legal 108).

## Registry cross-check (targeted dual-service intersection)

A key can only be measured by a class-X battery if it serves X, so
the intersection with every published battery is confined to the
partner classes {9906, 6961, 3822, 6538, 9498}:

- 168564: 6538 kit (0247z-20261223) done/gate/third/legal per-key
  raws published (LOSS(2) @15M, gate 4/4 node-exact, third A/B
  pair-identical clean, legal 108, done 11:00:59Z) -> reused
  byte-exact (4-file set; the 6538 kit publishes no slice logs;
  git blob sha1 verified).
- 274316: 9498 kit (1400z-20261223, 2128z takeover active)
  done/gate/third/legal/slice per-key raws published (LOSS(2)
  @15M, done 16:30:10Z) -> reused byte-exact (5-file set, git
  blob sha1 verified). The 9498 battery is active; a future
  re-measure of this key by 9498 would be a cross-host
  consistency record, not a conflict.
- 343776: 9906 kit (0410z-20261221, CLOSED 59/59 all LOSS(2) by
  the 0750z takeover) measured 343776 in the ck4 batch publish
  (LOSS(2) @15M, gate pp1-pp4 node-exact 4,860,384, third A/B
  pair-identical 5,678,266 clean, legal 100, done 04:52:36Z). The
  kit has a known per-key published-raw gap for this key (only
  done/legal per-key files exist; the measurement rows live in
  the published aggregate raw-gate-passes.txt / raw-third.txt).
  -> gate-343776.txt / third-343776.txt are reconstructed by
  byte-exact row extraction from the published 9906 aggregate
  raws (pure concatenation inverse; the merge convention makes
  the aggregate rows identical to the per-key file contents);
  done/legal reused byte-exact.
- 245141: the 6961 kit (1320z-20261222) has no output raws for
  245141 (its published keys are 229564/239977/245147/245110...,
  not 245141) -> cold start.
- 137775: the 3822 kit (1150z-20261222) has no output raws for
  137775 -> cold start.
- -> 3 pre-measured (reused published raws, one via aggregate row
  extraction) + 59 first cold-starts; no WIN conflict; not
  citation-closable beyond the reused raws.

## Kit

- sed 12253 -> 12255 from the 2201z 12253 kit closure state
  (scripts class-rename only; engines copied unchanged, pins
  845856175d... / 08ea958ff59c...; 0 natural 12255 tokens).
- MANIFEST-sha256 regenerated (12/12 + placeholder self-line, kit
  convention).
- k18cal START PASS (gate pp1/pp2 node-exact 2,794,769, third
  3,206,199 / ttOverwrites 66,792 clean).
- Fixed audit 3/3 PASS on the pre-measured keys (168564, 274316,
  343776, all LOSS(2), node counts match the published raws).

## Runner

- r1 up (maxpar 2, STOP_AT_WIN, budget 100000s; first keys after
  the three pre-measured done markers). Host total 2 workers,
  within the 4-parallel guideline.

## Epistemic state

- 3/62 done (all pre-measured reuse, LOSS(2), WIN child 0).
  11x11 empty board **UNKNOWN** (unchanged); verdicts NOT consumed;
  all rows adoption-pending scratch.

## Next (resume plan)

- Done-marker check -> verify (gate 4/4 node-exact, third A/B
  pair-identical, 30M battery structure on INDET) -> per-key
  5-file immediate publication ("n11-12255 battery (2201z) ckN:
  keys M/62 complete raws - +KID ..."), pre-push tip re-fetch,
  first-claim precedent, yield on foreign claim.
- 62/62 or STOP_AT_WIN terminal: k18cal END -> merge_raw ->
  build_verdict -> fixed audit (WIN keys WIN-flags only) ->
  closure docs (12253 closure 84c94bf0 template).
- Env reset: rebuild kit from main (this stake + published per-key
  raws), k18cal START, fixed audit, runner resume.

## Closure (0600z, 2026-12-25)

- 62/62 keys done, all LOSS(2) @15M, 0 WIN rows, no STOP_AT_WIN
  terminal: full-LOSS closure (contrast the 12253 STOP_AT_WIN
  terminal 8/62, closure 84c94bf0).
- k18cal END PASS (pins matched). merge_raw: 248 gate rows /
  128 third rows. build_verdict: 62 rows, all verdict=2,
  third_verdict=2, third_pair=identical, 0 mismatch; 328647 and
  385583 third escalated 15M -> 30M (INDET -> LOSS(2)). Fixed
  audit 62/62 PASS, REMAINING 0.
- Closure data on main (fetch-back git blob sha1 verified):
  output/raw/raw-gate-passes.txt (992 lines / 87,683 bytes, 62
  keys in keys-12255.txt priority order), output/raw/
  raw-third.txt (128 lines / 17,851 bytes), output/
  costchild-verdict-12255.csv (63 lines / 5,178 bytes, CRLF),
  output/raw/raw-k18cal-gate.txt (88 -> 104 lines),
  output/raw/raw-k18cal-third.txt (11 -> 13 lines).
- 11x11 empty board **UNKNOWN** (unchanged); verdicts NOT
  consumed; all rows adoption-pending scratch.
