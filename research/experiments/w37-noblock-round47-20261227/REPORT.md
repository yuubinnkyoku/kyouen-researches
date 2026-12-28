# Round47 task-227 — idx57 whole-formula DRAT proof **VERIFIED**; longer MapleChrono idx16/18 timed out

Generated: 2026-12-28T13:41:50+09:00 (Asia/Tokyo). All artifacts are new under `scratch/noblock-round47/` only; no commits or tracked edits were made by this task.

## Bottom line

- **idx57 fixed-P no-new-block: UNSAT, machine-checked whole-formula DRAT proof.**
  PySAT `CaDiCaL195` with `with_proof=True` returned UNSAT on `idx57_both.cnf` after **1601.287 s** solve wall / **1533.953 s** process CPU. Its emitted **640,265,514-byte full DRAT proof** was checked by a **freshly compiled official `drat-trim`**: exit code **0**, stdout contains **`s VERIFIED`**, drat-trim `verification time: 738.323 seconds` (subprocess elapsed 792.39 s including startup). Raw result: `runs/idx57_cadical195_both_proof.json`, log: `runs/idx57_cadical195_both_proof.log`.
  - **Independent second verifier corroboration:** root/lead's separate external `drat-trim` run on the same full proof (pid27612, launched 13:29:13) also completed **`s VERIFIED`**, with its own `verification time: 739.030 seconds`. Its verbatim stdout is preserved at `scratch/noblock-round47/root_full_verify.log` (written by the root's verifier, not by our worker). Two independent drat-trim processes on separate invocations/code paths both accepted the proof.
  - Consequently the whole `both` formula — residual CNF + 12 fixed-P units + 2 unique short singleton-block clauses + 8 full 96-literal known-model blocking clauses — is unsatisfiable. There is **no completion outside the 8 blocked known models** for fixed pair mask `pm=387`.
  - Under the tracked per-block exactness proofs (4+4 known models in the two idx57 singleton blocks; round45 re-verified 30/30 with fresh drat-trim), the fixed-P idx57 completion count is **exactly 8**, now with a machine-checked whole-formula certificate rather than only a solver-reported answer.
- **No SAT witness and no excess model** was produced by any worker.
- **idx16 / idx18 MapleChrono longer runs: bounded TIMEOUT only** (no SAT/UNSAT): idx16 stopped at 2320.028 s wall / 2086.125 s process CPU (5,873,586 conflicts); idx18 at 2322.611 s / 2246.062 s CPU (6,366,824 conflicts). Their conditional totals 14 each are **not** newly settled by solver-reported UNSAT; the DRAT-absent conditional claim remains unchanged. Do not claim a new result for idx16/18 from this round.
- **idx57 CaDiCaL300 proof worker: no result**, ran past its time limit because the internal interrupt did not stop it; externally stopped at 2657.5 s wall / 2564.156 s CPU, no proof emitted.

## 1. Rebuilt formulas and hash checks

Inputs were read-only from tracked `research/experiments/w37-noblock-round46-20261227/known_models.json` and tracked round40 `residual.cnf` / `cnf_meta.json`. Residual CNF SHA256 `cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd` (372 vars, 20,712 clauses). `build_cnfs.py` independently validates every known model: 96 selected variables, pair-mask match, raw residual clauses satisfied, and exact geometry loads `{0:4,1:24,2:372}`. It re-emits clauses with LF line endings exactly as the tracked solver scripts did.

**Important artifact discrepancy found:** tracked `w37-noblock-round46-20261227/formula_rebuild.json` records wrong hashes for the `both` mode (`idx57 912433…`, `idx16 30873d…`, `idx18 268317…`). Its ordering is residual + units + full blockers + short clauses. Tracked round45 logs/summary and round46 `summary.json` manifest/report instead expect **short clauses before full blockers**. With the reported ordering `residual + 12 pair units + unique short singleton-block clauses (first-appearance order) + full 96-literal blockers`, all six hashes below match the tracked reports exactly (sha256 of the actual emitted CNF bytes):

