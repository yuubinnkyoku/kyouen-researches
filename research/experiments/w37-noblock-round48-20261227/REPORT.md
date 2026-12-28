# Round48 task-231 — whole no-new-block DRAT attempts for idx16/idx18: **NO RESULT** (all four workers externally stopped still solving)

Generated: 2026-12-28T15:08+09:00 (Asia/Tokyo). All artifacts are new under `scratch/noblock-round48/` only; no commits, tracked edits, or edits outside this scratch directory were made.

## Bottom line

- **No SAT witness, no UNSAT result, no proof emitted, and no DRAT verification for idx16 or idx18.** The four requested CaDiCaL195/300 `proof=True` workers were all still actively solving when they were force-stopped externally at **15:06:18 JST**. This is an honest bounded **no-result** (and a worker timeout-control defect), not a mathematical negative and not a solver-reported timeout.
- **Exact formulas were rebuilt and hash-certified before launch.** All six tracked-report hashes match byte-for-byte: `idx16_both.cnf` 20,752 clauses / 368,884 bytes / SHA256 `02a11cf096e66065c4117739572a82c92c12e3ad6d9186529b3bf156d393fe24`; `idx18_both.cnf` 20,752 / 368,898 / SHA256 `614b9899d90b80d92402429c785e200ef16a2b1bacc2a00ef204a8cfc2e5e560`. Also idx57 both/allvars and idx16/18 allvars match (table below).
- **Conditional totals 14 each for idx16/idx18 remain unchanged and not newly machine-certified at the whole-formula level.** Round47's idx57 whole-formula `both` DRAT VERIFIED result is unaffected.
- **Why tlim was missed:** the internal `threading.Timer` interrupt at 2600 s and the hard-stop watchdog at 2675 s were Python threads; PySAT CaDiCaL's C `solve_limited` held the GIL, so neither callback ever executed. Workers continued consuming ~0.98 CPU-s per wall-s. At force-stop they had accumulated **3057–3074 process CPU seconds** over **~3096 wall seconds** each, i.e. ~496–514 s past the requested solve wall limit. Worker JSON/logs remained at their 14:14:40 `RUNNING`/`solving` snapshot because no solver return ever occurred. This is a timeout-control defect in `worker.py`, not a solver conclusion or hang.

## 1. Rebuilt formulas — all six hashes match tracked reports

Scratch from round47 was gone, so formulas were independently rebuilt from tracked inputs read-only: round40 `residual.cnf` (SHA256 `cf599b0d…cf0dd`, 381,906 bytes, CRLF) + `cnf_meta.json`; round41 `pairline_orbit_census_round42.tsv`; round44 `known_blocks.json`; round46 `known_models.json`. `build_cnfs.py` validates every known model (all 36: 96 sorted selected candidate indices, pair-mask match, every raw residual clause satisfied, exact geometry loads all 2 on all 400 points) and re-emits clauses with LF exactly as the tracked solver scripts did.

Construction (matches round47 REPORT): `residual clauses + 12 fixed-P pair units (ascending pv order) + short singleton-block clauses (block first-appearance order) + 96-literal full known-model blocking clauses`. `allvars` omits short clauses. Important decoding details discovered/confirmed while rebuilding:

- `known_models.json` `sel` entries are **zero-based candidate indices j in 0..371** (CNF variable number is j+1). `pv = [3, 7, 19, 22, 34, 40, 48, 110, 171, 233, 247, 364]`; pair units are `+(pv[i]+1)` if pm bit i is set else negative, in pv order. pm: idx57=387, idx16=70, idx18=73.
- Short clauses come from the **round44 `known_blocks.json` block grouping**, not consecutive equal labels. For each known singleton block, negate the selected **singleton-type** candidate variables common to all known models in that block (singleton type = exactly one of its 8 line points has demand 1; there are 144 such candidates vs 12 pair-type and 216 neutral). Result: idx57 has 2 blocks (size 4 each; 16 common selected singleton variables each) → two 16-literal clauses; idx16 and idx18 each have 14 singleton blocks (size 1; each model selects 18 singleton-type variables) → fourteen 18-literal clauses each.
- Ordering short clauses **before** full blockers is required; round46 `formula_rebuild.json` used the reverse order and recorded wrong `both` hashes (already documented in round47).

| formula | clauses | bytes | SHA256 | tracked report |
|---|---:|---:|---|---|
| `idx16_both.cnf` | 20752 | 368884 | `02a11cf096e66065c4117739572a82c92c12e3ad6d9186529b3bf156d393fe24` | MATCH |
| `idx18_both.cnf` | 20752 | 368898 | `614b9899d90b80d92402429c785e200ef16a2b1bacc2a00ef204a8cfc2e5e560` | MATCH |
| `idx16_allvars.cnf` | 20738 | 367685 | `80fa4d3163ebf5bc98acbfdb05ab534eb751f9c7751c35564c3ade634838d597` | MATCH |
| `idx18_allvars.cnf` | 20738 | 367700 | `9754d6a12b0783b0b636b2ff0d1d4033d4ad455094f591dadcd3e768ef5f25c7` | MATCH |
| `idx57_both.cnf` | 20734 | 365078 | `7d255484e583427f09d7e4ad5cf9eca776631c7b68f2cf9c52cee387b40f7303` | MATCH |
| `idx57_allvars.cnf` | 20732 | 364928 | `1568c82d9021cdccb6f78f0737a461081781a9c320bb9c0bcb554faad4433797` | MATCH |

