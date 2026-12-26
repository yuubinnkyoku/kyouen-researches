# REPORT — round16 fixed-Y0 disjoint 2-cover: dedicated symmetry-broken SAT portfolio

**Verdict: UNKNOWN / bounded wall-clock timeout. No SAT model, no UNSAT
certificate, no DRAT proof, no witness.** Ten solver processes were killed at
their external wall deadlines; one additional configured CaDiCaL300 process
crashed at 4.96 s before producing any result. This is **not** a negative
result: neither existence nor non-existence of a 2-cover disjoint from Y0 is
decided here. No tracked files were edited; only new gitignored
`scratch/y0-sat-round16/` (total size ~0.26 MB) was written.

## 1. What is new in round16

Round15 launched 22 workers on a 300-variable compact CNF (point-only 10,400
clauses; point+plane 20,800 clauses) and obtained only timeouts. Round16 adds
an exact symmetry reduction derived from Y0's automorphism stabilizer, verifies
it independently, and runs a smaller dedicated portfolio (peak 10 single-thread
workers) instead of 22.

### 1.1 Explicit `G = Stab_GSp(4,7)(Y0)`, order 16

`analyze_stab.py` extracts all 16 projective matrices with overlap 100 from
tracked `research/experiments/w37-frame-pgl-orbit-20261225/output/gsp_orbit_histogram.txt.small`
and computes their forward action on the freshly rebuilt W(3,7) geometry
(tracked `wplane.py`). `stab_analysis.json` records the result; `verify_sb.py`
re-audits it in `sb_audit.json`.

- 16 distinct projective matrices, all in GSp(4,7): `M^T J M = cJ` with c ∈ {1,2,4}; scalar counts {1:6, 2:2, 4:8}.
- Matrix set closed modulo scalars; induced permutation group order 16.
- Action on the 400 points: **25 orbits, all size 16** — G acts freely/semiregularly on points; all 400 point stabilizers are trivial.
- Projective permutation orders on lines: {1:1, 2:9, 4:2, 8:4}, agreeing with the tracked projective-order census.
- Every g maps Y0 onto itself (checked on line ids); faithful action on the 300 free lines.
- Orbits on the 300 free lines: 22 orbits = **16 regular orbits of size 16** (256 lines) + 5 of size 8 (40 lines) + 1 of size 4 (4 lines).
- Because G acts freely on points, in particular `Stab_G(point0)=1`: the 15 pair-cubes at point0 are not identified by G. The 15-cube split remains a complete disjoint partition but cannot be reduced using this stabilizer.

### 1.2 Exact symmetry breaking for full-instance runs

K3293 proves that any line-side 2-cover Z disjoint from Y0 has trivial stabilizer in Aut(W(3,7)); hence G acts freely on the set of solutions (16 distinct translates per solution). We use the standard lex-leader on two regular free-line orbits:

- Sequence y = the 32 bits of the first two regular free-line orbits in stored order (`stab_analysis.json`).
- Require `y(x) <=_lex y(T_g x)` for every one of the 15 nonidentity g ∈ G, where `(T_g x)_v = x_{g(v)}`.
- Encoding: 480 prefix auxiliary variables (ones after the 300 base variables) and 2,820 clauses; `p_0` true; `p_{t+1} ↔ p_t ∧ (y_t ↔ z_t)`; `p_t → (¬y_t ∨ z_t)`. With all-positive base rows and this encoding it is an exact equivalence per g.
- CNF sizes: SB2 point+plane = 780 variables / 23,620 clauses; SB2 point-only = 780 variables / 13,220 clauses; SB3 (48-bit sequence, three regular orbits) = 1,020 variables / 25,030 clauses (480→720 aux, 2,820→4,230 SB clauses).
- **Equisatisfiability:** every G-orbit of full-instance solutions contains a lex-minimal representative satisfying SB, and every SB-satisfying assignment is an actual full-instance assignment (aux variables impose no constraint on x except the SB filter). Thus full-instance `base ∧ SB` is equisatisfiable with `base`; UNSAT of an SB full formula would imply UNSAT of the original residual problem, and any SAT model needs no reconstruction and is validated against the original rows.
- **SB is never combined with a point-0 cube:** a cube at point0 is not G-invariant; a solution in that cube may have its canonical G-translate in a different cube at g(point0). The single cube run was plain, unsymmetrized.

Independent SB audit (`verify_sb.py` → `sb_audit.json`):

