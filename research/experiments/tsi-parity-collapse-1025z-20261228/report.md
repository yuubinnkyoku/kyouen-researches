# K3632 — Two-Step Invariance (TSI) + diagonal parity collapse for all D

**Lane:** 0937z fast lane (second item), 2026-12-28. **Kit:**
`research/experiments/tsi-parity-collapse-1025z-20261228/`. **Log:**
`research/log/2026-12-28-tsi-parity-collapse.md`.

## Main result (CLAIM, machine-verified)

**TSI (Two-Step Invariance).** For every token multiset X, every R with
2 <= R <= s(X) (= sum X), and every z >= 2:

    H(R, X, z) = H(R-2, X, z-2)

Machine-verified: 467,521 states (s<=20, z<=R+2) + 154,918 states
(s<=14, z<=30, i.e. no z upper bound needed), bad=0
(output/tsi_main.txt). The boundary R <= s(X) is SHARP: for R > s(X)
the identity fails (1,861 of 6,546 boundary states; first counterexample
s=1, X=[1], R=2, z=2: H=1 vs H(0,[1],0)=0). TSI is NOT an off-diagonal
triviality.

## Corollary: diagonal parity collapse for ALL D

On the deficit-D diagonal, DEFk-D = H(s-k, X, s-k-D) = H(R, X, R-D)
with R = s-k <= s-1 < s... <= s(X). TSI chains v_k = v_{k+2} (each step
valid iff z = R-D >= 2, i.e. k <= s-D-2, which covers the whole valid
range k = 1..s-D). Therefore:

**For every D and every fixed (s, X), the values H(s-k, X, s-k-D) over
valid k depend on k only through k mod 2.**

This is the weak form of shape universality, D-universal. It explains
the parity layer (P = par(s) for kappa odd / parp(s) for kappa even,
equivalently P(s) = 2 iff R = s-kappa odd) observed in ALL published
shape laws (S5..S10 x kappa=1..15, 90 instances, K3627-K3631): the
alternation is a consequence of TSI, not 90 independent accidents.

Directly verified without any law: D=0..20, s<=22 per D, kappa=1..22
(per-family odd-values equal, even-values equal), all PASS
(output/parity_collapse_d0_20.txt).

## Proof status

- **z >= 3 case: PROVEN (given the IH).** The option sets of (R,X,z)
  and (R-2,X,z-2) coincide: A-children H(R-1,Y,z) = H(R-3,Y,z-2) and
  B-children H(R-1,Y,z+1) = H(R-3,Y,z-1) by the induction hypothesis
  (R-1 <= s(Y) = s-1 iff R <= s; z, z+1 >= 2), and C-children
  1^H(R-1,X,z-1) = 1^H(R-3,X,z-3) by IH (z-1 >= 2). Equal option sets
  give equal mex.
- **z = 2 case: REDUCED TO LEMMA Z (addendum, same session).**
  (R,X,2) has the extra C-child c = 1^H(R-1,X,1); (R-2,X,0) has no
  C-child; A/B children coincide by IH. TSI at z=2 holds iff
  mex(S u {c}) = mex(S), S = A/B options of (R-2,X,0),
  mex(S) = H(R-2,X,0) =: g. The joint distribution of
  (h1, g) = (H(R-1,X,1), H(R-2,X,0)) shows ONLY the pairs
  (0,0), (0,2), (1,1), (2,0) — equivalently:

  **Lemma Z: H(R',X,1) XOR H(R'-1,X,0) in {0, 2} for 1 <= R' <= s(X).**

  Given Lemma Z, the z=2 case closes automatically: h1=2 -> g=0,
  c=3 > mex=0; h1=1 -> g=1, mex=1 forces 0 in S, c=0 in S; h1=0 ->
  g in {0,2}, c=1 > mex=0 resp. mex=2 forces 1 in S. Machine support:
  Lemma Z verified at s<=20 (46,014 states) and s<=26 (263,641
  states), only the 4 pairs, bad=0 (z2gap.py,
  output/z2gap_reduction.txt); the earlier disjunctive condition
  verified 9,447/9,447 (z2case.py, output/z2case.txt).
- Base cases R=2 (H(2,X,z)=0=H(0,X,z-2), z>=2) and R=3
  (H(3,X,2)=1=H(1,X,0), H(3,X,z)=2=H(1,X,z-2) for z>=3) verified by
  hand from the move rules (H(1,Y,w)=2 for w>=1, 1 for w=0, Y nonempty).

So the proof structure is now: TSI z>=3 (proven by induction) +
Lemma Z (CLAIM, 263,641 witnesses) ==> TSI fully proven. The single
remaining gap is Lemma Z. Even unproven, TSI is a CLAIM with ~620k
machine witnesses and a sharp boundary.

## Bonus: S10 law kappa extension 16..22

The K3631 S10 shape law (unchanged, P = par/parp by kappa parity)
verified at kappa=16..22 (domains s >= 10+kappa, s<=32): 165,185
families, bad=0 (output/kappa16_22.txt, run with the K3631 kit's
xcheck.py). Consistent with the collapse prediction; extends the S10
claim envelope to kappa=1..22 (s<=30 for kappa<=15; s<=32 for 16..22).

## Claim status

CLAIM, not a theorem. TSI envelope: s(X)<=20 (z<=R+2) and s(X)<=14
(z<=30); parity-collapse envelope D=0..20, s<=22; kappa-extension
envelope kappa=16..22, s<=32. No statement is universal over all s.
11x11 empty board UNKNOWN, untouched. Verdicts NOT consumed; WIN/LOSS
adjudication is the chain owner's exclusive right. check.py / build.py
not run (scheduled task without desktop access).

## Files

- engine.js — pinned engine (git-blob 563e361f; JS reference)
- tsi.py — TSI test + R>s boundary demonstration
- parity_collapse.py — D-general diagonal parity-collapse test
- z2case.py — z=2 boundary-case condition analysis
- z2gap.py — Lemma Z joint-distribution verification + reduction note
- report.md, MANIFEST-sha256, output/ (5 output files)

## Reproduce

```
python3 tsi.py 20 diag; python3 tsi.py 14 flat
python3 parity_collapse.py 0 12 22; python3 parity_collapse.py 13 20 22
python3 z2case.py 16
# kappa extension (needs the K3631 kit's xcheck.py):
python3 xcheck.py 16 22 32
```

## NEXT

- Prove Lemma Z: H(R,X,1) XOR H(R-1,X,0) in {0,2} (the mod-3
  conjecture H(R,X,1)+1 = H(R-1,X,2) was REFUTED, 9,509 bad at
  s<=18; Lemma Z is the surviving clean statement). A joint
  induction TSI + Lemma Z is the natural route: Z at R involves
  H(R-1,Y,1) (Z at R-1 on children) and H(R-1,Y,2) = H(R-3,Y,0)
  (TSI z=2 at R-1).
- TSI upgrades the parity layer of S5..S10 from CLAIM to
  THEOREM-modulo-TSI; a full proof would make all 90 law instances'
  P-layer theorem-grade.
- Off-diagonal structure: H(R,X,z) for fixed R as z varies (z=0,1
  anomalies: H(2,X,0)=0, H(2,X,1)=1, H(2,X,z>=2)=0) may expose the
  z=1 mechanism needed for the gap.
