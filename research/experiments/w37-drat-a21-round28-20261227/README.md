# drat-a21-round28 — per-tuple machine-checked DRAT certificates for all 16,807 normalized a=21 crosser tuples

Scratch-only deliverable for task-128 (`scratch/` is git-ignored). **No commits and no tracked edits.**
Everything is under `scratch/drat-a21-round28/` (`422,378,324` bytes = `402.81` MiB at finalization, dominated by `388.39` MiB of retained xz-compressed DRAT proofs; under the 550 MiB cap).

## Headline

**Every one of the 16,807 normalized a=21 crosser tuples now has its own exact fixed-tuple CNF that was proved UNSAT by CaDiCaL 1.9.5 with proof logging, and whose retained proof was independently checked `s VERIFIED` by drat-trim.**

| quantity | value |
|---|---:|
| tuples / indices | **16,807** (`0..16806`, all distinct) |
| `UNSAT_VERIFIED` rows | **16,807 / 16,807** |
| SAT / unknown / proof failures / missing | **0 / 0 / 0 / 0** |
| final proof mode | deletion-free DRAT additions (`deletion_free` for all 16,807) |
| drat-trim result | **VERIFIED 16,807 / 16,807**, exit code 0 for all |
| drat-trim RAT lemmas in core | **0** for every row (all core lemmas RUP; 634,849,627 resolution steps total) |
| stored compressed proofs | 16,807 `.additions.drat.xz` files, **407,253,428 bytes = 388.39 MiB** |
| decompressed deletion-free proofs | **1,720,181,349 bytes = 1.6020 GiB** raw ASCII DRAT |
| xz compression ratio | 0.23675 |
| proof raw size | min 27,313 B; median 81,684 B; mean 102,349.10 B; max 19,066,180 B (idx **9219**) |
| proof xz size | min 7,304 B; median 20,176 B; mean 24,231.18 B; max 3,948,192 B (idx **9219**) |
| CaDiCaL `solve()` time | sum **3,517.4025 s**; mean 0.2093 s; median 0.1669 s; min 0.0360 s; max **33.3474 s** (idx **9219**) |
| CaDiCaL conflicts | sum **23,231,358**; mean 1,382.24; median 1,266; min 292; max **216,241** (idx **9219**) |
| drat-trim verification time | sum **8,403.3830 s** (checker-reported); mean 0.5000 s; median 0.4510 s; max 41.5320 s (idx **9219**) |
| CNF sizes | variables 4,985..5,317 (base 4,035+m = 4,131..4,161); clauses 35,991..38,339 |
| CNF totals | 84,698,737 variables; 611,666,783 clauses across all tuples |
| stored-artifact integrity | rehashed all 16,807 xz + decompressed raw proofs: **0 mismatches** |
| independent post-run recheck | deterministic sample **204 / 204** fresh drat-trim runs VERIFIED, CNF regeneration hashes and xz/raw hashes match |

**Timing (JST, 2026-12-27).** Final run started `2026-12-27 17:27:24` and finished `2026-12-27 18:12:12 (approx from summary-file mtime; JST local)`, elapsed `2687.50` s, 12 workers, fresh bounded `ProcessPoolExecutor` per 300-tuple chunk, `57` pool generations. It verified `16,807` rows in this single uninterrupted run at `6.25` rows/s, stored xz `388.39` MiB / raw `1640.49` MiB, with `0` alerts and `0` incomplete-chunk/retry lines (`full/run_summary_20261227_181212.json`, `full/run_round28.log`). The lower rate than round27's solo 9.9 rows/s reflects CPU contention: the host has 8 cores/16 logical threads at load 100%, and a separate 12-worker round28 a22 run ran concurrently for most of the window. All `solve_s`, drat-trim time and worker-wall figures are wall durations measured under that load, not isolated timings.

**Hard tuple.** The tail is dominated by the single hard tuple idx9219 (m=126, the unique m=126 tuple): raw 19,066,180 B, xz 3,948,192 B = 0.97% of all stored xz bytes, 271,419 addition lines, 216,241 conflicts, solve 33.3474 s, drat-trim 41.5320 s. Excluding it, the next-largest compressed proof is 259,768 B and the next-largest solve is 2.5765 s. This is the same m=126 tuple that dominated round27, with larger wall times under concurrent load.

