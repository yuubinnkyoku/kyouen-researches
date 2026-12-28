# Round49 focused math lane (idx3-math49, task-238): line-level refinements of r48deep6 + refined-aggregate feasibility scan

Status: **INCOMPLETE / honest partial.** No structural contradiction, no UNSAT proof,
no new closure of idx3 or idx15. New sound analytic deliverable for mm-deepcuts49:
**36 line-level equalities refining r48deep6**, validated on all 37,296 tracked
census masks (1,342,656 evaluations, zero failures). New negative structural
result: even the r48deep6-level **aggregate relaxation** (including exact
partition/multiplicity sum rules of the refined index sets) is feasible for all
23 parity-allowed fixed-MM cases; aggregate arguments cannot close the remaining
nine fixed-MM cases. Everything is under NEW `scratch/idx3-math-round49/`
(<0.3 MB); tracked inputs read-only; no commits/tracked edits.

## 1. New sound cuts: 36 line-level refinements of r48deep6

Inputs read-only: tracked round48 `refined_cuts_validation.json` (U_pr point lists,
EoBact/H/Z index sets), `newcuts_validation.json` (Z_SA lines), `base_model.py`
geometry copied read-only into scratch.

For each O6 pair `pr` in `O6A`/`O6B` and each of the six E[pr] neutral lines `j`
(`j in E_var[pr]`), let `U_pr` be the 24-point set from r48deep6 and
`P_j = U_pr ∩ h2[j]`. Executed incidence assertions give `|P_j| = 4`, and all
four points lie on the line `j` (own coefficient 4). Summing the four exact
demand-2 point equations at `P_j` gives the sound equality

    (L_j)   sum_l w_l x_l = 8,      w_l = |h2[l] ∩ P_j|,

for every completion (every P, every MM; it is literally a 4-row sum of the
exact point equations, no completion/census assumption). There are
2 sides × 3 O6 pairs × 6 lines = **36** such equalities. Each has the same
support pattern: own E-line `j` weight 4; 4 EoB/EoA lines weight 1;
16 singleton lines weight 1; 8 zero-meet (Z) lines weight 1; no pair or MM
variable appears. Example (`cutsA`, pr=(0,1), own line x64):

    4*x64 + x17+x25+x28+x39+x104+x170+x241+x363
      + x93+x101+x137+x150+x155+x179+x191+x193+x216+x222+x253+x270
      + x279+x284+x298+x311+x315+x327+x353+x371 = 8.

(Singletons/Z/E sets per cut are explicit in `linecuts_validation.json`; every
formula is also in `linecuts.txt`.) Summing the six (L_j) for a fixed pr gives
the divided r48deep6 identity `2E[pr]+a_pr+h_pr+z_pr = 20+|P∩(block\pr)|`
(checked: own 4E[pr] plus other-E incidences reproduce 2Eo*; singles/Z
incidences reproduce 2h+2z plus the constant A-owner weight). Hence (L_j) are a
strictly finer, small-support version of the round48 cuts: 36 equalities
instead of 6. They are valid redundant cuts in the same sense as r48deep6
(exact consequences of the point equations); they add no new assumption.

Validation (`linecuts.py`, `linecuts_validation.json`, `linecuts.out`):
- incidence assertions at import: |P_j|=4, own weight4, sum of coefficients 32
  (4 points × 8 lines per point), 36 cuts;
- all 37,296 tracked census masks × 36 cuts = **1,342,656 evaluations, 0 failures**
  (`sel @ w == 8` always; vectorised numpy; 6.8 s).

## 2. r48deep6-level aggregate relaxation: feasible for all 23 fixed-MM values

`agg_refined.py` extends the tracked round48 pure aggregate model (`agg.py`,
r47new cuts) with integer auxiliaries per refined cut:
`a_pr = EoBact_pr sum`, `h_pr = H_pr sum`, `z_pr = Z_pr sum` (B side symmetric),
bounds 0..12 / 0..24 / 0..24, equations
`2E[pr]+a_pr+h_pr+z_pr = 20+|P∩(block\pr)|`, plus the following **exact
partition/multiplicity rules verified on the tracked index sets** (`check_sets()`,
assertions executed at import):

- `EoBact_pr` (cutsA) partition the 36 EoB lines: each EoB line has weight 2 on
  exactly one U_pr; hence `Σ_pr a_pr = EoB`. Symmetrically cutsB
  `Σ a'_pr = EoA`.
- `H_pr` (cutsA) partition the 72 B-owned singleton lines (24 per pr): hence
  `Σ_pr h_pr =` total selected B-owned singletons `= 12 - 2|P∩B|`. Symmetrically
  cutsB `Σ h'_pr = 12 - 2|P∩A|` (A-owned singletons).
