# task-94 REPORT — direct-trade-round21

Scope: scratch-only, new files under `scratch/direct-trade-round21/` only;
no commits, no tracked edits. All new artifacts are small (about 0.12 MB).

## Headline

- **Part1 direct a=19 confirmation advanced: 8/55 -> 14/55 INFEASIBLE.**
  Final direct counts: **14 INFEASIBLE, 41 UNKNOWN, 0 FOUND**.
  Newly resolved: n2 r23/r46 and n3 r23/r24/r26/r46. All cases with
  `n2<=3` (15/15) are now direct INFEASIBLE. Remaining direct UNKNOWN:
  n3 r27 plus all 40 cases n2=4..11.
- **Part2 partial-spread a=20: UNKNOWN, no FOUND, no INFEASIBLE.**
  Both the original round9 encoding (8 workers, 450 s: 526075 conflicts,
  3810019 branches) and a new channel+implied-constraint encoding (4 workers,
  360 s: 744 conflicts, 170451 branches) hit their time limits.
  Partial a20 remains open; this is not a negative result and gives no a>=21
  computational bound. The tracked a19-exclusion remains conditional exactly
  as before (compact 175/175 exact negative, H8 normalization, etc.).

## Part1 evidence

Scripts are byte-identical copies of tracked round19 files; only the
scratch-relative output locations differ. No FOUND flag was written.

| run tag | timeout/workers/parallel | cases | result |
|---|---|---|---|
| `confirm300_w8_p2_n2` | 300 s / 8 / 2 | n2 r23, n2 r46 | both **INFEASIBLE** (168.46 s, 151.26 s) |
| `confirm300_w8_p1_n3` | 300 s / 8 / 1 | n3 r23,r24,r26,r27,r46 | **INF, INF, INF, UNKNOWN, INF** (126.72, 243.42, 121.74, 300.59, 288.50 s) |

Per-stage summaries and per-case JSONs: `output/direct/`. Aggregate:
`output/direct_round21_summary.json` (produced by `summarize.py`).

| n2 | r23 | r24 | r26 | r27 | r46 |
|---:|---|---|---|---|---|
| 1 | INF | INF | INF | INF | INF |
| 2 | **INF** | INF | INF | INF | **INF** |
| 3 | **INF** | **INF** | **INF** | UNKNOWN | **INF** |
| 4..11 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |

Interpretation: direct full-400-line CP-SAT now independently confirms the
entire normalized `n2<=3` block. The overall a19 exclusion is still not
all-55 direct confirmed (41 cases remain UNKNOWN/timeouts) and remains
conditional on the tracked compact 175/175 exact negatives and the other
tracked hypotheses. No a19 trade was found.

## Part2 evidence

Model: partial-spread trade with a=20, `k_p in {0,1}`; selected lines are
pairwise skew within each side; P,N disjoint; both cover the same 160 points;
only `P0=1,N0=0` is assumed. Details/proofs of implied constraints are in
README.md.

Positive control: the tracked valid normalized a=24 partial trade hint
(`w37-trades25-20261226/output/a24_normalized_hint.json`) is accepted by
`partial_trade.py`: **OPTIMAL**, 1.86 s, 0 conflicts, 0 branches,
`common.verify` ok and partial histogram `{0:208,1:192}`. Artifact
`output/partial_a24_hint_control.json`. This confirms the new encoding is
not overconstrained on a known valid partial trade.

| encoding | workers | limit | seed | status | solve wall s | conflicts | branches | artifact |
|---|---:|---:|---:|---|---:|---:|---:|---|
| round9 original (verbatim copy) | 8 | 450 s | 0 | **UNKNOWN** | 450.282 | 526075 | 3810019 | `output/partial_a20_r9style_w8_450.json` |
| round21 channel+implied | 4 | 360 s | 2026122720 | **UNKNOWN** | 360.282 | 744 | 170451 | `output/partial_a20_extra_w4_360.json` |

Machine-readable: `output/partial_a20_summary.json`.
Controls at a19 (new model and round9 copy) were UNKNOWN under shared load
at 120 s; they are recorded in README.md and do not contradict the tracked
dedicated round9 a19 INFEASIBLE. No solution certificate was produced for
a20; equivalently no FOUND file exists. An initial debug-flagged 600 s run of
the new model crashed before persistence due to a script debug bug (fixed);
it is not counted as evidence.

## Honest conclusion

1. Direct a19: stronger (all `n2<=3` now INF; 14/55 INF total), still not
   all-direct negative; no trade found.
2. Partial a20: **UNKNOWN** with both encodings; remains open. No claim of
   infeasibility and no strengthened lower bound beyond prior tracked status.
3. No tracked changes, no commits. `scratch/direct-trade-round21/` is the
   complete deliverable.
