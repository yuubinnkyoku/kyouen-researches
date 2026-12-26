# bfixed-round17 — B_pseudo-fixed m=2 line-side 2-cover census: cube000 exhausted at 2800, total 10080

Task-76, executed 2026-12-26 19:46–20:11 JST by teammate `bfixed`. Scratch-only:
no tracked file was edited and no commit was made. All artifacts are under
`scratch/bfixed-round17/` (about 18 MB, under the 250 MB budget). Lead-directed
hard cutoff was 20:06 JST; all long runs had already ended naturally by then and
no `quotient_search.exe` process remained at 20:06:10 JST.

## 1. Result

**The round7 incomplete cube `000` (forced x0=x1=x2=0) of the B_pseudo m=2
line-side quotient system is exhausted: exactly 2800 solutions.** This upgrades
round7's lower bound to a complete census:

| piece | status | covers |
|---|---:|---:|
| round7 cubes 001,010,011,100,101,110 (assignment-disjoint, each exhausted) | exact | 7280 |
| this run, cube000 (x0=x1=x2=0) | exhausted, 8 independent runs | **2800** |
| **complete B_pseudo-invariant line-side m=2 covers** | **exact** | **10080** |

Relative to earlier work:

* old tracked 1428 `pseudo_full_240.log` masks are contained in the other cubes;
  cube000 has zero overlap with them, as the forced-bits partition predicts.
* New beyond round7's cube000 partial (1614): **1186 distinct verified covers**
  (2800 − 1614). Equivalently new beyond round7's 8894-element union: +1186.
* New beyond old1428 over the whole census: 10080 − 1428 = **8652**.

**Profiles remain only the known three. No fourth/NEW profile was found.**

| set | n | H_A | H_B | Y0_type | min/max overlap with Y0 |
|---|---:|---:|---:|---:|---|
| reproduced round7 R1 prefix | 1614 | 572 | 504 | 538 | 5 / 43 |
| **new beyond 1614** | **1186** | **484** | **344** | **358** | **10 / 45** |
| all cube000 | 2800 | 1056 | 848 | 896 | 5 / 45 |
| round7 union (tracked totals) | 8894 | 3548 | 2680 | 2666 | min 5 |
| **all 10080** | **10080** | **4032** | **3024** | **3024** | — |

The all-10080 totals add the 1186 beyond-round7 counts to round7's totals
(R1's 1614 is already inside round7's 8894). 4032+3024+3024 = 10080. The full
Y0-overlap histogram, sha256 and profile histograms for every mask are in
`logs/novel_final.jsonl` and `out/analysis_final.json`.

**Orbit membership: all 2800 are existing-orbit members.** See §5.

## 2. System reconstruction and fidelity

* Copied tracked `research/experiments/w37-sym2-round7-20261226/src/*` into
  `scratch/bfixed-round17/src/`; did not run the tracked copies in place.
  Scripts compute `HERE = Path(__file__).resolve().parent.parent` for
  `src/build_m2_systems.py` (so `HERE = scratch/bfixed-round17`) and
  `ROOT = HERE.parents[1]` which is now the repo root (`scratch/bfixed-round17`
  -> parent `scratch` -> parent repo). This matches the original scratch
  `scratch/sym2-round7/src` depth. `common.py` / `analyze.py` use the same
  anchoring; tracked `quotient.py` (w37-quotient-exact-20261206) and tracked
  `reps.py` (w37-invariant-m4-census-20261226) are imported read-only.
* `python scratch/bfixed-round17/src/build_m2_systems.py` rebuilt all systems.
  B_pseudo: order 4, 200 point orbits (all size 2), 204 line orbits
  (196 size 2 + 8 fixed = 400 lines), target |S|=100, nvars 204, ncons 201,
  terms 1804, equation sizes {8:200, 204:1}, rhs {2:200, 100:1},
  weights {1:1608, 2:196}, forced 0, trivial_fail False, unconstrained 0.
  This matches tracked `systems_m2_summary.json` / round7 REPORT.
* Binary compiled with the requested optimization from verbatim tracked source:
  `gcc -O3 -march=native -o scratch/bfixed-round17/bin/quotient_search.exe
  scratch/bfixed-round17/src/quotient_search.c` (gcc 15.2.0 MSYS2).
* `generate_cubes.py` wrote the 7 cubes (111 infeasible from root equation);
  `B_cube_000.txt` is 11,486 bytes, sha256 prefix `1DA2E4D4DAC14A93`.
