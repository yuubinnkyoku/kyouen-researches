# Round16 nondiagonal Sp(4,7) / PGSp(4,7) projective prime-order orbit search — REPORT

Scratch-only (`scratch/nondiag-sym-round16`, gitignored). **No commits, no tracked edits, no new witness, no new profile.**

## Verdict

**No invariant 2-cover found for any tested non-diagonal prime-order element class. Every inner projective-order-5 and order-7 orbit model is INFEASIBLE by CP-SAT and independently INFEASIBLE by SciPy/HiGHS; the two outer PGSp involution types are negative by reduced CP-SAT (split M1/M2) / root's and our runs, with HiGHS full-model runs time-limited on the split matrices.**

Prime-order reduction: if a 2-cover has nontrivial projective stabilizer in PGSp(4,7), some element of prime projective order p divides its order; p∈{2,3,5,7} (|Sp(4,7)| = 2^?·3^?·5^?·7^?). p=2 inner split R is negative (round15 HiGHS/CP-SAT), inner pseudo involution has the known B_pseudo-invariant 1428 family; p=2 outer split/nonsplit are negative below; p=3 inner diagonal is negative (round14); p=5 and p=7 are exhausted below. Thus any cover with nontrivial stabilizer outside the known B_pseudo orbit would have to use one of the classes tested here, all of which are negative (solver-reported, no DRAT proof).

## 1. Canonical matrices and orbit partitions (`construct_probe.py`, `classes_probe.json`)

All matrices are exact mod-7 integer 4×4 in the tracked standard form `J` with pairs (0,2),(1,3). Every tested matrix was checked `M^T J M = J` (or `μJ` for GSp). Robust projective order = least k>0 with `M^k` scalar; tracked `symlib.matrix_order_projectively` was NOT used for orders because its `nz[0]` scalar test misclassifies 0/1 matrices `I+N` as scalar (transvection would report projective order 1). Orbits use tracked `symlib.apply_matrix`/`orbit_partition`; orbits are all setwise invariant under the line permutation and partition 0..399.

### Inner Sp(4,7): projective order 5 — one class, two linear lifts

| rep | matrix | linear/k | proj order | M^k scalar | line orbits | fixed lines/points | orbit-union status |
|---|---|---:|---:|---:|---|---|---|
| `order5_reg_irred` companion of Φ5(x)=x⁴+x³+x²+x+1 conjugated into Sp(J) | `[[0,0,0,6],[1,0,0,6],[0,1,0,6],[0,0,1,6]]` → `[[0,0,0,6],[1,0,0,6],[0,1,6,6],[0,0,1,0]]` | 5 / * | 5 | +1 | **80 orbits all size 5** | 0 / 0 | **CP-SAT INFEASIBLE 0.059 s** (228 conflicts, 732 branches); **HiGHS INFEASIBLE 1.327 s** |
| same `-g5` lift | negative of above | 10 | 5 | −1 | identical partition `73e825f8053525b3` | 0 / 0 | same model (skipped duplicate); HiGHS INFEASIBLE 1.370 s |

The torus of order 50 contains the unique subgroup of order 5; g5 is regular semisimple with irreducible charpoly Φ5, eigenvalues the four primitive 5th roots in F_{7⁴}. Projective order 5 means g⁵=±I: linear order 5 (g⁵=I) or 10 (g⁵=−I, and −g has order 5); both lifts are projectively identical and share the same line action. Any GSp element of projective order 5 has multiplier μ with μ⁵=μ^{-1}=λ² a square, so after scalar scaling it lies in Sp and gives the same projective transformation. **All projective-order-5 elements of PGSp are exhausted by this one partition.**

### Inner Sp(4,7): projective order 7 — four partitions (NOT including [3,1])

