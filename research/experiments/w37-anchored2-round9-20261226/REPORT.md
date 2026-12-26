# anchored2-round9 — anchored a24 2-cover manifold

Scratch-only round-9 study (task-35). No tracked edits, no commits. Everything
lives under `scratch/anchored2-round9/` (~5.5 MB total).

## Setup (reconstructed from tracked sources only)

- Geometry `W(3,7)` and line indexing: `research/experiments/w37-3ovoid-plane-20261205/wplane.py`.
- `Y0`: `research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json` (100 lines, loads2, profile `Y0_type`).
- First a24 partial-spread trade `(A,R)`: `research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json`. Each side is 24 pairwise skew lines covering the same 192 points once. `Y0∩A=5`, `Y0∩R=4`.
- Anchored orientation `R` (resp. `A`): force `D⊇R, D∩A=∅` (resp. `D⊇A, D∩R=∅`). After fixing the 24 forced lines and deleting the 24 forbidden lines, **352 binary free variables** remain. Per point residual demand is 1 on the 192 support points and 2 on the other 208. Every 0/1 solution automatically has 76 free lines and total size100.
- Trade twin: `D ↦ (D∖target)∪forbid` is a bijection between the two orientation solution sets.
- Verification `common.py`: every reported `D` and twin is checked to have 100 distinct lines and point loads exactly `{2:400}`; anchor containment/avoidance is asserted separately.
- Exact profile: for the induced line-intersection graph on `S`, count over skew pairs `u<v` the number of lines of `S` meeting both (`common.py:profile`). All covers have 4550 skew pairs and 400 intersecting pairs; for every one of the 118 covers found here the adjacent-pair common-neighbour histogram is `{0:400}`. Known profiles: `H_A {0:2356,1:1664,2:456,3:72,4:2}`, `H_B {0:2296,1:1744,2:476,3:32,4:2}`, `Y0_type {0:2422,1:1592,2:416,3:104,4:16}`.

The `scratch/lead-anchored2` files are read only as optional already-found
witnesses (snapshot, random_trials.json, baseline D/twins); none of the search
results depend on their existence.

## Campaigns

Random-objective CP-SAT (`random_trials.py`): integer weights `c_l~Uniform[-100,100]`
on the 352 free lines, random max/min sign, time limit and worker count as listed.
`OPTIMAL`/`FEASIBLE` trial records yield one cover `D`; its twin is profiled too.
`unique` below counts distinct covers among `{D,twin}` of that batch.

| batch | trials | time/worker pool | hint / blocks | feasible | unique covers | D labels |
|---|---:|---|---|---:|---:|---|
| pilot `random_trials.jsonl` | 24 | 5 s / 12 proc | 50% valid hints, none blocked | 18 | 24 | H_A 17, Y0_type 1 |
| batch2 `random_trials_batch2.jsonl` | 168 | 6 s / 14 proc | all hinted, none blocked | 168 (167 FEASIBLE + 1 OPTIMAL) | 52 | H_A 162, Y0_type 6 |
| block3 `random_trials_block3.jsonl` | 140 | 8 s / 14 proc | hints blocked; no-goods for 42 R + 30 A covers | 35 (105 UNKNOWN) | 30 | H_A 24, Y0_type 11 |
| block4 `random_trials_block4.jsonl` | 168 | 7 s / 14 proc | valid unblocked Y0_type seeds; all older covers blocked | 168 (166 FEASIBLE + 2 OPTIMAL) | 20 | Y0_type 161, H_A 7 |
| block5 `random_trials_block5.jsonl` | 120 | 7 s / 8 proc | valid unblocked H_A seeds; all older covers blocked | 120 | 8 | H_A 118, Y0_type 2 |
| block6 `random_trials_block6.jsonl` | 168 | 12 s / 13 proc | hints blocked; no-goods for 57 R + 55 A covers | 12 (156 UNKNOWN) | 8 | H_A 12 |
| all-solution enum `enum_R_25s.json` | 25 s / 1 worker | R orientation, 57 old covers blocked | 1 solution (time-limited FEASIBLE) | twin pair | H_A | duplicate of batch6 trial5007/5023 |

