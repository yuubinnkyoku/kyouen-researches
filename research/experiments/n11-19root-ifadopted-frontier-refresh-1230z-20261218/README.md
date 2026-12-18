# n11 19-root frontier ifadopted refresh 1230z: first ledger-conditional projection since 11-22 -- 3,015 decisive keys conflict-free (A5), 3,224 ledger rows geometrically attributed (X5), 4 classes within 1-2 measurements of free (11779 / 19299 / 20417 / 23482), root16 free 10 -> 14 (long-lane, 2026-12-18)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** The 1015z ledger rows are used here
  only as a CONDITIONAL source (`ifadopted`). WIN/LOSS adjudication is
  chain-owner only; adoption remains pending.
- `verdict`/`third_verdict` values (1/2/0) are **per-row df-pn engine
  results at a cap**, NOT board verdicts. `free_now` /
  `excluded_now` under `ifadopted` are **projections**, not
  adjudicated facts.
- **No new measurements.** Joins/projection only. check.py / build.py
  NOT run against a full repo checkout (graph rebuilt from the
  published build script instead; see Method). PC unreachable
  (scheduled task): no mount, no bank.
- All 19 central-reply two-stone roots remain UNKNOWN.

## What this is

The 19-root central-reply frontier (19 unresolved first moves x 60
central replies -> two-stone roots {first, 60}, each with 119 third
moves whose options are S4 classes) was last recomputed on 2026-11-22
(`n11-central-reply-19root-frontier-refresh-20261122`). Since then the
public verdict ledger grew to 3,224 rows / INDET 0 (1015z refresh,
ledger sha256 `47ae3ad9...`) but the frontier was never recomputed.
This kit is that recomputation, in three variants:

- **baseline** = merged exact-S5 cache (20261121, `4fee9d5e...`) +
  update8 receipts, fail-closed. Reproduction of the 11-22 numbers.
- **ifadopted** = baseline + ALL 3,015 decisive ledger keys adopted.
- **ifadopted2** = baseline + only the 2,375 two_impl ledger keys
  (the subset with two independent implementations).

## Method

`scripts/ifadopted_frontier_refresh.py` (deterministic; all 10 input
sha256 pins asserted in-script, A0). The dependency graph was NOT
trusted from local state: it was rebuilt from the published build
script (`build_dependency_graph.py` + Board `independent.py`
`954d3a10...`) by `scripts/run_build_capped.py`, which caps the Board
`lru_cache`es (canonical/legal/completion 100k, children 4k). The
published Board uses unbounded caches; on this 1 GiB cgroup host those
are killed (SIGKILL 137, reproduced twice). All capped methods wrap
PURE functions of `(self, mask)`, so capping changes memory/speed
only, never results (same deviation class as the 92nd host's 200k
cap). Rebuild verification:

- rebuilt `dependency-summary.json` is **byte-identical** to the
  published one; the rebuilt `.gz` differs from the published blob by
  3 bytes (zlib version difference, `16,001,315` vs `16,001,318`);
  all downstream consumed fields verified equal.
- **X1**: the 11-22 `refresh-summary.json` (free_now 32 /
  excluded_now 23 / unknown 34,504 / joint greedy 34,603 / worklist
  65,290) reproduces **exactly** from the rebuilt graph (graph sha
  pin excepted); `per-root-coverage.csv` / `closure-classes.csv`
  match the published blobs modulo CRLF/LF.
- **X2**: 813 published closure masks re-checked against the rebuilt
  graph, 0 mismatches.

Ledger handling: all 3,224 ledger rows are keyed by canonical S5 key;
**A5** verifies every one of the 3,015 decisive keys lies inside the
graph S5 universe (962,525 masks) and has **0 WIN/LOSS conflicts**
against the merged cache + update8 receipts; **X5** regenerates every
row's board from its key and verifies it is a legal child of its
claimed serving class (3,224/3,224, noncanonical 0).

## Results (projection, not adjudication)

