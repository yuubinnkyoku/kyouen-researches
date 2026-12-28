# K3632 — Two-Step Invariance (TSI) + diagonal parity collapse for all D

**Lane:** 0937z fast lane (second item), 2026-12-28. **Kit:**
`research/experiments/tsi-parity-collapse-1025z-20261228/`. **Log:**
`research/log/2026-12-28-tsi-parity-collapse.md`.

## Result

**TSI (CLAIM, ~620k machine witnesses, sharp boundary):** for every
token multiset X, every R with 2 <= R <= s(X), and every z >= 2:

    H(R, X, z) = H(R-2, X, z-2)

Verified: 467,521 states (s<=20, z<=R+2) + 154,918 states (s<=14,
z<=30, no z bound needed), bad=0. The boundary R <= s(X) is sharp: for
R > s(X) the identity fails (1,861/6,546 boundary states; first
counterexample s=1, X=[1], R=2, z=2). TSI is not an off-diagonal
triviality.

**Corollary (parity collapse, D-universal):** on the deficit-D
diagonal DEFk-D = H(R, X, R-D), R = s-k, TSI chains v_k = v_{k+2}
(valid for all k <= s-D-2, covering the whole range), so for every D
and fixed (s, X) the values H(s-k, X, s-k-D) depend on k only through
k mod 2. Directly verified D=0..20, s<=22 per D, k=1..22, all PASS —
without using any value law. This explains the par/parp parity layer
of ALL published shape laws (S5..S10 x kappa=1..15, 90 instances,
K3627-K3631) as a single mechanism: the alternation is a consequence
of TSI, not 90 independent accidents. Equivalently P(s) = 2 iff
R = s-kappa is odd.

## Proof status

- z >= 3 case: PROVEN given the IH (option sets of (R,X,z) and
  (R-2,X,z-2) coincide: A/B children match by IH since s(Y)=s-1 and
  z, z+1 >= 2; C children match by IH since z-1 >= 2).
- z = 2 case: REDUCED TO LEMMA Z (addendum, same session): the joint
  distribution of (H(R-1,X,1), H(R-2,X,0)) shows only the pairs
  (0,0), (0,2), (1,1), (2,0), i.e. H(R',X,1) XOR H(R'-1,X,0) in {0,2};
  given this, the z=2 case closes automatically by mex structure
  (h1=2 -> c=3 > mex=0; h1=1 -> mex=1 forces 0 in S; h1=0 -> c=1 > 0
  or mex=2 forces 1 in S). Lemma Z verified: 263,641 states (s<=26),
  bad=0. Lemma Z is the single remaining gap; TSI z>=3 + Lemma Z
  ==> TSI proven.
- Base cases R=2, R=3 hand-verified from the move rules.

## Bonus

S10 law (K3631, unchanged) verified at kappa=16..22 (s <= 32, domains
s >= 10+kappa): 165,185 families bad=0 — extends the S10 claim
envelope to kappa=1..22 and confirms the collapse prediction beyond
kappa=15.

## Claim status

CLAIM, not a theorem. Envelopes: TSI s<=20 (z<=R+2) / s<=14 (z<=30);
collapse D=0..20 s<=22; kappa extension 16..22 s<=32. 11x11 empty
board UNKNOWN, untouched. Verdicts NOT consumed; WIN/LOSS adjudication
is the chain owner's exclusive right. check.py / build.py not run
(scheduled task without desktop access).

## NEXT

Prove Lemma Z (H(R,X,1) XOR H(R-1,X,0) in {0,2}); a full TSI proof
upgrades the parity layer of all 90 shape-law instances to
theorem-grade. The mod-3 variant was refuted; the joint TSI+Z
induction is the route.
## UPDATE (1030z lane, 2026-12-28): gap closed by K3633

Lemma Z is PROVEN (K3633, kit research/experiments/lemmaz-proof-1030z-20261228/): the joint distribution is the JD 4-pair THEOREM (h_t, f_t) in {(0,0),(1,1),(2,0),(0,2)}, with h_t = f_t (mod 2) in every pair. TSI is therefore a THEOREM (z = 2 closes by the four JD pairs; z >= 3 by the chain above; bases R = 2, 3 hand-checked), and the diagonal parity collapse plus the par/parp layer of all 90 shape-law instances (K3627-K3631) are theorem-grade. Also proven in K3633: C-parity H(R,X,z) = H(R-1,X,z-1) (mod 2), E0/E1 level parity, in-domain boundedness H <= 2 (all z). Remaining from NEXT: the cross-D meta-table (S5..S10).
