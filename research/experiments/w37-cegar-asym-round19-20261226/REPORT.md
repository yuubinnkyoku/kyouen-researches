# Round19 `cegar-asym-round19` — CEGAR stabilizer avoidance and XOR-hash SAT for trivial-Aut 2-covers (task-89)

Scratch-only experiment in a NEW `scratch/cegar-asym-round19/` (about 2.6 MB, far below 200 MB); **no tracked file edited, no commit, no push**. All outputs below are persisted under that scratch directory.

## 0. Bottom line

* **Two distinct valid 100-line 2-covers were found in round19: one by CEGAR, one by XOR-hash SAT.** Both independently validate (100 distinct lines, every one of 400 points has load exactly 2).
* **Both are `H_A`, exact complete Aut order 4 on both the line graph and the coloured line+point bipartite incidence graph** (`ir_aut_m2.exe`, cap 4096, nodes 101). **Trivial-Aut/asymmetric models: 0. No new orbit, no new profile, no Y0-disjoint cover, no Y0-containing m4.**
* Both models are new as literal masks (not in old1428 / known1621 / known10080), but **both have positive random-transvection walks into known1428**, and for both we recovered an explicit ambient involution `h = g B_pseudo g^-1` with 8 fixed lines / 196 line-pairs that provably stabilizes the model. They are existing pseudo-involution-orbit transports.
* **Round18 stabilizer recovery succeeded 11/11**: for every tracked round18 SAT model a literal walk path to known1428 was recorded and an explicit stabilizing involution `h` verified (`h(D)=D`, `h^2=±I`, 8 fixed lines, 196 pairs). Those 11 NAE constraints were preloaded into the CEGAR arms.
* **CEGAR works end-to-end on the one surviving model/iteration:** base exact-2of8 + blockers + 11 preloaded stabilizer constraints (`nvars=2556`, `clauses=44326`); Glucose42 returned model CEGAR-0 at `solve_elapsed=235.89 s`. Walk recovery found `h`, verified the model violates the new NAE clause, and the worker incrementally added exact no-good + 785 stabilizer-NAE clauses (+196 aux vars), reaching `nvars=2752`, `clauses=45112`, then resumed solving. **Only one round19 CEGAR iteration completed**; the second solve and seven other CEGAR arms produced no persisted model/DONE line and are censored at the session interruption. This is a bounded negative, not a non-existence result.
* **XOR-hash startup bug fixed and sampling executed:** eight arms were launched, one valid model was returned by Glucose42 (`1` parity hash of `200` lines, pool none, `solve_elapsed=242.335 s`). Its parity equation was independently rechecked from the logged `hash_specs` (`sum = 1 ≡ rhs`). Three Glucose42 arms reached their own 780 s maxtime and logged DONE (1 model, 2 zero-model interrupts); five Cadical/C300 arms persisted no terminal line and are censored, not UNSAT/timeout evidence.
* **No Aut-order-1 / trivial-stabilizer model was found, so no HUGE notification was triggered.**

## 1. Geometry, transvections and round18 stabilizer recovery

Geometry/pools are read read-only from tracked artifacts via the round18 `common.py` (copied to `src/common.py`): `wplane.build(7)` 400 isotropic lines in its canonical index order; pools old1428 / known1621 / known10080 from tracked round13/round17 artifacts.

`src/prep_transvections.py` materializes the 2400 symplectic transvections `T_{v,t}(x) = x + t <x,v> v` (400 canonical projective `v` × 6 nonzero `t`), both as line permutations and as 4×4 matrices over F7:
* `out/transvections.bin` SHA256 `864964c94b0e574b616f2f30a38a2efd46e6e2f4c83568874ebf8989300417b1`, **identical to round18's transvections.bin hash**; row index `r = 6*vi + (t-1)`, inverse row index `(r//6)*6 + (5 - r%6)`.
* `out/transvection_mats.npy` (2400×4×4 int16 mod7) SHA256 `c50f0ce089ed44d92e4f988ff2c1feab32c5e5ee7ba72aae9667ada872e800c6`.
* `out/known1428_hex.txt` (1428 masks, sorted repo membership source).
* Cross-check inside prep: independently rebuilt `orbit_search.build_orbit_tools()` rows equal our materialized perms exactly.