**Scope and conditional reading (do not overclaim).** This is a machine-checked DRAT certificate for every fixed-tuple CNF, with a paper-and-audit correspondence between a tuple's trades and models of its CNF (REPORT §2 and the a24 controls). It is **not** a Lean/Coq formalization: neither the round22 normalization/WLOG reduction nor the encoding equivalence is checked by a proof assistant. Conditional on (i) the prior tracked round22 normalization producing exactly these 16,807 tuples (round24 a21 mode: `TARGET=21, NN=13`), (ii) the soundness/completeness proof for the direct encoding below and (iii) trusting the independent drat-trim checker, this certifies that **no normalized partial-spread trade of size a=21 exists**. Tracked round24 had already reported a21 infeasible by homogeneous exact backtracking; round28 independently replaces that computation with per-tuple machine-checked UNSAT proofs. It does not reprove the normalization, does not address a22/a23/a24 or the full general-trade lower bound, and makes no claim about nonpartial/asymmetric trades.

## 1. What is encoded (fixed tuple K, target a=21)

The tuple map and geometry are unchanged from round27. For a fixed ordered tuple `K=(1,13,19,a,b,c,d,e)` from the 16,807 enumeration (`a∈22..28`, `b∈29..35`, `c∈36..42`, `d∈43..49`, `e∈50..56`; `e` fastest), let `L0=line0={0,...,7}`, `Skew0` = the 343 lines meeting neither `L0` point, and

- `Z0 = (⋃_{k∈K} k) \ L0` — always 56 points (8 pairwise-skew crossers, each meeting `L0` once at points 0..7);
- `C12 = { l ∈ Skew0 : l skew to every k∈K }` — the r=0 candidates. Its size depends on the tuple: **m = |C12| ∈ {96,98,99,100,101,102,103,104,111,126}**; for idx0 m=103.
- `Ω = all 400 points \ (L0 ∪ Z0)` — 336 points.

**Target21 bounds.** For target `a` the encoder parameterizes both cardinality bounds as `target-1` for x and `target-8` for y. Round28 runs `target=21`, so:

- **B. P size:** `Σ_{l∈Skew0} x_l = 20` (`a−1=20`, mtotalizer `CardEnc.equals(..., bound=20)` on literals `1..343`, `top_id=343`);
- **E. N_extra size:** `Σ_{l∈C12} y_l = 13` (`a−8=13`, mtotalizer `CardEnc.equals(..., bound=13)` on the m y-literals after `base_nv=4035+m`).

The other clauses are independent of target:

- `x_l`, 1..343 (fixed order for all tuples), intended meaning `l ∈ P \ {L0}`.
- `y_l` for `l ∈ C12`, intended meaning `l ∈ N \ K`.
- **A. Z0 exact cover.** For every `p∈Z0`: `∨_{l∈Skew0, p∈l} x_l` and pairwise `¬x_l ∨ ¬x_{l'}`. Every Z0 point has exactly 7 positive-r candidates (all in Pos).
- **C. Incidence equality outside `L0∪Z0`.** For every `p∈Ω`, let `X_p={l∈Skew0:p∈l}` (always 7 lines) and `Y_p={l∈C12:p∈l}` (can be empty): `AMO(X_p)`, `AMO(Y_p)`; for each `l∈X_p`: `x_l → ∨_{m∈Y_p} y_m`; for each `m∈Y_p`: `y_m → ∨_{l∈X_p} x_l`. If `Y_p=∅`, the first implication family is the unit clauses `¬x_l` for the 7 x-lines through p — correct equality `0=0`; the y-implication family is empty. In target21, 11,220 tuples have at least one such outside point (34,560 point-tuple incidences).
- **D. Disjoint sides.** For every `l∈C12`: `¬x_l ∨ ¬y_l`.
- **E. N_extra size.** `Σ_{l∈C12} y_l = 13` (mtotalizer; redundantly implied by A–D, retained as a propagation aid and proven redundant in REPORT §2.2).

Only two things changed relative to the tracked round27 target23 encoder: the two mtotalizer bounds (22/15 → 20/13) and the task-default target. All A/C/D base clauses, the tuple map, geometry and variable layout are unchanged. For idx0 (m=103): target21 CNF has 5,078 variables and **36,681 clauses** (base 12,285 + x-block 20,705 + y-block 3,691); round27 target23 idx0 had the same 5,078 vars/base but y-block 3,682 clauses and 36,672 clauses. The difference is entirely the y-mtotalizer block for bound 13 vs 15.

