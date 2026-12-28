# K3631 — D10 shape universality kappa=1..15 (V28 S10)

**Lane:** 0937z fast lane, 2026-12-28. **Kit:**
`research/experiments/shape-univ-d10-k1-15-1005z-20261228/`. **Log:**
`research/log/2026-12-28-shape-univ-d10.md`.

## Result

The parametric shape law S10 (D10) reproduces the pinned engine
(sha256 865b2f71..., git-blob 563e361f) exactly at DEFk-D10 =
H(s-k, X, s-k-10) for **kappa=1..15** (envelope s<=30 per kappa),
with only the parity layer alternating (P = par(s) for kappa odd,
parp(s) for kappa even). **397,624 families, bad=0.** This closes the
D5..D10 x kappa=1..15 shape-universality grid (90 law instances)
begun in K3627/K3628/K3629, and fulfils K3629's NEXT.

- Boundary exceptions concentrate at s=11 (kappa=1 only in-domain)
  and s=12 (kappa<=2), extending the s = kappa+D pattern of
  K3628/K3629. All are narrow single families or pattern classes
  (mu3n1 R=[4,4]/[5,4]; mu3R R=[5]&n3=2; mu2 j=1 R=[5,4]; mu4
  [4,4,4]).
- The mu2 r in {0,1,2} table is D10-specific in complexity: parametric
  exception families (R=[3,3], R=[4], R=[4,3], R=[3,3,3], R=[5]) that
  persist for all s, plus sig/mn conditions, unlike the
  tightness-driven S8/S9 mu2 splits. Derived mechanically from
  kappa=1,2,3 engine values (0 conflicts; raw tables preserved in the
  kit for the planned cross-D meta-table).

## New full-class laws first published here

- **DEF4-D10 .. DEF15-D10 (12 laws).** No prior publication found (no
  DEF4/5-D10 kit or commit, no shape-univ-d10 kit; commit-message
  search 2026-12-28).
- Re-derives DEF1-D10 (K3593), DEF2-D10 (K3599), DEF3-D10 (K3605),
  envelope extended to s<=30.

## Verification layers

1. Pinned engine; bridged DEF1/2/3-D10 law texts re-verified
   (sanity3.js, bad=0).
2. Full census kappa=1..15 s<=30: 397,624 families bad=0 (JS, chunked).
3. **Independent Python xcheck over the FULL envelope**: raw mex
   recursion re-implemented from the game definition (no empty-fiber
   shortcut), law hand-ported; kappa=1..15 s<=30, 397,624 families
   bad=0. A complete second implementation, not a sample.
4. Far-OOS probes: s=31..32 all kappa=1..15, s=33..34 kappa=1..3, all
   bad=0 (OOS evidence only, outside the claim envelope).
5. Falsifiability: 21 branch tampers, every one bad>0 immediately
   (kappa=1..5, s<=22); no tamper value-equivalent in-domain.

## Claim status

CLAIM, not a theorem. Envelope kappa=1..15, s<=30 per kappa. 11x11
empty board UNKNOWN, untouched. Verdicts NOT consumed; WIN/LOSS
adjudication is the chain owner's exclusive right. check.py /
build.py not run (scheduled task without desktop access).

## NEXT

Cross-D meta-table of S5..S10 skeletons (mu2 D-dependence dataset in
this kit); D11 needs DEF1..3-D11 parents first; proof attempts for the
parity layer and the r>=5 uniform tail from the engine recursion.
