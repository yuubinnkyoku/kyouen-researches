# Round 29 — restricted `a=28` S0-contained trades do not exist

Scratch workspace: `scratch/a28-moments-round29` only. No tracked files edited. Exact certificate: `certificate.py` → `certificate.json` (stdout `certificate.out`).

## 1. Verdict

**Theorem (restricted `a=28` nonexistence).** Let `S0` be the standard Desarguesian spread in `W(3,7)` (graphs `y=t x`, `t∈F49`, plus the vertical line). Let `R⊂S0` with `|R|=a`, choose `L0,L∞∈S0\R`, and let `A` be a partial spread of `a` isotropic lines disjoint from `R` with the same point-incidence vector as `R`. Then **there is no such pair `(R,A)` with `a=28`.**

The proof actually excludes every histogram/configuration left open by round 28: all `C(9,5)=126` `b`-histograms are eliminated. The same argument excludes `a=7,14,21` as well. Combined with round28's `7|a` theorem, **any nonempty trade side satisfying the round28 restricted hypotheses has `a≥35`** (we do not assert existence at `a=35`).

Scope is exactly the round28 scope: `R⊂S0` trades under the standard normalization; nothing is claimed about arbitrary trades in arbitrary spreads or other spread orbits.

## 2. Inherited reduction (round28, `w37-extendable-moments-round28-20261227`)

Write `F49=F7[w]/(w^2-3)`, `w^2=3`, Frobenius `x^7`, trace `Tr(a+bw)=2a`, norm-one subgroup `μ8={u:u^8=1}` of order8, and `x^6` maps `F49*` onto `μ8`.
Round28 proved (their §3):

1. every `N∈A` is the graph of a nonsingular self-adjoint map `φ_{a,b}(x)=a x+b x^7`, `a∈F49`, `b∈F7`, with `n_s=#{i:b_i=s}`;
2. `n_0=0`, `n_s≡0 (mod7)` for `s∈F7*`; with `n_s=7m_s`, one has `Σ_s m_s=4` (`126` histograms);
3. equal point incidence is equivalent to the multiset identity
   ```
   { a_i + b_i u : i=1..28 } = T   for every u∈μ8,        (R)
   ```
   where `T⊂F49*`, `|T|=28`, is the parameter set of `R={L_t:t∈T}`. (Use `x≠0`, divide `φ_i(x)` by `x`, put `u=x^6`.)
4. nonsingularity is `a_i∉b_i μ8` when `b_i≠0`; our proof only needs `b_i≠0` and distinctness of the `a_i` inside each equal-`b` class (both forced by `A` being a set of distinct lines and the RHS of (R) being distinct).

Let `B={s∈F7*:m_s>0}` be the support of the `b`-histogram and `A_s` the multiset of `a_i` with `b_i=s`, so `|A_s|=7m_s`, `Σ_{s∈B}m_s=4`. In particular `k:=|B|∈{1,2,3,4}`. For `k=4` necessarily `m_s=1` for all `s∈B`, so each `A_s` is a 7-element set.

## 3. Additive-character setup

Let `ζ=exp(2πi/7)` and for `c∈F49` define `χ_c(x)=ζ^{Tr(c x)}`. Define
```
α_c^{(s)} = Σ_{a∈A_s} χ_c(a),       τ_c = Σ_{t∈T} χ_c(t).
```
Taking the additive Fourier transform of (R) gives, for every `c∈F49` and every `u∈μ8`,
```
Σ_{s∈B} α_c^{(s)} χ_c(s u) = τ_c.             (F)
```
For `c=0` this is trivial; for `c≠0`, `χ_c(su)=χ_{cs}(u)` and `χ_{c}(su)` is a nontrivial character of `μ8` whenever `c≠0` (and `s≠0`).

### 3.1 Exact rank lemma

For `c∈F49*` and `S⊂F7*`, let `M(c,S)` be the `8×(1+|S|)` complex matrix with rows `u∈μ8` and columns `1` and `(χ_{c s}(u))_{s∈S}`. Componentwise the entries lie in `Z[ζ]`.

**Rank certificate (exact).** Reduce `Z[ζ]` modulo a prime ideal above a rational prime `q≡1 (mod7)`, i.e. evaluate `ζ` at a primitive 7th root of unity in `F_q`. If `rank_{F_q} M(c,S)=1+|S|`, then some minor is nonzero mod the prime, hence nonzero in `Z[ζ]`; therefore `rank_C M(c,S)=1+|S|`.