`B_pseudo = [[0,0,6,0],[0,0,0,6],[1,0,0,0],[0,1,0,0]] mod 7`, `B^2 = -I`, acts as an involution on projective lines. For a tracked round18 model mask `D`, `src/transport.py` runs a literal random walk `D -> T_{r1}D -> ... -> T_{rk}D = K` until `K` is literally in old1428. Then
`g = T_{r1}^{-1} T_{r2}^{-1} ... T_{rk}^{-1}` maps `K` to `D` (matrix product accumulated as `g = g @ T_{r}^{-1}`; `g^{-1}` accumulated as `T_r @ ginv`), and `h = g B g^{-1}`. We then compute the induced permutation on all 400 lines from the matrix action on points, and independently check `h^2 = ±I`, `h(D)=D`. `src/extract_round18.py` ran this on all 11 round18 models (`seeds 2026122600+i`, max 5,000,000 steps); `out/round18_transports.json` stores `h_matrix`, `h_perm`, fixed-line count and walk hit step.

| round18 idx | profile | Aut line/bip | overlapY0 | walk hit step | h fixed lines | h stabilizes D |
|---:|---|---|---:|---:|---:|---|
| 0 | Y0_type | 16/16 | 21 | 15196 | 8 | True |
| 1 | H_A | 4/4 | 25 | 96813 | 8 | True |
| 2 | H_A | 4/4 | 35 | 74689 | 8 | True |
| 3 | H_A | 4/4 | 32 | 25923 | 8 | True |
| 4 | H_A | 4/4 | 31 | 92045 | 8 | True |
| 5 | H_B | 16/16 | 27 | 6113 | 8 | True |
| 6 | H_A | 4/4 | 31 | 223800 | 8 | True |
| 7 | H_A | 4/4 | 31 | 12171 | 8 | True |
| 8 | Y0_type | 16/16 | 24 | 41041 | 8 | True |
| 9 | H_A | 4/4 | 29 | 317491 | 8 | True |
| 10 | H_A | 4/4 | 25 | 102647 | 8 | True |

All 11/11 `success=True`, `involution=True`, `stabilizes=True`, `sq_ok=True`; each h has exactly 8 fixed lines and 196 transposed pairs. These are explicit certificates that each round18 model is fixed by a conjugate of `B_pseudo` (positive known-orbit evidence independent of membership lists).

## 2. CEGAR stabilizer-avoidance encoding

`src/cegar_worker.py` builds exact-2of8 on 400 line variables: per point 56 negative triples + 8 positive 7-clauses = 25,600 base clauses. Random line-variable permutation, random phases, clause shuffling and solver seed are available; blockers are all-negative 100-literal clauses.

For a recovered involution `h` on lines (8 fixed, 196 pairs `{l,h(l)}`), `D` is `h`-invariant iff `x_l = x_{h(l)}` for every pair. We forbid that subspace with
`OR_{pairs} (x_l XOR x_{h(l)}) = 1`.
CNF: one auxiliary `z_p` per pair with the 4 Tseitin clauses `z <-> a XOR b` (`[a,b,-z],[-a,-b,-z],[a,-b,z],[-a,b,z]`), plus one 196-literal positive clause over all `z_p`. Cost **196 aux vars + 785 clauses per h** (fixed lines impose nothing). An exact 100-literal negative no-good for the found model is added too (1 clause), so the first CEGAR step adds 786 clauses and 196 vars. Before adding, the worker asserts the recovered model itself violates the new clause (all its pair XORs are 0); internal `h` recovery already verifies `h(D)=D`.

**Initial constraints for CEGAR arms with `--init-round18-h 1`:** 25,600 base + blockers (pool plus the 11 round18 masks) + 11×785 = 8,635 preloaded stabilizer clauses; `nvars = 400 + 11×196 = 2556`.

