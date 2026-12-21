# circle-66-m66-grind-0200z-20261217

**Result (K2556 candidate): m=66 on board 66 closure grind, batch 1 complete.** All **79,055** assignments whose search-free enumeration is < 1e6 (including all 504 zero-enumeration assignments) are closed with **cyclic = 0**: closed sets found total **5,884,592**, every one verified non-cyclic. This is 79,055 / 89,797 = **88.0% of the m=66-on-66 campaign assignments**, covering the entire small-enumeration stratum. **No closure claim is made yet**: 10,742 assignments with enumeration ≥ 1e6 remain (their closed/cyclic status is unknown). **11×11 remains UNKNOWN; no verdicts were consumed or produced.**

## What was run

`run66on66` (new mode in this kit's engine) iterates the exact same case sequence as `census66on66` (k = 4/3/2, t-structures from window BUD_k(66) − P(66), `casesFor` order), so canonical idx matches the published compact census table row-by-row. For each assignment it recomputes the search-free enumeration with XR2, cross-checks it against the published census row (`--census`, **89,797 rows, 0 mismatches across all runs**), and if the enumeration is under `--maxleaves 999999` runs the complement-side closure DFS (`runCasePruned(66, 66, …)`) with sum-pruning, x/y-range pruning, and the angle-sorted incircle check (`cyclicFast`).

- Batch: `--from 0 --to 89798 --maxleaves 999999`, executed in 285-second resume windows (records append to the output; complete idxs are skipped on resume). 3 process runs total.
- Per-record output: `{idx, k, extras, leaves, closed, cyclic, nodes, complete}` (no timings in canonical records).
- Totals: 79,055 complete records, closed 5,884,592, cyclic 0, leaves 647,151,550 (DFS leaves are ~19% of the raw enumeration after x/y pruning).
- by-k: k4 12,945 cases / 793,112 closed; k3 23,997 / 1,822,032; k2 42,113 / 3,269,448.
- Set partition verified: batch idx set ∪ {e ≥ 1e6} = all 89,797 idxs, overlap 0 (exact partition against the published census).

## Verification

- **Census cross-check**: every recomputed XR2 enumeration matched the published `census66on66-compact` row (0 mismatches).
- **Determinism**: 3 independent re-run pages (idx 10241–10999, 30000–30799, 80000–80799; 2,359 records) are byte-identical to the corresponding batch records. Canonical records contain no timings, so re-runs reproduce exactly. A full second batch run was not performed (compute cost); the page-level checks plus the deterministic engine cover reproducibility.
- **Engine regression (v2 = K2555 engine + additive `run66on66` mode)**: `run67on66` re-run is byte-identical with the published K2555 production output (closed 49,656 / cyclic 0); `controls` 7/7; `mut66` 3/3. All inherited modes unchanged.
- **Integrity**: 79,055 records, 0 duplicate idx, per-record sums equal the engine summary (closed 5,884,592 / cyclic 0 / leaves 647,151,550).

## Remaining workload (measured, from the published census)

| Stratum | Cases | Sum of enumerations |
| --- | --- | --- |
| e < 1e6 (this batch) | 79,055 | 3,466,301,224 |
| 1e6 ≤ e < 1e9 | 9,733 | ~621.4 G |
| 1e9 ≤ e < 1e12 | 994 | ~35.6 T |
| e ≥ 1e12 | 15 | ~109.9 T (max single 47,048,724,555,332 at idx 41677) |
| Total | 89,797 | 146,093,494,473,324 |

Next batches: the [1e6, 1e9) stratum is directly reachable with the same `--maxleaves` mechanism; the 15 giant assignments (≥ 1e12, ~110T of the 146T) need `forcePrefix` slicing as in the 0030z whale runs.

## Reproduction

```bash
node scripts/n66_closure.js run66on66 --from 0 --to 89798 --maxleaves 999999 \
     --census <path-to>/census66on66-compact.jsonl --out batch1.jsonl
# repeat until summary reports casesComplete: 79055 (resume windows)
```

The published compact table (`output/r66on66-batch1-compact.jsonl.part-0..4`, join with `cat part-0 … part-4`) records `{"i":idx,"c":closed,"l":leaves}` per assignment; `cyclic` is 0 for every record (see summary). The full records (with `extras`, `k`, `nodes`) regenerate deterministically from the engine; the extras are a pure function of idx via `casesFor`.

## Epistemic state

- 11×11 empty board: **UNKNOWN**, unchanged. No verdicts consumed.
- maxCircle(66) ≤ 66 is proved (K2555). Whether maxCircle(66) ≤ 65 holds is **open**: this grind must close all 89,797 assignments with cyclic = 0, and 10,742 remain.
- A cyclic set found in any remaining assignment would refute the m=66 closure immediately; none found so far.
