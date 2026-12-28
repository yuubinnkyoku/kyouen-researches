# Round44 pair-count task-212 — independent fixed-P census validation and DRAT-certified per-known-block exact counts (full fixed-P exactness still needs no-new-block exclusion)

## Bottom line

- **Independent validation passed for all 37,296 tracked census masks**: every mask selects exactly 96 of the 372 residual candidates, satisfies all 20,712 raw clauses of tracked `residual.cnf` (zero violations), and induces exact point loads equal to `dem` on all 400 points (zero violations). There are 148 distinct fixed pair subsets `P`, partitioning all 37,296 masks.
- **Fixed-P known-model extraction** (from the census alone, bit membership of the 12 pair variables): idx57 `pm=387, k=4, pairs=[0,1,7,8]` has **exactly 8 distinct known masks**; idx16 `pm=70, k=3, pairs=[1,2,6]` has **14**; idx18 `pm=73, k=3, pairs=[0,3,6]` has **14**. Other extracted known frequencies match the round42 table: idx0 15552, idx1 1344, idx2 132, idx4 72, idx13 80.
- **New DRAT-certified exact result per known singleton-block**: for each of the 30 known blocks (idx57: 2 blocks; idx16: 14; idx18: 14), fix the pair variables to `P` and fix every singleton variable (selected ones true, all other singleton variables false), then add blocking clauses for the known neutral completions of that block. CaDiCaL195 returns **UNSAT for all 30 blocks**, and the deletion-free additions-only DRAT trace is **verified by independently compiled drat-trim (`s VERIFIED`, exit 0) for all 30**. Therefore, within every known block, the exact neutral-completion counts are: idx57 blocks of sizes **4 and 4** (sum 8); idx16 **14 blocks each exactly 1** (sum 14); idx18 **14 blocks each exactly 1** (sum 14).
- **What is proved vs. still open**: all census masks are valid models, and the known blocks contribute *exactly* the counts above (no extra neutral completion hides inside a known block; DRAT-certified). The remaining gap for the full fixed-P exact count is proving that **no other singleton block is feasible**. Neither the fixed-P formula excluding known blocks (`blocksonly`) nor the fixed-P formula with all known full models blocked returned UNSAT/SAT within the timebox; no excess model or outside witness was found. Thus the count of completions inside the known blocks is independently exact, but an excess outside those blocks is not yet excluded by our own computation. Do not state full fixed-P exact counts as unconditionally proved on this report alone.

## 1. Independent instance and census validation

`analyze_fast.py` independently loads tracked `research/experiments/w37-c4-sat-enum-round40-20261227/cnf_meta.json` and `residual.cnf` read-only:

- raw `residual.cnf` SHA256 matches meta: `cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd`; 372 vars, 20,712 clauses.
- 400 lines x 8 points; demand histogram `{0:4, 1:24, 2:372}`; recovered from incidence: 12 pair-lines (D1 endpoints form perfect matching on 24 points; D2 point sets disjoint, 72 D2 points), 144 singletons (6 per D1 endpoint), 216 neutrals. Pair residual variables in order `[3,7,19,22,34,40,48,110,171,233,247,364]`, endpoint pairs `[(0,6),(1,15),(2,14),(3,17),(4,16),(5,13),(7,23),(8,22),(9,21),(10,20),(11,19),(12,18)]`.
- Vectorized validation over all 37,296 masks from tracked `generated_raw_masks.tsv`: row sizes all 96; raw clause violations **0**; incidence load violations **0**; 148 distinct P; weighted census sum over 112 orbit rows = 37,296; known-rep frequencies `{0:15552, 1:1344, 2:132, 4:72, 13:80, 16:14, 18:14, 57:8}` all equal table `known_per_subset_count`.

## 2. Known-block structure for idx57/16/18

All known masks for a fixed P are distinct. Grouping by the selected singleton-variable set (`block`) and neutral-variable set:

- **idx57** (k=4): 8 models in **2 blocks**, each block has **4** neutral completions. Block 0 labels `O4`x4; block 1 labels `O6`x4. All other 8 of the 12 pair-line variables are false (fixed by P); each remaining D1 endpoint picks one of six singletons.
- **idx16** (k=3): 14 models in **14 blocks**, each block has exactly **1** known neutral completion. Labels by block index: `O1`x4, `O2`x8, `O3`x2 (blocks 0–3, 4–11, 12–13).
- **idx18** (k=3): 14 models in **14 blocks**, each block has exactly **1** known neutral completion. Labels: `O1`x8, `O2`x4, `O5`x2 (blocks 0–7, 8–11, 12–13).
- Mask labels and exact block memberships are in `known_blocks.json`; full 372-variable selected rows are saved in `known_X.npy` (pair masks in `known_pms.npy`).

Note: capacity-only pruning of singleton blocks after fixing selected pair lines is far too weak (idx57 probe found 4,156,420 capacity-feasible block assignments and hit its 5M-node limit without exhausting), so the no-new-block exclusion cannot be replaced by simple D2 capacity backtracking.

