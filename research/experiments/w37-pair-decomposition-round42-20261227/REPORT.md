# Pair-line decomposition of anchored-C4 residual exact cover — task-201 (INTERIM / bounded honest report)

Status: **INCOMPLETE (no completeness proof yet; no outside witness).**
All work is new under `scratch/pair-decomp-round42/`; no commits, no tracked edits.
Inputs read read-only: tracked round40 `cnf_meta.json`, tracked round41 `generated_raw_masks.tsv`,
tracked round39 `Hcand_144x372.u16`, and lead's `root_pair_orbits.tsv` in this directory.

## 1. Verified decomposition of the residual (task data confirmed)

- Residual CNF: 372 variables, 20,712 clauses. D0=4 (no candidates), D1=24 (each 7 candidates),
  D2=372. Candidate split: **216 neutral** (0 D1 hits, 8 D2 hits), **144 singleton** (1 D1 hit,
  7 D2 hits), **12 pair-lines** (2 D1 hits, 6 D2 hits).
- D2 candidate-incidence groups: 12 points degree 6 (6 neutral only); 144 points degree 7
  (5 neutral + 2 singleton); 144 points degree 8 (4 neutral + 4 singleton); 72 points degree 8
  (5 neutral + 2 singleton + 1 pair-line).
- The 12 pair-lines are **pairwise disjoint as point sets** (a partial spread of 12 lines):
  each covers its 2 matched D1 endpoints + 6 distinct D2 points; the 72 pair-D2 points are
  partitioned among the 12 lines. Pair variable indices (0-based): 3,7,19,22,34,40,48,110,171,
  233,247,364, matching the mapping in the task statement (verified programmatically).
- Blocks: A={0,1,2,3,4,5}, B={6,7,8,9,10,11}. A pair-lines connect D1 points on anchor lines
  0 and 329; B pair-lines connect D1 points on anchor lines 7 and 16. Anchor lines form the
  quadrangle cycle 0-7-329-16-0 with D0 intersections {0,104,360,2}.

### 1.1 Hidden two-block / colour structure (new)

Within each block split pair-lines by colour:
`X_A={0,3,5}, Y_A={1,2,4}`; `X_B={6,8,11}, Y_B={7,9,10}`.
Define:
- `O6` = {(0,1),(2,5),(3,4),(6,9),(7,8),(10,11)} (6 pairs; one perfect-matching-like orbit);
- `E` = within-block cross-colour pairs (X-Y), 18 pairs = O6 ∪ 12 others;
- `M` = within-block same-colour pairs, 12 pairs:
  {(0,3),(0,5),(1,2),(1,4),(2,4),(3,5),(6,8),(6,11),(7,9),(7,10),(8,11),(9,10)}.

Line intersection facts (all computed from tracked incidence, not assumed):
- Every **neutral** line meets exactly 0, 2, or 4 pair-lines, and these are all its D2 points
  lying on pair-lines. Counts: 72 meet 0; 108 meet exactly 2, and their met pair is an E
  cross-colour pair (each of the 18 E pairs is met by 6 neutral lines); 36 meet exactly 4 =
  one pair from M in block A and one pair from M in block B (all 6×6 M-pair combinations occur,
  one neutral line each).
- Every **singleton** line meets exactly 2 pair-lines: its own pair at its D1 endpoint (1 point)
  and exactly one pair-line in the opposite block at a D2 point. For each ordered cross-block
  pair (own q, target r) there are exactly 2 singleton lines. (Full table in structure.json.)

### 1.2 Empirical exact pattern on the known 37,296 census

All 37,296 masks in tracked round41 census were parsed; every one is a valid full 2-cover
(full loads all 2), all have exactly 96 residual selected variables, and pair-count distribution
is {0:15552, 1:16128, 2:4536, 3:1008, 4:72}, 148 distinct pair subsets. This reproduces the task
data. Grouping known models by (P, singleton-choice set) gives multiplicity histogram
{1:36504, 2:360, 4:18}:
- k=0: 15552 models, 15552 distinct singleton sets (multiplicity 1);
- k=1: each P 1344 models, 1344 distinct singleton sets;
- k=2: O6-type P: 132 models from 120 singleton sets (108×1 + 12×2); M-type P: 72 models from
  48 sets (24×1 + 24×2); cross-block P: 80 models from 80 unique sets;
- k=3: each P 14 models from 14 unique singleton sets;
- k=4: each P 8 models from 2 singleton sets × 4 neutral completions.