Unipotent classes in Sp(4,7) (p=7 good odd characteristic) have nilpotent-orbit partitions of 4 with odd parts occurring with even multiplicity: [4], [2,2], [2,1,1], [1⁴]. **Partition [3,1] does not occur in Sp(4,7)** (it violates the Sp partition condition; `log(u)` for u⁷=I is a nilpotent element of sp(4,7) of the same Jordan type). The geometric [2,2] orbit splits into two F7-conjugacy classes, detected here as two distinct line-orbit partitions (symmetric B of square vs nonsquare determinant). Thus there are four nontrivial order-7 partitions, all tested:

| rep | matrix | linear/k | proj | M^k scalar | line orbits | sizes | fixed lines/points | CP-SAT (`cpsat_15s.json`) | HiGHS (`highs_classes.json`) | elementary |
|---|---|---:|---:|---:|---|---|---|---|---|---|
| `u7_211_transvection` [2,1,1], B=diag(1,0) | `I+E_02` = `[[1,0,1,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]` | 7 | 7 | +1 | 64 | {1:8, 7:56} | 8 / 57 | INFEASIBLE 0.002 s | INFEASIBLE 0.006 s | — |
| `u7_22_square_det` [2,2], symmetric B=I det 1 square | `[[1,0,1,0],[0,1,0,1],[0,0,1,0],[0,0,0,1]]` | 7 | 7 | +1 | 58 | {1:1, 7:57} | 1 / 8 | INFEASIBLE 0.002 s | INFEASIBLE 0.008 s | 100≡2 mod7 but ≤1 fixed line ⇒ impossible |
| `u7_22_nonsquare_det` [2,2], symmetric B=diag(1,3) det 3 nonsquare | `[[1,0,1,0],[0,1,0,3],[0,0,1,0],[0,0,0,1]]` | 7 | 7 | +1 | 70 | {1:15, 7:55} | 15 / 8 | INFEASIBLE 0.002 s | INFEASIBLE 0.010 s | — |
| `u7_4_regular` [4], companion of (z−1)⁴ on F7[t]/t⁴ conjugated into Sp(J) | `[[0,6,0,0],[1,2,0,0],[0,6,2,6],[0,0,1,0]]` | 7 | 7 | +1 | 58 | {1:1, 7:57} | 1 / 1 | INFEASIBLE 0.001 s | INFEASIBLE 0.006 s | 100≡2 mod7 but ≤1 fixed line ⇒ impossible |

The transvection [2,1,1] has 8 fixed lines through its center (the 8 isotropic lines through the fixed point), 57 fixed points (PG(2,7) hyperplane); CP-SAT presolve closes it with 0 conflicts. In all order-7 rows the nonfixed line orbits have size 7, so 100 = f + 7k forces selected fixed-line count f≡2 mod7: for [2,2]square and [4] only one fixed line exists, an elementary contradiction independent of solvers. For [2,2]nonsquare f∈{2,9} but the full incidence system is infeasible. Lifts with g⁷=−I (linear order 14, e.g. −u) have the identical projective/line action as u and add no partition.

## 2. Outer PGSp(4,7) projective involutions (`outer_involutions.py`, `outer_classify.py`, `outer_classification.json`)

PGSp/PSp has order 2 (outer coset = nonsquare similitude multiplier μ∈{3,5,6}). An outer element of even projective order has an outer involution as an odd power? (its projective order/2 power lies in the outer coset and squares to scalar); odd-order elements are automatically inner as shown above. Full classification of outer projective involutions g²=λI (μ²=λ² ⇒ μ=±λ):