**Model CEGAR-0 and the one completed iteration** (`cegar_g42_pool10080_s5101`, glucose42, seed 5101, perm1, rndphase1, shuffle1, pool10080):
* initial: 10,080 pool blockers + 11 round18 masks = 10,091 blocker clauses; total `44,326` clauses, `2,556` vars;
* model returned at `solve_elapsed=235.892 s`; transport walk hit known1428 at step `80324` in `7.078 s`, recovering verifying `h` (`h_matrix=[[6,6,4,6],[6,0,6,5],[1,0,1,1],[0,1,1,0]]`, 8 fixed/196 pairs);
* CEGAR step: exact no-good (1) + 196 XOR gadgets ×4 (784) + big OR (1) = **786 clauses added**, `nvars 2556 -> 2752`, `clauses 44326 -> 45112`; then idx=1 solve resumed.
* **No second model was persisted.** The log's last line is `MODEL idx=0` at wall 21:18:27 JST and has no INTERRUPT/DONE line for idx=1; the process was lost in the session gap (~21:21 JST). The idx=1 solve is therefore censored, not reported as UNSAT/timeout.

A second arm `cegar_g42_pool10080_s5201` (seed 5201) and baseline `cegar_g42_poolnone_s5202` (no preloaded h constraints, nvars400/25611 clauses) plus `cegar_g42_poolnone_s5203` were launched at 21:20:07 JST; they only logged `solver_built` (last writes 21:20:17 JST) before the gap. No extra model or DONE line survived. Those are also censored. First-wave arms `cegar_g42_poolnone_s5102`, `cegar_c195_pool10080_s5103`, `cegar_c153_pool1621_s5104`, `cegar_g42_pool1428_s5105` logged only startup/solver-built lines and have no model rows; censored.

## 3. Round19 models (independent validation + exact Aut + transport)

`src/quick_check.py` independently re-parses every raw model row, recomputes loads/profile/memberships and a Python transvection walk from a fresh seed; `bin/ir_aut_m2.exe out/geometry.txt out/tasks.bin out/aut_results.jsonl 4 4096` runs exact line-graph and coloured-bipartite individualization-refinement enumeration; `src/finalize.py` revalidates again and writes `results.jsonl`, `results_summary.json`, `summary.json`.

| idx | source arm | solver / key config | solve elapsed | hex (full witnesses in results.jsonl) | profile | Aut line/bip | complete (nodes) | overlap Y0 | in old1428 / known1621 / known10080 | walk hit known1428 (worker; independent quick_check) | h fixed/pairs, verified |
|---:|---|---|---:|---|---|---|---|---|---|---|---|
| 0 | `cegar_g42_pool10080_s5101` | glucose42 seed5101 perm1 rndphase1 shuffle1 pool10080 init11 | 235.892 s | `881580806884281940083480940c82088a40490509048680414864200c4420c61090090a0a0b00a21406041908a1461409a0` | H_A | 4/4 | True (101/101) | 23 | 0 / 0 / 0 | 80324; 66219 (final seed) | 8/196, True |
| 1 | `xor_g42_h1_sz200_none_s4105` | glucose42 seed4105 perm1 rndphase1 shuffle1 poolnone 1 hash of 200 lines, rhs1 | 242.335 s | `22a09444820148248888c4010c0c61081a00844524510880460501a884104425044a221010318c0c03011142218834060382` | H_A | 4/4 | True (101/101) | 33 | 0 / 0 / 0 | 5266 (first quick_check seed); 24673 (final seed) | 8/196, True |

Both have `valid=True`, `n_lines=100`, distinct lines 100, `loads_hist={"2":400}`, `aut_line_complete=True`, `aut_bip_complete=True`, `asymmetric_trivial_aut=False`, `new_orbit_candidates=0`. Aut counts are complete far below cap4096. The XOR model's logged parity hash (200 original line indices, target rhs 1) independently evaluates to odd parity `1`. Worker-recorded h matches the matrix-derived line permutation and independent walk-recovered h; `results.jsonl` stores both h matrices/permutations (worker h for CEGAR-0; quick_check h for XOR model and CEGAR-0).

## 4. Worker outcomes (JST, 2026-12-26)

### XOR-hash SAT (8 arms launched 21:04:30–32; `src/xor_worker.py` round18 bug fix)

Round18's startup crash came from an eager `ps.Glucose41` lookup while building the backend map. `src/xor_worker.py` now builds the map only from available backends (and drops absent Glucose41); the Tseitin XOR-chain encoder itself was exercised: every arm built a solver and started solving. Random subset sizes/targets are in each `logs/xor_*.log` `hash_specs` line (SHA of artefacts noted in summary).

