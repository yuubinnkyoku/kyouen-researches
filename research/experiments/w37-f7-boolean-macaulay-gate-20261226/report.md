# F7 Boolean Macaulay gate test for Q9.1 (W(3,7) point-side 3-ovoid)

Scratch-only report; no tracked/existing files were modified, no commits.

## Bottom line

* **Exact degree ≤ 2 for q=7, m=3, p=7 is ruled out.** The affine Macaulay matrix is
  **15,576 × 400** and has **rank 400 = full column rank** over F7. Its kernel is 0,
  so `1` is not in the span of the 400 Boolean quadrics (augmented rank 401).
* **Calibration W(3,3), m=3 over F5 is much harder than hoped.** No certificate was
  found through total degree **d=4**: d=2 rank 40/40; d=3 rank 625/640;
  d=4 rank **3740/5440**, with an explicit verified dual vector annihilating all
  5440 columns and taking value 1 on the constant monomial. Hence the minimal
  affine certificate degree satisfies **D3 ≥ 5**. d=5 was **not attempted**
  (dense matrix 15,504 × 32,640 would already be ~1 GB int16 and very slow).
* **Gate verdict: negative / stop.** The small known-empty instance already needs
  degree ≥ 5, with only 15 affine variables, whereas q=7 has 175 affine variables.
  The invariant degree-3 q=7 test was therefore **not attempted**, and it is
  **not** claimed negative. This pilot proves only that degree ≤ 2 is insufficient;
  degree ≤ 3 for q=7 remains untested. The F7 Boolean Macaulay route gives no
  cheap certificate for Q9.1 here.
* **DeepSeek invariant count is wrong:** the correct invariant dim of polynomials
  of total degree ≤ 3 in the 400 x-variables under an order-25 Singer subgroup is
  **433,097**, not 436,321. The excess is exactly **+3,224 = dim R_≤2^G − 1**, i.e.
  the lower-degree invariants were apparently double-counted.

All scripts are in `scratch/f7-macaulay/`; machine-readable outputs in `out/` and
`results.json`.

## 1. Data, incidence, affine setup, positive controls

`frame_data.txt` parses as 400 points, 400 line rows of 8 indices and 100 trailing
Y0 tokens. It agrees exactly (points in order and 400 isotropic line sets) with
`wplane.build(7)`. The incidence matrix N (400×400) has all row/column sums 8;
collinearity graph `C = (N N^T > 0) − I` is exactly SRG(400,56,6,8).

| object | field | n | points/line | rank N | nullity | x0 |
|---|---|---|---|---|---|---|
| W(3,7), m=3 | F7 | 400 | 8 | **225** | **175** | 3·1 (8·3=24≡3) |
| W(3,7), m=3 | F5 | 400 | 8 | 225 | 175 | 1·1 |
| W(3,7), m=3 | F3 | 400 | 8 | 225 | 175 | — |
| W(3,5), m=3 | F7 | 156 | 6 | 91 | 65 | 4·1 (6·4=24≡3) |
| W(3,3), m=2 | F5 | 40 | 4 | 25 | 15 | 3·1 (4·3=12≡2) |

For q=7,m=3,p=7: `N x0 = 8·3·1 = 3·1`; exact RREF gives K (400×175) with
`N K = 0`, `N x = 3·1 ⇔ x = 3·1 + K z`. With `u(z)=K z`, the Boolean quadrics are
`q_p(z) = (u_p+3)(u_p+2)` (roots u=4,5 ⇔ x=0,1). They are dense quadratic
polynomials in 175 z-variables.

Exactness: a 0/1 line sum is an integer in 0..8; congruent 3 mod 7 forces **exact 3**
(3+7=10>8, 3−7<0). The roots of t²−t over F7 (and over any char-7 extension) are
exactly 0,1. Thus `1 ∈ I` iff no 3-ovoid exists.

Affine reduction is degree-preserving: `rank K=175` and `Nx=3·1` is consistent, so
`ker(F7[x]→F7[z]) = I_lin`; any x-variable certificate of degree ≤d maps to an
affine z-certificate of degree ≤d and conversely (lifting a z-certificate gives
an x-certificate modulo I_lin of the same degree). The minimal certificate degree
is therefore the same before and after elimination.

