# lrat-pilot-round27 — per-tuple machine-checked DRAT certificates for all 16,807 normalized a=23 crosser tuples

Scratch-only deliverable (`scratch/` is git-ignored). **No commits and no tracked edits.**
Everything is under `scratch/lrat-pilot-round27/` (about 378.3 MiB / 396,681,441 bytes at finalization, dominated by the retained 357.84 MiB of xz-compressed DRAT proofs; under the 500 MiB cap).

## Headline

**Every one of the 16,807 round25 normalized a=23 crosser tuples now has its own exact fixed-tuple CNF that was proved UNSAT by CaDiCaL 1.9.5 with proof logging, and whose retained proof was independently checked `s VERIFIED` by drat-trim.**

| quantity | value |
|---|---:|
| tuples / indices | **16,807** (`0..16806`, all distinct) |
| `UNSAT_VERIFIED` rows | **16,807 / 16,807** |
| SAT / unknown / proof failures / missing | **0 / 0 / 0 / 0** |
| final proof mode | deletion-free DRAT additions (`deletion_free` for all 16,807) |
| drat-trim result | **VERIFIED 16,807 / 16,807**, exit code 0 for all |
| drat-trim RAT lemmas in core | **0** for every row (all core lemmas RUP; 635,122,438 resolution steps total) |
| stored compressed proofs | 16,807 `.additions.drat.xz` files, **375,222,968 bytes = 357.84 MiB** |
| decompressed deletion-free proofs | **1,627,356,324 bytes = 1.5156 GiB** raw ASCII DRAT |
| xz compression ratio | 0.23055 |
| proof raw size | min 25,284 B; median 75,558 B; mean 96,826 B; max 17,923,276 B (idx **9219**) |
| proof xz size | min 6,520 B; median 18,712 B; mean 22,325 B; max 3,585,236 B (idx **9219**) |
| CaDiCaL `solve()` time | sum **2,873.5125 s**; mean 0.1710 s; median 0.1495 s; min 0.0436 s; max **14.2158 s** (idx9219) |
| CaDiCaL conflicts | sum **21,999,482**; mean 1,308.95; median 1,182; min 304; max **206,135** (idx9219) |
| drat-trim verification time | sum **6,560.811 s** (checker-reported); mean 0.3904 s; median 0.368 s; max 16.044 s (idx9219) |
| CNF sizes | variables 4,985..5,317 (base 4,131..4,161); clauses 35,991..38,339 |
| CNF totals | 84,698,737 variables; 611,657,711 clauses across all tuples |
| stored-artifact integrity | rehashed all 16,807 xz + decompressed raw proofs: **0 mismatches** |
| independent post-run recheck | deterministic sample **209 / 209** fresh drat-trim runs VERIFIED, CNF regeneration hashes and xz/raw hashes match |

The single hard tuple is **idx 9219** (`1,13,19,25,34,42,44,50`; uniquely the only tuple with m=|C12|=126, 5,317 variables, 38,339 clauses). It accounts for 206,135 conflicts, 14.2158 s solve, 17,923,276 B raw / 3,585,236 B compressed proof (305,165 additions), 7,472,751 core resolution steps, and 16.044 s drat-trim time. Excluding it, the next-largest compressed proof is 242,484 B and the next-largest solve is 1.9394 s, so all other 16,806 tuples are small.

**Timing of the certificate production (JST, 2026-12-27):**