Total random trial records: **788** = 518 FEASIBLE + 3 OPTIMAL + 267 UNKNOWN.
Feasible trial records = **521**. The enum single solution is not a new unique
cover beyond batch6. UNKNOWN is a time-limit miss, never a negative proof.

No-good cut for an anchored cover `S` of the same orientation:
`sum_{l in S∩free} x_l <= 75`. Blocking all previously witnessed covers forces
every FEASIBLE answer of a blocked batch to be new relative to that block list.
Batches 4/5 kept one newly found valid seed unblocked as a feasible hint; they
show strong basin attraction (most trials return the seed or a small set of
neighbours). Unhinted short trials were often UNKNOWN (6/24); blocked invalid-hint
trials had low feasibility (35/140, 12/168), consistent with fewer easy attractors.

## Results

All 118 unique covers found by our runs (`out/final_summary.json`, `out/blocked_covers.json`):

- **118 unique anchored 2-covers**, twin-closed: 59 twin pairs, 59 R-anchored + 59 A-anchored.
- Every one independently passes size100 / distinct / loads `{2:400}` / anchor tests.
- Exact profiles: **H_A 94, Y0_type 24, H_B 0, outside-known-3 (`NEW_profile`) 0.**
- **No new profile, no asymmetric-profile/outside-known-3 candidate, no disjoint Y0 candidate.**
- Twin profile was equal to D's profile in all 59 pairs (H_A↔H_A, Y0_type↔Y0_type);
  no new profile was hiding in a twin.
- Overlap with Y0:
  - H_A: min **14**, max 31; histogram (ov:count) `14:1, 15:3, 16:4, 17:5, 18:9, 19:9, 20:6, 21:8, 22:7, 23:6, 24:8, 25:7, 26:5, 27:3, 28:4, 29:5, 30:3, 31:1`.
  - Y0_type: min **14**, max 27; histogram `14:1, 15:2, 16:2, 17:3, 18:4, 19:2, 20:2, 21:3, 22:2, 23:1, 26:1, 27:1`.
  - Per orientation minima: R-anchored min14 (both H_A and Y0_type), A-anchored min15 (both). This matches the root's exact minimization `out/minY0.log`: objective lower bound optimal, R-target total overlap14 and A-target total overlap15. No overlap 0..13 was found or can exist under those optima.
- Observed overlap range overall 14..31; high values up to30/31 appear only for H_A, Y0_type up to27.
- Including root witnesses in `blocked_covers.json`/`orbit_candidates`: **119 unique** covers = 60 R + 59 A = H_A 95 + Y0_type 24. The one extra is a root H_A witness not produced by our runs.

## Known-1428 transport scan (conservative membership evidence)

`pseudo1428.py` reconstructs the 1428 fixed `B_pseudo`-invariant covers from tracked
`research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/output/pseudo_full_240.log`
via `quotient.model_for`; quotient line ordering equals `wplane` ordering identically.
All 1428 verify; profiles among them: H_A 586, H_B 428, Y0_type 414; their Y0 overlaps range 9..45.

- None of our 118 covers equals a fixed1428 mask directly (direct intersection 0).
- `orbit_scan.c` applies a random walk of the 2400 symplectic transvections
  `T_v(x)=x+t<x,v>v` to each candidate and checks exact 400-bit equality with a
  known1428 mask (Zobrist prefilter, 7-word exact compare). Final run: 1.5M-step
  cap, 12 OpenMP threads, seed20261226, `OMP_NUM_THREADS=12` runtime <1 s.