* Bit order/semantics cross-check: independently expanding all 1428 old
  bitstrings from tracked `pseudo_full_240.log` through our rebuilt model
  reproduces the tracked `pseudo1428_masks.json` mask set exactly
  (`old_expanded_equals_tracked_json=True`, 1428/1428). The 1428 old log
  bitstrings are distinct.

### R1 — exact reproduction of round7's 1614 sanity point

`R1_file_subset_nu0_nodecap49059840`: default options `--heur file --branch
subset --varpick first` (nu=0), `--node-cap 49059840 --time-limit 1200`.
It ended at 19:58 JST with `status node_cap`:

| quantity | round7 cube000 REPORT | our R1 |
|---|---:|---:|
| status | time_limit (incomplete) | node_cap (incomplete by design) |
| solutions | 1614 | **1614** |
| conflicts | 29,851,200 | **29,851,200** |
| nodes | 19,582,153 | 19,582,154 |
| entries | 49,059,840 | 49,059,841 |
| max_depth | 29 | 29 |
| elapsed_s | 900.118 | 513.839 |
| profiles H_A/H_B/Y0_type | 572/504/538 | **572/504/538** |
| min Y0 overlap | 5 | **5** |

The node-cap stops one entry after round7's timeout point (hence nodes +1);
the deterministic traversal, conflict count, solution count, profile split and
minimum overlap match round7's cube000 row exactly. In addition R1's 1614
bitstrings are exactly the first 1614 bitstrings of R2. R1's solution file is
338,940 bytes (1614 complete lines), zero partial lines. The cosmetic 32-bit
`dp_calls` overflow noted in round7 also appears on long runs (R1,R2,R6 print
negative `dp_calls`); solution/node/entry/conflict/elapsed stats and outputs
are unaffected, as round7 documented.

## 3. Runs (all launched 19:49:25 JST, cube000, `--time-limit 1200`)

| tag | options (nu=0 unless noted) | status | sols | nodes | entries | conflicts | max_depth | elapsed_s | nodes/s |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| R1 | file/subset/first, node-cap 49059840 | node_cap | 1614 | 19,582,154 | 49,059,841 | 29,851,200 | 29 | 513.839 | 38,110 |
| R2 | file/subset/first | **exhausted** | **2800** | 30,348,402 | 75,991,515 | 46,227,415 | 29 | 820.891 | 36,970 |
| R3 | file/var/first | **exhausted** | **2800** | 43,095,479 | 86,185,359 | 43,089,880 | 55 | 799.659 | 53,892 |
| R4 | file/var/deg | **exhausted** | **2800** | 43,090,043 | 86,174,487 | 43,084,444 | 55 | 926.972 | 46,485 |
| R5 | file/var/wdeg | **exhausted** | **2800** | 43,090,043 | 86,174,487 | 43,084,444 | 55 | 921.049 | 46,784 |
| R6 | short/subset/first | **exhausted** | **2800** | 30,348,402 | 75,991,515 | 46,227,415 | 29 | 894.109 | 33,943 |
| R7 | short/var/first | **exhausted** | **2800** | 43,095,479 | 86,185,359 | 43,089,880 | 55 | 844.445 | 51,034 |
| R8 | short/var/deg | **exhausted** | **2800** | 43,090,043 | 86,174,487 | 43,084,444 | 55 | 863.328 | 49,912 |
| R9 | short/var/wdeg | **exhausted** | **2800** | 43,090,043 | 86,174,487 | 43,084,444 | 55 | 897.974 | 47,986 |

