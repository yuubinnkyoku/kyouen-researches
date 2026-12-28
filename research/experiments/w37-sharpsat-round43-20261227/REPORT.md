# Round43 task-206 — SharpSAT-TD exact count of anchored-C4 residual CNF

## Status

**BOUNDED / NO EXACT COUNT OBTAINED.**

- SharpSAT-TD was rebuilt from upstream source and ran on the tracked residual CNF.
- It printed **no model count** (neither exact integer nor `c s exact arb int`) before the
  configured wall-clock timeout / manual probe stops. There is no `s SATISFIABLE` line either.
- Consequently `T` is **not independently re-confirmed**, no `T > 37296` excess witness was
  produced, and no approximate estimate was obtained. The only lower bound remains the
  previously verified explicit-model set `T >= 37,296` (round42).
- All artifacts are new under ignored `scratch/sharpSAT-round43/` (~161 MB, well below 1.5 GB).
  No commits and no tracked edits were made by this worker.

## Input (read-only)

Tracked `research/experiments/w37-c4-sat-enum-round40-20261227/residual.cnf`:

- SHA-256 `CF599B0D4D9824C351582226E3B59B95E61DA04B58AEA8595F0A1FEB0EDCF0DD`
  (matches round42 / `cnf_meta.json`).
- SharpSAT output: `Parsed 372 vars, 20712 clauses, and 0 weights.`

## Build (source, MinGW, upstream commit)

- Upstream clone: `https://github.com/Laakeri/sharpsat-td.git`, commit
  `0c234c11b77115bad89484e80e1d2fc95dd42317` (2024-06-25), into `sharpsat-td/`.
- Patches saved as `patches_sharpsat_windows.diff`:
  1. `src/main.cpp`: removed unavailable `<sys/resource.h>`; added optional
     `SHARPSAT_PP_TECH` environment override for the preprocessing pipeline (default stays
     upstream `"FPVSEGV"`). Used only to build/run the hedged F-only binary; exactness of
     counting is independent of which sound preprocessing techniques are enabled.
  2. `src/component_cache.h`: `_WIN32` `freeram()` via `GlobalMemoryStatusEx` (`ullAvailPhys`).
  3. `src/preprocessor/treewidth.cpp` / `src/decomposition.cpp`: `WIFEXITED`/`WEXITSTATUS`
     fallbacks for MinGW; local invocation `flow_cutter_pace17.exe` with cmd.exe quoting/
     redirection instead of POSIX `timeout`/`/dev/null`; temp-file removal with `std::remove`.
  4. `flowcutter/pace.cpp`: self-deadline (`SHARPSAT_FC_TIMEOUT`, wall-clock seconds) checked
     in the partition search loop; on expiry it calls the existing `signal_handler(0)` which
     writes the best decomposition found and exits normally. This replaces POSIX
     `timeout` sending SIGTERM (Windows cmd.exe cannot deliver it to a native process).
- Toolchain: MSYS2 UCRT64 `g++ 15.2.0`; flags from upstream CMake
  (`-std=c++11 -O3 -DMPFR_USE_NO_MACRO`, link `-lmpfr -lgmpxx -lgmp -lws2_32`).
  `clhash.c` compiled separately with `gcc -std=c99 -O3 -msse4.1 -mpclmul`.
- Binaries (hash SHA-256):
  - `bin/sharpSAT.exe` (upstream default preprocessing) `008D208F6720EDC522262135CDFC6A3AC810CE993D2295A512B990BF8A0A77E8`
  - `bin/sharpSAT_alt.exe` (same source, optional PP override present)
    `73912B3EE28F1EE989640790F2D1F2160553BC818F20D4CA90C342407FD05D1D`
  - `bin/flow_cutter_pace17.exe` `58425AD7E3D7B8C10F3459C5CB88552EEDBAF7FD3032EEBED5264147BDE99ABD`