**Exact correspondence.** Decode `P={L0} ∪ {l:x_l=1}`, `N=K ∪ {l:y_l=1}`. Soundness and completeness for target21 are proved in REPORT §2: every model projects to a normalized partial-spread incidence trade of size 21 for K, and every such trade projects to a model. Thus an UNSAT proof of this CNF rules out every completion of tuple K. No symmetry breaking beyond fixing K is used.

## 2. Proof production, retention and checking

1. Each worker builds the CNF from `encode.py` (the frozen `encode_worker_snapshot_round28.py` is byte-identical, SHA256 `d695ac24ab54398f0bb3ababa1ca8c76d6f94085664e79a2a7984d5cb3ef98f0`) with `target=21`.
2. `Cadical195(bootstrap_with=clauses, with_proof=True).solve()` must return False (UNSAT). SAT or unknown is an immediate `ALERT_*` and never written as verified.
3. `get_proof()` returns CaDiCaL's text trace. Trace lines beginning `d ` (deletions) are dropped; the remaining **addition-only / deletion-free DRAT** trace is xz-compressed (`lzma.compress(..., preset=6)`) to `full/proofs/a21_idxNNNNN.additions.drat.xz` and atomically stored. (`xz` CLI 5.8.1 is available; compression used Python stdlib lzma/XZ.)
4. The worker writes the exact clauses it gave CaDiCaL to a temporary DIMACS file, decompresses the stored proof to a temporary file, runs the locally compiled **drat-trim** on that pair, and requires exit code 0 and the line `s VERIFIED`. Only then is the proof kept and a verified row returned. Temporary DIMACS/proofs are deleted; compressed proofs are never deleted.
5. `full/results.tsv` (completion order) and `full/results_sorted.tsv` (sorted by idx, SHA256 `9f2672a009dfa3cb084f49af826bc1f0c09f28487ebe9c4f80ea84080520139d`) record per tuple: crossers, m, CNF vars/clauses, status, CaDiCaL conflicts/decisions/propagations/restarts/solve_s, proof line counts, raw/xz proof sizes and both SHA256s, CNF SHA256, drat-trim exit/status/time/core lemmas/clauses/resolution steps/RAT count, worker wall, and proof path.
6. `summarize.py` checks exhaustive distinct coverage and recomputes every stored xz SHA256, decompresses every proof, checks raw SHA256/length, ends in `0`, no `d ` lines, exact addition-line count, and no unexpected files. `reverify_sample.py` selects `204` tuples, regenerates each target21 CNF independently, requires equality with the worker-recorded CNF SHA256, checks xz/raw hashes, and runs a fresh drat-trim on the decompressed stored proof: **`204`/`204` VERIFIED, `0` bad** (`full/reverify_sample.json`, `92.59` s). `postaudit_round28.py` additionally checks all 16,807 ledger rows against the expected target21 metadata (a21 proof paths, `nv = 4035+m+y_aux(m)`, exact clause-count decomposition, crossers, RAT-core 0) and checks every one of the 184 pre-run CNF snapshot hashes against the worker CNF hashes.