| formula | clauses | text bytes | SHA256 | matches tracked report |
|---|---:|---:|---|---|
| `idx57_both.cnf` | 20734 | 365078 | `7d255484e583427f09d7e4ad5cf9eca776631c7b68f2cf9c52cee387b40f7303` | round45 logs + round46 summary manifest |
| `idx57_allvars.cnf` | 20732 | 364928 | `1568c82d9021cdccb6f78f0737a461081781a9c320bb9c0bcb554faad4433797` | round45 logs + round46 summary manifest |
| `idx16_both.cnf` | 20752 | 368884 | `02a11cf096e66065c4117739572a82c92c12e3ad6d9186529b3bf156d393fe24` | round45 logs + round46 summary manifest |
| `idx16_allvars.cnf` | 20738 | 367685 | `80fa4d3163ebf5bc98acbfdb05ab534eb751f9c7751c35564c3ade634838d597` | round45 summary |
| `idx18_both.cnf` | 20752 | 368898 | `614b9899d90b80d92402429c785e200ef16a2b1bacc2a00ef204a8cfc2e5e560` | round45 logs + round46 summary manifest |
| `idx18_allvars.cnf` | 20738 | 367700 | `9754d6a12b0783b0b636b2ff0d1d4033d4ad455094f591dadcd3e768ef5f25c7` | round45 summary |

For idx57 `both`: the two short clauses have 16 literals each, negating the selected singleton variables common to each known block (`O4`x4 and `O6`x4). idx16/18 each have 14 singleton blocks and 14 short clauses of 18 literals. `allvars` files were built/checked for hash confirmation but were not solved this round.

## 2. Workers and results

Launched 2026-12-28 12:53:43–44 +09:00 as four detached single-process workers. At ~12:58 JST, after observing only 0.76–0.88 CPU-s/wall-s per worker under ~13 other unpinned heavy Python processes, each of our four was pinned to one distinct logical CPU and raised to High priority (`pinning.json`): idx16→CPU0(pid10476), idx18→CPU2(pid26744), CaDiCaL195→CPU4(pid22808), CaDiCaL300→CPU6(pid452). They then consumed ~0.90–1.00 CPU-s per wall-s. Internal time limit was 2320 s from each worker's setup.

| label | idx | solver | formula | proof? | final status | solve wall s | process CPU s | evidence |
|---|---:|---|---|---|---|---:|---:|---|
| `idx57_cadical195_both_proof` | 57 | CaDiCaL195 | `idx57_both.cnf` | yes | **UNSAT, DRAT VERIFIED (full)** | 1601.287 | 1533.953 | `runs/idx57_cadical195_both_proof.{json,log,full.drat,additions.drat}` |
| `idx57_cadical300_both_proof` | 57 | CaDiCaL300 | `idx57_both.cnf` | yes | EXTERNAL_STOP_AFTER_TLIM (no result/proof) | — | 2564.156 at stop | `runs/idx57_cadical300_both_proof.forced_stop.json`; JSON/stage still `RUNNING`/`solving` |
| `idx16_maplechrono_both` | 16 | MapleChrono | `idx16_both.cnf` | no (unsupported) | TIMEOUT_INTERNAL | 2320.028 | 2086.125 | `runs/idx16_maplechrono_both.{json,log}` |
| `idx18_maplechrono_both` | 18 | MapleChrono | `idx18_both.cnf` | no (unsupported) | TIMEOUT_INTERNAL | 2322.611 | 2246.062 | `runs/idx18_maplechrono_both.{json,log}` |

Solver statistics:

- **idx57 CaDiCaL195 UNSAT:** `restarts=86953`, `conflicts=3972375`, `decisions=4966916`, `propagations=234050403`. Worker JSON `status=UNSAT_DRAT_VERIFIED`, `sat=false`, `timedout=false`, `drat_verified=true`, `drat_verified_with=full`.
- **idx16 MapleChrono timeout:** `restarts=9317`, `conflicts=5873586`, `decisions=6689760`, `propagations=291877393`.
- **idx18 MapleChrono timeout:** `restarts=10266`, `conflicts=6366824`, `decisions=7242505`, `propagations=311968115`.
- **idx57 CaDiCaL300:** internal timer fired at 2320 s and called interrupt, but the solver continued; no UNSAT/SAT JSON/proof. Force-stopped at 13:38:01.549 JST with wall 2657.5 s and CPU 2564.156 s. Recorded honestly as an externally stopped run, not a timeout result from the solver or a negative.

MapleChrono timeouts are **bounded negatives only** and do not decide idx16/18 fixed-P counts. No SAT/witness/excess model exists in any result or log.

## 3. Proof certificate evidence

Files (both kept raw):

| artifact | bytes | SHA256 |
|---|---:|---|
| `idx57_both.cnf` | 365,078 | `7d255484e583427f09d7e4ad5cf9eca776631c7b68f2cf9c52cee387b40f7303` |
| `runs/idx57_cadical195_both_proof.full.drat` | 640,265,514 | `066dbf30d8eaf94666404a4c12e71b1a85403a57bb29b1aee08bfdea25d60ceb` |
| `runs/idx57_cadical195_both_proof.additions.drat` | 316,344,382 | `b738669b672f00508b815a72c3c264c5afb9795451e01299e69f997ab38b2bed` |

Proof was extracted via PySAT `get_proof()` in 206.937 s: 7,967,096 lines total = 3,987,228 additions + 3,979,868 deletions. Both proof files were hashed again independently after extraction and match the worker JSON. `full.drat` is the complete deletion-including DRAT trace; `additions.drat` is the deletion-free subset.