- Each of the 36 `Z_SA` lines has weight 2 on exactly two of the three U_pr
  (Z_pr size 24 each, pairwise intersections 12, every Z_SA line in exactly
  two): hence `Σ_pr z_pr = 2 zA`. Symmetrically cutsB `Σ z'_pr = 2 zB`
  on Z_SB.

(Beware swapped ownership labels: cutsA H are B-owned/target-A singletons,
total 12−2kB; cutsB H are A-owned/target-B singletons, total 12−2kA. The final
code uses this. The scan is a relaxation: aux values are free integers subject
only to these sums/bounds, so feasibility is not x-feasibility.)

Result (`agg_refined_scan_ref.json`): **all 23 parity-allowed fixed-MM cases are
OPTIMAL feasible**, 0.08–0.33 s each, 8 workers, seed1, tlim20 s; includes all
nine remaining targets:
```
 idx3 MM 0,2,4,6,8,10,12,14,16,18,20,22  -> OPTIMAL (all)
 idx15 MM 1,3,5,7,9,11,13,15,17,19,21    -> OPTIMAL (all)
```
Control without refined aux (`agg_refined_scan_noref.json`): likewise all 23
OPTIMAL. Sample refined solutions:
- idx3 MM4: E01=0,E25=0,E34=6; A-aux (a,h,z) = (0,12,9),(12,0,9),(10,0,0);
  Σa=22=EoB, Σh=12=12−2kB, Σz=18=2zA (zA=9); B-aux sums check likewise.
- idx15 MM13: E={01:0,02:0,04:0,13:6,15:0,23:0,25:0,34:0,45:6,67:0,69:2,
  610:0,78:6,711:0,89:0,810:2,911:2,1011:4}; A-aux
  (a,h,z)=(4,0,17),(0,10,11),(0,0,22); e0A=0 (allowed by relaxation though
  unseen in census); all refined equations hold.

Consequence: no aggregate-valued certificate using r48deep6 (even with exact
set-partition rules) can prove any remaining fixed-MM case infeasible. Any
contradiction for idx3/idx15 must use x-level integrality/locality inside the
refined subsets. This is a bounded negative for aggregate approaches, not an
UNSAT/census claim.

## 3. Exact point-equation propagation (why no immediate local contradiction)

`propagate.py` (unit propagation on all 24 D1 + 372 D2 exact equations and
owner-target sums, P fixed):
- idx3 P={0,2}: fixes 36/372 vars — pair vars x3=x19=1, other ten pvar=0, and
  24 singleton zeros (the D2 partners x4,x20 of the selected pairs plus D1
  conflicts); no neutral or other singleton is forced. Remaining D2 sums at
  pair0/pair2 points are 1 (not 0) over 7 unassigned lines: at each pair0 point
  the 7 are exactly 3 E-lines E(0,1),E(0,2),E(0,4), 2 MM lines, 2 B-owned
  singletons targeting0; at pair2 points E(2,5),E(2,3),E(0,2), 2 MM, 2 B-owned
  singletons targeting2. Summing those six residual equations reproduces the
  owner-target equation for q=0 (resp. q=2), so it adds no new aggregate
  constraint. No unit contradiction arises.
- idx15 P={0,2,6}: fixes 48/372 (x3=x19=x48=1, 9 pvar=0, 36 singleton zeros);
  same pattern, no contradiction.

## 4. Established / not established

Established (sound): 36 line-level identities (L_j) as 4-point sums of exact
point equations, validated 1,342,656/1,342,656 on census; partition/
multiplicity lemmas for EoBact, H_pr, Z_pr (executed set assertions);
feasibility of the refined aggregate relaxation for all 23 fixed-MM values
(CP-SAT OPTIMAL, bounded relaxation result); propagation counts.

Not established: any structural contradiction or UNSAT for idx3 or idx15; any
new INFEASIBLE or FEASIBLE actual x-model; any speed-up from (L_j) (not run in
CP-SAT here — handed to mm-deepcuts49 for integration). No closure/certificate
is claimed. idx3/idx15 global status unchanged (unknown; external 84/104 etc.
untouched).

## 5. Files (scratch/idx3-math-round49)

- `linecuts.py`, `linecuts_validation.json`, `linecuts.txt` — 36 new cuts
  (weights dict per cut, point lists, validation) — **deliverable to mm-deepcuts49**.
- `agg_refined.py`, `agg_refined_scan_ref.json`, `agg_refined_scan_noref.json` —
  refined aggregate relaxation scan (all 23 feasible).
- `propagate.py`, `prop_3.json`, `prop_15.json` — point-equation propagation.
- `base_model.py`, `agg.py`, `refined_cuts.py`, `refined_cuts_validation.json`,
  `newcuts_validation.json` — read-only copies of tracked round47/48 inputs.
- this `REPORT.md`.
