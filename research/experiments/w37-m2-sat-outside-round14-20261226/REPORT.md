# Round14 scratch — SAT enumeration outside explicit1621 (task-61)

**Bottom line.** 14 PySAT worker processes were launched at 2026-12-26 18:27:57 JST;
11 effective workers (3 non-incremental solvers failed at build) ran until they were
stopped at 18:35:50 JST (~7m53s wall). They produced **8 distinct valid 2-covers outside
the explicit 1621-mask pool** (`A` 186 repaired + `B` 1428 fixed + `E` 7 extras incl. Y0).
**Every one is profile H_A, every random transvection walk hit reconstructed known1428
within 15,844–240,064 steps (budget 20,000,000), and every line-graph and coloured
bipartite incidence-graph automorphism group has exact order 4.** Thus all 8 are
existing pseudo-orbit members; **no new orbit, no asymmetric 2-cover, no new profile, no
fixed-Y0 solution**. This is bounded enumeration, not an exhaustive census. No tracked
file was edited and no commit was made; all artifacts are new scratch files only.

## 1. Encoding and blockers

Variables are the 400 isotropic lines of W(3,7) in tracked `wplane.build(7)` order. For
each of 400 points its 8 incident lines have exact sum 2:

* at most 2: all C(8,3)=56 negative triples per point -> 22,400 clauses;
* at least 2: 8 positive clauses of size 7 (omit one variable) per point -> 3,200 clauses;
* explicit blockers: one all-negative 100-literal clause for each of the 1621 masks in
  tracked `pools.json.gz` (`A`+`B`+`E`) -> 1,621 clauses.

Total 27,221 clauses on 400 variables. The encoding and blocker set were verified in every
worker (`base=25600 blocked=1621 total=27221`). After each model the worker adds an
incremental 100-literal negative no-good in its own variable numbering and continues.
Diversification modes: random permutation of the 400 variable names, shuffled clause
order, random initial phase polarities (CaDiCaL `set_phases`, Glucose `set_phases`), solver
random seeds and (for CaDiCaL195 randomized runs) `lucky=0, shuffle=1`.

## 2. Workers

Launched 14 (`pids.json`), all stopped at 18:35:50.906 JST (`stopped.json`).

| tag | solver | seed | perm/rndphase/shuffle | models | status |
|---|---|---|---:|---|---|
| c195_base0 | cadical195 | 0 | 0/0/0 | 1 | produced_model |
| c195_p101 | cadical195 | 101 | 1/1/1 | 0 | stopped_no_model |
| c195_p102 | cadical195 | 102 | 1/1/1 | 0 | stopped_no_model |
| c195_ph201 | cadical195 | 201 | 0/1/1 | 1 | produced_model |
| c195_p301 | cadical195 | 301 | 1/0/1 | 0 | stopped_no_model |
| c300_p401 | cadical300 | 401 | 1/1/1 | 1 | produced_model |
| c300_base402 | cadical300 | 402 | 0/0/0 | 0 | stopped_no_model |
| c153_p501 | cadical153 | 501 | 1/1/1 | 2 | produced_model |
| g42_p601 | glucose42 | 601 | 1/1/1 | 1 | produced_model |
| g42_ph602 | glucose42 | 602 | 0/1/1 | 1 | produced_model |
| g4_p701 | glucose4 | 701 | 1/1/1 | 1 | produced_model |
| maplechrono_p801 | maplechrono | 801 | 1/1/1 | 0 | build_fail_nonincremental |
| maplesat_p803 | maplesat | 803 | 1/1/1 | 0 | build_fail_nonincremental |
| lingeling_p901 | lingeling | 901 | 1/1/1 | 0 | build_fail_nonincremental |

* `maplechrono`, `maplesat`, `lingeling` failed immediately with PySAT
  `NotImplementedError('Incremental mode is not supported ...')`; they did not solve and
  their absence is a build limitation, not a timeout or UNSAT claim.
* 7 effective workers produced models; 4 effective workers (`c195_p101`, `c195_p102`,
  `c195_p301`, `c300_base402`) had produced no model when stopped. `c153_p501` produced 2
  models; every other producing worker produced 1.
* Wall-clock stop was coordinated with the lead; the workers' own 780 s max-time had not
  yet expired. No claim is made about whether the 4 zero-model workers would later solve.

## 3. Models (all independently validated)

Every record was rechecked from geometry in `classify.py`: exactly 100 distinct lines,
all 400 point loads exactly 2, worker-reported lines consistent, and no literal membership
in A/B/E. `results.jsonl` stores full 100-line lists, full hex, profile, walk evidence,
source/timing and raw source records; `summary.json` adds exact Aut counts and worker status.

| # | worker tag | solver | seed | perm/rnd/shuf | solve s | total s | profile | walk hit step | Aut line / bip | hex |
|---:|---|---|---:|---|---:|---:|---|---:|---|---|
| 0 | c153_p501 | cadical153 | 501 | 1/1/1 | 196.24 | 218.84 | H_A | 90724 | 4 / 4 | `0x0510492600622085...` |
| 1 | c195_base0 | cadical195 | 0 | 0/0/0 | 319.63 | 341.68 | H_A | 216126 | 4 / 4 | `0x8450424124808618...` |
| 2 | c195_ph201 | cadical195 | 201 | 0/1/1 | 134.74 | 158.97 | H_A | 15844 | 4 / 4 | `0x604a2090c8605045...` |
| 3 | g42_p601 | glucose42 | 601 | 1/1/1 | 65.18 | 89.45 | H_A | 18496 | 4 / 4 | `0x840c2a80940c2184...` |
| 4 | g42_ph602 | glucose42 | 602 | 0/1/1 | 303.01 | 325.69 | H_A | 240064 | 4 / 4 | `0x28a0320104a086c0...` |
| 5 | g4_p701 | glucose4 | 701 | 1/1/1 | 271.66 | 295.94 | H_A | 106011 | 4 / 4 | `0x8540485602021884...` |
| 6 | c300_p401 | cadical300 | 401 | 1/1/1 | 365.21 | 390.26 | H_A | 224591 | 4 / 4 | `0x250b0080a2122831...` |
| 7 | c153_p501 | cadical153 | 501 | 1/1/1 | 239.62 | 458.48 | H_A | 112663 | 4 / 4 | `0x0262160124030425...` |

