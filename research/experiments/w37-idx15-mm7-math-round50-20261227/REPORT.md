# idx15 fixed-MM7 focused math round50 (task-243): honest partial, no closure

Status: **INCOMPLETE / honest partial**. No contradiction and no UNSAT/CP-SAT closure of
idx15 MM7 was obtained in the timebox. New sound analytic deliverables:

1. **1140 line-local identities** over exact residual point equations, all validated
   against all 37,296 tracked census masks: 42,517,440 evaluations, **0 failures**
   (`newids_validation.json`, `validate_newids.out`).
2. In particular **36 new MM-line identities** (not among the tracked 36 linecuts):
   for every MM neutral line `j` (covering 4 degree-7 "MM-points" M_j),
   `4*x[j] + sum_{8 Eo lines} x + sum_{8 S lines} x + sum_{8 Z lines} x = 8`,
   exact sum of the 4 demand-2 equations at `h2[j] cap MMP`. These are the first
   local identities that contain the MM variable itself (weight 4), so they couple
   the fixed aggregate `MM=7` to Eo/S/Z incidences.
3. Explicit fixed-P/MM7 aggregate case split (7 cases a=0..6, below) and the
   point-class incidence decomposition used to derive the identities.
4. Bounded negatives: bound propagation on 1610 equalities (exact point equations,
   aggregates, refined cuts, tracked linecuts36 and all 1140 new identities)
   fixes only the already known 48 variables (pvar12 + 36 S zeros); GF(2) rank 233
   and the system remains consistent even with `MM=7` parity; no modular obstruction.

Everything is under NEW `scratch/idx15-mm7-math-round50/` only; tracked inputs read
only; no commits/tracked edits.

## 1. Residual geometry (recomputed from tracked cnf_meta/structure via round49 base_model)

After the 4 anchor lines, residual points: 4 D0 (demand0), 24 D1 (demand1), 372 D2
(demand2); residual candidate lines = 372 binary variables. Point classes by incidence:

| class | count | demand | incident variable types (multiplicity) |
|---|---:|---:|---|
| D1 | 24 | 1 | PAIR 1 + S 6 |
| pair point | 72 (6 per pair) | 2 | PAIR 1 + E0 1 + Eo 2 + MM 2 + S 2 |
| MMp ("MM-point") | 144 | 2 | Eo 2 + MM 1 + S 2 + Z 2 |
| OTp (other deg-8) | 144 | 2 | E0 1 + Eo 1 + S 4 + Z 2 |
| D6p | 12 | 2 | E0 6 |

Line types: PAIR 12 (D1 2 + pair 6); S 144 (D1 1 + pair 1 + MMp 2 + OTp 4);
E0 (O6 pairs) 36 (pair2 + OTp4 + D6p2); Eo (E\\O6 pairs) 72 (pair2 + MMp4 + OTp2);
MM 36 (pair4 + MMp4); Z 72 (MMp4 + OTp4). Every MMp lies on exactly one MM line;
each E0 line has 0 MMp, each Eo line 4 MMp.

## 2. New sound identities (all exact sums of point equations)

`line_local_identities.py` / `line_local_identities.json`: for each of the 372 lines j
and each point class C with pts = (h1[j] union h2[j]) cap C nonempty, sum the exact
point equations at pts -> positive equality `sum_l w_l x_l = rhs`, where w_j=|pts|.
Coefficient assertions at generation: w[j]=|pts|. 16 distinct families (1140 total):