`certificate.py` checks exact ranks over `F_q` for `q=29,43,71,113` (all `≡1 mod7`) and obtains:

* **(R1)** for every `c∈F49*` and every `S⊂F7*` with `|S|≤3`, `rank M(c,S)=1+|S|`. This is 7,872 matrix checks, all full rank at every prime.
* **(R2)** for `|S|=4`: if the projective direction of `c` is in `D={±1,±2}={1,2,5,6}`, then `rank M(c,S)=4` for every 4-subset `S`; if the direction is in `I={0,±3,∞}={0,3,4,∞}`, then `rank M(c,S)=5` for every 4-subset `S`. This is 2,880 checks: 1,440 rank-5 (direction in `I`) and 1,440 rank-4 (direction in `D`).

(Projective directions are slopes `c_1/c_0`. Orthogonality under `Tr(cd)` permutes directions as `0↔∞, 1↔2, 5↔6, 3↔3, 4↔4`; in particular it preserves `D` and `I`; verified in certificate.)

## 4. Proof

### Step 1 — `k≤3` is impossible

Suppose `k=|B|≤3`. For any `c≠0`, equation (F) is a linear relation among the `8×(k+1)` columns `1` and `χ_{cs}(u)`, `s∈B`. By (R1) they are independent. Hence `α_c^{(s)}=0` for every `s∈B` and every `c≠0` (and `τ_c=0`).

By Fourier inversion on the additive group `F49`, the multiplicity function of `A_s` is constant:
`m_s(a):=#{i:b_i=s,a_i=a}=|A_s|/49=7m_s/49` for every `a∈F49`. An integer-valued multiplicity cannot be a noninteger constant, since `7m_s/49=m_s/7` and `m_s∈{1,2,3,4}`. Contradiction.

Thus `k=4` from now on. Then `m_s=1`, `|A_s|=7`, and the `a_i` in each class are seven distinct elements of `F49`.

### Step 2 — the seven points of each class form an affine `F7`-line in an allowed direction

Fix `c≠0` with projective direction in `I` and fix `s∈B`. Taking `S=B` (`|S|=4`) in (R2), the columns in (F) are independent, so `α_c^{(s)}=Σ_{a∈A_s} ζ^{Tr(ca)}=0`. Let `N_t=#{a∈A_s:Tr(ca)=t}` (`t∈F7`). Then `Σ_{t=0}^6 N_t ζ^t=0`. Since `Φ7(x)=1+x+⋯+x^6` is the minimal polynomial of `ζ` over `Q`, the degree-`≤6` rational polynomial `Σ N_t x^t` must be a rational multiple of `Φ7`; hence all integer counts `N_t` are equal. They sum to 7, so
```
Tr(c·) : A_s → F7 is a bijection for every c whose direction lies in I.   (U)
```
Now `ker Tr(c·)` is the projective direction orthogonal to `c`; by the orthogonality table it is again in `I` whenever `c` is in `I`. If two distinct points of `A_s` differed by a vector in a direction `ℓ∈I`, choosing `c∈I` with `ker Tr(c·)=ℓ` would make `Tr(c·)` noninjective on `A_s`, contradicting (U). Therefore **no pair difference of `A_s` has direction in `I`**; all `C(7,2)` secant directions lie in `D={1,2,5,6}`.

Choose coordinates `F49=F7²`. Direction `∞` is vertical, direction `0` horizontal. Since neither is allowed:

* no two points have equal first coordinate, so `A_s` is the graph `{(x,f(x)):x∈F7}`;
* no two points have equal second coordinate, so `f` is a permutation of `F7`;
* for `x≠y`, `(f(x)-f(y))/(x-y)` must belong to `D` (since slopes `3,4` are forbidden).

**Finite line lemma.** Exhausting all `7!=5040` permutations of `F7` (and checking all 21 secants) yields exactly **28** permutations satisfying the slope restriction, and they are precisely the affine maps `f(x)=m x+b` with `m∈D`, `b∈F7` (28 permutation table entries; certificate hashes/lists them; `valid_count=28`, non-affine count 0). Hence each `A_s` is an affine `F7`-line whose direction slope lies in `D`. Write `A_s=c_s+F7 d_s`, with direction `d_s` (slope) in `D`.