| variant | free_now | excluded_now | unknown | worklist | joint greedy |
|---|---:|---:|---:|---:|---:|
| baseline (== 11-22) | 32 | 23 | 34,504 | 65,290 | 34,603 |
| ifadopted (3,015 keys) | **35** | 1,403 | 33,121 | 60,134 | **32,733** |
| ifadopted2 (2,375 keys) | 34 | 1,186 | 33,339 | 61,055 | 32,908 |

- 3 newly free classes under ifadopted: **1016, 10237, 10968** (all
  board-verified; 1016 is free under ifadopted but NOT under
  ifadopted2 -- its closure depends on a non-two_impl row).
- 1,380 classes newly excluded (a ledger WIN child); frozen update8
  requirement: remaining 31,859 -> **30,422** (resolved 857,
  win_hit groups 99).
- Per-root free gains (of 119 thirds): root13 6->8, root14 6->8,
  root15 5->6, **root16 10->14**; all other roots unchanged.
- Board verification: 35/35 free candidates verified by Board
  regeneration (rejected 0).

### The 4 classes within 1-2 measurements of free (coordinator input)

Under ifadopted, four still-unknown classes have almost no unknown
cost children left (`output/closure-candidates-viable-ifadopted.csv`
head; baseline -> ifadopted unknown counts):

| class | serves root(s) | unknown children |
|---|---|---|
| 11779 | 16 | 60 -> **1** |
| 19299 | 37 | 59 -> **1** |
| 20417 | 37 | 59 -> **1** |
| 23482 | 26 | 55 -> **2** |

Each needs only 1-2 further LOSS child measurements (conditional on
ledger adoption) to become free. The next viable candidate after
these sits at 48 unknown children -- a sharp cliff.

**X4 cross-check vs class-health (disclosure).** All four are
`all_loss_full` in the 1015z class-health (every worklist row
measured LOSS), yet the graph still sees 1-2 unknown children. This
is a **coverage gap, not a conflict**: the class worklists were built
against a cache source newer than the 20261121 merged cache, and the
children excluded from those worklists as "already known" are absent
from every fail-closed public source used here (merged cache +
receipts + ledger). Counts are geometrically consistent (e.g. 11779:
graph 60 cost children vs 59 worklist rows; 23482: 55 vs 53). To
certify these classes free, the missing children must be either
re-covered from that source or re-measured. The remaining 3 of the 7
`all_loss_full` classes (1016, 10237, 10968) are already free_now
here. X4 total: 785/789 consistent, the 4 rows flagged
`consistent=False` in `output/ledger-class-xcheck.csv`.

### Addendum: the 5 residual children identified (same session)

`scripts/extract_residual_children.py` (same pins, same fail-closed
logic) extracts the exact residual children; all 5 are confirmed
absent from the merged cache, update8 receipts AND the ledger
decisive set (machine-checked), and are published in
`output/residual-children-nearfree.csv`:

| class | serves (first, third) | child s5_index | canonical key |
|---|---|---:|---|
| 11779 | (16, 69) | 93823 | `1297036830121656320:131073` |
| 19299 | (37, 30) | 645317 | `1153062242096250880:67633152` |
| 20417 | (37, 80) | 671129 | `1155173373140013056:131072` |
| 23482 | (26, 40) | 550446 | `1153203048571469824:16` |
| 23482 | (26, 40) | 744767 | `1152921573611536384:16` |

Each is a single S5 position: 5 direct df-pn measurements (or recovery
of the missing cache source) close all four classes under the
ifadopted projection.

### Addendum-2: residual children are outside the completed lanes (verified)

`scripts/check_residual_against_lanes.py` checks the 5 keys against
the published completed-lane rows of their classes (staged in
`input-lane-check/` from public main): the 11779/19299/20417
results-gate CSVs and the 23482 probe-worklist extract. Result
(`output/residual-children-lane-check.csv`, all PASS):

- lane row counts equal the class-health rows_total exactly
  (59 / 58 / 58 / 53);
- **none of the 5 residual keys appears in any lane row.**