| line type | point class | #pts | # lines | rhs | pattern of other coefficients |
|---|---|---:|---:|---:|---|
| E0 | D6p | 2 | 36 | 4 | E0_1 x10 |
| E0 | OTp | 4 | 36 | 8 | Eo_1 x4 + S_1 x16 + Z_1 x8 (= tracked linecuts36) |
| E0 | pair | 2 | 36 | 4 | Eo_1 x4 + MM_1 x4 + PAIR_1 x2 + S_1 x4 |
| Eo | MMp | 4 | 72 | 8 | Eo_1 x4 + MM_1 x4 + S_1 x8 + Z_1 x8 |
| Eo | OTp | 2 | 72 | 4 | E0_1 x2 + S_1 x8 + Z_1 x4 |
| Eo | pair | 2 | 72 | 4 | E0_1 x2 + Eo_1 x2 + MM_1 x4 + PAIR_1 x2 + S_1 x4 |
| **MM** | **MMp** | **4** | **36** | **8** | **Eo_1 x8 + S_1 x8 + Z_1 x8** |
| MM | pair | 4 | 36 | 8 | E0_1 x4 + Eo_1 x8 + MM_1 x4 + PAIR_1 x4 + S_1 x8 |
| PAIR | D1 | 2 | 12 | 2 | S_1 x12 |
| PAIR | pair | 6 | 12 | 12 | E0_1 x6 + Eo_1 x12 + MM_1 x12 + S_1 x12 |
| S | D1 | 1 | 144 | 1 | PAIR_1 x1 + S_1 x5 |
| S | MMp | 2 | 144 | 4 | Eo_1 x4 + MM_1 x2 + S_1 x2 + Z_1 x4 |
| S | OTp | 4 | 144 | 8 | E0_1 x4 + Eo_1 x4 + S_1 x12 + Z_1 x8 |
| S | pair | 1 | 144 | 2 | E0_1 x1 + Eo_1 x2 + MM_1 x2 + PAIR_1 x1 + S_1 x1 |
| Z | MMp | 4 | 72 | 8 | Eo_1 x8 + MM_1 x4 + S_1 x8 + Z_1 x4 |
| Z | OTp | 4 | 72 | 8 | E0_1 x4 + Eo_1 x4 + S_1 x16 + Z_1 x4 |

(Own variable j contributes |pts| and is omitted from the "other" pattern.)
The 36 **MM_MMp_4** identities are the recommended new-cut integration into the
actual CP-SAT model (as exact equalities on existing x, no new variables):
`4*x[MM_j] + sum_{l in Eo hitting MMp(j)} x_l + sum_{l in S hitting MMp(j)} x_l
 + sum_{l in Z hitting MMp(j)} x_l = 8`, always 8 distinct Eo, 8 S, 8 Z with weight1;
all four points lie on MM_j and no other MM variable occurs. Hence if x[MM_j]=1
exactly 4 of those 24 other lines are selected, if 0 exactly 8.

Validation (`validate_newids.py`, `newids_validation.json`): all 37,296 census masks
x 1140 identities = **42,517,440 evaluations, 0 failures** (numpy, 28.5 s). The tracked
linecuts family E0_OTp_4 is reproduced exactly (36, 0 failures). Identities are
universal (hold for every P/MM completion), not just idx15 MM7.

Summing the 36 MM_MMp_4 identities over all MM lines gives
`4*Eo + 2*(selected S total=18) + 4*Z + 4*MM = 288`; with Z=28, MM=7 this reproduces
Eo=28 (known) but at individual-line resolution. The Eo_MMp_4 identity couples Eo
lines to MM variables with weight1 and is another new family absent from tracked cuts.

## 3. idx15 (P={0,2,6}, k=3, MM=7): forced aggregates and case split

Here kA=2 (0,2 in A), kB=1 (6 in B). From the model balances / K3608 formulas:
`EA=25-MM=18`, `EB=29-MM=22`, `Z=21+MM=28`, `Eo=42-2MM=28`, `E0=12`.
Writing `E0A=2a`, `E0B=12-2a` (evenness r47new), the N1/N2 degree-8 identities give
`EoA=18-2a`, `EoB=10+2a`, `zA=22-3a`, `zB=6+3a`, with `a in {0,1,2,3,4,5,6}`
(also EoA,EoB even). Thus the MM7 refinement has only 7 aggregate cases:
a=0..6 -> (E0A,E0B,EoA,EoB,zA,zB) = (0,12,18,10,22,6) ... (12,0,6,22,4,24).