Fresh checker: official `https://raw.githubusercontent.com/marijnheule/drat-trim/master/drat-trim.c` downloaded to `drat-trim.orig.c` (59,546 bytes, SHA256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`), patched only `getc_unlocked`→`getc`, compiled `gcc -O3 -o drat-trim.exe drat-trim.c -lm` (MinGW UCRT64). `drat-trim.exe` 188,687 bytes SHA256 `e803d0c75ae08e5265055dd28eb9f1f6a556c96e3249e7952954b64d472e392a`. Smoke-tested `s VERIFIED`, exit 0 on a tiny UNSAT CNF before use.

Verification command actually used by `worker.py`:

```
scratch/noblock-round47/drat-trim.exe scratch/noblock-round47/idx57_both.cnf scratch/noblock-round47/runs/idx57_cadical195_both_proof.full.drat
```

Recorded stdout (verbatim tail in `runs/idx57_cadical195_both_proof.json` → `drat_full.stdout_tail` and worker log):

```
c parsing input formula with 372 variables and 20734 clauses
c finished parsing
c detected empty clause; start verification via backward checking
c 12592 of 20734 clauses in core
c 2342222 of 3987229 lemmas in core using 64356946 resolution steps
c 0 RAT lemmas in core; 1879423 redundant literals in core lemmas
s VERIFIED
c verification time: 738.323 seconds
```

Worker record: `drat_full.exit=0`, `drat_full.verified=true`, `drat_full.elapsed_s=792.39`, `stderr_tail=""`. The exit code, `s VERIFIED`, `full.drat` sha256 and CNF sha256 tie the machine-checked statement to the exact tracked-report formula.

### Timeline / timeout handling (why full got enough wall time)

1. 12:53:44 solve starts on CaDiCaL195.
2. Solve returns UNSAT (1601.287 s wall), proof extraction takes 206.937 s, completing ~13:23:53.
3. Worker starts drat-trim on `additions.drat` with a 240 s subprocess timeout; it expires at 13:27:53. This was **only a timeout**, not a verification failure.
4. Worker starts drat-trim on `full.drat` at 13:27:53. Because `worker.py` would have killed it at 13:31:53, parent Python pid22808 was suspended at 13:30:28 (`suspend.py`, NTSTATUS 0); its drat-trim child pid29280 kept running on CPU4 past the 240 s limit. Parent was resumed at 13:41:06 after the child exited; `subprocess.run` then returned normally and the worker wrote `UNSAT_DRAT_VERIFIED`.
5. Independently launched redundant checks confirmed the deletion-bearing full proof is the fast path: root's external full verifier pid27612 was still running when our full child had already verified, then also finished with `s VERIFIED` (`root_full_verify.log`, verification time 739.030 s). Our redundant full-bar diagnostic pid24236 was stopped after 69.95 CPU-s. External additions pid35936 had accumulated 628.06 CPU-s without finishing; a `-b` additions-only diagnostic showed only 1.68% backward progress at 137.2 CPU-s with a rising time-remaining estimate (~65+ min projected). Redundant processes were stopped once verification succeeded. The full proof with deletion information is what produced the certified result in 738.323 drat-trim verification seconds.

## 4. Scope and honest limitations

- Machine-checked: the exact `both` formula with SHA256 `7d2554…f7303` has a DRAT refutation `full.drat` sha256 `066dbf…0ceb`, verified `s VERIFIED` exit 0 by fresh drat-trim. Therefore no satisfying assignment exists outside the eight blocked known models under fixed P.
- The two short clauses are not extra unproved assumptions relative to `allvars`: they are entailed by residual+fixed-P units because each known singleton block's exactness was established by tracked round44 per-block DRAT proofs and re-verified 30/30 in tracked round45. This task did not re-run those 30 per-block proofs nor re-solve `idx57_allvars.cnf`; it reproduced their tracked hashes and relied on tracked round45 evidence for the per-block count 4+4. Combining whole-formula `both` UNSAT with that tracked per-block exactness yields fixed-P count exactly 8.
- This is a statement about the fixed-P idx57 residual formula and its 8 known models; any multiplication by orbit size / global total aggregation belongs to the lead's separate census accounting and is not independently rederived here.
- idx16/idx18 remain bounded solver timeouts; no UNSAT/SAT conclusion for them. CaDiCaL300 produced no result. No claim of a new smaller trade, new 2-cover, or other mathematical object is made.
- Raw proof artifacts total ~956 MB (~912 MiB); the tracked files at our 13:41 finalize totaled ~915 MiB. After verification, a root/lead-created xz-compressed copy of `full.drat` appeared under `runs/idx57_cadical195_both_proof.full.drat.xz` (still being written at 13:43:50; observed ~135–174 MB; not created by our scripts). Even counting that compressed copy alongside both raw proofs, the directory stays around 1.1 GiB, well below the 2 GB limit. Nothing outside new `scratch/noblock-round47/` was written by this task.

## 5. Artifacts / reproduction

Scripts in `scratch/noblock-round47/`: `build_cnfs.py` (hash-verified CNF rebuild), `worker.py` (PySAT solve, proof extraction, drat-trim), `launch.py` + `jobs_core.json` (detached workers), `pin.py` (CPU dedication), `monitor.py` (polling), `suspend.py` (timeout extension), `launch_verify.py` (independent diagnostics), `finalize.py` (summary), `drat-trim.orig.c`/`drat-trim.c`/`drat-trim.exe`, `formula_manifest.json`, `pids.json`, `pinning.json`, `external_verifiers.json`, `summary.json` + timestamped `summary_*.json`, `runs/`.

```
python scratch/noblock-round47/build_cnfs.py
python scratch/noblock-round47/launch.py --jobs jobs_core.json
python scratch/noblock-round47/pin.py --cpus 0,2,4,6 --priority high
python scratch/noblock-round47/finalize.py
```

The verified raw certificate is `runs/idx57_cadical195_both_proof.full.drat`; its worker JSON is the authoritative result record. `summary.json` records every worker, statuses, formula manifest, drat-trim hashes, pinning, forced stop metadata and `machine_certified.idx57_whole_formula_unsat=true`.