So the residual children were never part of the completed lanes: a
census-lane rerun cannot close them. Closing the 4 classes requires
directly measuring the 5 published keys (or recovering the missing
cache source that excluded them from the worklists).

### Ranked closure table composition (public-algorithm disclosure)

`output/closure-classes-ifadopted.csv` ranks the best class per
third-move group as the published 11-22 algorithm does; that
algorithm does not filter by status, so **131 of its 769 rows are
`excluded_now`** (a WIN child is proven), which can never serve as a
LOSS certificate. This is inherited from the published algorithm
(baseline: 23 such rows). For coordinator use this kit adds
`output/closure-candidates-viable-ifadopted.csv`: the same ranking
restricted to the **638 still-unknown** classes, re-ranked
(`viable_rank` 1..638).

## Audits (13/13 PASS, `output/audit-log.txt`)

A0 input pins 10/10; A1 Board cache-cap purity; A2 graph counts
(s5 universe 962,525 / S4 classes 34,949 / exact cache rows 5,851);
X2 published closure masks 813/813; A3 merged cache 5,857 rows
fail-closed; A4 ledger parse (rows 3,224, decisive 3,015, two_impl
2,375, dup disagreements 0); A5 ledger conflicts 0; A5b two_impl
universe 0 out; X1 baseline reproduction exact; X3 variant
monotonicity (free 32 <= 34 <= 35, newly free 3, newly excluded
1,380); A6 class-health rows 789; X5 ledger row attribution
3,224/3,224; X4 class-health consistency 785/789 (4 disclosed above).

## Outputs

- `output/ifadopted-summary.json` -- all variants, deltas, pins
- `output/per-root-coverage-ifadopted.csv` -- 19 roots x
  free/uncovered per variant
- `output/closure-classes-ifadopted.csv` -- published-algorithm
  ranking (769 rows, includes 131 excluded_now; disclosure above)
- `output/closure-candidates-viable-ifadopted.csv` -- viable-only
  ranking (638 rows; head = the 4 near-free classes)
- `output/class-delta-ifadopted.csv` -- 1,383 changed classes
  (3 newly free, 1,380 newly excluded)
- `output/ledger-class-xcheck.csv` -- 789-class ledger-vs-graph
  cross-check (4 `False` rows = the coverage-gap classes)
- `output/residual-children-nearfree.csv` -- the 5 residual child
  keys of the 4 near-free classes (addendum)
- `output/residual-children-lane-check.csv` -- lane-row absence check
  for the 5 keys (addendum-2; inputs in `input-lane-check/`)
- `output/audit-log.txt` -- 13 audit lines

CSVs are published with LF endings (csv.writer CRLF normalized).

## Reproduce

```sh
# stage pinned inputs (sha256s asserted in-script):
#   dependency-graph.json.gz (published blob ceffec65...; or rebuild,
#     see below), merged cache 4fee9d5e..., update8 receipts,
#   1015z ledger 47ae3ad9... + class-health b006b196...,
#   independent.py 954d3a10..., s5_evidence_policy.py 78655e94...
python3 scripts/ifadopted_frontier_refresh.py   # writes output/, asserts pins
# graph rebuild instead of trusting the blob:
python3 scripts/run_build_capped.py <graph_out> <summary_out> <rss_log>
```

## Sources (public main only)

The 10 pinned inputs of `ifadopted-summary.json` `pins`: the 11-22
frontier refresh kit outputs (reproduction basis), the 1015z public
verdict ledger refresh kit outputs, the 20261121 merged cache, the
update8 plan receipts, the published Board and evidence-policy
scripts, and the published dependency graph
(`research/experiments/n11-joint-s5-proof-planning-20261012/output/dependency-graph.json.gz`,
sha256 `ceffec65...`, unchanged on main since 2026-11-22 -- note the
2026-12-18 1200z plan-align kit stages a byte-different copy
(`54f9c364...`); logical equality of the two copies is not verified
here).

Verdicts are NOT consumed; every number is a coverage/structure
projection. The 11x11 empty board and all 19 central-reply roots
remain UNKNOWN.
