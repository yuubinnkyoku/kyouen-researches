# Round14 REPORT — triple-parity construction from explicit asymmetric m4 covers

Task: task-63. Date: 2026-12-26. Scope: `scratch/triple-parity-m4-round14/` only;
no commits, no tracked edits. All scripts are new scratch files.

## 0. Bottom line

**Exhaustive negative for the proposed triple-parity route.**

* Asymmetric×asymmetric: **1,923,741 pairs screened exactly; 28 eligible**
  (`r_p∈{1,2,3}` all p); **all 28 infeasible for C**.
* Optional extension, asymmetric×every other explicit m4 cover: **76,576,860
  pairs screened exactly; 460 eligible; all 460 infeasible for C**.
* Combined: **78,500,601 pairs** with at least one asymmetric member,
  **488 eligible**, **0 feasible C**, hence **0 triple-parity 2-covers**.
* Infeasibility is strong: for all 488 pairs even the **LP relaxation is
  infeasible** over reals with `0≤c_l≤1`; CP-SAT closes every pair at presolve
  (max 0.028 s); independent CNF encodings are UNSAT under both CaDiCaL153 and
  Glucose42. No `C` or `H` certificate exists in the outputs.

This is a negative result only for this sufficient construction from explicit
trivial-stabilizer covers. It says nothing against existence of other
asymmetric 2-covers, nor against triple parity with pairs of symmetric covers
(not scanned), nor against non-explicit m4 covers.

## 1. Inputs and validation

The four tracked `jsonl.gz` censuses supply the 1962 trivial-stabilizer masks:

| source | rows | notes |
|---|---:|---|
| `w37-asymmetric-m4-census-round10-20261226/results/asymmetric_164_masks.jsonl.gz` | 164 | 82 complement pairs, canonical+complement |
| `w37-asymmetric-gen2-census-round11-20261226/trivial_gen2_aut.jsonl.gz` | 1646 | both members |
| `w37-asymmetric-new236-round12-20261226/trivial_new236_aut.jsonl.gz` | 136 | 68 pairs; **file has 136 rows** (despite "new236" name) |
| `.../r10only82/trivial_r10only82_aut.jsonl.gz` | 16 | 8 pairs |
| **total** | **1962** | **1962 distinct masks**, no duplicates across files |

`screen_pairs.py` verifies for every row: `mask_hex` parses to ≤400 bits, it has
exactly 200 set bits, the set bits equal the stored `lines` list, and the
W(3,7) per-point loads are exactly `{4:400}`. Geometry is
`wplane.build(7)['iso_lines']` from tracked
`research/experiments/w37-3ovoid-plane-20261205/wplane.py`; `pt_lines` is
rebuilt from the 8-point lines and checked against `lines_through`. Every row
of all four files has a tracked trivial-stabilizer certificate; this task did
not re-run the automorphism enumerator.

## 2. Construction and formula

For m4 covers A,B and point p, let `r=|A_p∩B_p|`. Among the 8 lines through p,
`r` are in both, `r` are in neither (inclusion–exclusion:
`8-(4+4-r)=r`), `4-r` are A-only, `4-r` are B-only. The agreement set
`E_p={l∋p: 1_A(l)=1_B(l)}` has `|E_p|=2r`.

Necessary eligibility `r∈{1,2,3}`:

* `r=0`: E_p empty; `|C∩E_p|=0≠r-1=-1`.
* `r=4`: E_p is all eight incident lines; m4 C picks four, never `r-1=3`.

Sufficiency of the C constraints: let x,y be lines chosen by C among
both/neither; z,w among A-only/B-only. The constraints give
`x+y=r-1` and `z+w=4-(r-1)=5-r`. For `H=A⊕B⊕C`, both/neither lines
contribute `c_l` and A-only/B-only lines contribute `1-c_l`, hence
`load_H(p)=x+y+(4-r-z)+(4-r-w)=(r-1)+8-2r-(5-r)=2` for every p
(independent of r). Since `Σ_p load_H(p)=8|H|=800`, |H|=100 automatically.
`verify_triple` in `solve_cpsat.py` rechecks C m4, all 400 agreement
cardinalities, H size 100 and H loads `{2:400}` from raw bit masks.

## 3. Main scan: 1962 asymmetric covers, all C(1962,2) pairs