- Attempt 1: start 16:32:57, 16 workers, 7,873 rows verified in 610.3 s when the pool died; one worker hit PySAT/CaDiCaL `error('Cannot create proof file pointer!')` on idx7886 after about 490 proof-logged solves in the same process. See `ALERT_EXCEPTION_idx07886.json`; this was an infrastructure failure, not a SAT or proof failure. All 7,873 proofs retained.
- Attempt 2 (`--resume`): 16:46:30, 12 workers, added 480 rows (total 8,353) by 16:47:13, then the Windows `ProcessPoolExecutor(max_tasks_per_child=…)` recycling stalled. Parent only was stopped; all proofs retained.
- Attempt 3 (`--resume`, **final**): 16:49:15 → **17:03:57**, 12 workers, **fresh bounded process pool per 300-tuple chunk** (at most 25 proof-logged solves per worker lifetime), 29 pool generations. 8,454 new rows in **853.78 s** at 9.90 rows/s, 0 bad attempts, 0 chunk retries, 0 alerts. Combined ledger: 16,807 verified rows, 16,807 intact proof files. `full/run_resume2.log` is the clean final run log.

**Scope and conditional reading (do not overclaim).** This is a machine-checked DRAT certificate for every fixed-tuple CNF, with a paper-and-audit correspondence between a tuple's trades and models of its CNF (§2 of REPORT and the a24 controls). It is **not** a Lean/Coq formalization: neither the round22 normalization/WLOG reduction, nor the encoding equivalence, is itself checked by a proof assistant. Conditional on (i) the prior tracked round22 normalization producing exactly these 16,807 tuples, (ii) the soundness/completeness argument for the direct encoding below and (iii) trusting the independent drat-trim checker, this certifies that **no normalized partial-spread trade of size a=23 exists**. It does not classify other a, nonpartial/asymmetric questions, or anything beyond the round25 normalized partial-spread setting. It replaces round25's plain exhaustive-run evidence with per-tuple independently checked UNSAT proofs.

## 1. What is encoded (fixed tuple K)

For a fixed ordered tuple `K = (1,13,19,a,b,c,d,e)` from the round25 enumeration (`a∈22..28`, `b∈29..35`, `c∈36..42`, `d∈43..49`, `e∈50..56`), let `L0 = line0 = {0,...,7}`, `Skew0` = the 343 lines meeting neither `L0` point, and

- `Z0 = (⋃_{k∈K} k) \ L0` — always 56 points (8 pairwise-skew crossers, each meeting `L0` once at points 0..7);
- `C12 = { l ∈ Skew0 : l skew to every k∈K }` — the r=0 candidates. Its size depends on the tuple: **m = |C12| ∈ {96,98,99,100,101,102,103,104,111,126}**; for idx0 m=103.
- `Ω = all 400 points \ (L0 ∪ Z0)` — 336 points.

Boolean variables (optimized final layout):

- `x_l`, 1..343 (fixed order for all tuples), for `l ∈ Skew0`: intended meaning `l ∈ P \ {L0}`.
- `y_l`, for `l ∈ C12`: intended meaning `l ∈ N \ K`.
- auxiliaries of two PySAT `mtotalizer` cardinality blocks (x-block cached identically for all tuples; y-block cached by m). Only these auxiliary variables are existentially quantified; the projected `(x,y)` assignment is what matters.

Clauses (`encode.py`):

- **A. Z0 exact cover.** For every `p∈Z0`: `∨_{l∈Skew0, p∈l} x_l` and `¬x_l ∨ ¬x_{l'}` for all pairs. Every Z0 point has exactly 7 such positive-r candidates.
- **B. P size.** `Σ_{l∈Skew0} x_l = 22` (mtotalizer).
- **C. Incidence equality outside `L0∪Z0`.** For every `p∈Ω`, let `X_p={l∈Skew0:p∈l}` (always 7 lines) and `Y_p={l∈C12:p∈l}` (can be empty):
  - `AMO(X_p)` and `AMO(Y_p)`;
  - for each `l∈X_p`: `x_l → ∨_{m∈Y_p} y_m`;
  - for each `m∈Y_p`: `y_m → ∨_{l∈X_p} x_l`.
  If `Y_p=∅`, the first implication family is the unit clauses `¬x_l` for all 7 x-lines through p — correct equality `0=0` at such points. **11,220 tuples have at least one such outside point** (34,560 point-tuple incidences); `audit_tuples.json` records this, and the encoder handles it generically.