- Smoke tests:
  - `flow_cutter_pace17.exe` with `SHARPSAT_FC_TIMEOUT=2` on a 4-cycle produced a valid
    bag/tree-decomposition output and exited 0 at the deadline (platform behavior verified).
  - `sharpSAT.exe` on tiny `p cnf 3 2; 1 2 0; -2 3 0` printed
    `c s exact arb int 4` (correct: 4 models) and solved in ~2.15 s. Caveat: the Windows
    process then exited with `0xC0000374` (heap corruption at teardown); the count line was
    already printed correctly. No count line was ever reached on the real instance, so this
    exit-time anomaly does not affect the bounded negative reported here.

Build logs: `logs/build_flowcutter.log` (empty = success, 18.7 s),
`logs/build_sharpSAT.log`, `logs/build_sharpSAT_alt.log`.

## Runs (all on the same tracked residual.cnf)

Common invocation template: `sharpSAT[-_alt].exe -decot 10 [-decow W] -cs 1000
-tmpdir scratch/sharpSAT-round43/tmp <residual.cnf>` in `bin/`. Each run stdout/stderr is in
`logs/<tag>.out.log` / `.err.log`; wrapper metadata in `logs/<tag>.meta.json` (note: in these
two metadata files `start` was mistakenly written at completion; actual start times below are
from process creation timestamps; `run_sharpsat.ps1` was fixed afterwards for that field).

### Run 1 — upstream default preprocessing `FPVSEGV` (`bin/sharpSAT.exe`, `-decow 100`)

Tag `run_decot10_decow100_cs1000`; started **08:59:29 JST**, wrapper timeout 1800 s killed it
at **09:29:32** (`elapsed_sec=1800.09`, `timed_out=true`, exit code unavailable because tree
was killed).

- 08:59:29: process start; parsed 372 vars / 20712 clauses.
- `Init PP 372 20712 0 0.0048959`
- `PP: F 372 20712 0 0.0366596` — FailedLiterals finished.
- `PP: P 372 20712 0 0.1651618` — PropStren finished (stage lines print **after** a technique).
- Next active technique is **V = BackBone**; it has no start line and only prints on finish.
  At **09:22:31** the log gained `c o SAT` (file `LastWriteTime`), which in the source is
  printed only inside `BackBone()` when the first satisfying oracle call is found.
- No `PP: V` completion line, no `Preprocessed.`, no tree decomposition, no `Now solving.`,
  no count. So after ~30 min wall it was still inside BackBone preprocessing; P itself was
  fast (~0.13 s). Final stdout **238 bytes**, stderr 0 bytes.
- Observed at 09:25:45: CPU 1252.2 s, working set 148.3 MB. No evidence of a loop/hang bug;
  BackBone simply did not finish within the 30 min budget. Final result: **timeout, no count**.

### Run 2 — hedged F-only preprocessing, `-decow 100` (`bin/sharpSAT_alt.exe`)

Tag `alt_F_decot10_decow100_cs1000`; started **09:06:26 JST**, manually stopped **09:25:47**
(elapsed 1160.28 s; wrapper `timed_out=false`, `exit_code=-1` from our forced stop; not a
solver timeout or UNKNOWN declaration).

- `SHARPSAT_PP_TECH=F`: `PP techniques F`, `PP: F ... 0.0424773`,
  `Preprocessed. 0.0989566s Vars: 372 Clauses: 20712 Free vars: 0`.
- Primal edges **9756**; flowcutter 10 s; `c o width 315`; `Treedecomp end 10s`;
  `Now solving. 11.9887043`; `COEF: 0.8756653449644474 Width: 315`.
- Online ticks (`time elapsed` is solver elapsed):
  - 60.089 s: decisions **96,871**, conflicts **96,825**, conflict clauses 10,481/0/0
  - 121.089 s: decisions 176,003, conflicts 175,966
  - 182.089 s: decisions 267,509, conflicts 267,473
  - 243.089 s: decisions 364,880, conflicts 364,845
  - 304.895 s (default-weight run B below, not this run)
  - 365.089 s: decisions 517,961, conflicts 517,927
  - 426.089 s: decisions 599,599, conflicts 599,565
  - 975.089 s: decisions 1,247,277, conflicts 1,247,245
  - 1036.089 s: decisions 1,325,141, conflicts 1,325,109
  - **1097.089 s: decisions 1,388,321, conflicts 1,388,289, conflict clauses 16,189/0/0**