Forced zeros at fixed P: 12 pvar fixed (3 ones /9 zeros), 36 singletons owned by
pairs 0,2,6 fixed0 (D1 equations at their 12 endpoints); total48 similarly to
round49. Per point class residual equations after these zeros: D1 18 unselected
points remain choose-1-of-6 residual S; pair points 18 selected-pair points
choose-1 (6 vars: E0 1+Eo2+MM2+S1/2) and 54 unselected points choose-2-of-7;
MMp: 80 points with 2 residual S, 56 with1, 8 with0 (all still include their unique
MM variable); OTp: 40/68/32/4 points with 4/3/2/1 residual S; D6 unchanged.

Additional derived target-sum consequences (right-hand sides depend on MM row/column
counts): with R_X,R_Y selected MM cells in A rows from pairs inside XA,YA and
R'_X,R'_Y in B columns inside XB,YB (R_X+R_Y=R'_X+R'_Y=7):
`SX=12-2R_X`, `SY=12-2R_Y`, `S'X=8-2R'_X`, `S'Y=14-2R'_Y` (each S[q] target sums
from owner-target aggregates). These are sound but follow from existing equations.

## 4. Propagation and mod-2 checks (bounded negatives)

`propagate.py`: 1610 equalities = exact pt equations + pvar + target equations + E0/Eo/
EA/EB/Z/MM aggregates + N1/N2 + refined6 + tracked linecuts36 + all1140 new identities.
Bound propagation (monotone positive equalities) reaches fixpoint in 2 rounds:
**only 48 variables fixed** (PAIR: 3 ones,9 zeros; S: 36 zeros; none among E0,Eo,MM,Z),
no contradiction, 1553 equations still active. Thus these identities do not close
idx15 MM7 by unit/bound propagation alone.

`gf2.py`: GF(2) Gaussian elimination on 400 residual point equations (D1+D2) + fixed
pvar + parity aggregates E0/Eo/EA/EB/Z even, MM=7 odd, E0A/E0B/EoA/EoB even, refined6
and linecuts: rank 233, **consistent** (also every single parity and MM odd + each
other parity consistent). No mod-2 obstruction; any contradiction must use stronger
integrality/combinatorial structure.

## 5. Not done / not established

- No CP-SAT run with the new 36 MM_MMp_4 (or all 1140) identities was executed in
  this lane within the timebox; their speed-up on the actual idx15 MM7 model is
  therefore unmeasured. The sibling mm-linecuts50 lane integrates tracked linecuts34/36.
- No structural contradiction, no UNSAT proof, no closure of idx15 MM7 or idx15 or idx3.
- All claims here are sound identities validated on consus + bounded propagation/GF2
  negatives; no claim that census coverage proves identity (it is proved by exact sum
  of point equations and incidence assertions).
- Timebox overrun note: wall-clock sampling in this session advanced unexpectedly;
  work stopped after validation rather than starting long solver runs.

## 6. Files (all NEW scratch/idx15-mm7-math-round50)

- `line_local_identities.py`, `line_local_identities.json` (1140 identities with w/pts/pattern; **deliverable**)
- `validate_newids.py`, `newids_validation.json`, `validate_newids.out` (42.5M evals, 0 failures)
- `geom_identities.py`, `mm_linecut_identities.json`, `geom_identities.out` (36 MM-line identities, geometry)
- `propagate.py`, `prop_result.json`, `propagate.out` (1610-eq propagation, 48 fixed)
- `gf2.py`, `gf2` stdout (rank233 consistent)
- `local_at_P.py`, `local_at_P.out` (residual local equation statistics at P={0,2,6})
- `explore.py`, `inspect2.py`, `analyze_linecuts.py` and `.out` (geometry/census diagnostics)
- copies of tracked round49 inputs: `base_model.py`, `newcuts_model.py`, `refined_cuts.py`,
  `refined_model.py`, `newcuts_validation.json`, `refined_cuts_validation.json`,
  `linecuts_validation.json`, `linecuts.txt`, `run_case.py` (read-only reference copies)
- this REPORT.md.
