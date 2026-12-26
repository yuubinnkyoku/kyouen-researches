# scratch/y0-sat-round16 — fixed-Y0 disjoint 2-cover: dedicated SAT portfolio with exact Stab(Y0) symmetry breaking (round16)

Gitignored scratch only. **No tracked edits, no commits, no pushed files.**
Only this NEW directory `scratch/y0-sat-round16/` is written; total size is well below 200 MB.
Round15 reference (tracked, read-only): `research/experiments/w37-y0-sat-long-round15-20261226/`.

**Outcome: UNKNOWN / bounded timeout. No SAT model, no UNSAT proof, no witness.**
Ten single-thread solver processes ran to their external deadlines (~645–805 s wall each) and were killed; one configured CaDiCaL300 process crashed at 4.96 s. See `REPORT.md` and `final_summary.json` for full evidence.

## 1. Problem and instance

Same exact residual problem as round15, rebuilt from tracked inputs only:

- `Y0` = 100 isotropic lines of `W(3,7)` from tracked `research/experiments/w37-frame-pgl-orbit-20261225/input/dual_q7_m2.json` (K2903 line-side 2-cover).
- Geometry re-derived from tracked `research/experiments/w37-3ovoid-plane-20261205/wplane.py`: 400 points, 400 isotropic lines, 8 lines through each point.
- `Y0` has every point on exactly 2 lines; 300 free lines; every point lies on 6 free lines; every plane `p^perp` contains 8 lines = 2 Y0 + 6 free.
- Find `Z` = 100 free lines with every point on exactly 2 of them (`Y0 ∪ Z` is a 200-line m=4 cover, i.e. a line-side 2-cover disjoint from Y0).
- Compact direct CNF has **300 variables** and no auxiliaries in the base: each 6-line row is exactly-2-of-6 (20 negative triples + 6 positive 5-clauses = 26 clauses). **point-only**: 400 rows, 10,400 clauses. **point+plane**: 800 rows, 20,800 clauses.

`build_instance.py`, `instance.json`, `build_audit.json`, `solve_one.py`, `configs.json` are copies of the tracked round15 scratch scripts/data (scripts use `HERE`; instance identical). `solve_one.py` was extended locally with optional symmetry-breaking clauses; plain jobs (cubes) behave as in round15.

## 2. New result used for search: explicit stabilizer `G = Stab_GSp(4,7)(Y0)` of order 16

`analyze_stab.py` parses the 16 stabilizer matrices from tracked
`research/experiments/w37-frame-pgl-orbit-20261225/output/gsp_orbit_histogram.txt.small`
(rows with overlap 100), and computes their action on the 400 points and 400 lines
using the freshly built geometry. Output: `stab_analysis.json`.

Verified facts (`analyze_stab.py`, independently re-audited in `verify_sb.py`, `sb_audit.json`):

- 16 distinct projective matrices, each in GSp(4,7): `M^T J M = cJ`, c distribution {1:6, 2:2, 4:8}; set closed under multiplication modulo scalars.
- Permutation representation on the 400 points has order 16; **exactly 25 point orbits, all of size 16** — G acts semiregularly/freely on points. Hence every point stabilizer is trivial, including `Stab_G(point 0)=1`.
- Induced action on the 300 free lines is faithful, group order 16; permutation element orders {1:1, 2:9, 4:2, 8:4} (matches tracked projective-order census 1:1, 2:9, 4:2, 8:4).
- Every g maps Y0 setwise onto itself (verified on line ids) and therefore permutes the 300 free lines.
- Free-line orbits under G: **22 orbits = 16 regular orbits of size 16 (256 lines) + 5 of size 8 (40 lines) + 1 of size 4 (4 lines)**.
- Since every point stabilizer is trivial, no two of the 15 point-0 cubes are equivalent under Stab(Y0); the 15-way cube split at point0 cannot be reduced by G.

## 3. Exact symmetry breaking used in full-instance runs

K3293 proves any 2-cover disjoint from Y0 has trivial stabilizer in Aut(W(3,7))=PGSp(4,7). Hence G acts **freely on the set of solutions**: the 16 translates of any solution are distinct.

Take the first two regular free-line orbits from `stab_analysis.json` in stored order and concatenate them into a 32-bit ordered pattern
`y = (x_v : v in O1 then O2)`. For the action `T_g(x)_v = x_{g(v)}`, a solution x is canonical if
`y(x) <=_lex y(T_g(x))` for all 15 nonidentity g in G.
Every G-orbit of solutions contains at least one lex-minimal representative; if the 32-bit pattern has trivial stabilizer under G, that representative is unique. All coefficients are positive in the SB CNF, so any assignment satisfying `base ∧ SB` is an actual solution (no reconstruction), and `base ∧ SB` is equisatisfiable with `base` on the full instance.

Encoding (Tseitin-style prefix variables, appended after the 300 base variables):

- For each nonidentity g (15), positions t=0..31: aux `p_t`; unit `p_0`; recurrence `p_{t+1} ↔ p_t ∧ (y_t ↔ z_t)` (5 clauses for t<31); lex clause `p_t → (¬y_t ∨ z_t)` for all t (z_t = x_{g(v_t)}).
- Total: **480 auxiliary variables** (780 vars), **2,820 SB clauses**; total CNF **23,620 clauses** with point+plane (SB2), or **13,220 clauses** with point-only.
- `sb_orbits=3` (48-bit sequence, 720 aux, 4,230 SB clauses) is also run as an arm to make canonicalization essentially complete even when a 32-bit pattern has a stabilizer.

