# Independent adversarial audit — restricted a=28 impossibility (round 29)

Auditor: `audit-a28-29` (task-139). Scope: `scratch/audit-a28-round29` only; no worker file or tracked file was modified.

## 1. Verdict

**The restricted theorem is valid; I found no gap or counterexample.** Let `S0` be the standard Desarguesian spread of `W(3,7)`, let `R subset S0` be `a` spread lines, and let `A` be a partial spread of `a` isotropic lines, disjoint from `R`, with the same point-incidence vector. Then:

* no such pair exists for `a=28`;
* no such pair exists for `a=7,14,21`;
* combined with the round-28 necessary condition `7 | a`, every nonempty such trade has `a >= 35` (existence at 35 is not asserted or decided).

The conclusion is conditional only on the explicitly listed finite computations, all reproduced here independently in exact arithmetic. Confidence in the algebra/logic and checked finite lemmas: **very high**. The worker's scope warning is essential: this is **not** a statement about arbitrary trades in arbitrary spreads. By swapping `R` and `A`, the same conclusion holds if it is `A` rather than `R` that is contained in the standard spread. Explicit `a=24` trade sides are outside this hypothesis (round-28 tracked-spread containment check).

## 2. What was independently reproduced

Fresh code (no imports from the worker directory):

* `independent_audit.py` -> `independent.out`, `independent_results.json`: finite field, self-adjoint map classification, all modular ranks over **seven** primes, all 5040 permutations, quotient images, power sums, expanded strip enumeration.
* `cyclotomic_rank.py` -> `cyclotomic_rank.out`, `cyclotomic_rank_results.json`: exact ranks over `Q(zeta_7)` using integer cyclotomic arithmetic and division-free elimination.
* `moment_rref_audit.py` -> `moment_rref_audit.out`, `moment_rref_results.json`, `moment_forced_J48.json`, `moment_forced_J480.json`: fresh dense-F7 reproduction of the exploratory moment linear RREF.

All scripts exit 0. Total audit size is well under 100 MB (about 60 KB).

| Worker claim | Independent result |
|---|---|
| `F49=F7[w]/(w^2-3)`, `Tr(a+bw)=2a`, 8 norms-one elements `mu8` | Reproduced; all 48 nonzero elements satisfy `x^48=1`, a primitive element exists, `{x^6:x!=0}=mu8={u:u^8=1}`, `-1 in mu8`. |
| 343 self-adjoint maps `phi_{A,B}(x)=A x+B x^7` | Reproduced by enumerating **all 2401** F7-linear maps on F49: exactly 343 are self-adjoint for the trace form, exactly those maps. |
| 294 nonsingular maps; singular iff `A in B*mu8` for `B!=0` | Reproduced for all 343 maps by determinants: 49 singular total, 48 nonzero singular maps, criterion exact. |
| Orthogonality on directions | Independently brute-forced kernels: `0<->inf`, `1<->2`, `5<->6`, `3<->3`, `4<->4`. It is an involution preserving `D={1,2,5,6}` and `I={0,3,4,inf}`, with 24 nonzero vectors in each class. |
| **(R1)** every `c!=0`, every `S subset F7*`, `|S|<=3`: full rank `1+|S|` | **13,776/13,776** checks full over `q=29,43,71,113,127,197,211`. Worker's four-prime count 7,872 is `13776*4/7`; ranks are 2,3,4 for k=1,2,3. No failures. |
| **(R2)** size 4: direction `I` rank 5, direction `D` rank 4 | Modular: **5,040** checks = 2,520 D (all mod-rank 4) + 2,520 I (all mod-rank 5). Worker's four-prime counts are 1,440 per side. Additionally exact over `Q(zeta_7)`: all 15 subsets for all 4 projective directions in each class (60 matrices per class), D all rank **4**, I all rank **5**. Changing the primitive 7th root in F29 gave the same rank values. |
| Seven-point line lemma: 28 of 5040 permutations, all affine of slope in D | Reproduced exhaustively: exactly 28, equal as a set to `{(m x+b)_x : m in D, b in F7}`; non-affine count 0. Canonical sorted-table SHA-256 and list are recorded. |
| `Z=Tr(c*mu8)` has size 4 for direction D | Reproduced for all 24 nonzero D vectors. For normalized representatives: `c=(1,1),(1,6)` give `{2,3,4,5}`; `c=(1,2),(1,5)` give `{1,2,5,6}`. |
| No 4-subset B has both power sums zero | Reproduced all 15 subsets: exactly 3 have `S1=0` (`{1,2,5,6}`, `{1,3,4,6}`, `{2,3,4,5}`), with `S2=3,6,5` respectively; none has both zero. |
| Quotient strip cross-check: 0 solutions | Reproduced 0, expanded from the worker's 4 representatives (`144,060` configs) to **all 24 D vectors x 15 B x 7^4 y = 864,360 configs**, still 0. |
| Exploratory moment RREF: rank 168, nullity 126, 89 forced zero, saturation at j=48 | Independently reproduced: at j=48 raw rows 259, rank 168, nullity 126, forced 89; at j=480 raw rows 2590, rank 168, nullity 126, forced 89. The complete 89-variable forced lists agree exactly. `M_{1,c}=M_{7,c}=0` for all c confirmed. Intermediate ranks checked at j=6,7,13,21,28,36,42,48,480 match worker. |