`results/screen_summary.json`. Counting was done by 8-bit point patterns and
popcount lookup in numpy; all 1,923,741 pairs, no sampling.

| outcome | pairs |
|---|---:|
| eligible: every `r_p∈{1,2,3}` | **28** |
| invalid: some `r_p=0` or `4` | 1,923,713 |

Invalid-pair reasons (a pair may have both):

| reason | pairs |
|---|---:|
| only r=0 somewhere (no r=4) | 76,595 |
| only r=4 somewhere (no r=0) | 75,614 |
| both r=0 and r=4 somewhere | 1,771,504 |
| has r=0 | 1,848,099 |
| has r=4 | 1,847,118 |

Number of bad points per invalid pair ranges 1..400, median 12; the full
histogram is in `screen_summary.json` (981 pairs have all 400 points bad).

All 28 eligible pairs lie in the gen2 trivial set (indices in
`unique_1962_masks.txt` order; i<j): (168,868),(168,1105),(200,919),
(200,1054),(214,280),(214,1693),(226,537),(226,1436),(280,1759),
(396,710),(396,1263),(535,873),(535,1100),(537,1747),(710,1577),
(731,759),(731,1214),(759,1242),(868,1805),(873,1438),(919,1773),
(1054,1773),(1100,1438),(1105,1805),(1214,1242),(1263,1577),
(1436,1747),(1693,1759). Their `(n1,n2,n3)` point-count patterns are
`(78,260,62)` or its mirror `(62,260,78)` (8+8 pairs),
`(104,208,88)`/`(88,208,104)` (4+4 pairs), and
`(115,210,75)`/`(75,210,115)` (2+2 pairs); all satisfy
`Σ_p r_p = 8|A∩B|` with |A∩B|=98 or95.

### C feasibility on the 28 eligible main pairs

CP-SAT model in `solve_cpsat.py`: 400 Boolean `c_l`; for each p,
`Σ_{l∈L(p)} c_l=4` and `Σ_{l∈E_p} c_l=r_p-1` (800 equalities).

* CP-SAT 9.15: **28/28 INFEASIBLE**, max 0.006 s, 8 workers; one presolve log
  (`results/cpsat_pair0_debug.log`) shows `INFEASIBLE: 'linear: never in
  domain'`, `Unsat after presolving constraint #79`, problem closed by
  presolve in 0.012 s.
* CNF cross-check (`verify_unsat_sat.py`): each pair is encoded with explicit
  exactly-4-of-8 clauses (positive and negative 5-subset clauses) and
  exactly-(r−1)-of-2r agreement clauses; about 48,388–49,410 clauses.
  **CaDiCaL153 28/28 UNSAT, Glucose42 28/28 UNSAT** (max 0.119 s and 0.126 s per pair).
* HiGHS LP (`scipy.optimize.linprog`): the same equalities with
  `0≤c_l≤1` are **infeasible for all 28** (status 2). Thus no fractional C
  exists either; the contradiction is already linear, not an integrality
  effect.
* No pair reached SAT, so `results/cpsat_solutions.jsonl` contains only
  INFEASIBLE verdicts; there is no C mask and no H candidate.

Machine-readable: `results/unsat_crosscheck.json`,
`results/cross_analysis.json`, `results/final_summary.json`.

## 4. Optional extension: asymmetric × every other explicit m4 cover

`prepare_cross.py` reconstructed the full tracked explicit catalog as the
disjoint union of five sets and re-verified all 40,992 masks are exact m4
covers (200 bits, loads `{4:400}`):

| set | masks |
|---|---:|
| `w37-newtrades-round10-20261226/known27480_masks.txt.gz` | 27,480 |
| `.../new1670_masks.txt.gz` (round9 new) | 1,670 |
| `w37-switch-closure-round10-20261226/output/gen2_unique_masks_all.txt.gz` | 11,524 |
| `w37-trade-apply-gen2-round11-20261226/output/outside_masks.txt.gz` (r11 new236) | 236 |
| r10-only82 = `outside174_masks.txt.gz` minus gen2new minus r11new | 82 |
| **union, pairwise disjoint** | **40,992** |

The 1,962 asymmetric masks are a subset; the other 39,030 covers (`other`)
were sorted by integer mask value. Pair count = 1962×39030 = **76,576,860**.

