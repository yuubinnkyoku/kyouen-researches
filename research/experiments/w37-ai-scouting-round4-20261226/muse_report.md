# Round-4 Muse scout report: turning the four new symmetric m=4 covers into 2-covers / Y0 extensions

Task-16. No tracked edits or commits. Everything here is new scratch evidence.

## Calls

| call | model/mode | wall time | status | raw |
|---|---|---|---|---|
| brainstorm | `opencode run --standalone --auto -m 'opencode/muse-ember-1.1-free#max' --format json`, prompt on stdin | 177.95 s | rc=0, one text step, no tools | `muse_round4.stdout.jsonl`, `muse_round4.stderr.log`, `muse_round4.meta.json`, extracted text `muse_round4_answer.md` |
| critique | same flags; gave Muse its answer plus concurrent scout probe facts | 86.13 s | rc=0, one text step, no tools | `muse_round4_critique.stdout.jsonl`, `.stderr.log`, `.meta.json`, extracted text `muse_round4_critique_answer.md` |

Prompts: `prompt_round4.txt`, `prompt_critique.txt`. Wrapper: `run_muse.py` (subprocess, hard timeout, taskkill /T on expiry). Both calls finished below their 295 s / 240 s caps. No tool calls were made by the model.

## Ranked actionable ideas (Muse, revised with critique)

Ranking by expected upside per compute-hour. Odds are Muse's calibrated guesses after the critique, not mathematical probabilities.

### 1. Involution-swapped pair search (pair-first, not parent-first)
Thesis: for an involution g, search directly for a non-invariant 2-cover H with H disjoint from g(H); then C=H union g(H) is a g-invariant m4 cover split into two swapped halves.

Exact first computation:
- Phase 0 (cheap kill-test): on the g-line-orbits O, variables z_O in {0,1}; force z_O=0 for every g-fixed line; impose sum_O a_{pO} z_O = 4 at every point p (a_{pO}=|O intersect pencil(p)|). HiGHS. This decides whether any g-invariant m4 cover avoids all g-fixed lines, a necessary condition for a swapped decomposition.
- Phase 1: variables h_L for 400 lines; sum_{L through p} h_L = 2 for all p; h_L=0 for g-fixed L; h_L + h_{gL} <= 1 for each 2-orbit {L,gL}. Solve with CP-SAT or CaDiCaL. Pure Y0 extension version only needs h_L=0 on Y0 (not on g(Y0)).
- Success check: |H|=100, load {2:400}, H cap g(H)=empty, parent C load {4:400} and zero g-fixed lines; optionally H cap Y0=empty.

Expected outcome: SAT gives a genuinely new-orbit 2-cover and a splittable invariant parent; UNSAT kills only that rep's swapped subclass; timeout is inconclusive.
Pitfalls: exact-cover UNSAT/timeouts are expensive; only necessary zero-fixed parent condition is cheap; A-inner result for one representative does not transfer to other reps by orbit type alone; a split could also be invariant-invariant (B) or mixed (g(H1) need be neither half), not only swapped.
Revised odds: new-orbit 2-cover ~3-6% across B/C/D; Y0-disjoint lower; structural info ~40% if Phase0 decides.

### 2. Seed-and-repair around defect-optimal subsets / pairwise intersections
Thesis: the new m4 covers, their complements and pairwise intersections are near-2-covers in L1 load defect; find the exact 2-cover closest to the best seeds.

Exact first computation:
- For each of the eight new sets S (four C, four D): x_L in {0,1} for L in S (200 vars), minimize sum_p d_p with d_p >= load_p(x)-2, d_p >= 2-load_p(x), sum x=100 over at most 4 lines of S per point. This gives a defect-optimal 100-line subset. Also six intersections C_i cap C_j and six exclusives C_i \\ C_j as seeds.
- Repair: h_L for 400 lines, exact load 2 at every point, Hamming distance to seed <= R, escalate R=24,40,56,72,96; CP-SAT hinted at seed. Y0 variant: h_L=0 on Y0 and distance counted on 300 allowed lines. Prioritize the lowest-defect seeds; 10 min per (seed,R).

Expected outcome: positive = explicit exact 2-cover within R flips of structured seed; negative = certified distance lower bounds and stage-(a) optima if optimality certified.
Pitfalls: intersection defects are large (192-228; lowest p3_00 cap p3_01 =192), and one line flip moves 8 point loads, so at least 24 flips are needed from the best intersection; R<=96 approaches global search; timeout is not an optimum proof.
Revised odds: any nearby exact cover ~3-6%, Y0-disjoint <2%, structural only if optimality certified. Boolean-combination route is dead (see probes).