**Pattern (matches the known census exactly on all 4096 subsets, zero mismatch):**
| k | P condition | completions per subset | number of subsets | subtotal |
|---:|---|---:|---:|---:|
| 0 | empty | 15552 | 1 | 15552 |
| 1 | any of 12 | 1344 | 12 | 16128 |
| 2 | cross-block pair | 80 | 36 | 2880 |
| 2 | within-block O6 pair | 132 | 6 | 792 |
| 2 | within-block M same-colour pair | 72 | 12 | 864 |
| 2 | within-block E\O6 cross-colour pair | 0 | 12 | 0 |
| 3 | M pair in one block + single in the other block | 14 | 72 | 1008 |
| 4 | O6 pair in each block | 8 | 9 | 72 |
| ≥5 | any | 0 | — | 0 |

Predicted nonzero subsets = 148 = exactly the 8 known H-orbits; predicted total = **37,296**.
`pattern_check.py` checks all 4096 and writes `structure.json`.

**Important epistemic caveat:** this pattern is an empirical description of the known census,
not a proof that all integer completions obey it. It strongly suggests the exact completeness
theorem one should prove (e.g. by deriving the exclusions from the two-block/colour structure).
No outside subset was found feasible.

## 2. Solver probes and partial infeasibility outcomes

All computations here are bounded probes unless explicitly called a proof. CP-SAT status
INFEASIBLE is reported by OR-Tools CP-SAT 9.15 (single search worker) on the exact residual
linear model with pair variables fixed; no DRAT/external proof log was exported in this run.

### 2.1 Naive SAT (PySAT) — negative result
- CaDiCaL195 on the tracked residual CNF, pair variables fixed by unit clauses:
  idx0 (P=empty, known feasible) without phases: no result at 20,000 conflicts (~1.6 s).
  idx3 (k=2, pairs{0,2}, excluded): no result at 20,000 conflicts (~1.7 s).
  idx11 (k=5, pairs{0..4}, excluded): no result at 20,000 conflicts (~1.2 s).
- With phases set from a known census mask for P=empty, idx0 is SAT in 0.001 s (0 conflicts,
  48 decisions, model length 96). So phase hints make feasible models instant, but plain SAT
  enumeration/counting is not viable in the timebox.

### 2.2 LP relaxation (SciPy HiGHS) over all 112 H-orbit reps
- **LP INFEASIBLE for exactly 2 orbit reps:** idx56 (k=8, mask=383) and idx105 (k=8,
  mask=1751). This is a rigorous rational-LP infeasibility for those subsets and their orbits.
- The other 110 reps (including 102 excluded reps) are LP-feasible at the relaxation level.
  (Correction: earlier oral status said "LP all112 feasible"; the saved `lp_check_results.json`
  is authoritative: 2 infeasible, 110 feasible.)

### 2.3 CP-SAT batches on the 104 excluded H-orbit reps (single worker per orbit, 8 processes)
Passes: 4 s/orbit (all 104), then 15 s/orbit on the 49 UNKNOWN, then 30 s/orbit on the
remaining 28 UNKNOWN. Result archives: `cpsat_batch_t4_results.json`,
`cpsat_batch_t15_results.json`, and the latest pass in `cpsat_batch_results.json`.

**Pass 1 (4 s): INFEASIBLE 55 orbits** — solver-reported excluded subsets:
  `idx = [11,30,40,41,49,50,52,53,54,56,60,62,63,64,65,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,86,87,88,89,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111]`
  (55 orbits; times 0.10–3.46 s). These are all k≥5 except idx87 is k6, plus k=8 idx56,105;
  in fact every INFEASIBLE listed has k≥5 (idx87 is k6; idx56,105 are k8). **UNKNOWN at 4 s:
  49 orbits** — no conclusion, not UNSAT:
  `idx = [3,5,6,7,8,9,10,12,14,15,17,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,42,43,44,45,46,47,48,51,55,58,59,61,66,67,68,69,85,90]`.

**Pass 2 (15 s on the 49): INFEASIBLE 21 more orbits** (all k=5,6,7):
`idx = [12,25,26,29,36,37,38,39,44,48,51,55,58,59,61,66,67,68,69,85,90]`
(times 1.34–13.40 s). **UNKNOWN at 15 s: 28 orbits**:
`idx = [3,5,6,7,8,9,10,14,15,17,19,20,21,22,23,24,27,28,31,32,33,34,35,42,43,45,46,47]`.

Combined through 15 s: **76 of 104 excluded H-orbits solver-reported INFEASIBLE**, weighted
coverage **2,798 of 3,948 excluded subsets** (orbit-size weighted). By k:
INFEASIBLE {k5:9, k6:22, k7:17, k8:15, k9:7, k10:4, k11:1, k12:1};
UNKNOWN 28 orbits {k2:1, k3:5, k4:14, k5:8}, weighted 1,150 subsets
({k2:12, k3:148, k4:486, k5:504}).

