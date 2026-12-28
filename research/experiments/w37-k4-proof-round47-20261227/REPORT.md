# Round47 external DRAT proof attempts on untried k4 orbits idx20,21,32 (+ idx42 cadical300 retry)

Status: **no new DRAT certificate was obtained in this round.** All four long
`proof=True` runs hit the configured solve limit (`TIMEOUT_SOLVE`, wall
2282.05--2282.18 s, `tlim=2280 s`) before emitting a result or a saved proof.
There was no SAT result, no proof-too-large event, and no `drat-trim` result to
count. Consequently the verified-orbit totals are unchanged from round46.
All new files are under gitignored `scratch/k4-proof-round47/` (31 files,
2,043,735 bytes, far below the 3 GB cap). No tracked edits and no commits were
made by this task; the 19 modified tracked `costchild-verdict-*.csv` files
shown by `git status` were already present at round start (12:45:22 JST).

## 1. Attempted runs (all bounded negatives)

Orbit metadata from tracked round41/42 census. All four fixed CNFs were rebuilt
from tracked round40 `residual.cnf` + the 12 pair units and are
`p cnf 372 20724` (361,264 bytes each).

| idx | k | mask | pairs | orbit size | solver (proof=True) | config | tlim s | outcome | wall s | fixed.cnf SHA-256 |
|---:|---:|---:|---|---:|---|---|---:|---|---:|---|
| 20 | 4 | 77 | 0,2,3,6 | 36 | cadical195 | default `{}` | 2280 | TIMEOUT_SOLVE | 2282.05 | `9b54ccb1b5dc70b4361f47f7f5dfd45038f092cd4f0c9e621d210af73faa053c` |
| 21 | 4 | 78 | 1,2,3,6 | 36 | cadical195 | default `{}` | 2280 | TIMEOUT_SOLVE | 2282.09 | `dcd24c46aabd0a0c71b24a6076445ea7027edbe4381cf5b7c53d4b4fe9fcd643` |
| 32 | 4 | 197 | 0,2,6,7 | 36 | cadical195 | default `{}` | 2280 | TIMEOUT_SOLVE | 2282.14 | `9cf0e3ccb357baf9d22f4c6d92865729874b0093500de57aaac6790a49075234` |
| 42 | 4 | 323 | 0,1,6,8 | 36 | cadical300 | default `{}` | 2280 | TIMEOUT_SOLVE | 2282.18 | `fe0897f29aefefe3af08a8986fac0b5834778186975939a7ca1b522fbecd0dc2` |

- `idx20,21,32` were the three untried k4 orbits and occupied the priority
  slots, all with tracked-lineage CaDiCaL 1.95. The fourth slot was used
  concurrently for a retry of previously timed-out k4 `idx42` with the
  alternate bundled CaDiCaL 3.0.0 (`cadical300`, default config).
- Pool started **2026-12-28 12:50:37 JST** and ended **13:28:39 JST**
  (wall 2282.4 s), before its 2595 s hard wallmax. Each worker was killed by
  the pool at `tlim+~2 s` without a `solved.stage.json`; per-worker wall values
  are above. Child stdout logs are empty; no worker error was recorded.
- Timeout directories contain only setup `fixed.cnf` and an empty `child.log`.
  No `result.json`, `solved.stage.json`, `raw.drat`, or `proof.drat.xz` exists
  for any of the four runs. Thus nothing from these runs is an UNSAT proof or
  a verified result; these are bounded negative observations only.
- No excluded orbit returned SAT and no known-feasible orbit was submitted.
  `summary.json`: `solver_runs_with_result=0`, `verified_runs=0`,
  `verified_orbits=[]`, `verified_weighted_subsets=0`, `timed_out` has the four
  rows above. `verified_orbits.csv` is header-only.

## 2. Pipeline, tools, and sanity controls

- Scripts in scratch (no tracked file modified):
  - `common.py` byte-identical copy of tracked round43
    `w37-pair-verify-round43-20261227/common.py`
    (SHA-256 `0c33948b1f011f769f57103a205626ff0bc855c00ce504a51556e1c4f063461c`).
  - `worker.py` and `run_pool.py` byte-identical copies of the tracked round45
    `w37-k5-proof-round45-20261227` scripts (`e24c812cbf8ebb1a71d7a2a16fe3050d68432111739952268c208da309ca7f2d`
    and `99d2df8ef63c54de22d3f525c2a9c0af80bbf9de7e13608685a79aadb8278f7a`).
    Round46's directory on this checkout tracks only its report/json/proofs,
    not its scratch-only scripts, so the tracked lineage sources above were
    used directly. In particular this round kept the tracked worker's full
    raw-DRAT write + `drat-trim` + xz(`preset=3`) pipeline **unmodified**;
    there is no round46-style xz preset deviation here. No solve reached that
    proof-handling stage.
  - `summarize_round47.py` is a scratch adaptation of tracked round46
    `summarize_round46.py` (only the `r46` path/glob patterns and timeout tag
    extraction were changed; same strict count rule).
  - `sanity.py` and `reverify_hash_only.py` are new scratch scripts.