Full masks (100 hex digits; line l present iff bit l of the integer):

- model 0 (c153_p501): `0x05104926006220854049404140a21310a1084084e0280c84480303112301110880c4c440482500a29140222910360502c250`
- model 1 (c195_base0): `0x84504241248086182209222802c2100cc1440282901292110881841160280a19020a03280890504602c840182c18512111c0`
- model 2 (c195_ph201): `0x604a2090c86050451060360048a4844a0a4108450329412400c860e02848442429028aa0420924884c440422010042040111`
- model 3 (g42_p601): `0x840c2a80940c21842860423424280c0e01422441921822260600e20620264038310610602a824064440c8501004400820441`
- model 4 (g42_ph602): `0x28a0320104a086c0c0208124911888104036018c1280804a4904920208c04980c8a008425092150220140c901a4844450c82`
- model 5 (g4_p701): `0x854048560202188414a2180214410c24a4020c0609824a00482846142500411c00cc4408204a48260a0280489030d0428344`
- model 6 (c300_p401): `0x250b0080a212283110121090a241442090848a028c810882249049401809448484416004310c41411402a02a098251180a22`
- model 7 (c153_p501): `0x026216012403042521442024602207202903020a280742003202508631021082341241042a042245048842190a4248914248`

Walk hits range 15,844–240,064 steps against budget 20,000,000. For every model the
terminal mask emitted by `spwalk.exe` was checked to be a literal member of the
reconstructed 1428 set and an independently valid 2-cover. A hit proves the starting
model is an Sp-image (same orbit family) of a known1428 member; therefore all 8 are
existing-orbit transports, not independent new orbits. Model 7 is the second model from
the same incremental `c153_p501` solver instance after adding the no-good for model 0.

## 4. Automorphism orders

`make_ir_aut_m2.py` derives `ir_aut_m2.c` from tracked round11 `ir_aut.c` by changing only
the selected-side constants (100 lines; load 2; line graph n=100 8-regular edges=800;
coloured bipartite n=500, line degree 8, point degree 2, edges=1600; colour split at 100).
Compiled `gcc -O3 -march=native -fopenmp`. Exact individualization-refinement enumeration
with cap 4096 returned complete counts, not capped lower bounds:

* line graph (100 selected lines, edge iff intersect): order **4** for all 8 models;
* coloured bipartite incidence graph (100 lines colour0 + 400 points colour1): order **4**
  for all 8 models.

Calibration: on round13's tracked root model `sat_model0_aut_nx.json` (H_B), the adapted C
returns line count 16 complete and bip count 16 complete, matching root's independently
computed NetworkX line-graph Aut order 16. `aut_line_bip_final.jsonl` stores per-model
counts, completeness, search nodes and CPU elapsed. Since both groups have order 4 > 1,
none of these 8 models is asymmetric/trivial-stabilizer.

## 5. Honest limits

* Enumeration is bounded by wall-clock/CPU contention and the stop time; it is not a
  proof that no other models exist. 8 models are all outside the explicit1621 masks but
  belong to the already known pseudo orbit by walk evidence.
* A walk hit is decisive evidence of existing orbit; no-hit within 20M would only have
  been bounded evidence for a candidate. No candidate arose.
* Raw `models/*.models.jsonl` emitted before the stop contain a worker-side reporting bug:
  `valid:false` and `loads` keyed by point id (each value 2) because the old worker
  compared a point-keyed Counter to `{2:400}`. The underlying lines are valid, as
  independently confirmed in `results.jsonl`/`summary.json`. `worker.py` in this directory
  is fixed to write `valid:true` and `loads_hist:{"2":400}` for future runs; raw files are
  retained unmodified as emitted. Active-worker text logs remained empty due to buffering
  at forced stop, so structured `.models.jsonl` is the timing evidence.
* No NetworkX rerun was performed on the 8 new models; exact Aut results are from the
  calibrated C port, with complete counts far below cap.

## 6. Files

`worker.py`, `launch.ps1` (launched workers), `pids.json`, `stopped.json`; `models/` raw
worker outputs; `prepare_inputs.py`, `known1428_hex.txt`, `known1621_hex.txt`,
`transvections.bin` (SHA256 `864964C94B0E574B616F2F30A38A2EFD46E6E2F4C83568874EBF8989300417B1`,
copied read-only from scratch/m2-random-round14 where it was built by tracked
`orbit_search.build_orbit_tools`), `spwalk.c`/`spwalk.exe` (tracked round13 walker),
`classify.py`, `results.jsonl`; `make_ir_aut_m2.py`, `ir_aut_m2.c`/`.exe`,
`prep_aut.py`, `geometry.txt`, `tasks.bin`, `aut_tasks_hex.txt`,
`aut_line_bip_final.jsonl`, `make_calib.py`, `tasks_calib_root13.bin`,
`aut_calib_root13.jsonl`; `summarize.py`, `summary.json`, `make_report.py`,
`README.md`, `REPORT.md`, probe scripts. Total scratch size is well under 200 MB.