## 3. DRAT-certified exact neutral counts within every known block

For each known block (30 total):
1. Base = all 20,712 raw residual clauses.
2. Units fix all 12 pair variables according to P and **all 144 singleton variables**: selected singleton vars true, every other singleton var false (156 unit clauses total).
3. Block clauses negate exactly the neutral variables selected in each known completion of that block. Only the 216 neutral vars remain free.
4. `Cadical195` (PySAT 1.9.dev27, proof logging on) solves to **UNSAT**.
5. Extracted full proof; additions-only deletion-free trace ends with empty clause `0`; written `*.additions.drat`; CNF exactly as fed solver written `*.cnf`; independently compiled `drat-trim.exe` (source downloaded from official `marijnheule/drat-trim` master, patched only `getc_unlocked`->`getc` for Windows compile) reports `s VERIFIED` exit 0 for **30/30**.

Outcome table:

| idx | P pair mask | known models | known blocks | block sizes (neutral completions) | per-block UNSAT+DRAT VERIFIED | sum inside known blocks |
|---|---:|---:|---:|---|---:|---:|
| 57 | 387 | 8 | 2 | 4, 4 | 2/2 | **8** |
| 16 | 70 | 14 | 14 | 1 x14 | 14/14 | **14** |
| 18 | 73 | 14 | 14 | 1 x14 | 14/14 | **14** |

All 30 blocks' CNF hashes, proof hashes, line counts, solver conflicts/times, and drat-trim status are in `proof_manifest.json`; raw JSON logs are in `blocks_exact/idx*_k*.json`. Certificate files are `blocks_exact/idx{57,16,18}_k{rep}.cnf`, `.additions.drat` (verified), `.full.drat` and `.full.drat.xz` (raw solver trace including deletion lines, retained for provenance). Example idx57 k=0: CNF SHA256 `99d7236fa008b29377c3ac5a7fee40c76991788cbe53b33cef3d8934609fe046`, 20,872 clauses, solve 0.063 s / 12 conflicts, additions proof 189 lines SHA256 `4f98fad54631eaa8d32f5d7545d8b965a7311280ab3702a47f3a4481efa64b9b`, drat-trim exit 0 `s VERIFIED`.

Because each known completion was independently validated as a model of the raw CNF, the UNSAT proof for its block rules out every other neutral completion in that block; so the block counts are exact, not merely expected counts.

## 4. No-new-block attempts (bounded negative only)

Full fixed-P + block clauses (all selected variables of each known model negated) and the projected variant excluding only known singleton blocks were attempted on idx57 with external process timeouts (CaDiCaL cannot be interrupted from a Python thread here, so each worker is a separate process killed/collected by `run_portfolio.py`):

- Wave1 `idx57w1` (150 s runner limit, actual wall ~179 s), full-model blocking: cadical195, cadical300, cadical153, cadical103, glucose42, maplechrono, mergesat3 all `EXTERNAL_TIMEOUT`; kissat404 exited `3221225477` (Windows access violation) with no result. No SAT model, no UNSAT.
- `idx57blocksonly` (190 s limit, wall 212 s), clauses negating only known singleton blocks: cadical195, cadical300, cadical153, glucose42, maplechrono all `EXTERNAL_TIMEOUT`. No SAT model, no UNSAT.
- Wave1 idx16 (`idx16w1`, 150 s): cadical195, cadical300, maplechrono, mergesat3 all `EXTERNAL_TIMEOUT`.
- Wave1 idx18 (`idx18w1`, 150 s): cadical195, cadical300, maplechrono, mergesat3 all `EXTERNAL_TIMEOUT`.
- Final tuned CaDiCaL195 portfolio `idx57w2_tuned` (285 s limit; unsat/plain/elim/lucky options, alternates blocksonly/allvars/singneut, known-phase variant) is recorded in `runs/idx57w2_tuned/portfolio.json` and `summary.json`; see those for its final statuses. It found no SAT witness in the timebox.

No excess model was emitted: every SAT model check path in `solve_block.py` revalidates 96 selected candidates, exact loads, raw-CNF satisfaction, fixed-P match, distinctness from known masks, and would write `*.EXCESS.json`; no such file exists.

## 5. Status

- **Attained exact counts (inside known blocks, DRAT-certified)**: idx57 = 8, idx16 = 14, idx18 = 14, assuming only the known singleton blocks; in particular every known block's neutral-completion count is independently exact.
- **Open**: no-new-block UNSAT proof for full fixed-P exactness. No excess witness; no claim `T = 37296` or full fixed-P exactness independently established by this task.
- All artifacts are NEW under `scratch/pair-count-round44/` only (~263 MB at report time, limit 800 MB). No commits, no tracked edits.

## Reproduction

```
python scratch/pair-count-round44/analyze_fast.py
python scratch/pair-count-round44/run_all_blocks.py          # parallel 16 workers, writes blocks_exact/ + manifest inputs
python scratch/pair-count-round44/run_portfolio.py --idx 57 --tlim 150 --tag idx57w1 --jobs "cadical195:c195:none:allvars:1;..."
```