All nine ran concurrently on the 16-logical-core / 8-physical-core Ryzen 7
5800HS (other agents' Python jobs also present); each used only ~8.3 MB working
set. R1 finished at 19:58; R2..R9 exited naturally between about 20:02:45 and
20:04:52 JST; none was killed. `elapsed_s` is wall clock inside each process.
At 20:04:30 a process snapshot still showed R4 and R5 active (they ended at
~20:04:46 and ~20:04:52); by the 20:06:10 check all had written their complete
`status exhausted` logs/files and the active count was 0.

Exhaustiveness witnesses: three distinct tree shapes all end with 2800:
subset branching (R2,R6: 30,348,402 nodes), var-first branching (R3,R7:
43,095,479 nodes), and var-deg/wdeg (R4,R5,R8,R9: 43,090,043 nodes; this
instance's deg and wdeg picks coincide). R1 is a strict 1614-node prefix of the
same default traversal R2 completes. Our final analyzer parsed all R2..R9 as
2800 complete lines each (0 partial), distinct bitstrings 2800 each, and
verified as sets: **R2..R9 are all identical; R1 is their 1614-element subset;
R2 minus R1 = 1186**. The earlier 30 s probes (10 configs × 30 s, ~85–134 sols
each) showed `nu_applied=0` and no effect of `--nu` in these trees; long runs
likewise logged `nu_applied=0`.

## 4. Independent validation and profile census

`src/analyze.py` reads every `.sol` (tolerating a partially flushed last line
of a live run), expands each 204-bit string through the quotient variable ->
line-orbit map, and for each distinct mask independently checks: 100 distinct
lines, all 400 point loads exactly 2 (numpy incidence), and direct `lp`
invariance of the 100-line set. `bad=[]`; all 2800 distinct masks passed. It
then computes nonadjacent common-neighbour histograms in the induced graph via
a 100×100 adjacency matrix product and compares to `KNOWN_PROFILES`.

* all 2800: `H_A=1056, H_B=848, Y0_type=896`; only these three histogram
  signatures occurred; no `NEW_profile`.
* beyond R1's 1614 (1186): `H_A=484, H_B=344, Y0_type=358`; min Y0 overlap 10,
  max 45 (one mask at overlap5 overall is in R1, matching round7).
* R1 (1614): `H_A=572, H_B=504, Y0_type=538`; overlaps 5..43.
* old1428 expansion matches tracked mask json; zero old1428 masks in cube000.
* No duplicate within any run; across runs R2..R9 identical sets as above.

Raw validated records: `logs/novel_final.jsonl` (2800 lines, includes
`bits`, 100-hex mask, sorted line list, overlap, profile histograms, sha256).
Hex lists: `logs/covers_all2800_hex.txt`,
`logs/covers_beyond1614_hex.txt`. Summary: `out/analysis_final.json`,
`out/results_summary.json`.

## 5. Orbit membership of new masks vs known1428 (20M-step Sp-walk)

Prepared `transvections.bin` = raw little-endian uint16[2400][400], built by
`src/make_transvections.py` calling tracked
`w37-orbit-local2cover-20261226/orbit_search.build_orbit_tools()` (tracked
`wplane`); sha256 `864964c94b0e574b616f2f30a38a2efd46e6e2f4c83568874ebf8989300417b1`,
1,920,000 bytes, all 2400 rows verified permutations of 0..399. Known target =
tracked `pseudo1428_masks.json` `mask_hex` written to `known1428_hex.txt`
(1428 lines; spwalk loaded n=1428). `spwalk.exe` is our scratch copy of tracked
w37-m2-walk-round13 `spwalk.c`, patched only to raise the cover array capacity
from 2048 to 200000, compiled `-O3 -march=native -fopenmp`.

Each step applies a uniformly random one of the 2400 symplectic transvection
permutations to the current 100-line cover and tests the resulting mask against
the known1428 hash table. A hit at step t means the *starting* cover is the
image of a known1428 member under an invertible product of transvections.

| walk | covers | cap steps | seed | threads | hit | no-hit | hit-step min / median / p90 / p99 / max | wall |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| **beyond1614 only** (`walk_beyond1614_20M.tsv`) | **1186** | 20,000,000 | 12345 | 14 | **1186** | **0** | 33 / 41,080 / 177,349 / 426,087 / **711,892** | 4.3 s |
| all cube000 (`walk_all2800_20M_seed777.tsv`) | 2800 | 20,000,000 | 777 | 16 | **2800** | **0** | 8 / 40,844 / 177,284 / 455,140 / **767,639** | 9.0 s |

**Verdict:** every new mask beyond1614, and independently all 2800 including
the reproduced prefix, hit known1428 under a second seed too. No cover came
close to the 20M cap; there is **no walk-resistant candidate, no positive
evidence for a new Sp-orbit**, and all new covers are existing-orbit members in
the round13 sense. This is bounded positive orbit-membership evidence (hits are
membership certificates); it is not a proof that the random walk covers the
whole orbit or that no other orbit exists outside the enumerated B-fixed set.
An early 4-thread 100-cover smoke with cap200k had 5 no-hit within that small
cap; both full walks above resolve every mask with hits.

## 6. Interpretation and limits

* Finite exhaustive computation: assuming the tracked enumerator and rebuilt
  system are correct (validated by exact old1428 reproduction and independent
  direct verification of every emitted cover), **10080 is the exact total** of
  B_pseudo-invariant line-side m=2 covers. Round7's incompleteness caveat for
  cube000 is removed; no further runs are needed for this quotient census.
* This does not by itself classify all Sp-orbits or settle the other four
  involution quotients; it does show every one of the 2800 cube000 covers
  found is symplectically equivalent to a member of the known1428 family, and
  all profiles remain among H_A/H_B/Y0_type.
* No NEW histogram beyond the three known signatures appeared; min Y0 overlap
  over the complete cube000 remains 5 (round7 union min 5), and beyond-1614
  min is 10, so no overlap <=4 witness was produced.

## 7. Reproduce

From repo root PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path scratch/bfixed-round17/{src,systems,logs,bin,out}
Copy-Item research/experiments/w37-sym2-round7-20261226/src/* scratch/bfixed-round17/src/
Copy-Item research/experiments/w37-m2-walk-round13-20261226/spwalk.c scratch/bfixed-round17/src/
gcc -O3 -march=native -o scratch/bfixed-round17/bin/quotient_search.exe scratch/bfixed-round17/src/quotient_search.c
# spwalk.c copy enlarged CW capacity 2048 -> 200000 before compiling
gcc -O3 -march=native -fopenmp -o scratch/bfixed-round17/bin/spwalk.exe scratch/bfixed-round17/src/spwalk.c
python scratch/bfixed-round17/src/build_m2_systems.py
python scratch/bfixed-round17/src/generate_cubes.py
# R1 reproduction:
scratch/bfixed-round17/bin/quotient_search.exe scratch/bfixed-round17/systems/cubes/B_cube_000.txt --heur file --branch subset --node-cap 49059840 --time-limit 1200 --sol-out scratch/bfixed-round17/logs/R1_file_subset_nu0.sol > scratch/bfixed-round17/logs/R1_file_subset_nu0_nodecap49059840.log 2> scratch/bfixed-round17/logs/R1_file_subset_nu0_nodecap49059840.err
# exhaustive, e.g. default file/subset/first and var/deg:
scratch/bfixed-round17/bin/quotient_search.exe scratch/bfixed-round17/systems/cubes/B_cube_000.txt --heur file --branch subset --time-limit 1200 --sol-out scratch/bfixed-round17/logs/R2_file_subset_nu0.sol > scratch/bfixed-round17/logs/R2_file_subset_nu0_1200.log 2> scratch/bfixed-round17/logs/R2_file_subset_nu0_1200.err
scratch/bfixed-round17/bin/quotient_search.exe scratch/bfixed-round17/systems/cubes/B_cube_000.txt --heur file --branch var --varpick deg --time-limit 1200 --sol-out scratch/bfixed-round17/logs/R4_file_var_deg.sol > scratch/bfixed-round17/logs/R4_file_var_deg_1200.log 2> scratch/bfixed-round17/logs/R4_file_var_deg_1200.err
# full final analysis (all R*.sol) and summary:
python scratch/bfixed-round17/src/analyze.py R1=scratch/bfixed-round17/logs/R1_file_subset_nu0.sol R2=scratch/bfixed-round17/logs/R2_file_subset_nu0.sol R3=scratch/bfixed-round17/logs/R3_file_var_first.sol R4=scratch/bfixed-round17/logs/R4_file_var_deg.sol R5=scratch/bfixed-round17/logs/R5_file_var_wdeg.sol R6=scratch/bfixed-round17/logs/R6_short_subset_nu0.sol R7=scratch/bfixed-round17/logs/R7_short_var_first.sol R8=scratch/bfixed-round17/logs/R8_short_var_deg.sol R9=scratch/bfixed-round17/logs/R9_short_var_wdeg.sol --tag final
python scratch/bfixed-round17/src/summarize_final.py
# orbit membership:
python scratch/bfixed-round17/src/make_transvections.py
scratch/bfixed-round17/bin/spwalk.exe scratch/bfixed-round17/transvections.bin scratch/bfixed-round17/known1428_hex.txt scratch/bfixed-round17/logs/covers_beyond1614_hex.txt 20000000 12345 14 > scratch/bfixed-round17/logs/walk_beyond1614_20M.tsv 2> scratch/bfixed-round17/logs/walk_beyond1614_20M.err
```

Tracked sources were read-only. `R1` default traversal and schema names match
tracked round7; raw solution logs (`R*.log/.err/.sol`, walk TSVs) and validated
novel records are retained in scratch for curation.
