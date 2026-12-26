# direct-trade-round21 — task-94 (scratch only, no tracked edits/commits)

Round21 independent direct confirmations for the W(3,7) trade search.
Everything here is new under `scratch/direct-trade-round21/` (about 0.12 MB
excluding transient caches). Tracked inputs were only read.

## 1. Direct full-400-line CP-SAT for normalized nonpartial a=19

### Model and scratch copies

`common.py`, `run_one_a19.py`, `scan.py` are byte-identical copies of the
tracked files in `research/experiments/w37-a19-trade-round19-20261226/`
(SHA-256 prefixes `12B0EFF70EB6`, `1729A980A6D4`, `7DA93BC97245`). Because the
scripts locate outputs relative to their own directory, running the copies
keeps all new results in this scratch directory. No model change was made:
`direct_normalized_full400_a19_v1`, 2000 Bool variables, P/N over 400 lines,
`sum P = sum N = 19`, `P_l+N_l<=1`, `P0=P1=1`, `N_r0=N_r1=1` for the five H8
R-pair reps, equal point loads `kp=kn in {0,1,2}`, `sum z=n2`, no
`--fix-fiber-zero`, seed `2026122619`.

Tracked baseline (`output/results_summary.json` of round19):
**8 INFEASIBLE / 47 UNKNOWN / 0 FOUND** of 55 cases. Its n1 reps were all
INFEASIBLE; in n2 only reps 24, 26, 27 were INFEASIBLE; n2 reps 23, 46 and
all n3..n11 cases were UNKNOWN or had no persisted result.

`prior_status.json` records that baseline in the `{"cases":[...]}` format
consumed by `scan.py --only-unknown-from`.
`summarize.py` merges tracked final statuses with the new persisted scratch
JSONs and writes `output/direct_round21_summary.json`.

### Round21 runs (only previously non-INFEASIBLE cases)

Tag `confirm300_w8_p2_n2`: timeout 300 s, 8 CP-SAT workers per case,
2 OS processes in parallel, seed 2026122619, 2 cases, wall 171.17 s.

| case | previous | result | solve s | external wall s | conflicts | branches |
|---|---|---|---:|---:|---:|---:|
| n2 r23 = (2,3) | UNKNOWN | **INFEASIBLE** | 168.46 | 171.15 | 7773 | 580711 |
| n2 r46 = (4,6) | UNKNOWN | **INFEASIBLE** | 151.26 | 154.21 | 6995 | 553004 |

Files: `output/direct/confirm300_w8_p2_n2/n2_r23.json`, `n2_r46.json`,
`output/direct/confirm300_w8_p2_n2_summary.json`.

Tag `confirm300_w8_p1_n3`: timeout 300 s, 8 CP-SAT workers per case, 1 OS
process at a time (run alongside the part2 jobs), seed 2026122619, 5 cases,
driver wall 1145.95 s.

| case | previous | result | solve s | external wall s | conflicts | branches |
|---|---|---|---:|---:|---:|---:|
| n3 r23 = (2,3) | UNKNOWN | **INFEASIBLE** | 126.72 | 129.96 | 1019 | 78264 |
| n3 r24 = (2,4) | UNKNOWN | **INFEASIBLE** | 243.42 | 251.74 | 3080 | 653674 |
| n3 r26 = (2,6) | UNKNOWN | **INFEASIBLE** | 121.74 | 130.98 | 1761 | 61216 |
| n3 r27 = (2,7) | UNKNOWN | UNKNOWN (time limit) | 300.59 | 330.15 | 1639 | 365668 |
| n3 r46 = (4,6) | UNKNOWN | **INFEASIBLE** | 288.50 | 302.93 | 2128 | 88912 |

Files: `output/direct/confirm300_w8_p1_n3/n3_r*.json`,
`output/direct/confirm300_w8_p1_n3_summary.json`.

### Final direct counts