- Fresh checker: compiled locally from tracked vendor source
  `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c`
  (SHA-256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`)
  with `gcc -O2 -Dgetc_unlocked=getc`; gcc exit 0, no diagnostics. New binary
  `drat-trim.exe`: 184,530 bytes, SHA-256
  `e5a11acb06545a688a56d0910dd1e78674f8882ee0e4f633365c3c8bf5a57a79`.
- `sanity.json` (`all_ok=true`, not counted as new results):
  1. Rebuilt tracked round43 idx110 fixed CNF (`p cnf 372 20724`,
     SHA-256 `55715cfa7b13e3c6a25ecb811ae11dafe0c4648639eb8d9f5ab40d90546397e9`)
     matching its tracked `result.json`; decompressed its tracked
     `proof.drat.xz` to 467,166 bytes with SHA-256
     `1836e6759834fa595cbd5b084ae31205ee6762efa06caea319d69e2481203753`,
     matching tracked result. Fresh local `drat-trim.exe` returned exit 0,
     `s VERIFIED` in 0.398 s (verification time reported 0.269 s).
  2. Tiny 2-variable UNSAT formula solved with `proof=True` by both
     `cadical195` (11-byte, 3-line DRAT) and `cadical300` (10-byte, 3-line
     DRAT); fresh local `drat-trim.exe` returned exit 0 and `s VERIFIED` for
     both. This confirms the alternate solver produces checker-accepted DRAT
     format before relying on idx42 cadical300; it does not certify any orbit.
- `reverify_hash_only.json`: `checked=0`, `all_ok=null` with note that there
  are no result/proof artifacts to hash-check. No stored xz proof exists in
  this round, so there is nothing to compare back to a raw proof.
- Tracked inputs read only: round40 `residual.cnf` SHA-256
  `cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd`
  (381,906 bytes), round41/42 `pairline_orbit_census_round42.tsv` SHA-256
  `2c20f0d97f4fdb60ebe1f2fafadb57a38baffa3ce39d2e004dc4d0bdc531ef2c`.

## 3. Cumulative context (inherited; unchanged this round)

Per tracked round46 `REPORT.md`/`summary.json`, before this round all 17
excluded k5 orbits and all excluded k>=6 orbits were externally DRAT-verified
(84 of 104 excluded orbits, 3,302 of 3,948 orbit-weighted subsets), leaving 20
unverified excluded orbits (1 k2 + 5 k3 + 14 k4, weight 646), including the
three untried k4 orbits targeted here. Round47 verified none of them, so after
round47 the verified totals remain **84 orbits / 3,302 weighted subsets** and
the unverified set remains the same 20 orbits
`[3,5,6,7,8,9,10,14,15,17,19,20,21,23,27,31,32,33,42,43]`
(k4 unverified 14 orbits / 486 weighted subsets). No new k4 certificate exists
from this round. Previous round46 k4 timeout runs were `42,31,19,43,33` at
1800 s and `17` at 1080 s; round45 k4 timeout runs were `9,23,27` at 1620 s
and `7,10` at 1500 s (round45/46 reports also note k3 idx6,8 among their
timeouts). idx42 was retried here at 2280 s with cadical300 and again timed
out; no other prior k4 orbit was retried this round.

## 4. Honest limits

- Timeouts are not UNSAT and do not show the fixed CNFs are hard or
  satisfiable; they only record that these solver configurations did not
  finish within 2280 s wall under four-way local parallelism. Each worker
  used about one core; no solver conflict counts were emitted because the
  solve stage never completed.
- `proof=True` tracing was active, but since each process was killed during
  search and no `get_proof()`/raw file was produced or checked, no certificate
  can be claimed from these runs. No incomplete raw proof was retained.
- Certificates from prior rounds establish UNSAT only for their tracked fixed-P
  residual CNFs; no equivalence or prior result was re-audited here beyond the
  idx110 checker control. Trust assumptions for any future certificate remain
  tracked inputs, PySAT 1.9.dev27 / bundled CaDiCaL proof production, fresh
  locally compiled tracked-source drat-trim, Python lzma/xz, and SHA-256/OS.
- Portfolio is a bounded attempt, not exhaustive: the 14 excluded k4 orbits
  still have no external DRAT certificates.

## 5. Files and reproduction

All under `scratch/k4-proof-round47/`:
- `REPORT.md`, `summary.json`, `verified_orbits.csv` (header only),
  `reverify_hash_only.json`, `SHA256SUMS.txt`, `sanity.json`, `sanity/` control
  CNFs (`idx110/fixed.cnf`, tiny CNFs; raw control proofs removed after check).
- `proofs/pool_r47w1.log`, `proofs/summary_r47w1.json`, and the four timeout
  directories `idx020_cad195_r47`, `idx021_cad195_r47`, `idx032_cad195_r47`,
  `idx042_cad300_r47` (each only `fixed.cnf` + empty `child.log`).
- `pool_r47w1.stdout.log`, `pool_r47w1.stderr.log` (empty), `pool_r47w1.pid`,
  `jobs_r47_w1.json`, `gcc_drat_trim.log` (empty), `drat-trim.exe`.
- Scripts `common.py`, `worker.py`, `run_pool.py`, `summarize_round47.py`,
  `sanity.py`, `reverify_hash_only.py`.
- Reproduction from repository root (already completed; do not rerun inside
  the hard deadline):
  `$env:PROOF_SLOTS='4'; python scratch/k4-proof-round47/run_pool.py --jobs scratch/k4-proof-round47/jobs_r47_w1.json --outroot scratch/k4-proof-round47/proofs --parallel 4 --wallmax 2595 --tag r47w1`
  followed by `python scratch/k4-proof-round47/summarize_round47.py` and
  `python scratch/k4-proof-round47/reverify_hash_only.py`.
