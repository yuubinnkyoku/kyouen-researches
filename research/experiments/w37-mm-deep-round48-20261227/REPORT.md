# Round48 deep aggregate splits / refined degree-8 identities (task-233, mm-deep48)

Status: **INCOMPLETE / honest partial.** No fixed-MM case was closed by this lane
and no FEASIBLE target model was found. New analytic output: **six sound refined
degree-8 sub-block identities** that split r47new (N1)/(N2) into three component
identities each, validated on all 37,296 tracked census masks with **zero
failures**. Also delivered: exact aggregate-identity rank analysis, all-23 fixed-MM
aggregate relaxation scan under r47new (all feasible), and modest own CP-SAT runs
with the refined cuts. All new files are under NEW `scratch/mm-deep-round48/`
only (well below 500 MB); no commits, no tracked edits. Tracked inputs are read
only.

## 1. New sound identities: refined degree-8 sub-block splits (r48deep6)

Geometry (recomputed from tracked incidence in `refined_cuts.py`, all weight
assertions executed):
- `SA8` (72 deg-8 points) partitions by the three `O6A` pairs
  `pr in {(0,1),(2,5),(3,4)}` into `U_pr`, each of size 24: the points on the
  six `E[pr]` neutral lines (equivalently the unique `O6A` neutral candidate at
  the point is of pair `pr`). Every `E[pr]` line has weight 4 on `U_pr`; all
  other E-lines have weight 0 on `U_pr` except the `EoB` lines.
- For each `EoB` pair `e in {(6,7),(6,10),(7,11),(8,9),(8,10),(9,11)}`, exactly
  **2 of its 6 lines have weight 2 on `U_pr`**, the other 4 have weight 0.
  Let `EoBact_pr` be the set of those 12 lines (2 per EoB pair).
- Singletons owned in `A\pr` have weight 1 on `U_pr` (all 12 lines per owner);
  singletons owned in `pr` have weight 0; singletons owned in `B` have weight
  0 or 2. Let `SBhit_pr` be the **24** B-owned singleton lines of weight 2 on
  `U_pr` (exactly 4 per B owner).
- `MM` neutrals all have weight 0. Among the 36 `Z_SA` lines exactly **24** have
  weight 2 on `U_pr`; call this set `Z_pr` (the other 12 have weight 0).
- Summing the 24 demand-2 point equations on `U_pr` gives, for every completion
  (fixed P, k=|P|):

      (R-A_pr)  4*E[pr] + 2*EoBact_pr + 2*SBhit_pr + 2*z_pr
                = 48 - sum_{q in A\pr} (2 - 2*1[q in P])
                = 40 + 2*|P cap (A\pr)|

  where each named set sum is the number of selected residual lines (`E[pr]`
  is the existing integer E var). Symmetric for `SB8`, each `O6B` pair
  `pr in {(6,9),(7,8),(10,11)}`, with `EoA` pairs
  `(0,2),(0,4),(1,3),(1,5),(2,3),(4,5)`, 24 A-owned weight-2 singletons
  `SAhit_pr`, 24 `Z_SB` lines `Z'_pr`:

      (R-B_pr)  4*E[pr] + 2*EoAact_pr + 2*SAhit_pr + 2*z'_pr
                = 40 + 2*|P cap (B\pr)|.

Soundness: each (R) is literally an exact sum of 24 point demand equations
with integer weights (the incidence weight assertions are executed at import in
`refined_cuts.py`), so it is a redundant exact consequence of the full 372-var
model, including non-census loads; it is not a census-fit.
Consequences: summing the three A-cuts gives exactly r47new (N1)
(`4E0A+2EoB+2*(12-2|P cap B|)+4zA = 120+4|P cap A|` simplifies to
`2E0A+EoB+2zA=48+2k`); summing the three B-cuts gives (N2). The six refined
equalities are therefore strictly stronger than enh2+r47new (they refine N1/N2
into 3 pieces each, adding 4 independent linear constraints over Q).

Validation (`refined_cuts.py`, `refined_cuts.out`, `refined_cuts_validation.json`):
all 37,296 known census masks, 6 identities each = **223,776 evaluations, LHS
always 48, 0 failures**; alternative formulation `40+2|P cap (block\pr)|` also
0 failures. The explicit line index sets (`EoBact`/`EoAact` per Eo pair, `H`
singleton indices, `Z` indices, U point lists) are in
`refined_cuts_validation.json`. Sent to `mm-newcuts48` via message with ready
formulas.

## 2. Aggregate relaxation under r47new: no aggregate-level closure

