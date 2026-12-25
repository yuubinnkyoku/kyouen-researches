# n11 class-14204 battery (1125z, 2026-12-25): u62-band queue item viable_rank 170

From-scratch cost-child battery for class 14204, staked by the
1125z session immediately after the 13170 STOP_AT_WIN terminal
closure (same lineage). Other lineages untouched: 6126/9496 by
the 1030z host, 10583/10502 by the 0950z host; 12741 was taken
over by this lineage (orphan, 95 min silence) and runs on this
host. Same n11 lane protocol as the 13170 kit: per-key gate 4
fresh-cold passes @15M (4/4 INDET -> 30M battery b1-b4), third
A/B pair at the resolving cap (third INDET at cap -> A30/B30
@30M), STOP_AT_WIN, per-key 5-file immediate publication,
adoption-pending scratch.

## Keys extraction (38th consecutive extraction)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit; git blob sha1 121584c039ce3b9c59ef7c7f2942ebcf45587347
  verified on the bridged file, 663,972 bytes). Filter: `awk
  -F',' '$6 ~ /(^| )14204( |$)/ {print $2, $3, $4}'`
  (serves_classes word match), published priority order.
- Filter verification: the same filter reproduces keys-12741
  (0830z kit pin a55df131...) AND keys-13170 (1125z kit pin
  45728c74...) byte-exact on the same bridged CSV.
- keys-14204.txt: 62 keys, sha256
  d60ac7934b1ee4f0be2aaa8486def399cd03badf04bcc0acd19168205cb0c160,
  legal mean 108.435 (min 88 max 115), 0 duplicates,
  0 is_1500z_winchild keys.
- Dual-service 1 key (s5_index): 199727 (5343+14204, legal 88).

## Registry cross-check (targeted dual-service intersection)

- Dual-service argument confines the intersection to the
  partner class {5343}: the 5343 next-bracket battery (46
  keys) stopped at its first key 199719 WIN(1) (5343 excluded);
  199727 was never measured (no done-199727.txt anywhere on
  main, code search 0 hits) -> cold start.
- -> 0 pre-measured + 62 first cold-starts; no WIN conflict;
  not citation-closable.

## Kit

- sed 13170 -> 14204 from the 1125z 13170 kit closure state
  (scripts class-rename only; engines copied unchanged, pins
  845856175d... / 08ea958ff59c...; 0 natural 14204 tokens;
  inverse roundtrip 6/6 byte-exact).
- MANIFEST-sha256 regenerated (12/12 + placeholder self-line,
  kit convention).
- k18cal START PASS 12:14:37Z (gate pp1/pp2 node-exact
  2,794,769, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean).
- Fixed audit 0/0 PASS (no pre-measured keys).

## Runner

- r1 up (maxpar 2, STOP_AT_WIN, budget 100000s; first keys
  199727 (dual-service 5343+14204, cold) / 484178). Host total
  4 workers (12741 takeover r4 x2 + this battery x2), within
  the 4-parallel guideline.

## Epistemic state

- 0/62 done. 11x11 empty board **UNKNOWN** (unchanged);
  verdicts NOT consumed; all rows adoption-pending scratch.

## Next (resume plan)

- Done-marker check -> verify (gate 4/4 node-exact, third A/B
  pair-identical, 30M battery structure on INDET) -> per-key
  5-file immediate publication ("n11-14204 battery (1125z) ckN:
  keys M/62 complete raws - +KID ..."), pre-push tip re-fetch,
  first-claim precedent, yield on foreign claim.
- 62/62 or STOP_AT_WIN terminal: k18cal END -> merge_raw ->
  build_verdict -> fixed audit (WIN keys WIN-flags only) ->
  closure docs (13170 STOP_AT_WIN closure template).
- Env reset: rebuild kit from main (this stake + published
  per-key raws), k18cal START, fixed audit, runner resume.

## Closure (1125z, 2026-12-25 13:22Z): STOP_AT_WIN terminal

- 4/62 done at terminal: 3 LOSS(2) (484178 @15M gate 4/4
  node-exact 5,484,095 / third A/B pair-identical 6,430,993
  clean; 484379 @15M gate 4/4 node-exact 5,392,194 / third A/B
  pair-identical 6,294,238 clean; 484570 @15M gate 4/4
  node-exact 12,844,705 / third A/B INDET runlimit:cap ->
  A30/B30 @30M pair-identical LOSS 15,236,869 clean, the
  third-escalation pattern) + **199727 WIN(1) @15M** (gate
  pp1-pp4 WIN node-exact 5,800,791, third A/B pair-identical
  WIN 6,797,666 clean, legal 88, dual-service 5343+14204,
  **first WIN witness for class 14204**; for 5343 an
  additional WIN witness - its next-bracket battery already
  stopped at its first key 199719 WIN).
- STOP_FIRST_WIN 199727 12:47:02Z; in-flight 484379/484570
  (launched before the stop marker was visible) ran to
  completion per the in-flight precedent (published ck2);
  runner SLICE_END 13:19:18Z done=4/62, no further launches.
- Env reset ~12:24Z killed runner r1 mid-flight (no done
  markers yet); kit re-bridged 15/15 blob-sha1, k18cal START
  re-PASS 12:33:49Z, runner r2 completed the battery
  (recovery published as 39019357; the deterministic re-run
  re-derived the lost in-flight gate rows exactly).
- k18cal START 12:14:37Z / recovery START 12:33:49Z / END
  13:22:01Z all PASS (gate 2,794,769 node-exact, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- merge_raw: 16 gate rows / 10 third rows in keys-14204.txt
  priority order. build_verdict: 4 rows, 0 gate-vs-third
  mismatches, 0 pair mismatches.
- Fixed audit at closure: 3 PASS + 199727 WIN-flags only
  (WIN-gate-row; WIN-third-row - 8910 closure convention; all
  structural invariants pass: gate 4/4 node-exact per key,
  third A/B pair-identical, legal derived == expected,
  third-escalation structure on 484570).
- **Battery CLOSED (STOP_AT_WIN terminal, 4/62).** 58 keys
  remain unmeasured (moot for this kit per the STOP marker).
- 11x11 empty board **UNKNOWN** (unchanged); verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is chain-owner-only.