- Average ≈1,265 decisions/s over the run; conflict count is essentially equal to decisions
  at every tick. Working set observed ~42 MB at the end (cache cap was 1000 MB); the log
  showed repeated conflict-clause "cleaning"/cutoff messages but never solver completion.
- No `s SATISFIABLE`, no `Solved in`, no count. Result: **bounded probe, no count**.

### Run 3 — hedged F-only preprocessing, TD-dominant default weight (`bin/sharpSAT_alt.exe`, no `-decow`)

Tag `alt_F_nodecow_decot10_cs1000`; started **09:09:09 JST**, manually stopped **09:25:47**
(elapsed 997.64 s; `timed_out=false`, `exit_code=-1` forced stop).

- `PP techniques F`, `Preprocessed. 0.210657s Vars: 372 Clauses: 20712 Free vars: 0`.
- flowcutter 10 s gave `width 315`; `Now solving. 14.3887618`;
  `COEF: 10000000 Width: 315` (default `decow=-1`, weight_mode 1 => TD fully dominant).
- Online ticks:
  - 60.895 s: decisions **100,880**, conflicts **100,837**, conflict clauses 7,491/0/0
  - 243.915 s: decisions 329,135, conflicts 329,098, clauses 11,553/0/0
  - 304.895 s: decisions 411,809, conflicts 411,776, clauses 12,050/0/0
  - 792.894 s: decisions 979,157, conflicts 979,127, clauses 12,924/0/0
  - 914.902 s: decisions 1,129,849, conflicts 1,129,819, clauses 16,102/0/0
  - **975.895 s: decisions 1,198,046, conflicts 1,198,016, conflict clauses 18,676/0/0**
- Average ≈1,228 decisions/s; again conflicts ≈ decisions at every tick; WS ~41 MB.
- No completion/count. Result: **bounded probe, no count**.

Interpretation: both F-only configurations enter a long search with conflict count tracking
decision count and small resident memory; we did not reach any count within ~16–18 min of
search and did not establish a total lower/upper bound from them. These are honest bounded
observations, not a claim that SharpSAT-TD can never solve this instance with more time or
different configuration.

## Other exact counters attempted

- Ganak official Windows release `ganak-v2.12.0-windows-x86_64.zip` was downloaded and
  extracted into `ganak/` (13.2 MB zip; within scratch). `ganak.exe --help` failed:
  first `0xC0000135` (DLL not found) because `libflint-24.dll` is imported; the current MSYS2
  UCRT64 flint 3.4.0 package (downloaded/extracted only into scratch) provides
  `libflint-22.dll`. Renaming/copying that DLL into scratch/runtime led to
  `0xC0000139` (`STATUS_ENTRYPOINT_NOT_FOUND`), and `libopenblas.dll` is also absent.
  No system package was installed. **Ganak was not run and produced no estimate/count.**
- A `pip index versions d4` lookup listed a `d4` distribution, but it was not installed or
  tested (unknown/unverified relevance); no d4 run.
- The round42 note that `pyapproxmc`/ApproxMC approximation failed on this machine was not
  retried; no approximate value is available from this task.

## Artifacts in `scratch/sharpSAT-round43/`

- `REPORT.md` (this file), `summary.json`, `count.json` (`returned:false`)
- `run_sharpsat.ps1` — bounded wrapper with exit/timeout/meta capture
- `logs/*.out.log`, `logs/*.err.log`, `logs/*.meta.json`, build logs, `ganak_help*.{out,err}`
- `patches_sharpsat_windows.diff`, `sharpsat-td/` patched source tree (upstream clone + edits)
- `bin/sharpSAT.exe`, `bin/sharpSAT_alt.exe`, `bin/flow_cutter_pace17.exe`, built binaries
- `ganak/` downloaded release/runtime experiment (unusable ABI mismatch; no run)

Cleanup: all SharpSAT and Ganak child processes started by this worker were stopped; no
background jobs from this task remain running.
