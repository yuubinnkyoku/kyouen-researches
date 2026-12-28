# Round45 external DRAT certification of 4 additional excluded k5 pair orbits (task-216)

Status: **4 newly excluded k5 pair-orbit representatives have fresh external
`drat-trim` UNSAT certificates (`exit 0`, `s VERIFIED`), covering 324 orbit-weighted
excluded subsets.** They are all in the CP-SAT-only set `[22,34,35,59]`. No SAT/outside
witness occurred. All new files are under gitignored `scratch/k5-proof-round45/`
(final size about 196 MB, far below the 2 GB cap; raw DRAT was deleted only after xz/hash
recording); no tracked edits and no commits.

## 1. Verified result

| idx | k | pairs | orbit size | solve s | conflicts | raw DRAT bytes | xz bytes | drat-trim s | proof lines add/total |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 22 | 5 | 0,1,2,3,6 | 72 | 128.392 | 689,245 | 88,696,279 | 22,699,828 | 92.23 | 703,066 / 1,416,272 |
| 34 | 5 | 0,1,2,6,7 | 144 | 244.689 | 1,025,364 | 138,863,459 | 35,569,620 | 141.17 | 1,036,909 / 2,067,723 |
| 35 | 5 | 0,2,3,6,7 | 72 | 635.714 | 1,748,944 | 214,756,222 | 55,887,284 | 257.49 | 1,767,248 / 3,503,276 |
| 59 | 5 | 0,2,3,7,8 | 36 | 1224.396 | 2,577,115 | 329,823,346 | 85,878,320 | 480.18 | 2,577,712 / 5,119,912 |

Aggregate over these 4 (`summary.json`):
- raw proof bytes **772,139,306**; stored xz proof bytes **200,035,052** (~190.8 MiB);
  all 4 stored `proof.drat.xz` files present; raw >2 MB deleted after xz/hash.
- CaDiCaL conflicts **6,040,668**; summed solve time **2,233.191 s**; summed drat-trim time
  **971.074 s**; proof lines total **12,107,183** = 6,084,935 addition lines + 6,022,248
  `d ` deletion lines (full raw DRAT with deletions, not additions-only traces).
- Every `result.json` has `status=UNSAT_VERIFIED`, `drat_exit=0`,
  `drat_status_line="s VERIFIED"`, raw/xz/cnf SHA-256 hashes and sizes, and a `drat_tail`
  ending in `s VERIFIED`. Raw proof SHA-256 values:
  - idx22 `b9311ea2dccd33cd9f1ccd591d8f8c8a0da095a2cd499c72bd80dbdd06a0ced8`
  - idx34 `6d6512a50cfa7170f31055c6928c856dfeedde5026af6000e21e2e5b9d43db43`
  - idx35 `370231d4a51e1c0b665520d7eb4576aa00a775e491d515e8ea958572129ec85b`
  - idx59 `dc29cf0768a7a3879c53b4797edad59e5ca9edd07b386b7678bd45f42cd57d0b`

Cumulative excluded-orbit certification after round45 (prior rounds 43+44 verified 77
orbits / 2,870 weighted subsets; these 4 are new, none previously DRAT-verified):

| k | excluded orbits | DRAT-verified orbits | verified weighted subsets |
|---:|---:|---:|---:|
| 2 | 1 | 0 | 0 |
| 3 | 5 | 0 | 0 |
| 4 | 14 | 0 | 0 |
| 5 | 17 | **14** (10 prior + new 22,34,35,59) | **684** |
| 6 | 22 | 22 | 924 |
| 7 | 17 | 17 | 792 |
| 8 | 15 | 15 | 495 |
| 9 | 7 | 7 | 220 |
| 10 | 4 | 4 | 66 |
| 11 | 1 | 1 | 12 |
| 12 | 1 | 1 | 1 |
| **total** | **104** | **81** | **3,194 / 3,948** |

Remaining unverified excluded orbits (23 orbits, 1,114 weighted subsets):
`[3,5,6,7,8,9,10,14,15,17,19,20,21,23,25,27,31,32,33,42,43,46,47]`
(by k: k2=1 (12), k3=5 (148), k4=14 (486), k5=3 `[25,46,47]` (108)).

## 2. Pipeline and fresh checker

Inputs read read-only: tracked round40 `residual.cnf` SHA-256
`cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd` (381,906 B) and
`cnf_meta.json`; tracked round41 `pairline_orbit_census_round42.tsv`.
1. `worker.py` (byte-identical copy of tracked round44 script) rebuilds each fixed CNF:
   `p cnf 372 20724`, the 12 tracked pair variables fixed by unit clauses according to
   `rep_mask12`, plus tracked residual clauses. Each `fixed.cnf` and `cnf_sha256` recorded.
2. Solver: PySAT `cadical195`, `with_proof=True`, default CaDiCaL options, single search
   per orbit (not CP-SAT). Full raw DRAT returned by `get_proof()` written to `raw.drat`.
3. Each raw proof was checked fresh by this round's locally recompiled `drat-trim.exe`
   (`exit 0` + final status line exactly `s VERIFIED` required to count). Source: tracked
   `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` SHA-256
   `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d` (matches round43/44);
   compiled with `gcc -O2 -Dgetc_unlocked=getc`. New binary is 184,530 B, SHA-256
   `a64beed6a7c4c3277d3257ffad66b9d86edc9a86801db44332f092926c478785` (same size and source
   as prior binaries; binary hash differs from round44 `964967a7…` because of local
   toolchain/build path, as noted in round43).