### Step 3 — all four lines are parallel

Fix `c∈F49*` whose projective direction lies in `D`, and let `S=B`. Look at the contribution `α_c^{(s)}` from class `s`:

* if `Tr(c·)` is nonconstant on the line direction `d_s` (equivalently `d_s≠ker Tr(c·)`), then as `a` runs over `A_s=c_s+F7 d_s`, `Tr(ca)` runs over all of `F7`; hence `α_c^{(s)}=Σ_{t∈F7}ζ^t=0`;
* if `d_s=ker Tr(c·)`, then `Tr(ca)=Tr(c c_s)` is constant on `A_s`, so `α_c^{(s)}=7 ζ^{Tr(c c_s)}≠0`.

Let `B_c={s∈B:d_s=ker Tr(c·)}`. Equation (F) becomes
```
7 Σ_{s∈B_c} ζ^{Tr(c c_s)} χ_{cs}(u) = τ_c     for all u∈μ8.
```
If `0<|B_c|≤3`, this writes the constant function `τ_c` as a linear combination of the `|B_c|` functions `u↦χ_{cs}(u)`; by (R1) the functions `1` and these are independent, forcing the nonzero coefficients `7ζ^{...}` to vanish, impossible. Therefore **if `B_c≠∅` then `B_c=B`**.

Pick any `s0∈B`. Its line direction `d_{s0}` lies in `D`; orthogonality preserves `D`, so the orthogonal projective direction `c0=d_{s0}^⊥` is also in `D`. Thus `s0∈B_{c0}`, so `B_{c0}≠∅`, and hence `B_{c0}=B`. Consequently `d_s=d_{s0}` for every `s∈B`: **all four affine lines `A_s` are parallel to one common direction `d0∈D`**.

### Step 4 — quotient to `F7` and contradiction

Choose `c∈D` (a nonzero vector, e.g. the normalized slope representative) whose kernel direction is `d0`; then `π(x):=Tr(c x)` is an `F7`-linear map `F49→F7` with `ker π=F7 d0`. Every line parallel to `d0` is a fibre `π^{-1}(y)` (`y∈F7`). Write `π(c_s)=y_s∈F7`. Because `π` is `F7`-linear and `s∈F7`,
```
A_s+s u = c_s+s u+F7 d0 = π^{-1}( y_s + s π(u) )     (u∈μ8).
```
Thus for every `u∈μ8`, the multiset in (R) is the union over `s∈B` of the fibres over `y_s+s π(u)` (with multiplicities if fibres coincide). Since the RHS `T` is independent of `u`, the multiset
```
{ y_s + s π(u) : s∈B }                                              (Q)
```
of four elements of `F7` must be independent of `u∈μ8`.

Let `Z=π(μ8)`. For the four possible directions `c∈D`, direct exact computation gives
```
π(u)=Tr(cu), c∈D  ⇒  |Z|=4.
```
Explicitly: `c=(1,1)` or `(1,6)` gives `Z={2,3,4,5}`; `c=(1,2)` or `(1,5)` gives `Z={1,2,5,6}`.
For `s∈B` put `Y_s(z)=y_s+s z`. For every `z∈Z`, the multiset `{Y_s(z):s∈B}` is the same fixed multiset. Therefore its power sums are independent of `z∈Z`.

* First power sum: `P_1(z)=Σ_{s∈B} y_s + z S_1` with `S_1=Σ_{s∈B}s`. It is constant for all `z∈Z`; `|Z|=4>1`, hence `S_1=0` in `F7`.
* Second power sum: `P_2(z)=Σ_{s∈B} y_s² + 2z Σ_{s∈B}s y_s + z² S_2` with `S_2=Σ_{s∈B}s²`. The polynomial `P_2(z)-P_2(z_0)` has degree `≤2` and four distinct roots `z∈Z`, hence is identically zero; in particular `S_2=0`.

So a necessary condition for (Q) is
```
Σ_{s∈B} s = Σ_{s∈B} s² = 0    in F7, for a 4-subset B⊂F7*.              (N)
```
But (N) is impossible. Indeed `Σ_{s∈F7*}s=Σ_{s∈F7*}s²=0`. Let `{c1,c2}=F7*\B` be the 2-element complement. From `Σ_B s=0` we get `c1+c2=0`, so `c2=-c1` with `c1≠0`. Then `Σ_B s²=-Σ_C s²=-(c1²+c1²)=-2c1²≠0` in `F7` (as `2≠0` and `c1≠0`). Contradiction.