### 3. One-trade splittable neighbour (joint trade + split), a=8 first
Thesis: K3296 leaves a=8 as the first possible trade size; one trade applied to a new m4 cover might land on a splittable parent.

Exact first computation:
- Pure a=8 trade kill-test: fix ordered pair (S,T), e.g. (C_p3_01, C_p5_02), intersection 113, exclusives 87+87 lines. Variables x on S\\T, y on T\\S; sum x=sum y=8; 400 point-balance equations sum_{L through p} x_L = sum_{L through p} y_L; CP-SAT 180 s cap, enumerate at most 20 trades. For each trade S'=(S\\X) union Y verify load {4:400}; compute lambda_min(A_line(S')+8 I) (200x200 eigh) before any split test.
- Joint model for a=8 (then 12,16): also h on S union T with load2 at every point, h_L + x_L <=1 for L in S\\T, h_L <= y_L for L in T\\S; 30-60 min first pair.

Expected outcome: positive gives splittable parent one trade from a new seed; negative only for that pair/direction/a; grid-trade existence is not proved a priori.
Pitfalls: coupled balance+exact-cover hardest encoding; likely timeouts; large translate differences (trade sizes 174-220) do not imply an a=8 subtrade exists; one trade changes Y0 overlap by at most a, so direct extension not from luck.
Revised odds: new-orbit 2-cover ~3-5%, structural ~40% conditional on a=8 probe.

### 4. Complete the B-invariant 2-cover census and test disjoint pairs
Thesis: B-invariant 2-covers exist (>=1428 observed in a 240 s partial enumeration); a disjoint pair among them gives a splittable fixed-fixed B-invariant m4 parent.

Exact first computation: orbit variables z_O on 204 B-line-orbits (196 pairs + 8 fixed), coefficient a_{pO} in {0,1,2}; sum_O a_{pO} z_O=2 at all 400 points; enumerate (CP-SAT callback or HiGHS no-good cuts) with stated cap; pairwise bitset disjointness; record core, overlap Y0, union m4 fixed-line count and lambda_min check.

Expected outcome: disjoint pair gives two explicit 2-covers and splittable B-invariant parent; complete census with no disjoint pair kills only invariant-invariant B pairs.
Pitfalls: 1428 is a lower bound, one B-invariant m2 took 14.76 s in scout probe, 200k/2h completion unsupported; core of incomplete census is a superset of true core; no direct Y0 extension possible (K3293 forced-disjoint B =0).
Revised odds: disjoint pair 2-4%, direct Y0 extension 0%, structural ~40-60% if census completes.

### 5. Free disjoint pair with (corrected) normalization
Thesis: search for any two disjoint 2-covers H1,H2 without fixing Y0 or a parent; more freedom, parent-first split by construction.

Exact first computation: h1_L,h2_L 800 binary; per point sum h1=sum h2=2 (800 equations); h1_L+h2_L<=1 all L. CP-SAT likely inconclusive. If normalization used, first verify the point-stabilizer action on the eight isotropic lines of the GQ pencil (not all 57 PG lines); suggested fix is to prescribe only an ordered H1 pair, or run both collinearity cases relative to H1's pair.
Expected outcome: found pair has at least one half outside Y0's orbit; UNSAT unrealistic; timeout likely yields little.
Pitfalls: largest model; normalization unsound as originally stated; timeout inconclusive.
Revised odds: disjoint pair 2-4%, usable extension ~1%, structural ~15%.

### Not included: critique's "Idea 6"
Muse's critique proposed g-invariant Y0-disjoint 2-covers for A/C/D as a new top idea. This is already dead by K3293: all 14 prime-order reps have zero g-invariant 2-covers disjoint from Y0 (including A, C, D). Do not pursue as new.

## Scout probes run concurrently (scratch evidence, not independent certificates)

All used `wplane.build(7)` geometry and the saved certificate line sets from `w37-symmetric-m4-covers-20261226/output/*_inv_m4.json`.