- On 3,000 random 300-bit assignments with varied densities, the uniquely forced aux values for the 2,820-clause encoding satisfy all clauses exactly when independent lex comparison holds; 182/3000 satisfied SB (fraction 0.0607, close to 1/16 expected for free patterns).
- For 500 random assignments, all 16 G-translates were generated and tested: **every orbit had exactly one SB-satisfying representative** (histogram {1:500}); all-false and all-true patterns also pass.
- These checks confirm the encoding semantics and that the canonicalization is essentially complete on random patterns. They are not a formal proof for all 2^300 assignments, but the construction is the standard exact lex-leader recurrence.

## 2. Portfolio and actual outcomes

All workers were single-thread Python/PySAT subprocesses launched by `run_portfolio.py`, killed externally at each wave's wall deadline. CPU and RSS were sampled via Win32 `GetProcessTimes`/`GetProcessMemoryInfo` immediately before the kill. No solver returned SAT or UNSAT. Logs `logs/*.out|err` are all 0 bytes because PySAT only emits statistics at return; killed processes have no final conflict counts.

| job | solver | variant | SB | wall s | CPU s (user+sys) | RSS MB at kill | peak RSS MB | outcome |
|---|---|---|---:|---:|---:|---:|---:|---|
| sb2_cad195_pp_default | CaDiCaL195 | point+plane | SB2 | 805.17 | 584.43 (564.70+19.73) | 48.4 | 58.8 | TIMEOUT/UNKNOWN |
| sb3_cad195_pp_default | CaDiCaL195 | point+plane | SB3 | 805.24 | 581.31 (560.59+20.72) | 50.1 | 58.7 | TIMEOUT/UNKNOWN |
| sb2_cad300_pp_default | CaDiCaL300 | point+plane | SB2 | 805.28 | 568.40 (547.34+21.06) | 68.3 | 94.4 | TIMEOUT/UNKNOWN |
| sb2_cad195_po_default | CaDiCaL195 | point-only | SB2 | 805.28 | 617.13 (598.30+18.83) | 50.2 | 56.3 | TIMEOUT/UNKNOWN |
| sb2_cad195_pp_seeded | CaDiCaL195 | point+plane | SB2 | 805.28 | 552.24 (529.16+23.08) | 51.2 | 57.2 | TIMEOUT/UNKNOWN |
| sb2_glucose42_pp_rnd | Glucose4.2 | point+plane | SB2 | 805.25 | 596.15 (578.09+18.06) | 42.5 | 49.9 | TIMEOUT/UNKNOWN |
| sb2_maplechrono_pp_rnd | MapleChrono | point+plane | SB2 | 805.28 | 568.57 (546.55+22.02) | 49.3 | 54.1 | TIMEOUT/UNKNOWN |
| cube195_p0_01 | CaDiCaL195 | point+plane | none (plain cube pair 01) | 800.03 | 595.11 (575.97+19.14) | 50.1 | 56.9 | TIMEOUT/UNKNOWN |
| sb2_cad195_pp_seeded2 | CaDiCaL195 | point+plane | SB2 | 760.19 | 584.08 (567.50+16.58) | 52.3 | 58.0 | TIMEOUT/UNKNOWN |
| sb2_cad195_pp_rnd3 | CaDiCaL195 | point+plane | SB2 | 645.13 | 443.79 (427.67+16.12) | 49.9 | 56.2 | TIMEOUT/UNKNOWN |
| sb2_cad300_pp_seeded | CaDiCaL300 | point+plane | SB2 | 4.96 | n/a | n/a | n/a | CRASH rc=3221226356 (0xC0000374), no result |

Totals: 10 completed-by-deadline runs all TIMEOUT/UNKNOWN, sampled CPU **5,691.21 CPU-s** (~94.9 CPU-min), wall ~7,842 s across those processes, average ~0.73 core per worker; 1 crash; 14 queued backup jobs NOT_STARTED. Peak concurrent solver processes = 10. The crash is recorded by the launcher as `CRASH_NO_RESULT`; there is no result JSON/log content for it. It was the only run using `cadical300` together with `configure({seed:..., phase:0})` and `set_phases`/permutation; the cause of the 0xC0000374 exit was not investigated. CaDiCaL300 default (no configure) ran to timeout without crashing. The freed primary slot automatically launched the first backup plain cube `cube195_p0_01`.

Configuration details:

- `sb2_cad195_pp_seeded`: configure seed=1234567 phase=0; random variable permutation seed2026122610, clause/literal reorder seed2026122611, random preferred phases p+=0.35 seed2026122612.
- `sb2_glucose42_pp_rnd`: Glucose4.2 configure rnd-seed17, rnd-freq0.05, rnd-pol=true, rnd-init-act=true; random perm seed2026122601, reorder2026122602, phases p+=0.4 seed2026122603.
- `sb2_maplechrono_pp_rnd`: random perm2026122620, reorder2026122621, phases p+=0.4 seed2026122622.
- `sb2_cad195_pp_rnd3` (10th worker, tag r16c): random perm2026122650, reorder2026122651, phases p+=0.5 seed2026122652, no configure.
- `sb2_cad195_pp_seeded2` (9th worker/replacement, tag r16b): configure seed=424242 phase=0; random perm2026122640, reorder2026122641, phases p+=0.5 seed2026122642.
- Smoke calibration before launch (`calib/sb2_cad195_pp_default_b2000.json`): CaDiCaL195 point+plane SB2, 2,000-conflict budget → BUDGET_EXHAUSTED, 2,001 conflicts, solve wall 0.197 s, 175,350 propagations; confirms SB encoding builds and starts normally. No calibration conflict counts were collected for the other solvers (Glucose/Maple ignore PySAT conflict budgets as noted in round15).

Timeline (JST, 2026-12-26):
- `r16` primary launched 19:20:10 with wall 805 s; crash at +4.96 s, backup cube launched +5.4 s; deadline 19:33:35; all 8 active killed at ~805.2–805.5 s.
- `r16b` extra launched 19:21:08 with wall 760 s; killed 19:33:48.
- `r16c` tenth launched 19:22:30 with wall 645 s; killed 19:33:15.
- All processes confirmed gone after launchers exited. No solver result/proof/witness files exist; `witnesses/` is empty and `witness_independent_verification.json` records witness_count 0.

## 3. What can and cannot be concluded

Can conclude:
- The tracked Y0 has an explicitly extracted order-16 symmetry group in its line-set stabilizer, with 25 free point orbits of size16 sorted into 16+5+1 regular/subregular free-line orbits. This is reproducible from tracked matrices and geometry.
- The lex-leader SB2 encoding is well-formed, modest (480 aux vars, 2,820 clauses), and empirically exact on 3,000 random assignments and 500 random orbits (exactly one canonical rep in each observed orbit).
- Under dedicated peak-10-worker wall budgets (805 s primary, 760 s and 645 s for extra arms), the tested CaDiCaL195/CaDiCaL300/Glucose4.2/MapleChrono configurations with SB2/SB3, and one plain CaDiCaL195 point-0 cube (pair01), did not return in ~9–13 minutes wall / ~444–617 CPU-s each; they are UNKNOWN, not UNSAT. The base residual problem and its SB reductions remain undecided by this run.

Cannot conclude:
- No existence claim (no SAT model) and no non-existence claim (no UNSAT proof).
- No individual cube is proven UNSAT; only cube pair01 was attempted as plain backup, and it timed out. The other 14 cubes were never launched.
- No claim SB made the instance easy or hard; no completed SB solve exists to compare. No conflict counts for killed runs, so solver progress/relative speed cannot be compared quantitatively; only wall, sampled CPU, and RSS are measured.
- The crashed configured CaDiCaL300 arm yields no information about satisfiability and should not be counted as timeout evidence except as a tooling failure.

## 4. Reproduction

See `README.md` §5. Key final artifacts: `stab_analysis.json`, `sb_audit.json`, `configs_r16.json`, `configs_r16_extra.json`, `configs_r16_extra2.json`, `launcher_r16.out`, `launcher_r16b.out`, `launcher_r16c.out`, `summary_r16.json`, `summary_r16b.json`, `summary_r16c.json`, `results/*.json` (10 timeout records), `final_summary.json`, `witness_independent_verification.json`. Run `python finalize_r16.py` to regenerate the table data; it reads only files in this scratch directory.

## 5. Suggested next steps (bounded, not executed here)

1. Longer dedicated runs of the SB2 CaDiCaL195 point+plane arm (highest-priority single job) with native conflict/progress stats and external time budget; the SB cut is 16x in solution count but cost is unknown without completed solves.
2. If running UNSAT proof logging, enable it only in a job expected to finish, or build/use the native CaDiCaL binary with proof output; PySAT proof logging was not exercised to conclusion here.
3. Optionally use SB3/SB4 or a subgroup-chain lex-leader on all16 regular orbits; current audit shows SB2 already yields a unique representative in 500/500 random orbits, so additional orbits mostly affect rare symmetric patterns and may not justify aux overhead.
4. Re-test CaDiCaL300 configured arms with a simpler script/native build to isolate the 0xC0000374 crash before relying on that combination.
5. Combine SB with a G-invariant case split (e.g. on G-invariant statistics or orbit patterns) if a complete partition is needed; non-invariant point-0 cubes cannot be combined with canonicalization.