| tag | solver | hashes×size | pool | perm/rndphase | nvars | clauses | models | outcome / last evidence |
|---|---|---|---:|---|---:|---:|---:|---|
| `xor_g42_h1_sz200_none_s4105` | glucose42 | 1×200 | none | 1/1 | 599 | 26397 | **1** | DONE: idx0 at 242.33 s; idx1 ran 535.81 s then interrupted at total 780.06 s |
| `xor_g42_h2_sz128_1621_s4106` | glucose42 | 2×128 | 1621 | 0/1 | 654 | 28239 | 0 | DONE: idx0 interrupted after 778.88 s, total 781.02 s |
| `xor_g42_h3_sz96_10080_s4107` | glucose42 | 3×96 | 10080 | 1/1 | 685 | 36823 | 0 | DONE: idx0 interrupted after 808.86 s, total 811.45 s (interrupt latency) |
| `xor_c195_h1_sz200_none_s4101` | cadical195 | 1×200 | none | 1/0 | 599 | 26397 | 0 | CENSORED: only START/solver_built persisted |
| `xor_c195_h2_sz128_1621_s4102` | cadical195 | 2×128 | 1621 | 1/1 | 654 | 28239 | 0 | CENSORED: only START/solver_built persisted |
| `xor_c153_h1_sz200_1621_s4103` | cadical153 | 1×200 | 1621 | 1/1 | 599 | 28018 | 0 | CENSORED: only START/solver_built persisted |
| `xor_c153_h2_sz128_10080_s4104` | cadical153 | 2×128 | 10080 | 0/1 | 654 | 36698 | 0 | CENSORED: only START/solver_built persisted |
| `xor_c300_h1_sz160_1428_s4108` | cadical300 | 1×160 | 1428 | 1/1 | 559 | 27665 | 0 | CENSORED: only START/solver_built persisted |

All used shuffle=1. The five Cadical/C300 logs end at solver_built (last writes 21:04:31–34 JST); no model row or INTERRUPT/DONE line was written before the session gap, so their zero is not evidence of infeasibility and not a completed timeout. The three Glucose42 DONE lines are solver-reported maxtime interrupts, not UNSAT. The single XOR model is valid and new as a literal mask, but classified as known-orbit H_A transport.

### CEGAR SAT (8 arms launched 21:13:31–35 and 21:20:07)

All arms used `--maxtime 840` (first wave) or `610` (extra), `--walksteps 3000000`, and the same standard 25,600-clause exact-2of8 base. `init_h` is number of preloaded round18 stabilizer NAE constraints (11 = 8,635 clauses / 2,156 aux vars; 0 = baseline).

| tag | arm/wave | solver | seed, perm/rnd/shuf | pool | init_h | nvars | clauses | models | outcome / last evidence |
|---|---|---|---:|---|---:|---:|---:|---:|---|
| `cegar_g42_pool10080_s5101` | wave1 | glucose42 | 5101, 1/1/1 | 10080 | 11 | 2556 | 44326 | **1** | MODEL idx0 at 235.89 s / total 249.94 s incl. transport; CEGAR_ADD 786 clauses -> nvars2752/clauses45112; idx1 resumed; log last write 21:18:27, no DONE (censored before second model) |
| `cegar_g42_poolnone_s5102` | wave1 | glucose42 | 5102, 0/1/1 | none | 11 | 2556 | 34246 | 0 | CENSORED: only START/solver_built persisted |
| `cegar_c195_pool10080_s5103` | wave1 | cadical195 | 5103, 1/1/1 | 10080 | 11 | 2556 | 44326 | 0 | CENSORED: only START/solver_built/configure persisted |
| `cegar_c153_pool1621_s5104` | wave1 | cadical153 | 5104, 0/1/1 | 1621 | 11 | 2556 | 35867 | 0 | CENSORED: only START/solver_built/configure persisted |
| `cegar_g42_pool1428_s5105` | wave1 | glucose42 | 5105, 1/0/1 | 1428 | 11 | 2556 | 35674 | 0 | CENSORED: only START/solver_built persisted |
| `cegar_g42_pool10080_s5201` | extra | glucose42 | 5201, 0/1/1 | 10080 | 11 | 2556 | 44326 | 0 | CENSORED: launched 21:20:07, only START/solver_built persisted |
| `cegar_g42_poolnone_s5202` | extra baseline | glucose42 | 5202, 1/0/1 | none | 0 | 400 | 25611 | 0 | CENSORED: launched 21:20:07, only START/solver_built persisted |
| `cegar_g42_poolnone_s5203` | extra | glucose42 | 5203, 1/1/0 | none | 11 | 2556 | 34246 | 0 | CENSORED: launched 21:20:07, only START/solver_built persisted |

