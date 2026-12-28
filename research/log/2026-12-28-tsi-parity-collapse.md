# 2026-12-28 (0937z fast lane, item 2) — TSI + parity collapse (K3632)

## Session context

Same session as K3631 (D10 shape universality). After publishing
K3631, continued with the NEXT candidate "proof attempts for the
parity layer" — and found the mechanism.

## Discovery narrative

1. Extended the S10 law to kappa=16..22 (s<=32): all bad=0. The
   parity collapse continues past kappa=15.
2. Reframed the parity layer: P(s) = 2 iff R = s-kappa is odd
   (algebraic re-reading of par/parp by kappa parity).
3. Tested the weak form (parity collapse) directly for D=0..12,
   s<=22, kappa=1..22: ALL PASS — no value law needed. D-general.
4. Asked whether the collapse comes from an off-diagonal identity:
   H(R,X,z) = H(R-2,X,z-2) fails in general (14,244 violations at
   R > s) but holds for ALL tested states with R <= s(X), z >= 2:
   467,521 + 154,918 states bad=0. This is TSI, and its boundary
   R <= s(X) is sharp (first counterexample s=1 X=[1] R=2 z=2).
5. Proof analysis: z >= 3 case closes by induction (option sets
   coincide); the z = 2 case reduces to "c = 1^H(R-1,X,1) lies in S
   or exceeds mex(S)" (S = A/B options of (R-2,X,0)); machine-verified
   9,447/9,447, split c-in-S 6,479 / c>mex 2,968 / c==mex 0.
   One identified lemma remains for a full proof.

## K3632 content

1. TSI statement + ~620k witnesses + sharp boundary (tsi.py,
   output/tsi_main.txt).
2. Parity collapse D=0..20 (parity_collapse.py,
   output/parity_collapse_d0_20.txt) — explains the P-layer of all
   90 published shape-law instances as one mechanism.
3. z=2 case analysis (z2case.py, output/z2case.txt).
4. S10 kappa extension 16..22 (output/kappa16_22.txt, run with the
   K3631 kit's xcheck.py): 165,185 families bad=0.

## Operational notes

- Kit: research/experiments/tsi-parity-collapse-1025z-20261228/
  (engine.js, tsi.py, parity_collapse.py, z2case.py, report.md,
  MANIFEST-sha256, output/ 4 files).
- Collision check before push: latest main 8796746a (K3630 3/4,
  10:07Z); K3631 (this lane) landed 10:04Z; K3632 free.
- Python raw engine used throughout (memory-cheap; the JS engine is
  the pinned reference, byte-exact in kit).
- CLAIM status throughout; 11x11 UNKNOWN untouched; verdicts not
  consumed; adjudication is the chain owner's exclusive right;
  check.py/build.py not run (scheduled task without desktop access).

## NEXT candidates (not started here)

- z=2 gap: prove c in S or c > mex(S) (the 6,479/2,968 split suggests
  two mechanisms; H(R,X,1) values 2,1,2,0,... at R=1..4 are the
  handle; a mod-3 pattern H(R,X,1)+1 = H(R-1,X,2) (mod 3) was
  observed on small data and is worth systematic testing).
- Full TSI proof would make the parity layer of S5..S10 (90
  instances) theorem-grade.
- Off-diagonal z=0/1 structure (H(2,X,0)=0, H(2,X,1)=1,
  H(2,X,z>=2)=0) as the z=1 mechanism.

## Addendum (same session, ~10:40Z): z=2 gap reduced to Lemma Z

- Joint distribution of (h1, g) = (H(R-1,X,1), H(R-2,X,0)) in the z=2
  case: ONLY (0,0), (0,2), (1,1), (2,0) occur — Lemma Z:
  H(R',X,1) XOR H(R'-1,X,0) in {0,2} for 1 <= R' <= s(X).
- Given Lemma Z, the z=2 case closes automatically (mex structure);
  TSI z>=3 (proven) + Lemma Z ==> TSI proven. Single remaining gap.
- Lemma Z verified: s<=20 (46,014 states) and s<=26 (263,641 states),
  bad=0 (z2gap.py, output/z2gap_reduction.txt).
- The mod-3 conjecture H(R,X,1)+1 = H(R-1,X,2) (mod 3) was REFUTED
  (9,509 bad at s<=18) — small-sample coincidence.
- Boundedness observation: max H = 2 over s<=18, R<=s, z<=25 and
  s<=14, R<=s+5, z<=17 sweeps (H in {0,1,2} everywhere tested,
  including R > s).
- Kit addendum: + z2gap.py, + output/z2gap_reduction.txt; report.md
  and item proof-status sections updated.