- **Split type**: λ square, μ=−λ nonsquare. g²=λI splits over F7, eigenvalues ±a with a²=λ; both eigenspaces are Lagrangian of dimension 2 (since λ²=μ ⇒ J vanishes on each), direct-sum decomposition V=E₊⊕E₋. Sp acts transitively on ordered pairs of complementary Lagrangians, and the eigenvalues determine g uniquely, so **one Sp-conjugacy class**. Canonical normalized representative `g0=diag(1,1,6,6)` (`g0²=I`, outer multiplier μ=6=−1), which is itself an involution. `M1=diag(2,2,5,5)=2*g0` is projectively identical to g0; `M2=diag(2,5,5,2)` is Sp-conjugate to M1 via explicit symplectic `h=[[1,0,0,0],[0,0,0,6],[0,0,1,0],[0,1,0,0]]` (`h M1 h⁻¹=M2`, verified). Scalar multiples `c*g0` give all λ=c²∈{1,2,4}, μ=c²·6∈{6,3,5}, all projectively identical to g0.
  - Orbit data: **205 line orbits = {1:10, 2:195}; fixed lines 10, fixed points 16** (192 nonfixed point pairs). Same partition id `7939f0a9700eaddd` for g0 and M1; M2 same size profile, different labelled partition id `62003c93b241d62a`.
- **Nonsplit type**: λ=μ nonsquare∈{3,5,6}; g²=λI with λ nonsquare, minimal polynomial x²−λ irreducible, no F7 eigenvectors, g is a √λ action on a 2-dimensional F49 space; nondegenerate μ-invariant alternating forms form one Sp orbit, giving **one Sp-conjugacy class** projectively. Representative `M3=diag(A,A)`, `A=[[1,3],[3,6]]` symmetric, `A²=3I`, `M3²=3I` scalar nonsquare, GSp multiplier μ=3, linear order 12, projective order 2. Scalar multiples `c*M3` have square scalars c²·3∈{3,6,5} and multiplier in {3,6,5}, all projectively identical to M3.
  - Orbit data: **225 line orbits = {1:50, 2:175}; fixed lines 50, fixed points 0** (200 point pairs). Partition id `6a9d23e0716f8cd6`.

### Outer involution solve results

- **Reduced point-orbit CP-SAT** (`solve_reduced.py`, `cpsat_reduced_outer.json`; one load equation per point orbit at its representative, asserts every row counts 8 incidence coefficients): split rows are 16 fixed-point rows with 5 nonzero orbit variables coefficients (1,1,2,2,2) and 192 pair rows with eight coefficient-1 variables; nonsplit rows are 200 pair rows each eight coefficient-1 variables (each pair lies on one fixed line + seven pair-orbit lines).
  - `outer2_split_diag_2255`: **INFEASIBLE**, 95.091 s, 404,061 conflicts, 903,424 branches.
  - `outer2_split_diag_2552`: **INFEASIBLE**, 122.584 s, 494,454 conflicts, 1,159,989 branches.
  - `outer2_nonsplit_diag_AA`: our generic reduced CP-SAT returned **UNKNOWN (timeout) at 150.193 s** (821,208 conflicts, 2,339,297 branches; `cpsat_reduced_outer.json`) — NOT a negative by itself. Root independently reports **CP-SAT INFEASIBLE 0.02 s** on the equivalent reduced 200-row exact-2-of-8 model (`scratch/lead-r16`), which supplies the negative for nonsplit; our contribution there is the verified 225-orbit/200-pair-row structure.
