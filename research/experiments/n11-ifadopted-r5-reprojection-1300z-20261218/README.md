# n11 ifadopted r5 re-projection 1300z: the 5 residual-children LOSS keys close the 4 near-free classes under projection -- ifadopted free 35 -> 39 (board-verified), worklist 60,134 -> 60,125, viable ranking 638 -> 634 with new head 20421@47, 1230z headline reproduced field-exact (X1b), viable table reproduced 638/638 (X7) (long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The 1015z ledger rows and the 1300z
  residual-children verdicts are used here only as CONDITIONAL sources
  (`ifadopted*`). WIN/LOSS adjudication is chain-owner only; adoption
  remains pending for both.
- `verdict`/`third_verdict` values (1/2/0) are **per-row df-pn engine
  results at a cap**, NOT board verdicts. `free_now` / `excluded_now`
  under any `ifadopted*` variant are **projections**, not adjudicated
  facts.
- **No new measurements.** Joins/projection only. check.py / build.py
  NOT run against a full repo checkout (graph rebuilt from the
  published build script instead; see Method). PC unreachable
  (scheduled task): no mount, no bank.
- All 19 central-reply two-stone roots remain UNKNOWN.

## What this is

The 1230z kit (`n11-19root-ifadopted-frontier-refresh-1230z-20261218`)
projected the 19-root frontier under ledger adoption and identified 4
near-free classes (11779 / 19299 / 20417 / 23482) whose entire unknown
cost boundary was 5 S5 keys. The 1300z measurement kit
(`n11-residual-children-5key-measurement-1300z-20261218`) then measured
exactly those 5 keys: all LOSS(2) at cap 15M, gate==third node-exact,
pair-identical, audit 44/44. This kit folds those 5 verdicts into the
projection as a new variant layer:

- **baseline** = merged exact-S5 cache (20261121, `4fee9d5e...`) +
  update8 receipts, fail-closed. Reproduction of the 11-22 numbers.
- **ifadopted** = baseline + ALL 3,015 decisive ledger keys adopted.
- **ifadopted2** = baseline + only the 2,375 two_impl ledger keys.
- **ifadopted_r5** = ifadopted + the 5 residual-children LOSS keys.
- **ifadopted2_r5** = ifadopted2 + the same 5 keys.

ifadopted / ifadopted2 must reproduce the published 1230z headline
(X1b); ifadopted_r5 / ifadopted2_r5 are the new projections.

## Method

`scripts/ifadopted_frontier_refresh_r5.py` (deterministic; 14 input
sha256 pins asserted in-script, A0). Same frozen-geometry discipline as
1230z: every `free_now` class is re-verified by regenerating its FULL
canonical S5 child boundary with the independent Board and checking
every child is an exact LOSS in the variant's verdict source.

The dependency graph was rebuilt from the published build script, not
trusted from local state. This host kills background processes between
tool calls (three nohup attempts died mid-run), so the monolithic
`run_build_capped.py` route was replaced by
`scripts/resumable_build_graph.py`: it imports the published
`build_dependency_graph.py` UNMODIFIED (selected_roots ->
canonical_pair -> build_root) and checkpoints the accumulated builder
state after each completed root, with a wall-clock budget for foreground
slicing. Per-root results are pure functions of the pinned inputs, so
slicing changes wall-clock only, never results. The rebuild completed
in a single 52 s slice; Board lru_caches capped exactly as before
(canonical/legal/completion 100k, children 4k; pure functions of
`(self, mask)`).

Rebuild verification:

- rebuilt `dependency-summary.json`: every field equal to the
  published one except the self-referential `graph_bytes_gzip`
  (16,001,315 vs 16,001,318 -- the same 3-byte zlib framing
  difference the 1230z rebuild disclosed; rebuilt gz sha256
  `4ac8b6bc...`, recorded in the summary pins).
- **X2**: all 813 published closure-class masks match the rebuilt
  graph at the same class index.
- **X1**: the 11-22 refresh headline reproduced exactly (free_now 32 /
  excluded_now 23 / unknown 34,504 / joint greedy 34,603 / worklist
  65,290).
- **X1b**: the 1230z ifadopted/ifadopted2 headline reproduced exactly
  (free 35/34, excluded_now 1,403/1,186, unknown 33,121/33,339,
  worklist 60,134/61,055, joint greedy 32,733/32,908, board_verified
  35/34, closure classes 769/783, and all per-root free/uncovered/
  greedy vectors).
- **X7**: the published 1230z viable ranking reproduced field-exact,
  638/638 rows, 0 mismatches.

Residual-children ingestion audits (new):

- **A7**: 5/5 rows decisive, all LOSS(2), cap 15M, third_verdict ==
  verdict, third_pair == identical.
- **A8**: all 5 keys in the S5 cost universe at their recorded
  s5_index, canonical-safe, and WIN/LOSS-conflict-free against the
  merged cache, update8 receipts and the 1015z ledger (0 conflicts;
  they were unknown in every prior source).