`agg.py` builds a pure aggregate CP-SAT relaxation: 18 E ints (0..6), 36 MM
bits, 72 owner-target ints `s`, `S` definitions, per-q owner and main equations,
EA/EB/MM/Z identities, E0=12, parity lifts, colour equations, plus the full
r47new cuts (E0A/E0B/EoA/EoB even, N1, N2). No individual x variables, so it is
a relaxation. Results (`agg_scan_r47new.json`): **all 23 parity-allowed fixed-MM
cases are feasible (OPTIMAL, ~0.03–0.09 s each)**, including all remaining 9:
idx3 MM 4,6,8,10,12,14 and idx15 MM 7,9,13. Sample feasible aggregate values
show broad ranges (e.g. idx3 MM4: e0A=12,EoA=8,EoB=28,zA=0; idx3 MM6: e0A=0,
EoA=18,EoB=14,zA=19; idx15 MM7: e0A=8,EoA=10,EoB=18,zA=10). Hence **r47new
alone cannot close any fixed-MM case at the aggregate-relaxation level**, and
the remaining hardness is genuinely in the finer/local integrality. The relaxed
aggregate solutions also take e0A=0 or 12, values never seen in the known census
(census e0A in {2,4,6,8,10} even), showing that the aggregate relaxation is
strictly weaker than actual realizable loads; the refined cuts tighten the
degree-8 sub-block layer but are not expected to close MM cases by themselves.

## 3. Exact modular linear algebra / aggregate identity space

`linmod.py` builds the exact 400x372 point-incidence matrix A over Z and does
Gaussian elimination mod p=1,000,000,007 (also checked p=2,3,5,7,11,13,97,1009,
10007,1000003: rank **221** every time). Right nullspace dimension 151. Over a
list of 140 basic aggregate indicator columns (12 pair, 18 E, zA, zB, 72 s, 36
MM), the space of exact rational linear identities `c^T x = const` among those
aggregates has dimension **32** (`linmod_basic.out`). It includes the known
E0=12 identity (`E[0,1]+E[2,5]+E[3,4]+E[6,9]+E[7,8]+E[10,11]=12`) and the
zA/zB degree-8 balances; no additional short identity among only the 140 basic
aggregate forms was isolated beyond the known families. Output basis vectors are
RREF-derived general rational combinations, not claimed minimal; this is not a
classification theorem excluding all other basic-aggregate identities. The new
identities found in this lane therefore necessarily use finer sub-block
aggregates (Section 1).

## 4. Own modest CP-SAT runs with refined cuts

`run_refined.py` builds enh2 + r47new (natural domains; EoA/EoB 0..36) + the six
new (R) equalities directly on x (no new variables beyond r47new auxiliaries).
Runs (single worker, seed 1, tlim 240 s, results in `r48deep_*.json`):

| case | cuts | limit | workers/seed | status | wall s | branches | conflicts |
|---|---|---:|---|---|---:|---:|---:|
| idx3 MM4 | enh2+r47new+r48deep6 | 240 s | 1/1 | UNKNOWN | 240.21 | 110,781 | 9,102 |
| idx15 MM7 | enh2+r47new+r48deep6 | 240 s | 1/1 | UNKNOWN | 240.21 | 119,222 | 9,700 |

Both runs returned **UNKNOWN** (bounded negatives only): no FEASIBLE/OPTIMAL
target model, no INFEASIBLE, no closure, no outside witness. These are short
smoke tests of the refined-cut model, far shorter than the long r47new runs,
and are not a claim of speedup or of infeasibility. `summary.json` records these
numbers and the validation/aggregate scan digest.

## 5. Census-conditional observations (not proofs) and coordination note

Census masks with the same `(k,kA,kB)` as the targets: for `(2,2,0)` the only
observed MM values are `{6,8,12}`; for `(3,2,1)` they are `{9,11,13}`; global
census e0A values are only `{2,4,6,8,10}` (even, halves 1..5 both parities).
Targets `P=[0,2]` (idx3) and `P=[0,2,6]` (idx15) have **zero** known census
masks (the census covers 387 other P), so census cannot directly witness or
refute them; these are observed distributions only, not sound exclusions.

Coordination: at 14:53 I observed mm-newcuts48 first-wave logs all ending in
`AttributeError: 'CpSolver' object has no attribute 'DeterministicTime'` with
empty manager summary; notified mm-newcuts48 and sent the refined cuts. They
restarted `manager2.py` with fixed code at 14:56. My own runs are independent
and single-worker to stay modest under the shared 16-core load.

## 6. Established / not established

Established (sound): six refined degree-8 sub-block identities (R-A/B) proven as
exact sums of point equations and validated 223,776/223,776 on census;
aggregate relaxation feasibility for all 23 MM cases under r47new; rank/nullity
computations above; census conditional distributions above.
Not established: any new INFEASIBLE fixed-MM case from this lane, global UNSAT
for idx3/idx15, any FEASIBLE model, any outside witness, or that r47new/refined
cuts speed up CP-SAT. All solver statuses are bounded/solver-reported only.

Files: `base_model.py` (verbatim copy of tracked round47 model, read-only in
origin), `newcuts_validation.json` (copied ref), `refined_cuts.py/.out/json`,
`agg.py`, `agg_scan_r47new.json`, `linmod.py`, `linmod_basic.out`,
`explore_structure.py/.out`, `run_refined.py`, `r48deep_*.json`,
`summary.json`, this REPORT.