4. Checker sanity control before the wave (`checker_sanity.py`, not counted as new):
   rebuilt fixed CNF for tracked round43 idx110, decompressed its tracked xz proof; CNF
   SHA-256 `55715cfa…` and raw SHA-256 `1836e675…` / 467,166 B matched its tracked
   `result.json` exactly; fresh local drat-trim returned exit 0 / `s VERIFIED` in 0.529 s.
5. After fresh verification, raw proof xz-compressed (`preset=3`); raw >2 MB deleted only
   after xz hash/size recorded. All four raw proofs were >2 MB and deleted; none was kept.
6. Post-hoc integrity check `reverify_hash_only.py` (`reverify_hash_only.json`): all 4
   stored xz files decompressed again; xz SHA-256 matched `xz_sha256`, and decompressed
   bytes matched both recorded `raw_proof_sha256` and `raw_proof_bytes` (4/4 true). Combined
   with step 3, each stored xz is byte-for-byte the raw proof that fresh drat-trim reported
   VERIFIED. (Not re-run through drat-trim a second time.)

## 3. Runs, timeouts, and bounded negatives

All solve limits are in the requested 1500-1700 s range; at most 8 CaDiCaL workers were
concurrent, and replacement jobs only occupied slots freed by early verified solves.

- **Wave1** launched 2026-12-28 10:50:00 JST: 8 parallel cadical195 proof jobs, `tlim=1620 s`,
  parent `wallmax=2610 s`, `PROOF_SLOTS=8`, on `[22,34,35,6,8,9,23,59]`.
  - Verified UNSAT: idx22, idx34, idx35, idx59 (table above; wall including proof
    write/drat/xz: 317.49 s, 543.07 s, 1146.14 s, 2124.26 s).
  - **TIMEOUT_SOLVE at ~1622 s wall (no result, not proofs)**: idx `6,8,9,23`.
    Per the tracked orbit census, idx6 is k=3 size12 `(0,2,3)`, idx8 is k=3 size4
    `(1,2,4)`, idx9 is k=4 size12 `(0,1,2,4)`, idx23 is k=4 size12 `(1,2,4,6)`.
    (The task text called idx6/8 "k4 small"; the census rows show they are k=3. They were
    still run as requested and remain unverified bounded negatives.)
  - idx59's pipeline took 899 s after solving (raw write + drat-trim 480.18 s + xz), still
    completed and verified at 11:25:24 JST. Peak scratch during raw processing stayed well
    below 2 GB; final stored tree ~196 MB.
- **Replacement A**: idx27 (k4, size12 `(0,3,5,6)`, untried) launched 10:57:24 JST with
  `tlim=1550 s`, `wallmax=2280 s` -> `TIMEOUT_SOLVE` wall 1552.03 s at 11:23:16 JST.
- **Replacement B (retries)**: idx7 (k4, size12) and idx10 (k4, size6), both wave1 round44
  timeouts, launched 11:09:10 JST with `tlim=1500 s`, `wallmax=1520 s` -> both
  `TIMEOUT_SOLVE` at wall 1502.06 s (idx7) and 1502.13 s (idx10), parent ended 11:34:12 JST.
- No excluded orbit returned SAT; no known-feasible orbit was submitted. All timeouts are
  bounded negatives, not UNSAT proofs and not counted in the verified totals.

## 4. Honest limits

- Certificates establish UNSAT only for the fixed-P residual CNF built from tracked round40
  `residual.cnf` + the 12 pair units. Equivalence of that residual model to the original
  geometric outside-cover problem is inherited from prior tracked rounds, not reproved here.
- Trust assumptions: tracked inputs, PySAT 1.9.dev27 / bundled CaDiCaL 1.95 proof
  production, freshly compiled local drat-trim, xz and SHA-256/OS. The fresh drat-trim run
  was on each raw proof; xz copies were hash-matched back to those raws post-hoc.
- Portfolio bounded by wall deadlines, not exhaustive search: 23 excluded orbits remain
  without DRAT certificates. The 7 attempted-but-timed-out orbits (6,8,9,23,27,7,10) have
  no result; no conclusion is drawn for them or untried orbits.

## 5. Files and reproduction

All under `scratch/k5-proof-round45/`:
- `REPORT.md`, `summary.json`, `verified_orbits.csv`, `SHA256SUMS.txt`,
  `SHA256SUMS_tools_inputs.txt`, `reverify_hash_only.json`.
- `proofs/pool_r45w1.log`, `pool_r45w1b.log`, `pool_r45w1c.log` and matching
  `summary_r45w*.json`; `proofs/idxNNN_cad195_r45/` for each run (verified directories:
  `fixed.cnf`, `result.json`, `proof.drat.xz`, `solved.stage.json`, `child.log`; timeout
  directories: only setup `fixed.cnf`/`child.log`, no result/proof).
- Scripts: `common.py` (read-only copy of tracked round43 verify script), `worker.py` and
  `run_pool.py` (byte-identical copies of tracked round44 scripts), new
  `summarize_round45.py` (adapted from tracked round44 summarizer; same count rule),
  `reverify_hash_only.py`, `checker_sanity.py`, `jobs_r45_w1*.json`, `drat-trim.exe`.
- `checker_sanity/`: sanity control outputs `fixed.cnf`, `idx110.raw.drat`, `sanity.json`.