**Proof checker provenance.** `drat-trim.c` was copied from tracked `research/experiments/w37-lrat-a23-round27-20261227/drat-trim.c`, whose SHA256 `78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d` equals tracked `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream https://github.com/marijnheule/drat-trim commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`). Compiled locally with GCC 15.2.0: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`. Our scratch-built binary SHA256 is `7f0c9b242deee46926836e3e58993f13795e6229e105488866f2fb1ce6943ec9` (it differs from round27's locally built exe hash; a build-toolchain/path nondeterminism is plausible and not investigated). Its correctness as a checker was smoke-tested before the run on the tracked round27 pilot CNF+additions-only proof: exit 0, `s VERIFIED` (`drat_trim_round27_pilot.log`). All claims use this binary's outputs on every target21 proof.

## 3. Faithfulness controls and audits

- **Tuple-map + geometry audit** (`audit_tuples.py` -> `audit_tuples.json/.log`, `40.67` s, all 16,807 tuples): geometry equals tracked round25 `geom.txt`; `crossers_for_idx` agrees with tracked `progress_final.tsv` for all 16,807 rows (0 mismatches); each tuple passes pairwise-skew, distinct crossing points 0..7 with (1,13,19) at (0,1,2), |Z0|=56, C12 = r0 candidates exactly, C12 avoids Z0/L0, every Z0 point has exactly 7 positive candidates, every Ω point has exactly 7 x-candidates. Distributions match round27: m `{96:504,98:2016,99:3864,100:5292,101:3402,102:672,103:504,104:504,111:48,126:1}`; `34,560` zero-y point-tuple incidences in `11,220` tuples.
- **Target23 byte-regression of the generalized encoder** (`preflight_round28.py`): rebuilding target23 CNFs with the generalized encoder reproduces the tracked round27 worker-recorded `cnf_sha256` (and nv/nclauses/base_clauses/c12_count) **22/22 sample indices** exactly, including every1000th index, idx0, idx1, idx100, idx7890 and heavy idx9219. Thus the shared base/x blocks and target23 behavior are unchanged; only target-dependent y blocks/bounds differ.
- **Target21 structural + semantic bound tests** across one representative of every distinct m (all 10 values): the x-block in the CNF equals a freshly constructed `CardEnc.equals(..., bound=20)` and the y-block equals `CardEnc.equals(..., bound=13)`; both differ from the accidental target23 bounds 22/15. Direct solver tests on each block accept exactly the target count and reject count±1: x bound20 gives `19:UNSAT, 20:SAT, 21:UNSAT`; y bound13 gives `12:UNSAT, 13:SAT, 14:UNSAT`, for all 10 m values. Clause counts/literal bounds/dedup/aux ranges checked. The a24 positive control below additionally exercises the full formula+decoder.
- **a24 positive control, optimized encoder**: tuple idx7890 `(1,13,19,25,31,36,43,51)`, target a=24 (bounds23/16): CNF 5,060 vars, 36,534 clauses. CaDiCaL returned **SAT** (`4,566` conflicts, `5,518` decisions, `1,040,720` propagations, `66` restarts; wall `7.627` s under concurrent load). Decoded trade `P=[0,64,91,95,144,148,159,168,170,176,192,225,241,268,281,291,308,313,337,352,365,374,383,391]`, `N=[1,13,19,25,31,36,43,51,70,88,151,161,163,173,178,227,270,282,306,315,355,370,373,381]` was **VERIFIED** by a copy of tracked round25 `verify_found.py`: a=24, sizes[24,24], incidence_hist `{0:208,1:192}`, partial_spread, pairwise skew both sides, equal incidence, exact normalization crossings (`control_verify.log`).
- **Tracked round25 FOUND witness also accepted and target21 rejects it**: forcing the x/y projection of tracked `control24_progress.tsv.FOUND.json` (`P=[92,202,...]`, `N=[1,13,19,25,31,36,43,51,73,...]`) via assumptions into target24 yielded SAT with projected sets equal to tracked P/N; the identical forced projection into the target21 idx7890 CNF yielded **UNSAT** (correct: a 24-line trade violates x bound20/y bound13). This confirms target21 is not accidentally the a24 formula.
- **Independent post-run checks**: `summarize.py` full rehash/decompression of all 16,807 stored artifacts (0 bad), `204`/`204` fresh drat-trim sample reverify, `postaudit_round28.py` (all rows metadata + 184/184 pre-run CNF snapshot exactly equal worker CNFs), `drat-trim` RAT-core count 0 on every row.

Residual risk/trusted base: encoding equivalence is a mathematical proof plus finite audits and SAT control, not machine-formalized; PySAT's mtotalizer, CaDiCaL, PySAT's proof conversion, xz/lzma, drat-trim and OS hashing are trusted. All stored traces verify with 0 RAT lemmas in core, so no RAT-specific concern remains in any core.

## 4. Artifacts (under `scratch/drat-a21-round28/`)

- `README.md`, `REPORT.md` — this summary and the detailed proof/audit/run report.
- `results_summary.json` — compact machine-readable summary (SHA256 `716673491f7b6761490bdb255d4a9821973d71dbb6a194ed274e4112c7480b67`); `provenance.json` — hashes/versions/inputs (`057efceb82f362b31a0c2d8f71c1c2fa85a49dbecc1839c5da3f3c8591b16607`).
- `full/results_sorted.tsv` — **authoritative compact per-tuple ledger** (16,807 rows + header, SHA256 `9f2672a009dfa3cb084f49af826bc1f0c09f28487ebe9c4f80ea84080520139d`). `full/results.tsv` is the completion-order raw ledger (SHA256 `dadb9115a246bb87b425b3fd51e84fee504ced4db5f1658276c8cb3681bbc937`); both contain the same verified rows (postaudit).
- `full/results_summary_all.json` — full aggregates, distributions, heavy-tail lists and stored-artifact integrity result (SHA256 `9d258d428a2b49feb57345e2c1d06922f5e121352db965b72bdad9e9dbebe923`).
- `full/proofs/a21_idxNNNNN.additions.drat.xz` — 16,807 xz-compressed deletion-free DRAT certificates, `407,253,428` bytes = `388.39` MiB total, retained in scratch as evidence. Root curates tracking and cleanup; this teammate has not deleted proofs.
- `full/reverify_sample.json` (SHA256 `b77157737dcb99538c0f13c784168d384e5bd1eddd63616fc2799e2c431a6b81`), `full/reverify_sample.log`; `postaudit_round28.json` (SHA256 `0d5313ef86766dd71ee401d9204db4fe461ecab057e6e3e5ac9a8ab1f5aace84`); `audit_tuples.json` (SHA256 `fed366f35396400b3d30c469f328eaf0aca0c903eef7df2f7ffba246bfebf441`)/`.log`.
- `full/run_round28.log` (SHA256 `4c8faf8ecbab6f0b364b018c962fc8d0835f54d2474483f9527431af52031dc8`), `full/run_summary_20261227_181212.json` — clean final run log/summary; no SAT/UNKNOWN/exception/proof-fail rows or alerts.
- Encoders/runners: `encode.py` (target21 main + target23 regression + target24 control; SHA256 `d695ac24ab54398f0bb3ababa1ca8c76d6f94085664e79a2a7984d5cb3ef98f0`), `encode_worker_snapshot_round28.py` (frozen identical copy, SHA256 `d695ac24ab54398f0bb3ababa1ca8c76d6f94085664e79a2a7984d5cb3ef98f0`), `run_all.py` (`c0763c2dd4948baa39c5aa63e6f1e99e77e378f2474bfbe825dc37fc60685e3a`), `summarize.py` (`eee60c94840720c7ed3455be54407c168cfe198d0773f361dfc420414d70de43`), `reverify_sample.py` (`ce596cf00066e3b7450ff3a4018e6a9c7e89e9c3a05d87026310891f6af922f0`), `preflight_round28.py` (`b640f5154c5a65f2c1f9ba19bf7dd57ae0ae23228b6ed55d833ee32f852e47ba`), `postaudit_round28.py` (`5dbfb98a55c35cd4e1cb69d9205bb5825a906d6a8ccc6b242b936b3dad11e7ea`), `render_reports_round28.py`, `finalize_round28.py` (`8a1f784901f2c26d0309d24eadde6acc29b5dde2d2ebd8ccc6a78c279e36f867`), `drat-trim.c`/`drat-trim.exe` (`78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d` / `7f0c9b242deee46926836e3e58993f13795e6229e105488866f2fb1ce6943ec9`), `verify_found.py`/`common.py`/`audit_tuples.py` (copies of tracked verifier/geometry helpers).
- `preflight_round28.json/.log` (SHA256 `f265b6c7b67a4ad1d7f8944e3c505df5451a1fdd4944965ad03df943f1ed2c07`), `control_a24_idx7890_verify_input.json`, `control_verify.log`, `drat_trim_round27_pilot.log`. Old round27 pilot artifacts copied for the checker smoke and stale round27 scripts were removed from scratch.

## 5. Reproduction (from `scratch/drat-a21-round28`, PowerShell)

```powershell
# checker (tracked vendor source copied byte-identically)
gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c

# preflight: tuple map, target23 byte-regression, target21 structural/semantic bounds,
# a24 positive control, checker smoke, 184-index target21 CNF snapshot
python -u preflight_round28.py | Tee-Object preflight_round28.log
python -u audit_tuples.py | Tee-Object audit_tuples.log

# full final pipeline (fresh output directory; proof files are never touched by --resume)
python -u run_all.py --workers 12 --chunk-size 300 --retry-rounds 2 --progress-every 25 *> full/run_round28.log
# resume only missing indices after any interruption (keeps all existing verified proofs):
python -u run_all.py --workers 12 --resume --chunk-size 300 --retry-rounds 2 --progress-every 25 *> full/run_resume.log

# aggregation + artifact integrity + post-run sample/independent audits
python summarize.py
python reverify_sample.py
python postaudit_round28.py
python finalize_round28.py
python render_reports_round28.py
```

See [REPORT.md](REPORT.md) for the full soundness/completeness proof for a=21, audits, aggregate numbers, heavy tail and limits.