**14 INFEASIBLE / 41 UNKNOWN / 0 FOUND** of 55 (gain +6 INFEASIBLE over the
tracked baseline).

| n2 | r23 | r24 | r26 | r27 | r46 |
|---:|---|---|---|---|---|
| 1 | INF | INF | INF | INF | INF |
| 2 | **INF** | INF | INF | INF | **INF** |
| 3 | **INF** | **INF** | **INF** | UNKNOWN | **INF** |
| 4..11 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |

(Bold = resolved by round21; n1, n2 r24/r26/r27 and n3 none were already INF
from tracked runs.)

Consequence: under the unchanged normalized direct model, **all 15 cases with
n2<=3 are now direct INFEASIBLE**, and only n3 r27 plus the 40 cases n2=4..11
remain unresolved directly. No FOUND occurred. This is still not an all-55
direct confirmation: the round19 a19 exclusion remains conditional on the
compact 175/175 exact negatives, H8 normalization and the other hypotheses
listed in the tracked README. No DRAT proof was produced here.

## 2. Partial-spread trades at a=20 (k_p in {0,1}, n2=0)

### Definition and normalization

A partial-spread trade is a pair of disjoint line sets P,N with
`|P|=|N|=20` and equal point loads `k_p=inc_P(p)=inc_N(p) in {0,1}`.
Consequences used by the models: each side is a partial spread (selected
lines are pairwise skew); both sides cover the same point set S of
`8*20=160` points; each selected line has all 8 points in S and meets exactly
8 distinct lines of the opposite side. `P0=1,N0=0` is WLOG: choose any P-line
and map it to canonical line 0 by line transitivity of the symplectic group,
then N cannot contain line 0 because P,N are disjoint. No normalization of a
second line is assumed (unlike the nonpartial a19 normalization).

### Encodings

1. **Round9 original encoding**, copied verbatim:
   `k2_trade_r9.py` (tracked `k2_trade.py`, SHA prefix `3E8237D7E6FF`) and
   `pattern_trade.py` (SHA prefix `11F91D31CB19`), called as
   `--a 20 --n2 0 --partial`. P,N Bool; `P_l+N_l<=1`; `P0=1,N0=0`;
   `sum P=sum N=a`; point sums `ps==ns<=1`; its auxiliary x/degree variables
   are as in round9. This is the same model that produced the tracked round9
   statuses partial a=15..19 INFEASIBLE and a=20 UNKNOWN (2 workers, 90 s and
   180 s).
2. **Round21 channel-plus-implied model** in `partial_trade.py`:
   P,N,c Bool (1200 vars); `sum P=sum N=a`; `P_l+N_l<=1`; `P0=1,N0=0`;
   for every point p, `sum_{l ni p} P_l == c_p == sum_{l ni p} N_l`.
   Here `c_p` is the common load in {0,1}; this alone already forces each side
   to be a partial spread. With default `extra_implied_constraints=True`
   (4405 constraints) it also adds only logical consequences:
   `sum_p c_p=8a`; for each line l, `sum_{p in l} c_p >= 8 P_l` and
   `>= 8 N_l`; `sum_{m adj l} P_m <= 8` and same for N; `sum_{m adj l} N_m >= 8 P_l`
   and `sum_{m adj l} P_m >= 8 N_l`; and `sum_{m adj l} P_m <= 56(1-P_l)`
   (same for N). `--no-extra` is a baseline without these.

### Positive control (validity of the round21 encoding)

Tracked `research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json`
is a valid partial-spread trade with a=24 (P contains line 0, N does not).
`partial_trade.py --a 24 --hint ... --seconds 60 --workers 8` returns
**OPTIMAL**, solve 1.86 s, 0 conflicts, 0 branches; independent
`common.verify` gives `ok=true`, `partial_spread=true`, incidence histogram
`{0:208, 1:192}`. `FOUND=false` because a=24 is not below 24. Artifact:
`output/partial_a24_hint_control.json`. This checks that the new channel and
implied constraints do not overconstrain a genuine partial-spread trade.

