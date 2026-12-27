# Round42 exact-count task-203 — independent count vs 37,296 (BOUNDED / NO EXACT TOTAL)

## Status

**No exact total T obtained. No approximate T estimate obtained. No evidence of any model
outside the known 37,296; equally, no independent proof that T=37,296.**
All artifacts are new under ignored `scratch/exact-count-round42/`; no tracked edits/commits.

## What was verified (positive evidence)

- Located the formula at tracked
  `research/experiments/w37-c4-sat-enum-round40-20261227/residual.cnf`.
  Re-hashed: SHA-256 `cf599b0d4d9824c351582226e3b59b95e61da04b58aea8595f0a1feb0edcf0dd`,
  matching tracked `cnf_meta.json`. Parsed header `p cnf 372 20712`.
- `prep.py` independently parsed all 20,712 clauses and checked every one of the 37,296
  explicit masks in tracked round41 `generated_raw_masks.tsv` (read-only):
  - 37,296 rows, 37,296 distinct masks, each selects exactly 96 of the 372 candidate variables;
  - every mask satisfies **all** raw CNF clauses (0 violations);
  - clause classes: 504 binary AMO, 17,376 ternary AMO, 2,832 positive clauses (24 ALO + 2,808 omit), no units.
  - `prep_summary.json` written; `prep.log` records the run (~1559 s wall under heavy load).
- Thus the known set is a verified subset of models: `T >= 37,296` (assuming CNF semantics),
  so any exact total must be at least 37,296. `T > 37,296` remains open.

## Structural analysis (exact, useful for next attacks)

From `cnf_meta.json` (`analyze2.py`, `analyze3.py`):

- 4 points demand0 (saturated), 24 points demand1 (D1), 372 points demand2 (D2).
- D1 points are paired into **12 blocks**: a block either selects its unique pair-variable
  (1 line covering both D1 points + 6 D2 points), or one of 6 singletons per endpoint
  (36 singleton-pair options; 2 lines covering 1 D1 + 7 D2 points each). Endpoint singleton
  D2 sets are disjoint in every block (overlap 0 for all 36 options), so a non-pair block covers 14 D2 incidences.
  Per block options = 1 + 36 = 37.
- Variable classes: 12 pair vars, 144 singleton vars (6 per D1 point), 216 neutral vars
  (cover only D2; 8 D2 points each). Selected count for k pair-vars: k + 2(12-k) + (72+k) = 96
  neutral count 72+k. Known pair-count distribution over masks: k=0:15552, 1:16128, 2:4536, 3:1008, 4:72.
- D2 neutral incidence: 216 points of neutral degree5, 144 of degree4, 12 of degree6 (total D2 incidence classes deg6:12, deg7:144, deg8:216).
- D2 points split by which D1 blocks have non-neutral candidates through them.
  Writing blocks 0..5 as A and blocks 6..11 as B (natural 6+6 split):
  - A1B0: 12 points (no D1-block candidates, neutral only; these are the degree-6 points);
  - A1B1: 36 block pairs x 4 points = 144;
  - A1B2: 18 groups x 2 = 36; A2B1: 18 groups x 2 = 36;
  - A2B2: 72 groups x 2 = 144.
  No D2 point is touched by more than 2 blocks from either side. This 6+6 footprint structure is the
  most promising decomposition lead for a structural/cached exact counter.
- Neutral-line signatures relative to block footprints are numerous (198 distinct multiset types among 216),
  so no trivially small neutral orbit collapse was found in the timebox.

## Exact methods attempted (honest outcomes)

1. **Custom C++ exact-cover DPLL** (`exactcover.cpp`, g++ -O3, MinGW):
   point-demand propagation (unit/forced selection, r=0 forbid), branch on point with minimum
   C(|available|,r) (D1 7-way or D2 pair branches), connected-component splitting,
   128-bit-fingerprint residual-state cache. Instance from `instance.txt`.
   - No-cache 8.0 s: nodes=317,492; leaves=0; conflicts=179,740; forced=2,152,063; comps=0;
     maxDepth=30; rate ~40k nodes/s. (`bench_nocache.log`)
   - With cache 8.0 s: nodes=283,659; cacheHits=0; cacheSize=123,196; leaves=0; comps=0;
     maxDepth=30; rate ~35k nodes/s. (`bench_cache.log`)
   - Conclusion: generic DPLL on this residual exact cover did not reach a single leaf in 8 s;
     no component decompositions or cache hits occurred at shallow depth. No count from it.
     Larger budgets were not run given external CPU load/timebox.
2. **SharpSAT-TD (exact, upstream source)** cloned to `tools/sharpsat-td` (GitHub Laakeri/sharpsat-td).
   Built successfully on Windows/MinGW after compatibility patches:
   `main.cpp` removed unavailable `sys/resource.h`; `component_cache.h` added `_WIN32` `freeram()`
   fallback; `treewidth.cpp`/`decomposition.cpp` added WIFEXITED stubs; `treewidth.cpp` command
   patched to invoke local `flow_cutter_pace17.exe` without Unix `timeout`/`/dev/null`.
   Binaries: `tools/sharpsat-td/build/sharpSAT.exe` and `flow_cutter_pace17.exe` (assembled from
   pace.o + flowcutter objects). Manual g++ build ~4-5 min first attempt (cold, heavy load).
   **15 s probe** (`sharpsat_probe.log`) on residual.cnf with `-decot 1 -decow 100 -cs 1000`:
   parsed `372 vars, 20712 clauses`; printed init/PP stage lines; process still running at 15 s
   and was killed. **No count printed, no status beyond PP lines; not a timeout/UNKNOWN claim
   about its eventual solve.** Binary is ready for a longer dedicated run next round.
3. **pyapproxmc** attempted `pip install pyapproxmc` into `pydeps/` for approximate sanity:
   PyPI reachable, only source tarball for Windows; MSVC CMake build failed after ~259 s
   (`sbva`/CMake build failed), no module installed. No ApproxMC estimate obtained.
   (No external getrusage etc. resources were left running on our side; final sharpSAT probe killed.)

## Timebox/external notes

Agent timebox was extended to ~08:40; heavy external load (many concurrent workers) slowed
builds/tests. Final CPU-sensitive compiles were stopped at lead request. No commits, no tracked edits.

## Artifacts

- `REPORT.md`, `summary.json`
- `prep.py`, `prep.log`, `prep_summary.json`
- `exactcover.cpp`, `exactcover.exe`, `instance.txt`, `bench_nocache.log`, `bench_cache.log`
- `analyze2.py`, `analyze2.txt`, `analyze3.py`, `analyze3.txt`
- `sharpsat_probe.log`, `sharpsat_probe.err`
- `tools/sharpsat-td/` (upstream clone + patches + built binaries; scratch only)
