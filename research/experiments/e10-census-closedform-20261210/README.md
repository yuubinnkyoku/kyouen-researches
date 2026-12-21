# e10: Proposition C (census closed form) + valuation profile + Corollary D2 bound sharpening

Date: 2026-12-10 (UTC). Lane: s11 fast lane. Predecessor: e9 (K2022/K2023).

## What this kit proves / computes

This kit closes e9's next-candidate (c), the structure rule behind the j2
histogram: the entire 117,170-class census has a per-prime closed form
(Proposition C), every decided unit has an exact point-level valuation profile
(Lemmas K'/V/E, Corollaries D2/P2), and the neutral 2-level j2=t turns out to
be unrealizable (Corollary D2), which sharpens the neither-orbit bound
39,390 -> 37,932. Paper proofs are item K2028; the machine census is item
K2029. The pipeline reuses the e9 kit verbatim (S0-S11) plus a pinned,
parsed e9.log, so every e9 cross-check re-runs inside e10.

### Branch equation and T1

Realization points (w, r) of a branch (sign, p, q) satisfy the quartet branch
equation aL*w^2 - pq*r^2 = cL (= -+2C^2) exactly (K1994). Substituting
aL = 9pq +- 2C^2 gives the exact identity

    T1:  pq * s+ * s- = eps * 2C^2 * (w^2 + 1),   s+- = r +- 3w,

so v_p(s+ s-) = v_p(2C^2) + v_p(w^2+1) - v_p(pq) for every prime p. All
profile lemmas below pair T1 with the class contract.

### Lemma K' (2-adic lock, all levels)

Branch with pq odd and 2^t || C (t >= 1), any z-class with j2 = v2(g) in
[0, t]: z is odd (m = 1+2t-2j2 >= 1, D odd), and the class contract
X1 = z*r1 (mod M) reduced mod 2 forces X1 = r1 (mod 2); with
min(v2(X1), v2(r1)) = 0 both are odd, so at EVERY realization point
v2(w) = v2(r) = j2 exactly. (K2022 Lemma K was the special case j2 = t-1.)

### Corollary D2 (neutral 2-level is DEAD; new)

A class with j2 = t has NO realization point. Proof: the lock gives
v2(w) = v2(r) = t, so w = 2^t*w1 with w1 odd, and s+- = 2^t*(r1' +- 3w1)
with both quotients even, so v2(s+ s-) >= 2t+2. But T1 gives
v2(s+ s-) = 1+2t+v2(w^2+1)-v2(pq) = 1+2t (w even => w^2+1 odd, pq odd),
and 1+2t < 2t+2. Contradiction. Asymmetry note: an odd unit at its neutral
level j = k has m = 0, its contract disappears and the level survives; the
2-unit at j2 = t keeps m = 1, and that residual contract kills the level.
6,054 census classes sit at j2 = t; none is realized (0 points, expected 0).

### Lemma K'' + Corollary P2 (exact blocked-side profile, uniform proof)

For a decided 2-unit (j2 in [0, t-1], sigma decided): multiply the contract
by g to aL*w = z*r (mod 2^{1+2t-j2}), divide by 2^{j2} and reduce mod 4
(aL = pq mod 4 since v2(2C^2) >= 3; z = sigma*3pq mod 2^{2t-2j2} with
2t-2j2 >= 2). This gives w1 = sigma*3*r1' (mod 4), hence the blocked side
= 2^{j2}*(r1' + 3w1) = 2^{j2}*10*r1' (mod 2^{j2+2}) with r1' odd, so

    v2(blocked) = j2 + 1  exactly, for every j2 in [0, t-1] (including j2=0);

the covered side follows from T1: j2 >= 1 (w even) -> v2(cov) = 2t-j2
exactly; j2 = 0 (w odd, v2(w^2+1) = 1) -> v2(cov) = 2t+1 exactly.
K2012's Lemma J 2-unit case (blocked < t for j2 <= t-2) and K2022's soft
observation (blocked = t at j2 = t-1) are both corollaries.

### Lemma V (odd-unit lock, l != 3) and Lemma E (blocked-side exact value)

Decided odd unit l^k || C with l != 3 (so v_l(aL) = 0, l does not divide pq):
z is an l-unit (z^2 = D mod l^m, v_l(D) = 0), the contract mod l forces
v_l(w) = v_l(r) = j exactly at every realization point (Lemma V); reducing
the divided contract mod l (aL = 9pq, z = sigma*3pq mod l) gives
r1' = 3*sigma*w1 (mod l), so v_l(blocked) = j exactly and, via T1,
v_l(cov) = 2k - j + v_l(w^2+1) (Lemma E). The 3-unit profile
(v3(w) = j-1 on decided levels j >= 1) is K1996 A' and is only re-checked.

### Proposition C (census closed form)

For every branch, #classes = prod_p S_p where the per-prime level counts
r_p(j) = # z mod p^{V_p - 2j} with z^2 = D are closed forms:

- 2-unit (2^t || C, pq odd): D = (pq)^2 = 1 (mod 8) always, V2 = 1+2t,
  r2(j) = 4 for j <= t-1, r2(t) = 1; S_2 = 4t+1.
- odd unit l != 3 (l^k || C): D = 9P^2 (mod l^{2k}) always, V_l = 2k,
  r_l(j) = 2 for j <= k-1, r_l(k) = 1; S_l = 2k+1.
- 3-unit (e3 = v3(aL) = 2, k >= 2; all 95 branches have e3 = 2 and no
  k = 1 3-unit, computed): D = 9P^2 (mod 3^{2k}), V3 = 2k+2, r3(j) = 6 for
  j <= k-1, r3(k) = 3, r3(k+1) = 1; S_3 = 6k+4.
- core prime p (p^V || aL, p does not divide pq or C): v_p(D) = V,
  r_p(j) = p^{floor((V-2j)/2)}; S_p = geometric sum. The core p = 2 of a
  C-odd branch (pq even, V = 1+v2(aL), v2(D) >= V) is geometric too.

Consequences, all verified: per-unit class marginals are flat on decided
levels (r_p(j) * prod_{p' != p} S_p'); sigma balance n(j,+1) = n(j,-1) =
r_p(j)/2 * others on decided levels (component-wise z_p -> -z_p involution);
the j2 histogram is reproduced in closed form and the level-0 total equals
the soft (j2 = t-1) total, 24,216 (both are 4*prod_{p!=2} S_p per branch);
type closed forms DEAD = r3(0)*prod_{p!=3} S_p, and with decW_i = sum of
decided r_i(j)/2, neutral_i = sum of neutral r_i(j), K_other = prod of core
S_p: PURE0 = K_other*prod(neutral_i), PURE+-1 = sum over nonempty unit sets
S of K_other*prod_{i in S} decW_i * prod_{i not in S} neutral_i, MIXED =
sum over S of (2^{|S|}-2) * (same product) - 475/475 branch x type cells.

### Corollary D2 bound sharpening

DEAD2 (j2 = t) classes cannot realize any orbit, so they leave both live
counts: live classes (bound - DEAD) 79,196 -> 73,142 (all 6,054 DEAD2
classes), and inside hardF'' the 1,458 MIXED cap-hard classes at j2 = t on 44
branches drop out of the neither-orbit bound:

    #neither orbits <= 37,932   (from 39,390; largest per-branch tightenings:
    pos(301729,60817) 5604->5376, pos(2026009,53353) 3378->3216,
    pos(247253,18833) 1392->1264, pos(2062141,205) and pos(471745,99793)
    2242->2144). pos(89,17) is unchanged (Delta 0: its sole odd unit 3^2
    cannot be sigma-mixed alone once the 2-unit is neutral).

## Census results (S12/S13/S14, item K2029)

- S12: product formula 95/95, per-level predictions 1,203/1,203, structure
  checks 95/95 (1,203), marginal cells 1,203, sigma-balance decided cells
  412, type closed forms 475/475, j2 histogram reproduced, level-0 = soft =
  24,216, DEAD2 classes 6,054.
- S13 (all 2,600 census/brute/walked points): 2-unit points 1,336 with
  K' lock 1,336/1,336, P2 exact j2>=1: 792, j2=0 profile 544/544 (blocked
  = 1 on all), Lemma J hard j2=0 instances 448 violations 0, DEAD2 points
  0; odd units: Lemma V locks 1,532, Lemma E blocked exact 1,532, cov
  formula 1,532, 3-unit v3(w) = j-1: 1,276; soft 704/704, hard 632/632 vs
  e9.log.
- S14: Delta 1,458 on 44 branches; global #neither <= 37,932; pos(89,17)
  stays 24; live-class bound 79,196 -> 73,142.

## Epistemic status

Proposition C, Lemmas K'/K''/V/E and Corollaries D2/P2 are proved on paper
(K2028) for all branches satisfying the stated hypotheses; the S_3 level
count r3(j) = 6 additionally assumes k >= 2 (the mod-3 reduction
u = D/9 = (pq)^2 (mod 3) needs 2k-2 >= 1), and e3 = 2 is a scope condition
verified for all 95 branches (no k = 1 3-unit exists among them, computed).
The census numbers, the histogram, and the bounds are finite computations
over the pinned 95-branch universe (K2029). #neither orbits <= 37,932 is a
class-count bound, not a proof of global neither-freedom; realization
decisions stay with the long-term lane. The 11x11 empty board is UNKNOWN
(not consumed); no verdicts consumed; WIN/LOSS rulings stay with the chain
owner.

## Reproduction

```
node --no-warnings scripts/e10_census_closedform.js > output/runN/e10.log
```

Requires the pinned e3/e4/e7/e8/e9 kits in sibling directories (paths
resolved relative to the script; sha256 PIN check aborts on mismatch).
Runtime ~11 s. Deterministic: run1 and run2 logs are byte-identical
(see MANIFEST-sha256.txt). Exit code 0 with `E10_TOTAL_BAD=0` on success;
any parse/replication mismatch or criterion violation increments the bad
counter and exits 1. `scripts/make_e10.py` regenerates
`e10_census_closedform.js` from the pinned e9 script (sha256-verified)
plus two exact-match patches (e9.log pin/parse at the end of S0; S12-S15
appended after S11); `scripts/e9_soft_forcing.js` is the pinned input copy.

## Inputs (sha256 pinned in-script)

- e3 kit: `scripts/branches_110.txt`, `output/run1/{analysis.log,search-1..5.log}`
- e4 kit: `output/run1/e4.log`
- e7 kit: `output/run1/e7.log`
- e8 kit: `output/run1/e8.log`
- e9 kit: `output/run1/e9.log` (soft classes 24,216, j2 histogram, soft/hard
  point counts 704/632, trichotomy 39,390/44,254 parsed and cross-checked)

## Outputs

- `output/run1/e10.log`, `output/run2/e10.log` (byte-identical)