**Soundness caution:** SB is NOT added to point-0 cubes. A cube at point0 is not G-invariant; the canonical representative of a solution in that cube could lie in another cube at g(point0). Plain cubes therefore remain unsymmetrized split cases; symmetry-broken runs are full-instance formulas only.

Audit (`verify_sb.py`, `sb_audit.json`):

- Re-derived matrices, GSp scalar check, closure of matrices and permutations, element orders, free point action (25 orbits of size16) all pass.
- Reproduced the 2,820-clause SB encoding on 3,000 random 300-bit assignments (varied densities): CNF semantics (unique forced prefix values) agree exactly with independent lex comparison in all 3,000 cases. 182/3,000 random assignments satisfy SB (0.0607, consistent with ~1/16 for free patterns).
- For 500 random assignments, generated the 16 G-translates and checked how many satisfy SB: **500/500 orbits had exactly one SB representative** (min 1, all counts 1). All-false and all-true patterns also satisfy SB.

## 4. Portfolio actually launched

Single-thread Python/PySAT worker per job, each in its own subprocess, externally killed at wall deadline by `run_portfolio.py`; timeout process CPU/RSS sampled from Windows before kill. Peak concurrent workers: **10** (8 primary + extra replacement + 10th) versus 22 in round15; all single-thread.

Config files: `configs_r16.json` (8 primary + 15 queued plain cube backups), `configs_r16_extra.json` (1 job), `configs_r16_extra2.json` (1 job). Generated by `make_configs_r16.py` and inline config creation recorded in launcher outputs.

| wave | job id | solver | variant | symmetry break | notes |
|---|---|---|---|---|---|
| primary (8 slots) | sb2_cad195_pp_default | CaDiCaL195 | point+plane | SB2 | default |
| primary | sb3_cad195_pp_default | CaDiCaL195 | point+plane | SB3 (48-bit) | default |
| primary | sb2_cad300_pp_default | CaDiCaL300 | point+plane | SB2 | default |
| primary | sb2_cad195_po_default | CaDiCaL195 | point-only | SB2 | fewer rows, smaller CNF |
| primary | sb2_cad195_pp_seeded | CaDiCaL195 | point+plane | SB2 | configure seed=1234567, phase=0; random var perm + clause/lit reorder + phases p+=0.35 |
| primary | sb2_glucose42_pp_rnd | Glucose4.2 | point+plane | SB2 | rnd-seed17, rnd-freq0.05, rnd-pol, rnd-init-act; random perm/reorder/phases p+=0.4 |
| primary | sb2_maplechrono_pp_rnd | MapleChrono | point+plane | SB2 | random perm/reorder/phases p+=0.4 |
| primary (replaced after crash) | sb2_cad300_pp_seeded | CaDiCaL300 | point+plane | SB2 | configure seed=987654321, phase=0; random perm/reorder/phases p+=0.35 — **CRASH rc=0xC0000374 (3221226356) at 4.96 s**, no result |
| backup slot | cube195_p0_01 | CaDiCaL195 | point+plane | none (plain cube) | point0 pair (0,1); started in freed slot at +5.4 s; no SB |
| extra 9th (tag r16b, launched 19:21:08) | sb2_cad195_pp_seeded2 | CaDiCaL195 | point+plane | SB2 | configure seed=424242, phase=0; random perm/reorder/phases p+=0.5 |
| extra 10th (tag r16c, launched 19:22:30) | sb2_cad195_pp_rnd3 | CaDiCaL195 | point+plane | SB2 | random perm/reorder/phases p+=0.5, no configure |

The other 14 plain round15 cubes and all non-CaDiCaL configs from round15 were not launched (backup queue never reached).

## 5. Commands

```powershell
cd scratch/y0-sat-round16
python analyze_stab.py                      # extract/audit G=Stab(Y0); writes stab_analysis.json
python verify_sb.py                          # independent SB + group audit; writes sb_audit.json
python make_configs_r16.py                   # writes configs_r16.json
python solve_one.py --config configs_r16.json --id sb2_cad195_pp_default --budget 2000 --out calib/sb2_cad195_pp_default_b2000.json   # smoke test: BUDGET_EXHAUSTED, 2001 conflicts, 0.197 s solve
python run_portfolio.py --wall 805 --max-parallel 8 --config configs_r16.json --tag r16
python run_portfolio.py --wall 760 --max-parallel 1 --config configs_r16_extra.json --tag r16b
python run_portfolio.py --wall 645 --max-parallel 1 --config configs_r16_extra2.json --tag r16c
python finalize_r16.py                       # writes final_summary.json
python verify_witness_r16.py                 # independent geometry check of any witnesses/*.json
```

## 6. Files

- Source: `analyze_stab.py`, `verify_sb.py`, `make_configs_r16.py`, `solve_one.py` (extended copy), `run_portfolio.py` (extended copy for process CPU/RSS sampling), `finalize_r16.py`, `verify_witness_r16.py`, `build_instance.py`.
- Audit/data: `build_audit.json`, `instance.json`, `stab_analysis.json`, `sb_audit.json`, `configs*.json`, `calib/`.
- Run: `launcher_r16.out`, `launcher_r16b.out`, `launcher_r16c.out`, `logs/`, `results/`, `summary_r16.json`, `summary_r16b.json`, `summary_r16c.json`, `final_summary.json`, `witnesses/` (only if SAT), `witness_independent_verification.json` (after `verify_witness_r16.py`), `REPORT.md`.
