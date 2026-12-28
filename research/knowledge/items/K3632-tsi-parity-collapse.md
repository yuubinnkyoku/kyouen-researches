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
- z = 2 case: reduced to "c in S or c > mex(S)" with c =
  1^H(R-1,X,1), S = A/B options of (R-2,X,0); machine-verified
  9,447/9,447 (c in S: 6,479; c > mex: 2,968; c == mex: 0). This is
  the single remaining gap.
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

Close the z=2 gap (two visible mechanisms: c in S vs c > mex; the
H(R,X,1) z=1 anomaly is the handle); a full TSI proof upgrades the
parity layer of all 90 shape-law instances to theorem-grade.