**Pass 3 (30 s on the 28): INFEASIBLE 9 more orbits**
`idx = [7,10,22,24,28,35,45,46,47]` (times 16.97–28.03 s; 6 k=5 orbits plus k=4 idx7,10).
**UNKNOWN at 30 s: 19 orbits**:
`idx = [3,5,6,8,9,14,15,17,19,20,21,23,27,31,32,33,34,42,43]`.

**Final CP-SAT tally: 85 of 104 excluded H-orbits solver-reported INFEASIBLE**, weighted
**3,176 of 3,948 excluded subsets**. By k: INFEASIBLE {k4:2, k5:15, k6:22, k7:17, k8:15,
k9:7, k10:4, k11:1, k12:1}; remaining UNKNOWN 19 orbits {k2:1, k3:5, k4:12, k5:1},
weighted 772 subsets ({k2:12, k3:148, k4:468, k5:144}). Thus every excluded orbit with k≥6
is INFEASIBLE, and only one k=5 orbit (idx34, size144) remains UNKNOWN; the hard core is the
k=2 exclusion (idx3, 12 subsets), the five k=3 exclusions (148 subsets), and twelve k=4
exclusions (468 subsets). Full log `cpsat_batch_t30.log`, archive `cpsat_batch_results.json`.

- Known controls: idx57 (k=4 known) returned OPTIMAL/FEASIBLE 0.331 s in a 10 s probe;
  idx0,idx1,idx2,idx13,idx16,idx18 were UNKNOWN at 10 s without phase hints (finding a known
  model from scratch is nontrivial for this CP model without hints).

### 2.4 Modular consistency (partial, killed for time)
Pure-Python Gaussian elimination mod p (p=2,3,5,7) on the equality system with fixed pair
variables was run only for excluded orbit reps idx in {3,5,6,7,8,9,10,12,14,15,17,19,20,21,22,
23,24,25,26,27,28,29,30,31,32} (26 reps; see `modular_check.log`). All were consistent modulo
all four primes; no modular obstruction found in the tested portion. Run was stopped before the
remaining 78 excluded reps.

## 3. What is and is not established

Established:
- Residual incidence, 12-pair partial-spread decomposition, two-block/colour structure and
  neutral/singleton pair-intersection counts above (verified from tracked data).
- All 37,296 known census masks are valid completions; their per-P frequencies and the exact
  match of the empirical pattern on all 4096 subsets (sum 37,296; 148 nonzero subsets).
- LP infeasibility for excluded orbits idx56 and idx105.
- CP-SAT-reported INFEASIBLE for 85 excluded orbits through 30 s (weighted 3,176/3,948
  excluded subsets; bounded proof objects not independently audited; CP-SAT version OR-Tools
  9.15), including all excluded orbits with k≥6 and all but one k=5 orbit; see §2.3.
- CP-SAT/LP UNKNOWN outcomes are bounded negatives only.

Not established:
- No rigorous exhaustive UNSAT for the remaining 19 excluded H-orbits UNKNOWN at 30 s
  (772 subsets: all k=2/k=3 exclusions, twelve k=4 exclusions, one k=5 orbit idx34). All
  CP-SAT INFEASIBLE results would still need independent proof-log audit for a fully rigorous
  certificate.
- No independent re-enumeration/certification of the per-subset counts on the 8 feasible orbits;
  their counts come from the tracked census and were only verified as frequencies of valid
  known masks. (The census itself exhausts known PSp orbits constructively per round41 audit,
  but our task has not independently certified that no extra completions exist in those or
  other P.)
- Therefore **no completeness proof and no exact count derived independently**; 37,296 remains
  the known-census total, and no outside witness was found. Any feasible completion outside
  the known 148 subsets would be an immediate outside witness; none emerged.

## 4. Files
`structure.json`, `pattern_check.py`, `lib_residual.py`, `analyze_models.py`,
`analyze_incidence.py`, `analyze_pairgraph.py`, `analyze_ha.py`, `G144_on_pairs.json`,
`lp_check.py`, `lp_check_results.json`, `modular_check.py`, `modular_check.log` (partial),
`probe_one.py`, `test_orbit_sat.py`, `cpsat_probe.py`, `cpsat_batch.py`,
`cpsat_batch_t4_results.json`, `cpsat_batch_t4.log`, `cpsat_batch_t15_results.json`,
`cpsat_batch_results.json` (pass-3 latest archive), `cpsat_batch_t15.log`, `cpsat_batch_t30.log`,
`unknown_ids.txt`, `unknown_t15_ids.txt`.
All sizes small (< 0.2 MB total at time of writing), far below 800 MB.
