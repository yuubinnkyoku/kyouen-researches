# Round48 (task-230) — direct CaDiCaL DRAT proof attempts on final excluded orbits idx3 / idx15

Generated: 2026-12-28 14:55 JST. All artifacts are new under gitignored
`scratch/final2-proof-round48/` only (about 3.56 MB total). No commits and no
tracked edits were made by this task. `scratch/mm-newcuts-round48/` already
existed at start and was not touched.

## Bottom line

**All six long `proof=True` runs hit the 2400 s solve limit. There was no
UNSAT, no SAT, no emitted raw proof, and therefore no new DRAT certificate.**
The verified excluded-orbit totals are unchanged from round47: **84 of 104
excluded orbits verified, 3,302 of 3,948 orbit-weighted subsets; idx3 and
idx15 remain UNKNOWN/open and must not be reported as excluded by a new
machine-checked proof from this round.** Their CP-SAT UNKNOWN history is
unchanged; this round adds only bounded CDCL timeout observations.

Pool started **2026-12-28 14:06:11 JST** and ended **14:46:17 JST** (wall
2405.5 s). It was a detached process (pool pid 11628) with `wallmax=0`
(disabled) and `PROOF_SLOTS=6`; each worker was killed at tlim+~2--5 s without
a `solved.stage.json`.

## 1. Targets, fixed CNFs, hashes

Targets read from tracked `w37-pair-hard-round44-20261227/root_pair_orbits.tsv`
(agrees with tracked `pairline_orbit_census_round42.tsv`):

| idx | k | mask | pairs | orbit size | known count | fixed CNF SHA-256 | bytes | header |
|---:|---:|---:|---|---:|---:|---|---:|---|
| 3 | 2 | 5 | 0,2 | 12 | 0 | `2c7520de1b860f4d7c3b9131b5a6716f49f32f3bc7ab2628725ca8ce569d699f` | 361266 | `p cnf 372 20724` |
| 15 | 3 | 69 | 0,2,6 | 72 | 0 | `f5d97cd98817b185d7fe29babe3184598f35d1ab087aee13cdeb4746f9f7d97e` | 361265 | `p cnf 372 20724` |

Each `fixed.cnf` is the tracked round40 residual CNF (372 candidate-line
variables, 20,712 demand clauses) plus **12 pair-variable unit clauses** for
the target orbit mask; LF newlines. Pair variables are candidate indices
`pv = [3,7,19,22,34,40,48,110,171,233,247,364]` (1-based variables), i.e.
candidate lines `[11,34,63,...]`. Unit literals for both targets:
`4 -8 20 -23 -35 -41 -49 -111 -172 -234 -248 -365`; idx3 additionally flips
`49` negative (bit0/2; mask5), idx15 leaves `49` positive (bits0/2/6; mask69).
Selected pair lines: idx3 `[11,34]`, idx15 `[11,34,63]`.

`build_fixed_targets.py` built both formulas via tracked-lineage
`worker.build_fixed`, parsed them back, and independently verified:
- header `p cnf 372 20724`, exactly 12 unit clauses and 20,712 non-unit clauses;
- all 20,712 non-unit clauses equal the tracked residual clauses in order;
- unit variable indices equal the 12 `pv` variables, signs encode exactly
  `mask=5` (idx3) and `mask=69` (idx15), popcounts k=2 and k=3.

Input hashes (read-only tracked):
- round40 `residual.cnf`: `cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd` (381,906 B) — matches expected.
- round41/42 `pairline_orbit_census_round42.tsv`: `2c20f0d97f4fdb60ebe1f2fafadb57a38baffa3ce39d2e004dc4d0bdc531ef2c` — matches expected.
- round44 `root_pair_orbits.tsv`: hash recorded in `formula_manifest.json`.
- round40 `cnf_meta.json`: hash recorded in `formula_manifest.json`.
Full details in `formula_manifest.json`.

## 2. Runs — all bounded TIMEOUT_SOLVE (**0 results, 0 certificates**)

PySAT 1.9.dev27 external solvers, `with_proof=True`, `use_timer=True`, run via
unmodified tracked round45-lineage `worker.py`/`run_pool.py` copied into this
scratch dir. All jobs tlim=2400 s, max_raw_mb=1400, verify_timeout=1800 s.

| job / outdir | idx | solver | config | tlim s | outcome | wall s | solved.stage | result.json | proof |
|---|---:|---|---|---:|---|---:|---|---|---|
| `idx003_r48_195` (pid37400) | 3 | cadical195 | default `{}` | 2400 | TIMEOUT_SOLVE | 2402.02 | absent | absent | none |
| `idx003_r48_300` (pid27980) | 3 | cadical300 | default `{}` | 2400 | TIMEOUT_SOLVE | 2403.12 | absent | absent | none |
| `idx003_r48_195s1` (pid12152) | 3 | cadical195 | `{"seed":1}` | 2400 | TIMEOUT_SOLVE | 2403.21 | absent | absent | none |
| `idx015_r48_195` (pid36508) | 15 | cadical195 | default `{}` | 2400 | TIMEOUT_SOLVE | 2403.52 | absent | absent | none |
| `idx015_r48_300` (pid4844) | 15 | cadical300 | default `{}` | 2400 | TIMEOUT_SOLVE | 2404.33 | absent | absent | none |
| `idx015_r48_195s1` (pid6056) | 15 | cadical195 | `{"seed":1}` | 2400 | TIMEOUT_SOLVE | 2404.72 | absent | absent | none |