Hence no solution exists with `k=4`; together with Step 1 this excludes every histogram at `a=28`. ∎

As a cross-check, `certificate.py` also exhausts all `4·15·7^4=144,060` quotient tuples `(c,B,(y_s))` and finds 0 satisfying (Q); the power-sum proof above is the human-readable contradiction.

## 5. Corollaries and honest scope

* **`a=28` is settled negatively** in the same restricted model as round28. The count of surviving `b`-histograms drops from `126` to `0`.
* The `k≤3` Fourier rank argument also rules out `a=7,14,21`: for `a=7m` with `m≤3`, any histogram has `|B|≤3` and class sizes `7m_s` with `m_s≤3<7`; Step1's contradiction `m_s/7∉Z` applies. (For `a=28`, `k≤3` similarly dies and only `k=4` needed Steps2–4.) Therefore under round28 hypotheses there is no nonempty trade with `a<35`; combined with `7|a`, the first possible size is `a=35`, not claimed to exist.
* No assertion is made about `a=35,42,...`; no assertion about non-`S0`-contained trades, other spread orbits, or the unqualified extension statement already refuted by round28 witness231/base24.
* The proof uses classical complex additive characters on `F49`; the only computer-checked inputs are finite lemmas with exact certificates: (R1)/(R2) modular ranks (full rank mod a good prime rigorously implies full rank over `C`), the 5040-permutation line lemma, the explicit four `Z` sets, and the quotient cross-check. No SAT/DRAT, no floating-point rank decisions, no tracked data dependence beyond the round28 reduction.

## 6. Moment / polynomial route (task requested; exploratory, not needed for the final proof)

Independently of the Fourier/geometry proof we derived the full power-sum system. From (R), for every `j≥1` and `u∈μ8`,
```
Σ_i (a_i+b_i u)^j = p_j(T)=Σ_{t∈T}t^j.
```
Since `n_0=0`, `b_i∈F7*` and `b_i^j` depends on `j mod6`; since RHS and LHS values are periods `x^48` on nonzero values, all `j` reduce to `j=1..48`. Expanding and reducing the polynomial in `u` modulo `u^8-1`, with
`M_{r,c}=Σ_i a_i^r b_i^c` (`r=0..48`, `c mod6`, `a_i^0=1`, and `a_i^r` reduced into `1..48` for `r≥1`), every coefficient of `u^ρ` (`ρ=1..7`) gives a linear equation over `F7` in the `294` unknowns `M_{r,c}`; the `ρ=0` coefficient defines `p_j(T)`.

`moments_linear3.py` / `rref_linear.txt` show:
* the linear system has rank `168`, nullity `126` (saturated already at `j=48`; checked through `j=480` with no further rank growth);
* `89` individual moments are forced to zero, including `M_{1,c}=0` and `M_{7,c}=0` for all `c` (`Σ_i a_i b_i^c=0`, `Σ_i a_i^7 b_i^c=0`);
* via Frobenius `M_{7r,c}=M_{r,c}^7` and invertibility of `(s^c)_{c=0..5,s∈F7*}`, `M_{7,c}=0` for all `c` implies `Σ_{i:b_i=s}a_i=0` in every `b`-class.

These are genuine strong exact constraints, but the linear relaxation alone does not contradict `a=28` (nullity remains126). The rank-126 coincidence with the histogram count is not used. The Fourier/geometry argument above resolves the remaining nonlinear/realizability content. The exploratory artifacts are kept for audit; `certificate.py` contains the final proof checks and a compressed moment RREF check.

## 7. Reproduction / artifacts

Run:
```
python scratch/a28-moments-round29/certificate.py
```
Artifacts in `scratch/a28-moments-round29`:
* `REPORT.md` (this file)
* `certificate.py`, `certificate.json`, `certificate.out` — final proof finite checks (self-contained; ~60 KB total scratch)
* `moments_linear3.py`, `rref_linear.txt`, `moments_linear3.out` — exploratory full moment linear ideal (`j=1..480`, RREF)
* `fourier_rank_exact.py` — earlier exact-rank sweep; `strip_search.py` — direct strip enumeration cross-check.

No commits, no tracked edits; the pre-existing modified tracked CSVs in `git status` were not touched.
