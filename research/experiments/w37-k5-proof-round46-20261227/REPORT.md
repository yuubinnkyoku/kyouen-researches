# Round46 external DRAT certification of the 3 remaining excluded k5 pair orbits (task-220)

Status: **all 3 previously unverified excluded k5 pair-orbit representatives
`idx25,46,47` now have fresh external `drat-trim` UNSAT certificates
(`exit 0`, final line `s VERIFIED`), covering 108 orbit-weighted excluded subsets.**
No SAT/outside witness occurred. All new files are under gitignored
`scratch/k5-proof-round46/` (final tree about 182 MB, far below the 3 GB cap; raw DRAT
was deleted only after xz/hash recording; no tracked edits and no commits).

## 1. Verified result

| idx | k | pairs | mask | orbit size | solve s | conflicts | raw DRAT bytes | xz bytes | drat-trim s |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 25 | 5 | 0,1,3,4,6 | 91 | 36 | 430.877625 | 1,238,209 | 161,489,466 | 43,695,728 | 201.840320 |
| 46 | 5 | 0,2,3,6,8 | 333 | 36 | 1286.349141 | 2,413,221 | 296,856,620 | 80,798,912 | 401.481850 |
| 47 | 5 | 1,2,3,6,8 | 334 | 36 | 843.184910 | 1,833,809 | 217,742,200 | 59,415,944 | 255.197644 |

Aggregate over these 3 (`summary.json`):
- raw proof bytes **676,088,286**; stored xz proof bytes **183,910,584** (~175.4 MiB);
  all 3 stored `proof.drat.xz` files present; raw >2 MB deleted after xz/hash.
- CaDiCaL conflicts **5,485,239**; summed solve time **2,560.411675 s**; summed drat-trim
  time **858.519814 s**; proof lines total **10,976,622** = **5,528,843** addition lines
  + **5,447,779** `d ` deletion lines (full raw DRAT with deletions).
- Every `result.json` has `status=UNSAT_VERIFIED`, `drat_exit=0`,
  `drat_status_line="s VERIFIED"`, `drat_timed_out=false`, raw/xz/cnf SHA-256 hashes and
  sizes, and a `drat_tail` ending in `s VERIFIED`.
- Fresh verification timestamps in JST: idx25 result written 12:04:45 (solved 11:59:27);
  idx47 result 12:12:48 (solved 12:06:19); idx46 result 12:23:26 (solved 12:13:42).
- Raw proof SHA-256 / stored xz proof SHA-256:
  - idx25 raw `5336e872b6910cc031ff190a4c98bea0956e4d527a8fde472d5600f02d600ecf`,
    xz `38d224176c23dfe216ad2f08c18311c03ea75a23efb18f842b93ee8eed40de3b`
  - idx46 raw `4e743937f0373bd39f83dd527e61e2fe44f1099b8dc1c3c114d3d99866df4675`,
    xz `09eace532bae2c81a1ae17c866cc3cc1b80ea2a6936a4439072db3eeec105cd8`
  - idx47 raw `c79c8508dccaee8e79106cfb3880e65de26349e45ffcc8a8e9fc79b1ef52bb9f`,
    xz `1f01812cae6ec4105e094eb06730cdd56b48cf3c5d6b9a7ff860e3d35346c12c`

Cumulative k5 effect: the excluded k5 orbits were 17 total; round45 reported 14
externally DRAT-verified (684 orbit-weighted subsets; 3 remaining `25,46,47`).
With these 3 new verifications, **all 17 excluded k5 orbits are DRAT-verified**
(684 + 108 = **792 orbit-weighted subsets**). Remaining unverified excluded orbits are
the 20 orbits `[3,5,6,7,8,9,10,14,15,17,19,20,21,23,27,31,32,33,42,43]`
(k2=1, k3=5, k4=14); none was certified in this round.

## 2. Pipeline and fresh checker