No DONE/interrupt/UNSAT lines survived for any CEGAR arm; only `cegar_g42_pool10080_s5101` produced a model, and it was in the second solve (idx1) when lost. PIDs/config metadata are in `out/xor_pids.json`, `out/cegar_pids.json`, `out/cegar_pids_extra.json`.

## 5. Interpretation and honest limits

* Every round19 model is a new explicit mask but has exact non-trivial Aut and a literal transport walk into known1428 with a recovered explicit `h=gBg^-1` stabilizing it. Thus both are known-orbit (pseudo-involution) transports, consistent with the tracked K3435/K3446 picture; they are not new-orbit or asymmetric discoveries.
* The CEGAR mechanism is genuinely implemented and verified end-to-end, but only **one** model/iteration completed before the shared run was interrupted. Excluding `Fix(h)` for 11 round18 conjugates plus model CEGAR-0's conjugate removes only a tiny fraction of the huge known orbit; no conclusion about existence/non-existence of trivial-Aut 2-covers follows. A meaningful CEGAR test would need many sequential iterations and/or stronger multi-symmetry exclusion.
* XOR-hash constraints were correctly encoded this time and did yield one model, but random parity targets did not escape the symmetric basin in the one surviving cell; the zero-model cells are bounded/censored observations, not hardness or infeasibility evidence.
* No CP-SAT arms were run in round19. Scratch size is ~2.6 MB (well under 200 MB). No tracked edits, commits, or pushes occurred.

## 6. Reproduce (all paths scratch-relative; inputs tracked read-only)

```powershell
cd scratch/cegar-asym-round19
python -u src/prep_transvections.py          # rebuilds transvections.bin/mats, known1428 hex (~46 s)
python -u src/extract_round18.py             # recovers/verifies 11 round18 stabilizers (~80 s)
# search arms (see results_summary.json:workers for every command/config/seed):
python -u src/cegar_worker.py --solver glucose42 --tag cegar_g42_pool10080_s5101 --seed 5101 --perm 1 --rndphase 1 --shuffle 1 --pool 10080 --maxtime 840 --walksteps 3000000
python -u src/xor_worker.py --solver glucose42 --tag xor_g42_h1_sz200_none_s4105 --seed 4105 --perm 1 --rndphase 1 --shuffle 1 --pool none --hashes 1 --hash_size 200 --maxtime 780
# classification/finalization:
python -u src/quick_check.py                 # independent validation, profiles, fresh walks, Aut batch input
bin/ir_aut_m2.exe out/geometry.txt out/tasks.bin out/aut_results.jsonl 4 4096
python -u src/finalize.py                    # results.jsonl, results_summary.json, summary.json
```

## 7. Files

`README.md`, `REPORT.md`, `results.jsonl` (2 full records incl. h witnesses), `results_summary.json` (full worker tables, counts, hashes), `summary.json` (compact), `src/` (`prep_transvections.py`, `transport.py`, `extract_round18.py`, `xor_worker.py` fixed, `cegar_worker.py`, `quick_check.py`, `finalize.py`, copies of round18 `common.py`, `spwalk.c`, `ir_aut_m2.c`), `bin/` (`ir_aut_m2.exe`, `spwalk.exe`), `models/` (2 raw worker model rows), `logs/` (all worker logs + `finalize.log`), `out/` (`transvections.bin`, `transvection_mats.npy`, `known1428_hex.txt`, `round18_transports.json`, `geometry.txt`, `tasks.bin`, `quick_check.json/.log`, `aut_results.jsonl`, pids JSONs, `prep_meta.json`).
