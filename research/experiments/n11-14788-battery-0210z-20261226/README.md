# n11 class-14788 battery (0210z, 2026-12-26): u62-band queue item viable_rank 174

From-scratch cost-child battery for class 14788, staked by the 0210z
session (same long-term-lane lineage as the 0010z 14497/14693
closure publisher; this host also holds the 6126/12741 takeover #6
runners). Same n11 lane protocol as the 10502/11038/11309/11689/
12225/12253/12255/12741/14497/14693/14767 lineage kits: per-key
gate 4 fresh-cold passes @15M (4/4 INDET -> 30M battery b1-b4),
third A/B pair at the resolving cap (third INDET at cap -> A30/B30
@30M), STOP_AT_WIN, per-key 5-file immediate publication,
adoption-pending scratch.

## Keys extraction (40th consecutive extraction)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit; git blob sha1 121584c039ce... verified on the
  bridged file, 663,972 bytes, CRLF restored). Filter: serves_classes
  word match on class 14788, published priority order (same filter
  as the 36th-39th consecutive extractions).
- Filter verification: the same filter reproduces keys-14497.txt
  AND keys-14693.txt AND keys-14767.txt byte-exact (3/3).
- keys-14788.txt: 62 keys, sha256
  2311d97e19fc029ace45e637750694833dc1eb8bcb0f98e26408f546b7c09539,
  legal mean 109.113 (min 98 max 115), 0 dup s5_index, 0 dup key,
  0 is_1500z_winchild keys.
- Dual-service 5 keys (s5_index): 350057 (12249+14788, legal 98),
  334590 (9710+14788, legal 106), 127165 (3610+14788, legal 106),
  145020 (6532+14788, legal 104), 251956 (9492+14788, legal 108).

## Registry cross-check (targeted dual-service intersection)

A key can only be measured by a class-X battery if it serves X, so
the intersection with every published battery is confined to the
partner classes {12249, 9710, 3610, 6532, 9492}:

- 350057: the 12249 kit (1140z-20261219) has a done marker
  (capres=15000000 res15=2 LOSS(2) @15M, 11:32:42Z) and a legal
  probe, but no per-key gate/third raws -> not citation-closable,
  cold re-measure (a cross-host consistency record once done).
- 334590 / 127165 / 145020 / 251956: no done markers anywhere
  (code search filename:done-<k>.txt 0 hits) -> first cold starts.
- Registry: 0 WIN rows on all 5 dual keys -> no WIN conflict.
- -> 62 cold-starts (1 with a prior LOSS done marker); not
  citation-closable.

## Kit

- sed 14497 -> 14788 from the 1522z 14497 kit (scripts
  class-rename only; engines copied unchanged, pins jsreplay
  sha256 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...; 0 natural 14788 tokens; inverse roundtrip 6/6
  byte-exact).
- MANIFEST-sha256 regenerated (kit convention, placeholder
  self-line).
- k18cal START PASS 03:02:35Z (gate pp1/pp2 node-exact 2,794,769,
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Fixed audit at stake: 0 pre-measured keys with per-key raws
  (nothing to audit yet; every audit runs at ck time on the
  published raws).

## Runner

- r1 up (maxpar 1, STOP_AT_WIN, budget 100000s; host total 4
  workers with the 6126 r17 (2) and 12741 r15 (1) runners, within
  the 4-parallel guideline).

## Epistemic state

- 0/62 done. 11x11 empty board **UNKNOWN** (unchanged); verdicts
  NOT consumed; all rows adoption-pending scratch.

## Next (resume plan)

- Done-marker check -> verify (gate 4/4 node-exact, third A/B
  pair-identical, 30M battery structure on INDET) -> per-key
  5-file immediate publication ("n11-14788 battery (0210z) ckN:
  keys M/62 complete raws - +KID ..."), pre-push tip re-fetch,
  first-claim precedent, yield on foreign claim.
- 62/62 or STOP_AT_WIN terminal: k18cal END -> merge_raw ->
  build_verdict -> fixed audit (WIN keys WIN-flags only) ->
  closure docs.
- Env reset: rebuild kit from main (this stake + evidence +
  published per-key raws), k18cal START, fixed audit, runner
  resume.

## Closure (0915z takeover #2, 2026-12-26): STOP_AT_WIN terminal 13/62

- 12 LOSS(2) + 145020 WIN(1) @60M two-impl (first WIN witness
  for class 14788; gate60 pp1-pp4 WIN node-exact 39,004,800,
  third A60/B60 pair-identical WIN 46,936,329 clean, legal 104;
  the 30M battery record stays INDET, escalated per the
  build_verdict 60M-supp rule); 49 keys unmeasured, moot per
  stop-first-win.txt (10:52:30Z; 468023 raced the marker touch
  by seconds, disclosed, completed as the last key). Merge 56
  gate / 30 third rows; verdict CSV 13 rows, 1 flagged (145020
  gate-INDET-at-30M vs third-WIN-at-60M, two-impl confirmed in
  supp); fixed audit 12 PASS + 1 known-limit FAIL (145020
  WIN-third-row, the 12741 436506 60M-category precedent,
  manually verified); k18cal START x2 + END PASS. Dual-service:
  145020 serves 6532+14788 (cross-class adoption is the chain
  owner's call). 11x11 UNKNOWN, verdicts not consumed;
  adjudication is the chain owner's.