`cross_screen.c` (gcc -O3 -march=native, 14.6 CPU s / 15.5 wall s) read the
8-bit per-point patterns and tested every cross pair, stopping at the first
point with r=0 or r=4.

| cross outcome | pairs |
|---|---:|
| eligible every r∈{1,2,3} | **460** |
| invalid | 76,576,400 |
| invalid, first bad point has r=0 | 38,288,200 |
| invalid, first bad point has r=4 | 38,288,200 |

(The exact equality of the last two is explained by complement closure: the
catalog contains B and its complement, which swaps r=0↔r=4 at every point
and leaves the first bad position unchanged.) Of the 76,576,400 invalid pairs,
3,528,080 already fail at point 0; the full first-bad-point histogram is in
`results/cross_screen_summary.json`.

For the 460 eligible pairs (`results/cross_eligible.txt`, r-vectors
independently recomputed from masks in `final_audit.py`):

* 206 distinct asymmetric A appear (pair counts: round9 44, gen2 368,
  new236-trivial 48); 220 distinct other B appear (pair counts: known27480
  280, gen2new11524 164, r9new1670 16; none from r11new236 or r10only82).
* r-point-count patterns are numerous (mostly mirrored pairs under
  B↔B^c), e.g. `(86,204,110)`/mirror 34 each, `(105,206,89)`/mirror 28
  each, down to multiplicity-2 patterns; full table in
  `results/cross_analysis.json`.
* `solve_cross.py`: CP-SAT **460/460 INFEASIBLE**, max 0.028 s; HiGHS LP
  **460/460 infeasible** (status 2).
* `verify_cross_sat.py`: explicit CNF encodings, **CaDiCaL153 460/460 UNSAT**
  (max 0.141 s), **Glucose42 460/460 UNSAT** (max 0.174 s), total 97 s.
* Again no SAT, no C and no H candidate.

Cross scope limits: the scan covers every pair containing at least one mask
of the 1962 asymmetric/trivial-stabilizer set. Pairs of two non-asymmetric
covers (symmetric or otherwise outside the 1962) were deliberately not scanned
(that is ~761M pairs and outside the task). The catalog here is exactly the
explicit masks available in the five tracked sources above; non-explicit m4
covers are out of scope.

## 5. Totals and interpretation

| scan | pairs | eligible | C feasible | C infeasible | 2-covers produced |
|---|---:|---:|---:|---:|---:|
| asymmetric×asymmetric | 1,923,741 | 28 | 0 | 28 | 0 |
| asymmetric×other explicit | 76,576,860 | 460 | 0 | 460 | 0 |
| **all pairs with an asymmetric member** | **78,500,601** | **488** | **0** | **488** | **0** |

Why the construction dies here: eligibility is already rare (28+460 of 78.5M,
about 6.2e-6), and every eligible instance has a linearly inconsistent C
system. A quick structural consequence from summing agreement constraints over
points is `Σ_{l∈A△B} c_l = 250-|A∩B|` and
`Σ_{l∉A△B} c_l = |A∩B|-50`; each eligible pair individually satisfies these
necessary identities, so the contradiction is a finer LP combination found by
HiGHS/CP-SAT presolve, not this coarse count. No positive certificate was
produced, so there is nothing to check for Y0 overlap, profile membership or
split status. The original question of whether a genuinely new/asymmetric
2-cover or Y0 extension exists remains open; triple parity from the explicit
asymmetric catalogue does not deliver one.

## 6. Artifact audit

* All scripts deterministic; no random seeds except 500 random invalid-pair
  spot-checks in `final_audit.py` (fixed seed 20261226).
* `final_audit.py` re-derives every one of the 28+460 r-vectors from raw
  `mask_hex` and incidence, checks all arithmetic sums, checks catalog
  disjointness/complement closure, and cross-matches CP-SAT/SAT records. It
  passed.
* `results/cross_patterns_u8.bin` (~16.4 MB) is the only large intermediate;
  total scratch directory is far below 150 MB. Compiled `cross_screen.exe` is
  small and can be rebuilt from `cross_screen.c`.
* `results/cpsat_pair0_debug.log` is a verbose presolve excerpt for one main
  pair; a redundant duplicate debug record from that run was removed.
* Total scratch size 21.4 MB.
* No tracked edits (git status was checked at start/end; pre-existing
  modifications by other workers were not touched). No commits.