- **D. Disjoint sides.** For every `l∈C12`: `¬x_l ∨ ¬y_l`.
- **E. N_extra size.** `Σ_{l∈C12} y_l = 15` (mtotalizer). This is redundantly implied by A–D (see REPORT), retained as a propagation aid and explicitly justified.

**Exact correspondence.** Decode `P={L0} ∪ {l:x_l=1}`, `N=K ∪ {l:y_l=1}`. Soundness and completeness are proved in REPORT §2: every model projects to a normalized partial-spread incidence trade of size 23 for K, and every such trade projects to a model. Thus an UNSAT proof of this CNF rules out every completion of tuple K. The argument is not merely "C++ said so": it is a direct exact-cover/incidence encoding with no symmetry breaking beyond fixing K.

## 2. Proof production, retention and checking

1. Each worker builds the CNF from `encode.py` (`encode_worker_snapshot.py` is the byte-identical target-23 encoder used by the first attempt; `encode_snapshot_vs_final.diff` shows the only later change was generalizing cached bounds for the a24 control; target-23 clauses were verified identical on samples including idx0, idx1, idx7890 and idx16806).
2. `Cadical195(bootstrap_with=clauses, with_proof=True).solve()` must return False (UNSAT). SAT or unknown is an immediate `ALERT_*` and never written as verified.
3. `get_proof()` returns CaDiCaL's text trace. Trace lines beginning `d ` (deletions) are dropped; the remaining **addition-only / deletion-free DRAT** trace is xz-compressed (`preset=6`) to `full/proofs/a23_idxNNNNN.additions.drat.xz` and atomically stored. For idx0 both the original full trace with deletions (`a23_idx0_cadical195.drat`, 165,078 B) and its deletion-free version were each verified by drat-trim.
4. The worker writes the exact clauses it gave CaDiCaL to a temporary DIMACS file, decompresses the stored proof to a temporary file, runs the independently compiled **drat-trim** on that pair, and requires exit code 0 and the line `s VERIFIED`. Only then is the proof kept and a verified row returned. Temporary DIMACS/proofs are deleted; compressed proofs are never deleted.
5. `full/results.tsv` (completion order) and `full/results_sorted.tsv` (sorted by idx, SHA256 `f299553966bab9fe98344806d00054736290777b1be483e8ff68b4c9a3e668b9`) record per tuple: crossers, m, CNF vars/clauses, status, CaDiCaL conflicts/decisions/propagations/restarts/solve_s, proof line counts, raw/xz proof sizes and both SHA256s, CNF SHA256, drat-trim exit/status/time/core lemmas/clauses/resolution steps/RAT count, worker wall, and proof path.
6. `summarize.py` checks exhaustive distinct coverage and recomputes every stored xz SHA256, decompresses every proof, checks raw SHA256/length, ends in `0`, no `d ` lines, exact addition-line count, and no unexpected files: **16,807/16,807 checked, 0 bad** (`full/results_summary_all.json`). `reverify_sample.py` selects 209 tuples (every 100th index plus pilot/crash/heavy-tail boundary indices and top-10 xz/solve/conflict/drat-time tuples), regenerates each CNF independently, requires equality with the worker-recorded CNF SHA256, and runs a fresh drat-trim on the decompressed stored proof: **209/209 VERIFIED, 0 bad** (`full/reverify_sample.json`, 90.84 s).