## 3. Logical audit of the proof

I checked the quantifiers and every inference, not only the numerical tables.

### 3.1 Inherited reduction (round 28)

The alternating form is `beta((x,y),(x',y'))=Tr(x y'-x' y)`. The trace pairing has Gram matrix `diag(2,6)` on basis `(1,w)`, which is nondegenerate. A line avoiding both coordinate spread lines is a graph `y=phi(x)` of an invertible F7-linear map; its total isotropy is exactly self-adjointness for `Tr(xy)`, giving `phi_{A,B}(x)=A x+B x^7`, `A in F49`, `B in F7`. This proves the classification and the nonsingularity criterion used.

For `R={L_t:t in T}`, `T subset F49*`, `|T|=a`, equal incidence is equivalent to
```
{A_i+B_i u : i=1..a} = T   for every u in mu8.                  (R)
```
Indeed `phi_i(x)/x=A_i+B_i x^6` and `x^6` surjects onto `mu8`; partial-spread distinctness gives the multisets. Expand (R) raised to the j-th power for `1<=j<=6`. As a polynomial in `u` over F49 it has degree `<=j<=6<8=|mu8|`, hence vanishes identically. The coefficient of `u^j` gives `sum_i B_i^j=0` for `j=1..6`. With `n_s=#{i:B_i=s}`, the matrix `(s^j)_{j=1..6,s in F7*}` is a nonzero-determinant Vandermonde times diagonal, so `7 | n_s` for all `s!=0`. Also `n_0=0`: a line with `B_i=0` and nonsingular `phi` is a line of S0; it cannot be in R (disjointness), and if not in R it is point-disjoint from all R while meeting A, contradicting equal incidence. Thus for `a=28`, writing `n_s=7m_s` for `s in F7*` gives `m_s>0` on `B`, `sum_{s in B}m_s=4`, so `k=|B|<=4`. For `k=4`, all `m_s=1`, each `A_s` is a 7-element set, and the values within a class are distinct (R has 28 distinct values at each u).

### 3.2 Additive Fourier transform

With `chi_c(x)=zeta^{Tr(cx)}`, `alpha_c^{(s)}=sum_{a in A_s}chi_c(a)`, `tau_c=sum_{t in T}chi_c(t)`, transforming (R) gives for all `c in F49`, `u in mu8`:
```
sum_{s in B} alpha_c^{(s)} chi_{c s}(u) = tau_c.                (F)
```
This is exact: `chi_c(A_i+B_i u)=chi_c(A_i)chi_{c s}(u)`. For `c!=0,s!=0`, these are the columns of `M(c,B)`.

### 3.3 Step 1: `k<=3` impossible