Positive controls (all 0/1 vectors, every line load verified exactly, then encoded
as z via the free columns of RREF(N); in every case **all 400 quadrics evaluate to
0**, and the dense coefficient evaluation matches the direct evaluation):

| control | field | size | line loads | affine dim | # nonzero q_p |
|---|---|---|---|---|---|
| `q7_m2_milp_plane.json` | F7 | 100 | all 2 | 175 | **0** |
| `q7_m4_milp_plane.json` | F7 | 200 | all 4 | 175 | **0** |
| `q5_m3_milp_plane.json` | F7 | 78 | all 3 | 65 | **0** |
| `q5_m3_dfs.json` | F7 | 78 | all 3 | 65 | **0** |
| `q3_m2_dfs.json` | F5 | 20 | all 2 | 15 | **0** |

Caveat: q=7,m=1 is **not** a valid UNSAT control over F7, because 8≡1 mod7 permits
the trivial all-ones solution (line sum 8≡1); over F5/F7 the calibration m values
used above are all free of wrap-around (q=3 line size4 mod5; q=5 line size6 mod7;
q=7 m=3 mod7).

## 2. q=7,m=3,p=7: exact degree ≤ 2

Affine Macaulay matrix A (monomials of z-degree ≤2 × generator multiples of
degree ≤0): **15,576 rows × 400 columns**; only constant multipliers exist.

* Gaussian rank over F7: **400 / 400** (full column rank), kernel = 0.
* Target e_const (1 at the constant monomial): **not in column span**; augmented
  rank 401.
* Runtime: 9.1 s (incremental echelon, 14.9 s total incl. setup). `out/membership_q7_m3_p7_d2.json`.
* Since the only combination with zero quadratic part is the zero combination,
  no combination can be the nonzero constant 1.

Direct positive-control checks at degree 2 (all must and do return "not in span"):
q=7,m=2: full columns rank 400, 9.1 s; q=7,m=4: rank 400, 0.66 s;
q=5,m=3: 2,211×156, rank 156, negative; q=3,m=2: 136×40, rank 40, negative.
Also q=5,m=1 over F7 (known UNSAT: no ovoid for odd q / Thas; ILP infeasible K1661)
gives 2,211×156 rank 156 and is **negative already at degree 2**, confirming that
degree-2 Macaulay is blind even to this known-empty neighbor. (q=7,m=1 over F7 is
SAT by the all-ones wrap-around solution and is not an empty control.)

## 3. Calibration W(3,3), m=3 over F5

Line size 4, line sums integer 0..4; ≡3 mod5 forces exact 3. `N x0 = 4·(2·1)=8≡3`,
so x0=2·1; roots x=0,1 correspond to u=x−2∈{3,4}; quadrics
`q_p(z) = (u_p+2)(u_p+1)`. rank N=25, nullity=15, so only **15 affine z-variables**.

| degree d | ambient monomials | generator-multiple columns | rank | kernel on columns | `1` in span? | runtime |
|---|---|---|---|---|---|---|
| 0,1 | — | 0 (no constants/linears survive affine elimination) | — | — | no (trivial) | — |
| 2 | 136 | 40 | 40 (full) | 0 | **no** | 0.005 s |
| 3 | 816 | 640 | 625 | 15 | **no** | 1.2 s incremental / 1.0 s batch |
| 4 | 3,876 | 5,440 | **3,740** | 1,700 | **no** | **237–279 s** batch |

d=4 details (`out/membership_q3_m3_p5_d4.json`, logs `out/log_q3_m3_d4.txt`,
`out/log_q3_m3_d4_dual.txt`): column space dim 3,740, left-nullspace dim **136**.
The batch elimination produced an explicit vector y∈F5^3876 with
`A^T y = 0` on all 5,440 columns and `y·e_const = 1`; this was independently
rechecked against the rebuilt matrix in `summarize.py` (`results.json`:
`d4_dual_independent_check`). Therefore `1 ∉ span(columns)` rigorously.
The identical d=3 rank 625 was reproduced by two independent elimination orders
(incremental and batch). Conclusion: **minimal affine degree D3 ≥ 5**; whether
D3=5 or higher was not determined (d=5 not attempted). The same d≤3 ranks occur
for q=3,m=1 over F5 (40/40 at d=2, 625/640 at d=3, negative), another known-empty
calibration; q=3,m=1 d=4 was not run.

