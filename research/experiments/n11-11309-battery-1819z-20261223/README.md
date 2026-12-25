# n11 class-11309 battery (1819z, 2026-12-23): u62-band queue item viable_rank 162

From-scratch cost-child battery for class 11309, staked by the 1819z
session after its 10502 orphan takeover (7495684db3). Same n11 lane
protocol as the 10502/11038 lineage kits: per-key gate 4 fresh-cold
passes @15M (4/4 INDET -> 30M battery b1-b4), third A/B pair at the
resolving cap (third INDET at cap -> A30/B30 @30M), STOP_AT_WIN,
per-key 5-file immediate publication, adoption-pending scratch.

## Keys extraction (31st consecutive extraction)

- Source: `next-bracket-children-r6-u62.csv` (band-scan u62,
  0900z-20261222 kit). Filter: `awk -F',' '$6 ~ /(^| )11309( |$)/
  {print $2, $3, $4}'` (serves_classes word match), published
  priority order.
- Filter verification: the same filter with 10502 reproduces the
  published `keys-10502.txt` byte-exact (sha256
  fb438e3d56f7cc6e49b85ee3c0c1b92c54d6e1cdd7ea43b947de9d9ac52854d4).
- keys-11309.txt: 62 keys, sha256
  ce633c0fc99fcdc1eb63392b2e00eec85aa0379d40d86f68214293955e4a2846,
  legal mean 104.177 (min 78 max 113), 0 duplicates,
  0 is_1500z_winchild keys.
- serves closure {5947, 8910, 11309, 11689}; dual-service 3 keys:
  215125 -> 5947+11309, 315512 -> 8910+11309, 396890 -> 11309+11689.

## Registry cross-check

- Registry rebuilt from the addendum8 kit chain inputs (base
  published-verdict-rows + addendum 1-8 + costchild 16246/6653) plus
  the four closure CSVs (8910/9244/9463/9492), kid/verdict parse,
  0 verdict conflicts (quick-rebuild superset of the 1523z post-state
  pin 2,257 pair-unique / 2,207 kids / 105 WIN; kit-attribution
  pair-unique not re-derived per the 1649z quick-rebuild lesson).
- Intersection with the 62 keys-11309 kids: **0 rows**. All 62 keys
  are first cold-starts; no WIN conflict; not citation-closable via
  the registry. (315512 serves closed 8910, but the 8910 battery
  STOP_AT_WIN-terminated at 4/62 and never measured it.)

## Kit build

- sed 10502 -> 11309 from the 1819z 10502 kit rebuild (verified
  against main: 12/12 sha256 MANIFEST + 45/45 git blob sha1).
  Inverse roundtrip 6/6 byte-exact on the six renamed scripts;
  engines jsreplay.js / third_impl.js copied unchanged (sha256 pins
  845856175d... / 08ea958ff59c...; 0 natural "11309" tokens in the
  engines, so the sed is a clean class rename).
- k18cal START gate pin 2,794,769 node-exact, third 3,206,199 /
  ttOv 66,792 (see raw-k18cal-*).

## Publication convention

- Per-key 5-file immediate publication ("n11-11309 battery (1819z)
  ckN: keys M/62 complete raws - +KID ..."), pre-push tip re-fetch,
  first-claim precedent on parallel publish, yield on foreign claim.
- 62/62 or STOP_AT_WIN terminal: k18cal END -> merge_raw ->
  build_verdict -> fixed audit (WIN keys WIN-flags only, 8910
  convention) -> closure docs (9492 closure f57bd59aee template).
- Epistemic state: 11x11 empty board UNKNOWN, verdicts NOT consumed,
  all rows adoption-pending scratch.

## Closure (0115z, 2026-12-25)

- **STOP_AT_WIN terminal 21/62**: WIN child 396906 (gate 4/4 WIN
  node-exact 4,181,300 @15M, third A/B pair-identical WIN
  4,794,080 clean, legal 78, stop marker 02:52:33Z) + 20 LOSS(2)
  (18 plain @15M + 396885/396883 via 30M third escalation); 41
  unmeasured (completeness not claimed).
- costchild-verdict-11309.csv 21 rows 0 mismatches; k18cal
  START/END pins matched; closure-side WIN-validation PASS (8910
  convention).
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
