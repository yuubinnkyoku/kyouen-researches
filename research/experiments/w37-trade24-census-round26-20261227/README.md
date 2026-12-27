# trade24-census-round26 — fixed-union a24/a23 exact-cover census (task-117)

Scratch-only round26 deliverable. **No tracked files were edited and no commits
were made.** Everything here is new and under the gitignored
`scratch/trade24-census-round26/` tree (well below 150 MB).

## Headline

**Complete negative on the selected explicit a24 trades and all their fixed
subunions.**  For each of the two explicit partial-spread a=24 trades in tracked
`w37-trades25-20261226/output` (plus the tracked conjugated copy of the first as
a control):

| trade pair | U24 size | lines contained in U24 | U24 partitions (DLX = bitmask) | distinct U24 trades | U23 subunions | solutions per U23 | extra U23 solutions |
|---|---:|---:|---:|---:|---:|---:|---:|
| first (`a24_normalized_hint.json`) | 192 | 48 | **2** (only A24,R24) | 1 (the known a24 trade) | 24 | 1 (only R24\{r}) | **0** |
| second (`a24_second_trade.json`) | 192 | 54 | **2** (only A24,R24) | 1 (the known a24 trade) | 24 | 1 (only R24\{r}) | **0** |
| control `first_conjugated` (`a24_hint_normalized.json`, documented Sp-transvection image of first) | 192 | 48 | **2** (only its A24,R24) | 1 (the tracked pair) | 24 | 1 (only R24\{r}) | **0** |

There is **no extra a24 decomposition**, hence no new a24 trade from these
fixed unions, and **no additional U23 decomposition**, hence **no partial-spread
a23 trade witness** on any of the 72 fixed U23 subunions. `summary.json` has
`alerts: []`, `any_positive_alert: false`.

This is a statement about these fixed unions only, not a global non-existence
proof for a=23 or for other trade supports. It is consistent with the tracked
round25 capstone K3517 (conditional computational minimum a=24).

## Sources located

* First explicit pair: tracked
  `research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json`
  (round7). SHA256 starts `ae5910e087fa483b`.
* Second explicit pair: tracked
  `research/experiments/w37-trades25-20261226/output/a24_second_trade.json`
  (round8). SHA256 starts `b317696a82c713ec`. This is the second explicit
  round8 trade; there is no tracked directory literally named
  `w37-trade-small-round8`. The round8 directories checked were
  `w37-trade-below24-round8-20261226` (its `a24_hint.json` is a read-only copy
  of the first hint; its new object is the a28 general trade) and
  `w37-a24-extension-round8-20261226` (uses the first hint).
* Extra control only: tracked
  `research/experiments/w37-partial-a20-norm-round22-20261227/a24_hint_normalized.json`.
  Its README states it is obtained from the first hint by one symplectic
  transvection (word `[2]`), not a third independent construction. We verified
  it as an a24 pair and ran the same census as a consistency control.

Other derived trade catalogues (e.g. differences among later m4 covers) were
not used as input to this fixed-union census.

Actual line ids used (quotient.geometry(7) ordering):

```
first A: [0,70,90,94,143,154,158,167,169,182,191,231,240,267,287,290,307,312,343,351,371,373,382,390]
first R: [7,13,20,27,34,40,48,50,69,87,150,160,162,172,177,226,269,281,305,314,354,369,372,380]
second A: [0,77,83,94,100,117,122,153,199,234,246,269,280,282,288,300,305,313,346,352,374,379,389,399]
second R: [3,14,15,25,35,40,43,56,72,84,97,118,124,232,272,275,281,294,306,312,351,378,382,387]
```

## Method (short)

1. Geometry: `common.py` is a byte-identical copy of tracked
   `w37-direct-trade-round21-20261227/common.py`
   (SHA256 `12b0eff7…79cf048`); from its scratch location it imports tracked
   `w37-quotient-exact-20261206/quotient.py` and builds canonical
   `geometry(7)`: 400 points, 400 isotropic lines, 8 points/line, 8 lines/point.