- **A9**: independent Board re-derivation of the 1230z nearfree
  attribution -- each key is regenerated as a canonical child of its
  recorded class (11779 / 19299 / 20417 / 23482), and the nearfree
  "unknown in all prior sources" flags were re-checked against the
  actual sources.

Variant discipline:

- **X3**: monotonicity base(32) <= ifadopted(35) <= ifadopted_r5(39)
  and ifadopted2(34) <= ifadopted2_r5(38) board-verified free sets.
- **X6**: the newly board-verified free set of ifadopted_r5 over
  ifadopted is exactly [11779, 19299, 20417, 23482].
- **X4/X5**: ledger class-health cross-check 785/789 consistent and
  all 3,224 ledger rows geometrically attributed (same disclosed
  4 mismatches as 1230z; see that kit's ledger-class-xcheck.csv).

## Results (all PROJECTIONS, adoption-pending)

ifadopted -> ifadopted_r5:

- board-verified free classes **35 -> 39** (exactly the 4 near-free
  classes; class-delta-ifadopted-r5.csv: unknown 1/1/1/2 -> 0).
- free thirds per root: root37 4 -> 9 (+5), root36 4 -> 8 (+4),
  root16 14 -> 16 (+2), root24 8 -> 10 (+2), root26 7 -> 8 (+1);
  all other roots unchanged (+14 thirds total).
- worklist 60,134 -> 60,125; joint greedy 32,733 (unchanged);
  closure classes 769 -> 765; unknown classes 33,121 -> 33,117.
- viable ranking 638 -> 634 rows; new head **20421@47** (was 49: two
  of the 5 keys also served it), then 16757@48, 23963@48, 16371@49
  (was 50), 30345@50, 10324@51, 12264@51, 5473@51, 23101@52.
- 8816 (the census-cross next candidate) drops 56 -> 55, viable rank
  21 -> 17.

ifadopted2 -> ifadopted2_r5: free 34 -> 38, worklist 61,055 ->
61,046, closure classes 783 -> 779, joint greedy 32,908 -> 32,909
(+1; greedy re-selection after the free-set change, disclosed as-is),
unknown 33,339 -> 33,335.

## Outputs

- `output/ifadopted-summary.json` -- all 5 variants, deltas, pins,
  residual5 inputs, audit-relevant counts.
- `output/per-root-coverage-ifadopted.csv` -- per-root free /
  uncovered / greedy for all 5 variants.
- `output/closure-classes-ifadopted-r5.csv` -- ranked closure
  classes under ifadopted_r5 (765 rows).
- `output/closure-candidates-viable-ifadopted-r5.csv` -- still-unknown
  viable ranking under ifadopted_r5 (634 rows).
- `output/class-delta-ifadopted-r5.csv` -- the 4 classes flipped free.
- `output/closure-classes-ifadopted.csv`, `class-delta-ifadopted.csv`,
  `ledger-class-xcheck.csv` -- regenerated 1230z reproductions
  (byproducts of X1b/X4; content equal to the 1230z kit's published
  versions).
- `output/audit-log.txt` -- 19/19 PASS.

## Reproduction

Inputs are the sha-pinned published artifacts listed in the summary
`pins` (14 files). Rebuild the graph with
`scripts/resumable_build_graph.py` (any number of budgeted slices;
checkpoint pickle stays outside the repo), then run
`scripts/ifadopted_frontier_refresh_r5.py` from a checkout root. All
audits are fail-closed; any drift aborts.

## Addendum (same session): next-bracket key worklist

`scripts/extract_next_bracket_r5.py` (7 sha-pinned inputs, audits
A0-A6 in `output/audit-log-next-bracket.txt`, 7/7 PASS) enumerates the
unknown cost children of every still-unknown viable class under
ifadopted_r5 with unknown <= 56, as canonical S5 keys, deduplicated
across classes and ranked by cross-class coverage:

- bracket: **32 classes** (unknown 47-56), head 20421@47, 16757@48,
  23963@48, 16371@49, 30345@50, 10324@51, 12264@51, 5473@51, 23101@52.
- **1,712 distinct keys** (1,718 key-class pairs; only 6 keys serve 2
  classes, none serve 3+). Output:
  `output/next-bracket-children-r5-u56.csv` (priority, s5_index, key,
  legal, serves_count, serves_classes), summary:
  `output/next-bracket-summary-r5-u56.json`.
- fail-closed checks: every key re-derived from the graph + all four
  verdict sources (unknown in each), canonical-safe, in-universe at
  its s5_index, not quarantined, and regenerated as a Board child of
  every class it serves (1,718/1,718 pairs, 0 misses).
- **Strategic reading**: the near-free well is dry. After the 1300z
  5-key measurement, the cheapest remaining class closure costs ~47
  measurements of ~92-legal positions (mean legal 91.6 across the
  bracket; the 5 measured keys had 74-84). Projection-level free-class
  gains now cost ~50 exact S5 verdicts each, so further frontier
  movement needs either sustained measurement volume, structural
  solver gains, or chain-owner adoption of the pending sources.
