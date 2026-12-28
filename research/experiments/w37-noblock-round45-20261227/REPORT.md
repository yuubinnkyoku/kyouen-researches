# Round45 task-217 — fixed-P no-new-block for idx57 (and secondary idx16/18)

## Bottom line

- **idx57 fixed-P no-new-block: PySAT `MapleChrono` reported UNSAT** on the formula
  `residual.cnf + 12 fixed-P unit clauses + 8 full-model blocking clauses + 2 short known-singleton-block clauses`
  (`both` mode) after **912.581 s** wall / **1,901,490 conflicts**, exit code 0, result JSON
  `runs/idx57_proof_w1/idx57_maplechrono_both.json`.
- **DRAT status:** this UNSAT result is **solver-reported, not DRAT-certified**. MapleChrono in this PySAT build
  does not emit a proof (`get_proof()` is empty even on a toy UNSAT formula). The two CaDiCaL proof runners
  (`cadical195` and `cadical300`, `both`) were killed at the 1230 s external wall without returning a result;
  no proof file exists. Thus the task's strict condition "UNSAT verified by drat-trim" is **not met for the
  whole no-new-block formula**. If MapleChrono's UNSAT answer is trusted, then the fixed-P exact count is **8**;
  the fully machine-checked whole-formula statement remains open by this report alone.
- No SAT/excess model was found by any worker. All known idx57 models and all known blocks were accounted for.
- Secondary idx16/18: 300 s MapleChrono/CaDiCaL300 runs; see final table/status below (no positive implied).

## 1. Rebuilt inputs and independent checks

Tracked round44 scratch data (`known_X.npy`, `known_pms.npy`) was gone, so it was rebuilt from tracked census
artifacts only, under `scratch/noblock-round45`:

- `common.py:load_instance()` reads tracked `research/experiments/w37-c4-sat-enum-round40-20261227/residual.cnf`
  and checks SHA256 `cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd`, 372 variables,
  20,712 clauses; reconstructs 400 lines x 8 points, demand `{0:4,1:24,2:372}`, 12 pair / 144 singleton /
  216 neutral candidate variables.
- `prep.py` rebuilt `known_X.npy` and `known_pms.npy` from tracked round41 `generated_raw_masks.tsv`.
  It validated the known models for idx57/16/18 and matched their block metadata exactly against tracked
  round44 `known_blocks.json`. (The optional full 37,296-model pure-Python revalidation was killed as too slow;
  it had already written the arrays. Known idx57/16/18 validation and frequency/table matching passed.)
- `solver.py` with tracked round44 `--block-mode fixknown` reproduces **both** round44 per-block CNFs byte-for-byte:
  - idx57 k0: 20,872 clauses, 363,671 text bytes, SHA256
    `99d7236fa008b29377c3ac5a7fee40c76991788cbe53b33cef3d8934609fe046` (matches `proof_manifest.json`).
  - idx57 k4: 20,872 clauses, 363,667 text bytes, SHA256
    `d12f784bbe1fcae07c1ece9438574b4c8d26e178b5c56486e0c96674d859e6e4` (matches manifest).
- Freshly compiled `drat-trim.exe` (official `marijnheule/drat-trim` source, patched `getc_unlocked` -> `getc`
  for MinGW, `gcc -O3`) was used, not the round44 binary.

## 2. Fixed-P formulas for idx57

idx57 = census orbit representative with `k=4`, pair mask `pm=387` (pairs `[0,1,7,8]`), 8 known masks in
2 singleton blocks (4 each, labels `O4`x4 and `O6`x4).

| mode | construction | clauses | text bytes | SHA256 |
|---|---|---:|---:|---|
| `allvars` | residual +12 pair units +8 full-model clauses length 96 | 20,732 | 364,806 | `1568c82d9021cdccb6f78f0737a461081781a9c320bb9c0bcb554faad4433797` |
| `both` | `allvars` +2 short clauses length 16 negating the selected singleton variables of each known block | 20,734 | 365,078 | `7d255484e583427f09d7e4ad5cf9eca776631c7b68f2cf9c52cee387b40f7303` |

Every known idx57 mask satisfies the raw residual CNF, the 12 pair units, and has 96 selected candidates;
each full-model blocking clause is false on exactly its corresponding known mask. The two short clauses
exclude the two known singleton blocks. They are **entailed** by residual+units because round44 proved each
block has exactly its 4 known neutral completions with DRAT: for a fixed pair/singleton assignment, blocking
the known neutral completions is UNSAT. So `both` and `allvars` have the same satisfying assignments
(completions outside the 8 known masks). `both` was used for the w1 portfolio as the strongest equivalent form.

## 3. Portfolio results

Runtime: `runner.py` launches each `solver.py` as a separate Python process; threads cannot interrupt CaDiCaL
through PySAT, so after 1230 s wall the runner kills remaining processes with `taskkill /F /T`.
6 workers (<=6 cores) were used for idx57:

| worker | solver | formula | proof requested | status | wall / detail |
|---|---|---|---|---|---|
| `c195_both_proof` | CaDiCaL195 | both | yes | EXTERNAL_TIMEOUT at 1230 s | no result, no proof |
| `c300_both_proof` | CaDiCaL300 | both | yes | EXTERNAL_TIMEOUT at 1230 s | no result, no proof |
| `c195_allvars` | CaDiCaL195 | allvars | no | EXTERNAL_TIMEOUT at 1230 s | no result |
| `maplechrono_both` | MapleChrono | both | no (unsupported) | **UNSAT, exit 0** | **912.581 s**, restarts 3699, conflicts 1,901,490, decisions 2,186,411, propagations 92,737,572 |
| `glucose42_both` | Glucose42 | both | no | EXTERNAL_TIMEOUT at 1230 s | no result |
| `c153_both` | CaDiCaL153 | both | no | EXTERNAL_TIMEOUT at 1230 s | no result |

Raw evidence: `runs/idx57_proof_w1/idx57_maplechrono_both.json`, worker `.log` files, and
`runs/idx57_proof_w1/portfolio.json` (wall 1234.87 s). The MapleChrono process exited normally well before
the kill limit; its JSON records `sat: false, status: UNSAT, timedout: false`.

`verify.py` is ready to run drat-trim on any solver-emitted proof; it found zero UNSAT JSONs with proof
files in w1 because the CaDiCaL proof workers never returned and MapleChrono does not write proofs.

### What is and is not established

1. **Solver-reported result:** MapleChrono says the equivalent `both` formula is UNSAT, i.e. no completion
   of fixed P lies outside the 8 known models. Combined with the known counts inside each block this gives
   fixed-P count **8** conditional on trusting that UNSAT result.
2. **Machine-checked part:** all 30 tracked round44 per-known-block exactness proofs (idx57 k0,k4; idx16/18
   14 each) were independently re-verified by our fresh `drat-trim.exe`: **30/30 `s VERIFIED`, exit 0**
   (`block_proof_reverification.json`, 19.1 s total). This is what justifies the short clauses and the
   per-block exact counts 4+4.
3. **Not attained:** a deletion-allowing raw DRAT trace for the whole fixed-P no-new-block formula verified
   by drat-trim. CaDiCaL195 and CaDiCaL300 proof runs were still searching at 1230 s (machine was shared
   with ~17 other solver processes). PySAT's MapleChrono returned no proof, so the whole-formula result is
   not independently certificate-checked. There is no claim of a DRAT-verified exact total from this task.
4. No SAT witness or excess model exists in any output directory.

## 4. Secondary idx16/18

See `runs/idx16_18_w2/portfolio.json` and worker logs. 4 workers were launched at 11:31:34 with a 300 s
external wall (`MapleChrono both` and `CaDiCaL300 both proof` for each of idx16 and idx18); their final
statuses are collected in `summary.json` and the table below.

| idx | worker | solver | formula | proof | status at 300 s external wall |
|---|---|---|---|---|---|
| 16 | `maplechrono_both` | MapleChrono | both | unsupported | EXTERNAL_TIMEOUT |
| 16 | `c300_both_proof` | CaDiCaL300 | both | yes | EXTERNAL_TIMEOUT (no result/proof) |
| 18 | `maplechrono_both` | MapleChrono | both | unsupported | EXTERNAL_TIMEOUT |
| 18 | `c300_both_proof` | CaDiCaL300 | both | yes | EXTERNAL_TIMEOUT (no result/proof) |

All four worker logs contain only the `[setup]` line; no SAT/UNSAT JSON or proof was produced. `both` CNF
hashes: idx16 `02a11cf096e66065c4117739572a82c92c12e3ad6d9186529b3bf156d393fe24` (20,752 clauses),
idx18 `614b9899d90b80d92402429c785e200ef16a2b1bacc2a00ef204a8cfc2e5e560` (20,752 clauses).
These are bounded negatives only; known-block exactness for idx16/18 (14 each) was re-verified from round44
DRAT proofs, but no no-new-block conclusion is claimed for either orbit.

## 5. Artifacts and reproduction

All artifacts are new under `scratch/noblock-round45/` only (small: scripts, logs, JSONs, drat-trim binaries).
No commits and no tracked edits were made by this task.

```
cd scratch/noblock-round45
python prep.py                       # rebuilds arrays; validates idx57/16/18 known models
python -u runner.py --jobs jobs_w1.json --tlim 1230 --tag idx57_proof_w1
python -u runner.py --jobs jobs_w2.json --tlim 300  --tag idx16_18_w2
python verify.py --dir runs/idx57_proof_w1
python finalize.py                   # summary.json + formula hashes
```