- **All 119 combined candidates hit a known1428 mask**, max hit step 548630, so
  every sampled anchored cover is an explicit sampled Sp(4,7)-transport of a
  fixed pseudo-involution cover. Mapping of candidate profile to hit mask profile:
  **H_A→H_A 95/95, Y0_type→Y0_type 24/24**; no candidate hit a fixed H_B mask.
  Hits by candidate profile: H_A n95 min99 median66779 max548630; Y0_type n24
  min1940 median34697 max127435. 110 distinct known masks were hit.
- This is stochastic orbit-membership evidence, not an exhaustive group computation;
  a hit at a recorded step is an exact witness `g(D)∈known1428`. Initial four/minY0
  covers were already classified by root with similar hits.

Interpretation: every anchored 2-cover we sampled lies in the known pseudo-invariant
transport families; the sampled anchored manifold has at least two profile strata
(H_A and Y0_type), both known, and zero sampled H_B or new-profile points. The
anchored manifold is certainly large (successive blocking kept returning new H_A/Y0
covers); we did not exhaust it and cannot claim that H_B or a new orbit is absent.

## Coupled opposite-oriented disjoint pair (negative)

`coupled_check.py` independently rebuilds 704 Boolean variables `x,y` over the same
352 neutral lines: both satisfy the identical residual demand rows; `x_k+y_k<=1`;
`X=R∪U`, `Y=A∪V`. Result: CP-SAT **INFEASIBLE**, wall 0.295 s (solver0.253 s,
1364 branches, 0 conflicts), reproducing root's coupled.log INFEASIBLE0.26 s.
No disjoint witness exists for this anchored model (solver-proved, not a human proof).
A backbone probe of one residual completion `U` (76 lines) found **no forced neutral
line**: for each of its 76 lines, deleting/forcing it off leaves a feasible residual
completion. Thus the coupled infeasibility is not caused by a single line present in
every completion; it is a global incompatibility of two disjoint completions.
`out/coupled_check.json` stores the result. No `coupled_SAT_witness.json` exists.

## Honest limits

- Negative results are time-limited: 267 UNKNOWN random trials are not evidence of
  infeasibility. Only coupled INFEASIBLE and root's min-overlap OPTIMAL results are exact.
- The enumeration pilot returned only one solution in 25 s under 57 no-goods; we did
  not complete/exhaust the anchored manifold.
- Orbit scan is randomized; all hits occurred, but no non-hit orbit or trivial
  stabilizer classification was attempted for these anchored covers (known transports
  of pseudo-involution covers are symmetric, consistent with sampled profiles).
- No candidate with profile outside the known three, none with twin outside, and none
  with overlapY0 0 or 1 (or even2..13) was observed.

## Artifacts / reproduce

- `common.py` geometry/verification/profile; `random_trials.py` parallel random objectives;
  `enumerate_solutions.py` time-limited all-solution pilot; `coupled_check.py` coupled model.
- `build_blocks.py` aggregates every verified witness from our jsonl/enum plus read-only root
  witnesses into `out/blocked_covers.json`; `final_summary.py` rebuilds `out/final_summary.json`
  (all numbers above). `make_orbit_inputs.py` builds binary scan inputs.
- `pseudo1428.py` → `out/pseudo1428_masks.json`; `out/transvection_perms.npy`/`.bin` from
  tracked `w37-orbit-local2cover-20261226/orbit_search.py:build_orbit_tools()` (2400×400).
  `orbit_scan.c` → `gcc -O3 -march=native -fopenmp -o orbit_scan.exe orbit_scan.c`;
  final outputs `out/orbit_scan_hits_final.txt`, `out/orbit_candidates_meta.json`.
- Raw per-trial lines and logs are in `out/random_trials*.jsonl` and `logs/`.
- Reproduce: `python common.py`, then `python final_summary.py`; rebuild blocks with
  `python build_blocks.py`, rebuild inputs `python make_orbit_inputs.py`, run scanner as above.
- All scratch temp is small (~5.5 MB); tracked working tree remains clean (`git status -uno` empty).