Inputs read read-only: tracked round40 `residual.cnf` and `cnf_meta.json` (via tracked
round43 `common.py` copied unmodified), tracked round41 census
`pairline_orbit_census_round42.tsv`.
1. `worker.py` is the tracked round45 worker copied into this scratch directory. It
   rebuilds each fixed CNF `p cnf 372 20724` (12 pair variables fixed by units + tracked
   residual clauses); each `fixed.cnf` and `cnf_sha256` recorded.
   **One scratch-only deviation from the byte-identical tracked worker:** xz compression
   uses `preset=1` instead of `preset=3` to shorten post-verification compression latency
   before the hard wall deadline. Solver invocation, raw DRAT bytes written, drat-trim
   invocation/check, and result accounting are unchanged. `run_pool.py` and `common.py`
   are unmodified tracked copies.
2. Solver: PySAT `cadical195`, `with_proof=True`, default CaDiCaL options, one single
   search per orbit (not CP-SAT). Full raw DRAT (additions + deletions) written to
   `raw.drat`, then checked fresh by locally compiled `drat-trim.exe` built from tracked
   vendor source `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c`
   (SHA-256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`) with
   `gcc -O2 -Dgetc_unlocked=getc`. New binary is 184,530 B, SHA-256
   `9cb69a78dd7d0430b4690f3b6c8c6fe9064dc6da6e62f35d66f9a1b79bc10fb1` (same size and
   source as prior rounds; binary hash differs by local toolchain/build path).
   Only `exit 0` and final status exactly `s VERIFIED` counts.
3. Fresh-checker sanity control before the wave (`sanity.py`, `sanity.json`, not counted):
   rebuilt tracked round43 idx110 `fixed.cnf`; CNF SHA-256
   `55715cfa7b13e3c6a25ecb811ae11dafe0c4648639eb8d9f5ab40d90546397e9`, decompressed raw
   proof SHA-256 `1836e6759834fa595cbd5b084ae31205ee6762efa06caea319d69e2481203753`
   / 467,166 B matched tracked result; fresh local drat-trim returned exit 0 /
   `s VERIFIED` in 0.451 s.
4. Raw proof xz-compressed after fresh verification; raw >2 MB deleted only after xz
   hash/size recorded. All 3 raw proofs were >2 MB and deleted.
5. Post-hoc integrity check `reverify_hash_only.py` (`reverify_hash_only.json`): for all
   3 stored xz files, xz SHA-256 matched recorded `xz_sha256`, decompressed SHA-256 and
   byte count matched recorded `raw_proof_sha256` / `raw_proof_bytes`, and `fixed.cnf`
   SHA-256 matched recorded `cnf_sha256` (3/3 accepted, `all_ok=true`). Combined with
   step 2, each stored xz is byte-for-byte the raw proof that fresh drat-trim verified.
   (Not re-run through drat-trim a second time.)

## 3. Runs, probes, timeouts, and bounded negatives

At most 8 long proof workers were concurrent. Launch and timeout walls are JST.

- **Short k4 probe (no proof)**, 11:51:13--11:51:36 JST: 9 untried k4 candidates
  `[17,19,20,21,31,32,33,42,43]`, `cadical195` `proof=False`, `tlim=20 s` each (parallel 9,
  wallmax 45 s). All 9 returned `TIMEOUT_SOLVE` at ~22 s with no result; used only to pick
  long-run candidates. Not counted as proofs.
- **Wave1** launched 11:52:15 JST: 8 parallel `cadical195` `proof=True` jobs,
  `tlim=1800 s`, `max_raw_mb=520`, `verify_timeout=1100 s`, `PROOF_SLOTS=8`, parent
  `wallmax=2580 s`, on priority k5 `[25,46,47]` plus k4 `[42,31,19,43,33]`.
  - Verified UNSAT: **idx25, idx46, idx47** (table above; pool wall including raw
    write/drat/xz 750.60 s, 1233.84 s, 1871.30 s). idx46 total_time was 1869.66 s and
    the pool recorded it verified before the 12:35 wall.
  - **TIMEOUT_SOLVE at ~1802 s wall (no result, no proof)**: k4 idx `42,31,19,43,33`.
    Per tracked census: idx42 k4 size36 `(0,1,6,8)`; idx31 k4 size36 `(0,1,6,7)`;
    idx19 k4 size72 `(0,1,3,6)`; idx43 k4 size36 `(1,2,6,8)`; idx33 k4 size72
    `(1,2,6,7)`. Wave1 parent ended 12:23:26 JST.
- **Wave2 replacement** (freed slot after idx25 verified): idx17 k4 size72
  `(0,1,2,6)` launched 12:10:32 JST, `tlim=1080 s`, `max_raw_mb=520`,
  `verify_timeout=700 s`, `wallmax=1590 s` -> `TIMEOUT_SOLVE` wall 1082.12 s, parent
  ended 12:28:34 JST. Bounded negative, no proof.
- `jobs_r46_w3.json` (idx21, idx20, idx32 short fallback) was prepared but **never
  launched**; no other job ran after wave2.
- No excluded orbit returned SAT; no known-feasible orbit was submitted. All timeouts
  are bounded negatives, not UNSAT proofs and not counted in verified totals.

## 4. Honest limits

- Certificates establish UNSAT only for the fixed-P residual CNF built from tracked
  round40 `residual.cnf` + the 12 pair units. Equivalence of that residual model to the
  original geometric outside-cover problem is inherited from prior tracked rounds, not
  reproved here.
- Trust assumptions: tracked inputs, PySAT 1.9.dev27 / bundled CaDiCaL 1.95 proof
  production, freshly compiled local drat-trim, Python lzma xz, SHA-256/OS.
- Bounded portfolio, not exhaustive: the 14 excluded k4 orbits remain without DRAT
  certificates. The 6 k4 orbits attempted this round (42,31,19,43,33 at 1800 s; 17 at
  1080 s) and all 9 short probes have no result; no conclusion is drawn for them or the
  other k4 orbits. No retry of prior round45 k4 timeouts was performed this round.

## 5. Files and reproduction

All under `scratch/k5-proof-round46/`:
- `REPORT.md`, `summary.json`, `verified_orbits.csv`, `SHA256SUMS.txt`,
  `reverify_hash_only.json`, `sanity.json`.
- `proofs/pool_r46w1.log`, `pool_r46w2.log`, `summary_r46w1.json`, `summary_r46w2.json`.
- Verified directories `proofs/idx025_cad195_r46`, `idx046_cad195_r46`,
  `idx047_cad195_r46`: `fixed.cnf`, `proof.drat.xz`, `result.json`,
  `solved.stage.json`, `child.log` (raw deleted).
- Timeout directories `proofs/idx{017,019,031,033,042,043}_cad195_r46`: only setup
  `fixed.cnf` / `child.log`; no result or proof.
- `probe_k4/` short no-proof probe logs/results.
- Scripts: `worker.py` (tracked round45 copy + xz preset=1 note above), `run_pool.py`
  and `common.py` (byte-identical tracked copies), `summarize_round46.py` (adapted from
  tracked round45 summarizer, same strict count rule), `reverify_hash_only.py`,
  `sanity.py`; job lists `jobs_probe_k4.json`, `jobs_r46_w1.json`, `jobs_r46_w2.json`,
  `jobs_r46_w3.json` (unused); `drat-trim.exe` compiled fresh.
- Reproduction from repository root:
  `$env:PROOF_SLOTS='8'; python scratch/k5-proof-round46/run_pool.py --jobs scratch/k5-proof-round46/jobs_r46_w1.json --outroot scratch/k5-proof-round46/proofs --parallel 8 --wallmax 2580 --tag r46w1`
  (then `summarize_round46.py`, `reverify_hash_only.py`).