Because minimal x-degree equals minimal affine degree, this also says the
x-variable Macaulay degree for the tiny q=3 instance is ≥5.

## 4. Singer/Reynolds reduction and corrected invariant counts

Explicit order-25 g∈Sp(4,7) with respect to the standard form (verified
g^T J0 g=J0, g^25=I, g^5≠I):

```
g_std = [[0,0,0,6],
         [1,0,0,5],
         [0,1,5,3],
         [0,0,1,0]]  (mod 7)
```
(constructed as T^{-1} C T, where C is the companion matrix of the irreducible
quartic factor x^4+2x^3+4x^2+2x+1 of Phi_25 over F7 preserving an alternating
form; see `step4_singer_counts.py` and `out/step4_singer_counts.json`).

Verified action on the actual frame_data point/line sets:
* **16 point orbits of size 25**, and **16 line orbits of size 25**;
* every nonidentity power g^k has cycles only of lengths 5 (when 5|k) or 25;
  hence no nonconstant monomial of degree ≤3 is fixed by any nonidentity element.
  (Explicit fixed-monomial counts for g^k, k=1,5,10,20,24 are all 0.)

Burnside gives exact monomial-orbit counts in the 400 x-variables:

| exact degree | all monomials | fixed by identity | fixed by nonidentity | G-orbits = invariants |
|---|---|---|---|---|
| 0 | 1 | 1 | 24×1 | **1** |
| 1 | 400 | 400 | 0 | **16** |
| 2 | 80,200 | 80,200 | 0 | **3,208** |
| 3 | 10,746,800 | 10,746,800 | 0 | **429,872** |

Cumulative invariant dimensions `dim R_≤d^G`: **1, 17, 3,225, 433,097** for
d=0,1,2,3. The claim 436,321 is too large by 3,224, which is precisely
`R_≤2^G − 1 = 17+3,208`; it is not the Burnside count of this G-action.

Consequences for an invariant degree ≤3 certificate (Reynolds is exact because
|G|=25 is invertible in F7; G permutes the 400 line equations and the 400 point
quadrics):

* Domain invariants: 16 line orbits × dim R_≤2^G + 16 point orbits × dim R_≤1^G
  = 16·3,225 + 16·17 = **51,600 + 272 = 51,872** unknown coefficients.
* Ambient invariant rows: **433,097** (vs full x-variable 10,827,401 rows and
  32,400,800 columns; vs affine z-variable 924,176 rows × 70,400 columns).
* Reynolds would shrink a q=7 degree ≤3 test to a sparse-looking 433,097 × 51,872
  system, but this was **not built or solved**; dense int16 storage alone would be
  ~45 GB, and the calibration gives no reason to expect a degree-3 certificate.

## 5. Honest conclusion / next decision

* Proven exact negative: q=7,m=3 has **no degree ≤2 certificate** (full column
  rank 400); degree 0/1 are trivially impossible.
* Calibration: the known-empty W(3,3) m=3 over F5 has **no certificate through
  degree 4** (D3≥5), with an explicit dual certificate at d4. This is a small
  15-variable instance, so expecting a degree-3 certificate for the 175-variable
  q=7 instance is not supported. **Do not continue the Boolean Macaulay route as a
  cheap Q9.1 attack without a fundamentally stronger sparse/Wiedemann or
  Gröbner engine and a reason to believe D7 ≤ 3.**
* Not proven here: that q=7 has no degree-3 certificate. The invariant degree-3
  matrix was not attempted, and degree 5+ for q=3 was not attempted. A tuple
  claimed timeout is not a negative result; the only negatives reported are the
  exact rank/dual computations above.

## Files

* `common.py` — data loading, RREF/nullspace over F_p, affine encoding, dense quadric coefficients.
* `macaulay.py` — monomial enumeration, dense Macaulay builder, incremental and batch exact echelon membership, dual extraction.
* `step1_basics.py` — data/incidence/rank/controls; `out/step1_basics.json`.
* `step2_membership.py` — CLI degree-d membership tests; `out/membership_*.json`, `out/log_q3_m3_d4_dual.txt`.
* `step4_singer_counts.py` — explicit Singer element, orbit and Burnside counts; `out/step4_singer_counts.json`.
* `summarize.py` — aggregates `results.json` and independently re-verifies the d4 dual vector.
* `results.json` — all numeric results in one machine-readable file.