For `c!=0`, R1 makes the constant column and `chi_{c s}` (`s in B`) independent. Hence every `alpha_c^{(s)}=0` for `c!=0`; at `c=0`, `alpha_0^{(s)}=|A_s|=7m_s`. Fourier inversion on the additive group of F49 gives every point multiplicity in `A_s` equal to `7m_s/49=m_s/7`, not an integer because `m_s in {1,2,3,4}`. Contradiction.

This simultaneously kills `a=7,14,21`: there `sum m_s=m<=3`, so nonempty support has `k<=3`, while each positive `m_s<=3` still makes `m_s/7` nonintegral.

### 3.4 Step 2: `k=4` forces four affine lines

For `c` in direction `I`, R2 gives exact complex rank 5 of `M(c,B)`. Equation (F) then forces all `alpha_c^{(s)}=0`. For fixed `s`, put `N_t=#{a in A_s:Tr(ca)=t}`. Then `sum_{t=0}^6 N_t zeta^t=0` with rational/integer coefficients and degree `<=6`; the minimal polynomial of `zeta` is `Phi_7`, so all `N_t` are equal. They sum to 7, hence all 1: `Tr(c .)` is bijective on `A_s`.

Every direction in `I` is the kernel of `Tr(c .)` for some `c` in direction `I` (orthogonality preserves I and is involutive). If two points of `A_s` differed in an I-direction, that trace would not be injective. Hence all 21 secant directions of `A_s` lie in D. Neither horizontal nor vertical is allowed, so `A_s` is the graph of a permutation `f` of F7; every secant slope `(f(y)-f(x))/(y-x)` lies in D. Exhaustion of all 5040 permutations yields precisely the affine maps with slope in D, i.e. `A_s=c_s+F7 d_s` with direction `d_s` in D.

### 3.5 Step 3: all four lines are parallel

Fix `c` in direction D. On an affine line `A_s=c_s+F7 d_s`, `Tr(c .)` is either constant on `A_s` (if `d_s=ker Tr(c .)`) or surjective onto F7 (otherwise). Thus `alpha_c^{(s)}` equals `7 zeta^{Tr(c c_s)}!=0` in the first case and `0` otherwise. Let `B_c` be the set of classes in the first case. Then
```
7 sum_{s in B_c} zeta^{Tr(c c_s)} chi_{c s}(u) = tau_c   for all u in mu8.
```
If `1<=|B_c|<=3`, R1 contradicts this because the coefficients are nonzero and the constant column is independent. Thus every nonempty `B_c` equals B.

Pick `s0 in B`. Its direction `d_{s0}` is in D, so `c0=d_{s0}^perp` is also in D and `s0 in B_{c0}`. Therefore `B_{c0}=B`, forcing every `d_s=d_{s0}`. All four affine lines are parallel to one `d0 in D`.

### 3.6 Step 4: quotient and power-sum contradiction

Choose nonzero `c` with direction in D and kernel `F7 d0`; put `pi(x)=Tr(c x)`. Then `A_s=c_s+F7 d0` is the fibre of `pi` over `y_s=pi(c_s)`. Shifting by `s u` sends it to the fibre over `y_s+s pi(u)`. Grouping (R) by classes shows that for every `z=pi(u)` in `Z=pi(mu8)`, the multiset of four fibre indices
```
{y_s+s z : s in B}
```
must be independent of `z` (the RHS `T` is a fixed 28-element set; multiplicities in the fibre union are determined by these four indices). Since `|Z|=4`, its first two power sums are constant for `z in Z`:
```
P1(z)=sum y_s + z S1,
P2(z)=sum y_s^2 + 2z sum s y_s + z^2 S2.
```
Constancy of `P1` over four distinct z gives `S1=sum_{s in B}s=0`. Constancy of `P2` makes a degree-<=2 polynomial over F7 have four distinct roots, so it is zero and `S2=sum_{s in B}s^2=0`.

No 4-subset of F7* has `S1=S2=0`: sum of all nonzero residues is 0 and sum of their squares is 0; if B has sum zero, its two-element complement is `{c,-c}`, so the sum of squares over B is `-2c^2!=0`. Contradiction. This finishes a=28.