Additional a=19 controls (not decisive negatives, recorded for transparency):
the new extra model at 4 workers/120 s returned UNKNOWN (208192 conflicts,
697661 branches); the new no-extra model at 4 workers/120 s returned UNKNOWN
(42350 conflicts, 316314 branches); the round9 copy at 4 workers/120 s
returned UNKNOWN (851 conflicts, 151469 branches). These controls ran while
the a20 jobs and other workload shared the machine; the tracked round9 a19
INFEASIBLE (2 workers, 46.33 s) should be reproduced dedicated if needed.
They are why both encodings, rather than only the new one, were tried at a20.

### a=20 results

| encoding / run | workers | limit s | seed | status | solve wall s | conflicts | branches | artifact |
|---|---:|---:|---:|---|---:|---:|---:|---|
| round9 original (`k2_trade_r9.py --partial`) | 8 | 450 | 0 | **UNKNOWN** | 450.282 (process 450.613) | 526075 | 3810019 | `output/partial_a20_r9style_w8_450.json`, `.json.log` |
| round21 channel+implied (`partial_trade.py`) | 4 | 360 | 2026122720 | **UNKNOWN** | 360.282 (process 360.293) | 744 | 170451 | `output/partial_a20_extra_w4_360.json` |

Machine-readable summary: `output/partial_a20_summary.json`.
**No FOUND and no INFEASIBLE: partial-spread a20 remains UNKNOWN.**
UNKNOWN is a resource limit, never a negative result. Consequently partial
a20 is still open, and no computational lower bound of a>=21 follows from
this task. The tracked conditional statements about a19 and the rigorous
a>=15 bound are unchanged.

Run-log note: an earlier debug-flagged `partial_trade.py --a 20 --workers 8
--seconds 600` attempt exited before writing its JSON because the debug
extraction called `solver.Value` on a non-solution status. The script now
extracts debug values only for FEASIBLE/OPTIMAL. That aborted attempt is not
counted as evidence (no artifact); only the persisted runs above are reported.

## Files / reproduce

- `common.py`, `run_one_a19.py`, `scan.py` — verbatim tracked round19 copies.
- `prior_status.json` — tracked baseline in scan input format.
- `summarize.py`, `output/direct_round21_summary.json` — direct aggregation.
- `partial_trade.py` — round21 partial model (a24 positive control, a19
  controls, a20 run).
- `k2_trade_r9.py`, `pattern_trade.py` — verbatim tracked round9 copies.
- `output/direct/...` — new direct per-case JSONs and stage summaries.
- `output/partial_*.json` — partial controls and runs.
- `output/partial_a20_summary.json` — part2 summary.

```powershell
python scratch/direct-trade-round21/scan.py --tag confirm300_w8_p2_n2 --timeout 300 --workers 8 --parallel 2 --n2 2 --only-unknown-from scratch/direct-trade-round21/prior_status.json
python scratch/direct-trade-round21/scan.py --tag confirm300_w8_p1_n3 --timeout 300 --workers 8 --parallel 1 --n2 3 --only-unknown-from scratch/direct-trade-round21/prior_status.json
python scratch/direct-trade-round21/summarize.py
python scratch/direct-trade-round21/k2_trade_r9.py --a 20 --n2 0 --partial --workers 8 --seconds 450 --seed 0 --out scratch/direct-trade-round21/output/repro_r9_a20.json --tag repro_r9_a20
python scratch/direct-trade-round21/partial_trade.py --a 20 --seconds 360 --workers 4 --seed 2026122720 --out scratch/direct-trade-round21/output/repro_extra_a20.json --tag repro_extra_a20 --debug
```

All scripts write only relative to this scratch directory (or the explicit
`--out` path). No tracked file was modified and no commit was made.