- `probe_invariants.log`: fixed-line counts under the four new g's: B_pseudo 8 fixed (C has4, D4); p3_00 10 fixed (C2,D8); p3_01 16 fixed (C8,D8); p5_02 0 fixed. Pairwise C_i cap C_j sizes 103,90,98,98,99,113; intersection load hists all nonconstant, none constant3. Y0-intersection hists: B {0:56,1:224,2:120}, p3_00 {0:59,1:226,2:115}, p3_01 {0:80,1:232,2:88}, p5_02 {0:57,1:238,2:105}. Line graph spectra all eigenvalues > -8 (min about -7.98..-7.89), 24 once, 6 mult25; point graph 28-regular, -4 mult200.
- `probe_spread_overlap.log`: HiGHS 0/1 MILP for a spread subset (50 lines, load1 all points) inside each of 8 new sets: INFEASIBLE for all eight in 0.07-0.11 s. Therefore none of these eight contains a spread; no m1+m3 decomposition; no XOR of two GSp translates of these eight can be a 2-cover (pair XOR load 8-2t equals2 only at pointwise t=3, which would make C\\hC a spread inside C). Max-overlap-2-cover MILP on 400 lines hit 30 s limit with no incumbent for all four C.
- `boolean_probe.log`: all 2^16 Boolean functions of the four new C covers: zero give a 2-cover. Adding complements changes no patterns. MILP selecting an arbitrary Boolean function of the 4 new C + 4 new D + 12 Singer C covers (20 bits, 160 realized patterns): INFEASIBLE. The larger 56-set catalogue (4 C + 4 D + 48 known) has 400 distinct membership patterns, so no compression. (Note: prompt line said "all 52 known covers give400 patterns"; actual run was all56 sets; result about no compression should be read with that correction.)
- `probe_phase0_zero_fixed.log` (Muse's quick kill-test): A_inner diag(1,-1,1,-1) mod7, verified inner involution, 64 fixed lines,168 pairs,232 orbits: Phase0 INFEASIBLE in 0.01 s. B_pseudo (196 pairs), C_outer (195 pairs), D_class4 (175 pairs): HiGHS limit at20 s, unknown. Unforced g-invariant m4 HiGHS 20 s limit for A,B,C,D in this setup (different from K3310's 6-9 s first solutions; likely solver/option difference).
- `probe_swapped_halves.log`: direct pure H SAT (no tau(Y0) exclusion) with CaDiCaL195: B_pseudo 392 vars/24388 clauses timeout90 s; C_outer 390 vars/24131 clauses timeout90 s. No SAT/UNSAT. A not run because Phase0 already infeasible.
- `probe_invariant_m2.log`: HiGHS invariant load equations: B_pseudo m2 optimal in14.76 s, 100 lines, 4 chosen fixed-line orbits (known positive control); all other m2/m4 cells (A,C,D m2; A,B,C,D m4) hit15 s limit. No new positive/negative conclusion from timeouts.

## Corrections and honest caveats

1. The scout prompt's "elementary observation" that an odd-order g cannot hide non-invariant halves is NOT valid as stated. If C=H1 union H2 and g preserves C, g(H1) is another 2-cover subset of C but need not equal H1 or H2; it can overlap both or be a third half. Thus no permutation-of-two-objects argument applies. Retract "only involutions can hide halves"; p3/p5 covers are not excluded from hiding non-invariant halves by that argument.
2. The critique's Idea6 is excluded by K3293 (all prime-order invariant Y0-disjoint 2-covers zero), as noted above.
3. Muse's critique objected to the flag normalization using PG(3,7)'s 57 lines per point and PGL(3,7); in the GQ only 8 isotropic lines per point are relevant. That objection is not directly applicable, but the stabilizer's transitivity on the GQ pencil still needs checking before trusting an UNSAT; the suggested safer fixes are valid.
4. Spectral -8 is only a necessary condition for a ±1 split, not sufficient; all observed new covers lack -8 anyway.
5. Probe results are bounded HiGHS/CaDiCaL scratch computations. Infeasible/optimal outputs are solver-reported, not independent DRAT/manifest-certified; timeouts/limits are unknown, not negative proofs. Spread-free is a scratch probe pending independent verification.
6. Muse odds and runtime extrapolations are heuristic guesses, revised downward after scout timeouts.
7. Raw model outputs contain no hidden tool invocations; both calls produced one step_start, one text, one step_finish.

## File inventory (scratch/opencode-round4-muse)

- Prompts: `prompt_round4.txt`, `prompt_critique.txt`.
- Runner/meta: `run_muse.py`, `muse_round4.meta.json`, `muse_round4_critique.meta.json`.
- Raw streams: `muse_round4.stdout.jsonl`, `muse_round4_critique.stdout.jsonl`, both stderr logs empty.
- Extracted answers: `muse_round4_answer.md`, `muse_round4_critique_answer.md`.
- Scout scripts/logs: `probe_new_covers.py/.log`, `probe_invariants.py/.log`, `probe_spread_overlap.py/.log`, `boolean_probe.py/.log`, `probe_phase0_zero_fixed.py/.log`, `probe_swapped_halves.py/.log`, `probe_invariant_m2.py/.log`.