## 4. Nuance found and resolved: the D-rank-4 assertion

The worker's modular test in direction D obtains `rank_{F_q}=4`. In general a modular rank 4 only proves `rank_C>=4`; it does **not** alone prove the exact equality `rank_C=4` (the matrix has five columns). Thus the worker certificate's finite output, by itself, rigorously supplies only the lower bounds needed for R1 and for the I-cases, not the stated D equality.

I resolved this adversarially:

* `cyclotomic_rank.py` computes directly in `Z[zeta_7]` (integer coefficients in basis `1,zeta,...,zeta^5`, with `zeta^6=-(1+...+zeta^5)`) using division-free row elimination, which is rank-preserving over the field `Q(zeta_7)`.
* All 15 four-subsets for each of the four projective direction representatives in D have exact rank **4**; all I representatives have exact rank **5**. Scaling `c` by `lambda in F7*` only maps S to `lambda S`, so the four representatives cover all 24 nonzero vectors per direction class.
* Independently, the modular results also give lower bounds 4/5, agreeing with the exact values.

Therefore the worker's D-rank-4 claim is **true**, but is supported by my additional exact computation rather than by the worker's modular output alone. More importantly, **the proof never uses rank 4 in direction D**. Step 2 uses only the full rank 5 in direction I; Step 3 uses only R1 for sets of size at most 3. The theorem's finite dependencies are therefore just R1, R2-I, the permutation lemma, `|Z|=4`, and elementary quotient algebra.

## 5. Exploratory moment route and ancillary code

The moment linear relaxation is not used in the proof. Its reported numbers are nevertheless correct: I reproduced rank 168, nullity 126, 89 forced zero moments, saturation at j=48 through j=480, and the identical forced list. Since nullity remains 126, it alone does not contradict a=28. The inference `M_{7,c}=0` for all c plus invertibility of `(s^c)_{c=0..5,s in F7*}` implies `sum_{i:b_i=s}a_i=0` is valid. Its coincidence of 126 with histogram count is not used.

Ancillary observations (not gaps in the theorem):

* Worker `fourier_rank_exact.py` is an earlier exploratory script with dead code and a missing `itertools` import; it is not part of the final certificate and was not used as evidence here.
* Worker `moments_linear3.py` writes to a root-relative scratch path. I did not execute worker scripts that rewrite their artifacts; my independent scripts write only into this audit directory.
* The final worker `certificate.py` is self-contained; I audited its logic and reproduced all final finite counts independently rather than trusting its execution.

## 6. Scope, residual assumptions, confidence

* **Trusted inputs:** standard finite-field algebra, complex additive-character Fourier inversion, `Phi_7` irreducibility/minimal polynomial, and the exact modest finite enumerations above. No SAT/DRAT, no floating-point rank decisions, no heuristic search enters the proof.
* **Normalization `L0,Linfty`:** any ordered pair of distinct lines of the standard spread can be taken to the coordinate lines by an F49-linear map of determinant in F7* (a symplectic similitude); thus the reduction to `T subset F49*` is not a hidden orbit assumption. Round-28's `n_s` and graph reduction were independently checked algebraically as described; I did not re-audit its tracked-data census claims, which are not used here.
* **No claim at or above 35:** the proof only gives necessary conditions. It does not produce an a=35 trade, and does not classify non-S0-contained trades or other spread orbits.
* **Tracked-tree integrity:** I made no tracked edits or commits. Files under `scratch/audit-a28-round29` are the only outputs from this audit; the worker's reported SHA-256 prefixes matched the worker files I re-hashed read-only, and I never overwrote worker artifacts.

**Bottom line:** restricted a=28 is impossible; restricted a=7,14,21 are impossible; hence any nonempty restricted S0-contained trade has size divisible by 7 and at least 35. No discrepancy requiring a worker/theorem retraction was found. The only certificate-wording caveat is that D-rank-4 needs an exact upper bound, supplied independently here and unused by the proof.