2. Verify each input a24 with both `common.verify` and an independent manual
   incidence audit: sizes24/24, distinct ids, disjoint sides, pairwise skew
   each side, equal point incidence, histogram `{0:208, 1:192}`, support192.
3. U24 = points on R24 (= points on A24). Enumerate every geometry line whose
   8-point mask is a subset of U24. Exact cover matrix: columns = 192 points of
   U24, rows = contained lines.
4. Enumerate **all** exact covers with (i) Knuth DLX / Algorithm X and (ii) a
   separate bitmask Algorithm X implementation with no shared search code.
   Require identical solution sets and `status=COMPLETE` (no node/solution/time
   cap hit) from both. Validate each partition's size, disjointness and union.
5. Every unordered pair of distinct partitions gives reduced trade
   `P=B_i\B_j`, `N=B_j\B_i`, of size `24-|B_i∩B_j|`; validate each with the
   manual audit and `common.verify`; count distinct unordered trades and match
   side sets against the tracked explicit pairs.
6. For each `r` in R24, U23 = U24 \ points(r) (184 points). Any line inside U23
   is automatically inside U24; code enumerates contained lines directly from
   geometry and asserts equality with the parent-filtered list. Enumerate all
   exact covers of U23 by 23 contained pairwise-skew lines with both
   enumerators. Compare with known `R24\{r}`. For any extra solution B23,
   report both B23 vs `R24\{r}` and the reduced trade after cancelling common
   lines, with `common.verify` (none exist).

## Aut / graph information

For every U24 trade found, exact incidence invariants were computed: bipartite
intersection graph between the two sides has 24+24 vertices, degree 8 at every
vertex, 192 edges, and exactly one connected component `[24,24]`, hence it is
indecomposable; `common.verify` reports `n2=0` and all gamma degrees 0
(partial-spread type, no point with load 2). This holds for first, second and
the conjugated control.

An optional exact bipartite graph automorphism-order computation using
NetworkX `GraphMatcher` was attempted; it did not finish within 300 s on the
first graph and the attempt was terminated. **No exact automorphism-group order
is claimed or needed for the negative census.** Structural graph invariants
above are complete and recorded in the JSON; the optional `--aut` path is not
part of the result. The abandoned partial log is kept as
`logs/optional_aut_attempt_partial_hung.log`.

## Files

| path | purpose |
|---|---|
| `census.py` | source: geometry audit, manual+common verifier, DLX, independent bitmask enumerator, U24/U23 census, checkpointing |
| `common.py` | byte-identical copy of tracked round21 verifier/geometry helper (read-only import of tracked quotient.py) |
| `output/summary.json` | compact machine-readable final summary (`alerts: []`) |
| `output/census_first.json`, `output/census_second.json`, `output/census_first_conjugated.json` | full results: input lists, contained lines, partitions, trades/validations, every U23 row with contained lines, solutions, node counts |
| `output/checkpoints/*.json` | per-problem checkpoint/final records, 75 files all `status=COMPLETE` |
| `results.md` | compact tables extracted from the JSON |
| `REPORT.md` | detailed counts, proof of completeness/scope, aut/trade identity notes |
| `logs/census_run.log` | captured output of final authoritative run (2026-12-27 15:55:10–15:55:14 local) |
| `logs/optional_aut_attempt_partial_hung.log` | partial output of optional `--aut` attempt, not evidence for counts |

Total scratch tree is well under 1 MB (limit 150 MB). No tracked files changed.

## Reproduction (from repo root)

```powershell
python -u scratch\trade24-census-round26\census.py
```

The final run completed in 8.22 s wall including start/test logging; the
census itself (three cases including control) is under 1 s of solver time.
Exit code 0 means no positive alert; exit code 2 would indicate a positive
extra U23 solution or an alerting U24 trade.