Only the two `idx16/18_both.cnf` files were targeted for solving. `formula_manifest.json` records all six.

## 2. Fresh DRAT checker ready

Official `drat-trim.c` source (59,546 bytes, SHA256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`, obtained from the same official source already cached at `C:\Users\yuubi\AppData\Local\Temp\drat\drat-trim.c`) was copied to `tools/drat-trim.orig.c`, patched only `getc_unlocked` → `getc` (5 occurrences) for MinGW, and freshly compiled with `gcc -O3 -o tools/drat-trim.exe tools/drat-trim.c -lm` (188,687 bytes, SHA256 `ce6325f075c7492f5cc7013d1b87ed61d53438d22b90c6edd706989e8d0edb28`). Smoke test on tiny UNSAT `p cnf 1 2 / 1 0 / -1 0`: exit 0, `s VERIFIED`. **No round48 proof existed, so drat-trim was never run on idx16/idx18.**

## 3. Workers and observed outcome

Four detached Python/PySAT workers launched **2026-12-28 14:14:40 JST**, each pinned to a distinct logical CPU at High priority (worker-confirmed `priority_ok=true`, `affinity_ok=true`), all `proof=True`, `tlim=2600.0` s, solving the exact `both` formula.

| label | idx | solver | CNF | pid | pinned CPU | status at 15:06:18 force-stop | measured wall s | measured process CPU s | result/proof |
|---|---:|---|---|---:|---:|---|---:|---:|---|
| `idx16_c195_both_proof` | 16 | CaDiCaL195 | idx16_both.cnf | 35656 | 8 | `EXTERNAL_STOP_AFTER_TLIM_NO_RESULT`; still solving | 3096.0 | 3057.47 | none; no `.full.drat`, no drat log |
| `idx18_c195_both_proof` | 18 | CaDiCaL195 | idx18_both.cnf | 4492 | 10 | same | 3096.0 | 3073.22 | none |
| `idx16_c300_both_proof` | 16 | CaDiCaL300 | idx16_both.cnf | 28584 | 12 | same | 3095.9 | 3074.03 | none |
| `idx18_c300_both_proof` | 18 | CaDiCaL300 | idx18_both.cnf | 19868 | 14 | same | 3095.9 | 3072.36 | none |

`forced_stop.json` records exact PID/start/stop/wall/CPU/threads/working set measured immediately before `Stop-Process -Force`; all four PIDs confirmed dead afterwards. Raw worker artifacts are the immutable 14:14:40 snapshots: `runs/<label>.json` (`status=RUNNING`, `stage=solving`, CNF SHA256 and drat exe SHA256 recorded, no solve fields), `runs/<label>.log` and `.console.log` (only the `START` line, 265/266 bytes). No `.full.drat`, `.drat_full.log`, or stage `done` JSON exists. No SAT model, no UNSAT return, no proof extraction, no verification.

Polling evidence: at 14:54:16 process CPU was 2347–2362 s per worker; at 15:05:39 wall ≈3059 s and CPU ≈3013–3030 s, each still consuming ~0.98 CPU-s/wall-s. No progress line beyond START appeared at any poll. Solver-reported conflict counts are unavailable because `solve_limited` never returned; do not invent them.

### Timeout-control defect / remediation

`worker.py` scheduled `threading.Timer(2600, s.interrupt)` and a second `threading.Timer(2675, hard_stop os._exit(43))`. Neither ran: `solve_limited` executes the C solver while holding the Python GIL, starving both Python timer threads. Hence no internal timer log, no watchdog JSON, and no return. For future rounds, enforce the wall/CPU deadline from **outside** the solver process (parent OS-level wait/timeout and forced stop, or native GIL-free control), and record `EXTERNAL_STOP_AFTER_TLIM` explicitly; do not rely on in-process Python timers around PySAT `solve_limited`.

## 4. Scope and honest limitations

- Bounded no-result only: the exact idx16/idx18 `both` formulas were fed to four proof-capable CaDiCaL workers, which consumed ~3057–3074 CPU-s each (~3096 wall-s) without returning SAT/UNSAT before external force-stop. We do not claim "UNSAT", "timeout reported by solver", or any change to conditional exact totals 14 for idx16/18.
- No whole-formula DRAT proof was obtained or verified for idx16/idx18. The fresh drat-trim binary is ready and hash-recorded but unused on these formulas.
- No new mathematical object, count, orbit, or trade is claimed. idx57 round47 certificate remains untouched.
- Overrun past tlim2600 was unintentional and caused by the Python-timer/GIL defect above; reported transparently.

## 5. Artifacts / reproduction

Under new `scratch/noblock-round48/`: `build_cnfs.py` (independent hash-checked rebuild), `idx16_both.cnf`, `idx18_both.cnf`, four hash-reference CNFs, `formula_manifest.json`, `tools/drat-trim.orig.c`/`drat-trim.c`/`drat-trim.exe`, `worker.py`, `launch.py`, `pids.json`, `runs/` raw snapshots/logs, `forced_stop.json`, `finalize.py`, `summary.json`, `SHA256SUMS.txt`, this `REPORT.md`. Scratch total is far below 3 GB (CNFs only ~0.4 MB each; no proofs). No tracked edits/commits.

```
python scratch/noblock-round48/build_cnfs.py    # rebuild + verify all six hashes
python scratch/noblock-round48/launch.py        # launched 14:14:40 JST (do not rerun as-is: timer defect)
python scratch/noblock-round48/finalize.py      # summary + SHA256SUMS from immutable snapshots
```