**Proof checker provenance.** `drat-trim.c` and `lrat-check.c` were copied from tracked `research/experiments/parabola-drat-trim-20261109/vendor/` (upstream https://github.com/marijnheule/drat-trim commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, provenance JSON in that vendor dir). SHA256 source: drat-trim.c `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d`, lrat-check.c `6283834a55a39b2b879ee18e7542ad3e969eba564eee5e4ec28cdf39d68a95d0` (both byte-hash tracked). Compiled locally with GCC 15.2.0: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c` (binary SHA256 `a44dbc6168491a14bffa677b3c6f81b037ae77391d81db850c510f6c9325b571`); lrat-check binary `2391e297f4e4c98752bbf3e84e73b4470a7e7e66e26b11cfc83ae8320044a6fd`. Tool versions/driver hashes are in `provenance.json`.

**Pilot before scaling.** idx0 direct proof: original CNF `a23_idx0_mtotalizer.cnf` (5,078 vars, 36,672 clauses, old pilot variable layout) + full 7,137-line/165,078 B DRAT verified by drat-trim `s VERIFIED` (791 of 3,406 lemmas in core, 27,505 resolution steps, RAT core 0, 0.168 s initial / 0.592 s under load). drat-trim `-L` produced `a23_idx0_core.lrat` (396,058 B), independently verified by `lrat-check.exe` `c VERIFIED`. The final full run re-proved idx0 in the optimized layout (`full/results_sorted.tsv` row0; raw 79,070 B, xz 19,944 B, drat-trim VERIFIED); both layouts are valid, independent certificates for idx0.

## 3. Faithfulness controls and audits

- **a24 positive control, optimized encoder**: tuple idx7890 `(1,13,19,25,31,36,43,51)`, target a=24 (bounds23/16): CNF 5,060 vars, 36,534 clauses. CaDiCaL returned **SAT** (0.32 s, 4,566 conflicts). Decoded trade `P=[0,64,91,95,144,148,159,168,170,176,192,225,241,268,281,291,308,313,337,352,365,374,383,391]`, `N=[1,13,19,25,31,36,43,51,70,88,151,161,163,173,178,227,270,282,306,315,355,370,373,381]` was **VERIFIED** by tracked round25 `verify_found.py` (a=24, sizes24/24, incidence_hist {0:208,1:192}, partial_spread, pairwise skew both sides, equal incidence, exact normalization crossings). See `control_audit.py/.log`, `control_a24_idx7890_verify_input.json`, `control_verify.log`. This is a different valid trade from the tracked FOUND witness, demonstrating the encoder is not overconstrained to one completion.
- **Tracked round25 FOUND witness also accepted**: forcing the x/y projection of the tracked `control24_progress.tsv.FOUND.json` witness (`P=[92,202,...]`, `N=[1,13,19,25,31,36,43,51,73,...]`) via assumptions yielded SAT, and the projected sets equal the tracked P/N exactly (`control_audit.log`). Thus both a fresh decoded model and the original tracked a24 trade satisfy the encoding.
- **All-tuple geometry/identity audit** (`audit_tuples.py` -> `audit_tuples.log/json`, all 16,807 in 14.4 s): generated geometry equals tracked `geom.txt`; `crossers_for_idx` agrees with tracked `progress_final.tsv` for all rows (0 mismatches); every tuple's crossers are pairwise skew, meet L0 exactly at points0..7 with (1,13,19) at (0,1,2); |Z0|=56; `C12` equals the r=0 lines in Skew0 and equals the lines skew to L0 and all crossers; C12 avoids L0/Z0; every Z0 point has exactly 7 positive candidates; every outside point has exactly 7 x-candidates. Distributions (C12 size, positive candidate count, r) are recorded in `audit_tuples.json` and match the m-distribution in the full ledger.
- **Residual risk / trusted base**: the encoding equivalence is a mathematical proof plus finite audits and SAT control, not machine-formalized; PySAT's mtotalizer and CaDiCaL are trusted to generate correct DRAT; drat-trim is the trusted checker. A proof that verifies only shows the encoded CNF is UNSAT, so faithfulness rests on REPORT §2. The deletion-free transformation was checked per row by drat-trim; all 16,807 traces verified with 0 RAT lemmas in core (so no RAT-specific concern remained in any core).

## 4. Artifacts (under `scratch/lrat-pilot-round27/`)

- `README.md`, `REPORT.md` — this summary and the detailed proof/audit report.
- `full/results_sorted.tsv` — **authoritative compact per-tuple ledger** (16,807 rows + header, sorted by idx, 7,235,166 B, SHA256 `f299553966bab9fe98344806d00054736290777b1be483e8ff68b4c9a3e668b9`). `full/results.tsv` is the completion-order raw ledger (same verified rows compacted on resume).
- `full/results_summary_all.json` — full aggregates, distributions, heavy-tail lists and stored-artifact integrity result.
- `full/proofs/a23_idxNNNNN.additions.drat.xz` — 16,807 xz-compressed deletion-free DRAT certificates, 357.84 MiB total, retained in scratch as evidence. Root plans to track only the compact ledger/summaries/scripts/reports, not these 357 MiB proofs.
- `full/reverify_sample.json`, `reverify_sample.py/.log` — post-run independent sample re-verification (209/209).
- `full/run_resume2.log` — clean final run log; `full/run_summary_20261227_170328.json` final summary. `full/run_attempt1.log`, `full/run_summary_attempt1.json`, `full/run_resume.log`, `full/ALERT_EXCEPTION_idx07886.json` are incident evidence for attempts 1–2 (retained; no proof loss).
- Pilot idx0: `a23_idx0_mtotalizer.cnf`, `a23_idx0_meta.json`, `a23_idx0_solve_result.json`, `a23_idx0_cadical195.drat` (full text trace), `a23_idx0_cadical195_binary.drat` (raw PySAT binary proof, not used for checking), `a23_idx0_additions_only.drat`, `a23_idx0_core.lrat`, `drat_trim_a23_idx0.log`.
- Controls/audits: `control_audit.py/.log`, `control_a24_idx7890_decoded.json`, `control_a24_idx7890_verify_input.json`, `control_verify.log`, `verify_found.py`, `common.py` (copies of tracked round25 verifier/geometry helper), `audit_tuples.py/.log/.json`, `control_decoded_found.json`, `proof_logged.py`, `smoke_opt.py`, `profile_one.py`.
- Encoders/runners: `encode.py` (final, target23 final layout + target24 control), `encode_worker_snapshot.py` (first-attempt target23 encoder), `run_all.py` (chunked bounded pool with `--resume`), `summarize.py`, `reverify_sample.py`.
- `provenance.json` — SHA256 of tools, scripts, pilot files and tracked inputs; GCC/Python/PySAT versions.

## 5. Reproduction (from `scratch/lrat-pilot-round27`, PowerShell)

```powershell
# compiler/checkers (tracked vendor sources -> scratch binaries)
gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c
gcc -std=c99 -O2 -Dgetc_unlocked=getc -o lrat-check.exe lrat-check.c

# pilot: original idx0 proof check (full trace with deletions) and LRAT check
.\drat-trim.exe a23_idx0_mtotalizer.cnf a23_idx0_cadical195.drat
.\drat-trim.exe a23_idx0_mtotalizer.cnf a23_idx0_cadical195.drat -L a23_idx0_core.lrat
.\lrat-check.exe a23_idx0_mtotalizer.cnf a23_idx0_core.lrat

# control and audits
python control_audit.py
python verify_found.py control_a24_idx7890_verify_input.json
python audit_tuples.py

# full final pipeline (fresh output directory recommended; proof files are never touched by --resume)
python -u run_all.py --workers 12 --chunk-size 300 --retry-rounds 2 --progress-every 25
# resume only missing indices after any interruption (keeps all existing verified proofs):
python -u run_all.py --workers 12 --resume --chunk-size 300 --retry-rounds 2 --progress-every 25

# aggregation + artifact integrity + post-run sample re-verification
python summarize.py
python reverify_sample.py
```

See [REPORT.md](REPORT.md) for the complete soundness/completeness proof, audit evidence, incident analysis and limits.