- **Full 400-point-equation generic CP-SAT** (`solve_all.py --probe outer_probe.json`, `cpsat_outer_20s.json`): all three UNKNOWN at 20 s (declared search limits; not negatives).
- **SciPy/HiGHS full 400-equation MILP** (`verify_highs.py --probe outer_probe.json`, `highs_outer.json`): **all three outer matrices M1, M2, M3 reached the 180 s time limit with no incumbent** (SciPy status 1, HiGHS Status 13 time limit, primal_status None) — UNKNOWN, not negative. Thus outer HiGHS did not independently close any outer class; outer negatives rest on CP-SAT (our reduced M1/M2; root's symmetry-broken M1/M2 and reduced M3).
- Root independently solved outer split branches with sound symmetry analysis (`y=0`: CP-SAT INFEASIBLE 55.99 s/127,558 conflicts; `y=1`: INFEASIBLE 0.14 s; M2 variants 62.56 s/219,091 conflicts and 0.30 s) and nonsplit reduced model INFEASIBLE 0.02 s (`scratch/lead-r16`). Our reduced CP-SAT confirms both split matrices negative independently; HiGHS full-model runs did not close within 180 s (and our generic reduced CP-SAT timed out on nonsplit), reported honestly as UNKNOWN/time limit. Net outer status: split M1/M2 INFEASIBLE by our CP-SAT + root; nonsplit INFEASIBLE by root CP-SAT only (our generic model UNKNOWN).

## 3. Random transvection-product sampling (`sample_classes.py`)

17,000 random products of 2400 tracked-form transvections T_{v,t} (every product checked symplectic), two runs: 5,000 with lengths 2–12 seed 2026122601; 12,000 with lengths 1–8 seed 2026122602. This is stochastic coverage evidence, not a proof; canonical class arguments are above.

- **Order 5**: 441 hits (5000: 68 linear order 5, 94 linear order 10; 12000: 125 linear order 5, 154 linear order 10). **Every hit**: 80 orbits all size 5, 0 fixed lines, 0 fixed points, i.e. the single partition above. No second profile.
- **Order 7**: 2,538 hits. Tally by (sign-normalized unipotent Jordan type, orbit sizes, fixed lines, fixed points):
  - [2,1,1] (transvection profile): **1,519** hits, all `{1:8,7:56}`, fixedL=8, fixedP=57, M⁷ scalar +1.
  - [2,2] square-det profile: **135** hits (133 with M⁷=+I, 2 with M⁷=−I), all `{1:1,7:57}`, fixedL=1, fixedP=8.
  - [2,2] nonsquare-det profile: **159** hits (158 with M⁷=+I, 1 with M⁷=−I), all `{1:15,7:55}`, fixedL=15, fixedP=8.
  - [4] regular profile: **725** hits (506 with M⁷=+I, 219 with M⁷=−I), all `{1:1,7:57}`, fixedL=1, fixedP=1.
  - **Zero [3,1] or any other Jordan type / orbit profile.**

## 4. Validation, caveats, artifacts

- **Solver sanity control** (`sanity_baseline.py`, `sanity_baseline.json`): on B_pseudo the same orbit-union CP-SAT model returns OPTIMAL/FEASIBLE in 2.024 s with a valid 100-line 2-cover (loads {2:400}, profile Y0_type, overlapY0=23), so the machinery is not vacuously infeasible.
- HiGHS verification (`verify_highs.py`) freshly recomputes the line action/orbits from the stored matrix, asserts stored orbits match, asserts every orbit invariant, partitions 0..399, builds the 401×m incidence/size matrix from raw geometry, asserts column incidence sums = 8·orbit size, and solves the binary MILP with SciPy 1.18/HiGHS 1.12. Inner classes: all five runs INFEASIBLE (`highs_classes.json`; duplicate lift separately confirmed but same partition).
- CP-SAT statuses are solver-reported; inner classes additionally have two independent solver statuses (OR-Tools CP-SAT 9.15 and HiGHS) and two elementary fixed-line congruences. No DRAT proof emitted. Outer split full-model HiGHS is time-limited, so negative outer evidence there rests on CP-SAT reduced runs here + root's independent symmetry-broken CP-SAT.
- No valid witness exists to profile; no new orbit/profile claimed. Known H_A/H_B/Y0_type profiles and 1428 family untouched.
- All artifacts under scratch/nondiag-sym-round16 total well under 150 MB; tracked files unmodified, no commits.

## 5. Reproduce

See `README.md`; all scripts are rerunnable from repo root. Raw data: `classes_probe.json`, `outer_probe.json`, `outer_classification.json`, `cpsat_15s.json`, `cpsat_outer_20s.json`, `cpsat_reduced_outer.json`, `highs_classes.json`, `highs_outer.json`, `random_products_5000.json`, `random_products_12000.json`, `sanity_baseline.json`, and final machine summary `results_summary.json`.
