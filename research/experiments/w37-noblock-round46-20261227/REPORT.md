# Round46 task-222 — idx57 whole-formula proof retry and MapleChrono idx16/18 longer runs

## Bottom line (timebox deadline)

- Generated: 2026-12-28T12:39:34+09:00. Wall timebox for solvers was ~12:40 JST; all workers were started 12:22:57-12:23:00 JST. All 10 were still in `solving` stage at the deadline and were forcibly stopped with PowerShell `Stop-Process -Force` at 12:39:16 JST; the first `finalize.py` `taskkill` attempt at 12:38:46 did not terminate the detached processes (CPU kept accruing until the PowerShell stop).
- **No whole-formula DRAT-verified proof and no SAT/excess witness was obtained within this timebox.** Every worker is either still solving at the deadline (externally terminated, `EXTERNAL_TIMEOUT_AT_TIMEBOUND`) or, if a solver reported UNSAT, its proof/verification outcome is recorded below. This is an honest bounded negative for (a)/(b), not a mathematical negative.
- Solver-reported UNSAT without a drat-trim `s VERIFIED` line remains only solver-reported evidence, not a machine-checked whole-formula proof.

## Rebuilt formulas (exact hashes checked against tracked round45)

The round45 scratch scripts were gone; formulas were independently rebuilt from tracked round41 `generated_raw_masks.tsv` + round40 `cnf_meta.json`/`residual.cnf` and matched the round45 `summary.json` SHA256 values exactly (byte-for-byte text sizes too), including round44 `fixknown_0/4` hashes. The `both` mode ordering is `residual + 12 pair units + short block clauses + full-model blocking clauses`.

| formula | clauses | text bytes | SHA256 | matches |
|---|---:|---:|---|---|
| `idx57_allvars` | 20732 | 364928 | `1568c82d9021cdccb6f78f0737a461081781a9c320bb9c0bcb554faad4433797` | round45 exact |
| `idx57_both` | 20734 | 365078 | `7d255484e583427f09d7e4ad5cf9eca776631c7b68f2cf9c52cee387b40f7303` | round45 exact |
| `idx57_blockonly` | 20726 | 361414 | `33f143917128bf6d801e3bfd177a0524c43cf7b89f442dda7b7a120082cd97c7` | round45 exact |
| `idx16_allvars` | 20738 | 367685 | `80fa4d3163ebf5bc98acbfdb05ab534eb751f9c7751c35564c3ade634838d597` | round45 exact |
| `idx16_both` | 20752 | 368884 | `02a11cf096e66065c4117739572a82c92c12e3ad6d9186529b3bf156d393fe24` | round45 exact |
| `idx18_allvars` | 20738 | 367700 | `9754d6a12b0783b0b636b2ff0d1d4033d4ad455094f591dadcd3e768ef5f25c7` | round45 exact |
| `idx18_both` | 20752 | 368898 | `614b9899d90b80d92402429c785e200ef16a2b1bacc2a00ef204a8cfc2e5e560` | round45 exact |

All formulas: 372 vars; known models idx57=8 (blocks 4+4), idx16=14 (14 singleton blocks), idx18=14. Tracked round45 MR `REPORT`/`summary` were read-only; no tracked edits or commits.

## Worker results

| label | idx | solver | formula | proof? | status at deadline | wall s | CPU s (final stop) | stage / solver-reported detail |
|---|---:|---|---|---|---|---:|---:|---|
| `idx57_c300_both_proof` | 57 | cadical300 | idx57_both.cnf | yes | EXTERNAL_TIMEOUT_AT_TIMEBOUND | 998.2 | 740.0 | stage=solving; reported=RUNNING |
| `idx57_c195_both_proof` | 57 | cadical195 | idx57_both.cnf | yes | EXTERNAL_TIMEOUT_AT_TIMEBOUND | 998.2 | 720.2 | stage=solving; reported=RUNNING |
| `idx57_c300_allvars_proof` | 57 | cadical300 | idx57_allvars.cnf | yes | EXTERNAL_TIMEOUT_AT_TIMEBOUND | 998.2 | 733.2 | stage=solving; reported=RUNNING |
| `idx57_c195_allvars_proof` | 57 | cadical195 | idx57_allvars.cnf | yes | EXTERNAL_TIMEOUT_AT_TIMEBOUND | 997.2 | 719.8 | stage=solving; reported=RUNNING |
| `idx57_c153_both_proof` | 57 | cadical153 | idx57_both.cnf | yes | EXTERNAL_TIMEOUT_AT_TIMEBOUND | 997.2 | 717.8 | stage=solving; reported=RUNNING |
| `idx57_c300_both_seed1_proof` | 57 | cadical300 | idx57_both.cnf | yes | EXTERNAL_TIMEOUT_AT_TIMEBOUND | 997.2 | 727.0 | stage=solving; reported=RUNNING |
| `idx16_maplechrono_both` | 16 | maplechrono | idx16_both.cnf | no | EXTERNAL_TIMEOUT_AT_TIMEBOUND | 997.2 | 737.1 | stage=solving; reported=RUNNING |
| `idx18_maplechrono_both` | 18 | maplechrono | idx18_both.cnf | no | EXTERNAL_TIMEOUT_AT_TIMEBOUND | 997.2 | 732.4 | stage=solving; reported=RUNNING |
| `idx16_c300_both_proof` | 16 | cadical300 | idx16_both.cnf | yes | EXTERNAL_TIMEOUT_AT_TIMEBOUND | 996.2 | 736.9 | stage=solving; reported=RUNNING |
| `idx18_c300_both_proof` | 18 | cadical300 | idx18_both.cnf | yes | EXTERNAL_TIMEOUT_AT_TIMEBOUND | 996.2 | 730.7 | stage=solving; reported=RUNNING |

## Interpretation and limits

- (a) idx57 whole no-new-block: proof-capable CaDiCaL195/300/153 workers were retried on the exact round45 `both` formula (`7d2554…`) and, for diversity, `allvars` (`1568c8…`) and a CaDiCaL300 seeded/shuffled configuration. Results above are bounded by the ~17-minute wall window.
- (b) idx16/idx18 conditional totals: MapleChrono was rerun longer on the exact round45 `both` formulas (`02a11c…`, `614b98…`), with bonus CaDiCaL300 proof workers on the same formulas. No conclusion beyond the status table; any solver-reported UNSAT would at most give conditional exact totals 14 for that idx unless DRAT-verified whole-formula.
- The host was shared with other active solver processes (root `final2-round46` workers and others), so each worker obtained only roughly 0.73-0.76 CPU-seconds per wall second (~704-740 s CPU over ~950-965 s wall); the ~16-minute wall window corresponds to only ~12 minutes of solver CPU per worker, below round45's 1230 s timeout per worker. Longer uninterrupted runs are required to decide (a)/(b).
- Proof artifacts: none unless a `.additions.drat`/`.drat.log` file appears in `scratch/noblock-round46/runs`; `pids.json`, per-worker `.log`, `.stage`, `.json` and `summary.json` are the raw evidence. All artifacts are under new `scratch/noblock-round46/` (<2 GB).

## Reproduction

```
python scratch/noblock-round46/prep.py
python scratch/noblock-round46/build_cnfs.py
python scratch/noblock-round46/launch.py
python scratch/noblock-round46/finalize.py --kill
```