`proofs/summary_r48w1.json` has `results` all six rows above; counts
`TIMEOUT_SOLVE: 6`. Each of the six `proofs/<job>/` directories contains only
`fixed.cnf` (byte-identical to the hashed formula) and an empty `child.log`.
No `raw.drat`, `solved.stage.json`, `result.json`, `proof.drat.xz`, or
`validation.json` exists for any job. No solver conflict/decision stats were
emitted because the solve stage never completed; no incomplete raw proof was
retained. Solver `proof=True` tracing was active throughout, but no
`get_proof()` was reached and no drat-trim run on an orbit proof occurred.

## 3. Fresh checker and sanity controls (not new results)

- Fresh `drat-trim.exe` compiled locally from tracked vendor source
  `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c`
  (SHA-256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`)
  with `gcc -O2 -Dgetc_unlocked=getc`; gcc exit 0, no diagnostics; binary
  184,530 bytes SHA-256 `dd10a738a85f6993b0d28de11ea23afe81b57e41773f905c145a76fb49fa4c72`.
- Checker sanity tracked idx110 (`sanity.json`, `all_ok` implied by asserts):
  rebuilt fixed CNF SHA-256 `55715cfa7b13e3c6a25ecb811ae11dafe0c4648639eb8d9f5ab40d90546397e9`;
  decompressed tracked round43 `proofs/idx110/proof.drat.xz` to 467,166 bytes
  SHA-256 `1836e6759834fa595cbd5b084ae31205ee6762efa06caea319d69e2481203753`;
  fresh local `drat-trim.exe` returned **exit 0, `s VERIFIED`** in 0.365 s
  subprocess (reported verification time 0.233 s).
- Tiny 2-variable UNSAT formula solved with `proof=True`: both `cadical195`
  and `cadical300` emitted 9-byte DRAT `0\nd -1 0\n`; fresh local drat-trim
  returned exit 0, `s VERIFIED` for both. This confirms both bundled solvers
  produce checker-accepted DRAT under this pipeline; it certifies no orbit.
  Raw sanity proof copies were removed after checking.

## 4. Honest limits

- Timeouts are not UNSAT and not evidence of satisfiability; they only record
  that these six configurations did not finish within 2400 s wall under
  six-way local parallelism. No conclusion about feasibility/hardness of the
  fixed CNFs follows.
- Only two targets are considered. No other excluded orbits were retried this
  round; no SAT candidate was produced so `validate_result.py` (prepared
  independent full-cover validator/classifier) was not invoked on a real
  model. All six timeout dirs contain only fixed CNF + empty log, so there is
  nothing to hash-check as a proof and no stored xz proof exists.
- Trust assumptions for any future certificate remain tracked inputs,
  PySAT 1.9.dev27 / bundled CaDiCaL proof production, freshly compiled
  tracked-vendor drat-trim, Python lzma/xz, SHA-256/OS. This round's only
  positive evidence is checker/solver sanity, not an orbit closure.
- Root's round47/other workers may continue elsewhere; this task did not use
  the round47 `both` formula or add any short/full blocker clauses. It tested
  exactly residual + 12 pair units.

## 5. Files and reproduction

Under `scratch/final2-proof-round48/`:
- `REPORT.md`, `formula_manifest.json`, `sanity.json`, `SHA256SUMS_initial.txt`,
  `SHA256SUMS_final.txt`.
- `fixed/idx003/fixed.cnf`, `fixed/idx015/fixed.cnf`.
- `jobs_r48_w1.json`, `proofs/summary_r48w1.json`, `proofs/pool_r48w1.log`,
  `proofs/idx*/{fixed.cnf,child.log}`, `pool_r48w1.{stdout,stderr}.log`,
  `pool_r48w1.pid`.
- Scripts: `build_fixed_targets.py`, `sanity.py`, `validate_result.py`,
  `inspect_prev.py`, plus tracked round45 copies `worker.py`/`run_pool.py`
  (byte-identical hashes recorded) and tracked round43 copy `common.py`;
  `drat-trim.c`, compiled `drat-trim.exe`, `gcc_drat_trim.log`.
- Reproduction from repo root: `$env:PROOF_SLOTS='6'; python -u
  scratch/final2-proof-round48/run_pool.py --jobs
  scratch/final2-proof-round48/jobs_r48_w1.json --outroot
  scratch/final2-proof-round48/proofs --parallel 6 --wallmax 0 --tag r48w1`.
  Completed 14:46:17 JST; do not rerun inside deadline.
