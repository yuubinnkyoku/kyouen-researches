# claim: 1011z e14 closed form (K2773 next-task 1)

- status: CLOSED (2026-12-21 1011z session, K2774 item published)
- session: fast lane 0905z continuation (after K2773 e13 publication)
- kit: `research/experiments/e14fourteenth-1011z-20261221/` (published,
  11 files, git blob SHA fetch-back verified byte-exact)
- K item: K2774-e14fourteenth-closed (CLOSED)

## result

**e14 = +937.2950458409538196438349580760609509485987472590902300791060993
905405840165706664866172608184828138355961299402672197545229985457…**
[PROVED-level derivation, prec130 ~120 digits]

- fourteenth-order expansion, new letter W(c) at position 14 (degree-14
  poly in b), j^-14 coefficient comparison; W(c0) constant term
- survival table (rest side): H:7 K:16 L:23 M:23 N:20 P:15 Q:11 R:7 S:5
  T:3 U:2 V:1 W:1 = 134 terms; machine-generated equation and display
  formula (no hand transcription anywhere)
- survival per K2773 prediction: ALL confirmed (W(c0), V'd1 first-alive
  (V deg 13), U''d1^2/2, T3rd d1^3/6, S4th d1^4/24, R5th d1^5/120,
  Q6th d1^6/720 first-alive (Q deg 8)); **P7th d1^7/5040 first-alive
  (P deg 7): the first order at which P's TOP derivative survives**
  (r <= min(7, 14-7) = 7); **N7th = 0 identically continues** (N is
  degree 6)
- observation target e14 ~ +937.295 (K2773 prec130 2-point flat,
  Richardson +937.295011) matched to 4.58e-5 (within the O(1/j^2)
  residual of the Richardson estimate)
- byproducts: **e15 ~ -1892.667** [COMPUTED, prec130 2-point flat
  (-1892.6666/-1892.6669)], **successive ratio drift past -2
  continues**: -1.9634(e12/e11), -1.9848(e13/e12), -2.0032(e14/e13),
  -2.0194(e15/e14); differences shrink (0.0214->0.0184->0.0162,
  ~x0.87/step) while moving away from -2 (t = -1/2 singularity
  interpretation must include finite-n overshoot; observation +
  provisional interpretation, unproven), Newton e14_j deviation =
  e15/j quantitatively (-1.89e-4 @ 1e7, 1/j proportional at 2 points),
  R14(c0) = -54.48305 ~= W(c0) = -54.49839 with **R14 = W + X/j
  quantitatively confirmed** (0.0153 ~= 153.4/1e4), R15(c0) = +153.372
  previews the position-15 letter X(c0) (two independent estimates
  agree to 2e-4 relative)

## scope (executed as planned)

- two-path G..W agreement (worst W reldiff 1.1e-59), regression 61
  items (K2764..K2772 + 8 K2773 constants, prefix PASS)
- dbg_a14 float64 series checker: worst 6.266e-16 (a14/b14/w14/W_poly
  re-synthesis, order-13 regression also PASS)
- dbg_eq14: prec130 rest method (d truncated k=12, rest = j^14(T_lo-1),
  Richardson(1e7,1e8) = +937.2950458409 matching the closed form to
  12 digits) + Newton e14_j end-to-end (deviation = e15/j, 1/j
  proportional at 2 points; j=1e9 point excluded: j^13 amplification)
  + **route (b) per-letter Decimal convolution** (ordered-tuple d-array
  with 1/r! Taylor convention, partition-table-free; sum C_p =
  G'*e14 = -69.7308040797, |diff| 5.88e-61) + K2773 cross-validation
  (19 constants prefix, e14 obs 4.58e-5, e13 published 1.27e-51) +
  prec62 residual table extended to E14 (+2.3e-55, ~x2.6/order noise
  amplification law continues) + determinism byte-exact
- **PROOF.md transcription wall (new this session)**: the d-notation
  D-form published in PROOF.md was machine-reverse-converted and
  verified to match the generated E14 expression as an exact token
  sequence (1025 tokens). The published equation is provably
  identical to the machine-generated one.

## methodological note (K2773 machine-generation approach reapplied)

The E14 equation (134 terms) and the verifier display formula were
machine-generated from the multiset table by build_e14.py, with wall
(a) (n=13 exact reproduction of the published E13 D-form, random
Fraction values, 2 rounds) passing on the first attempt. This is the
second consecutive session with zero transcription bugs. Composition
table: n=14 is not prime, so the new named power polynomials are
p7_2, p2_7, p1_14 (three, vs only p1_13 for prime 13); selftest
fingerprints 1/14! = 1/87178291200, (7,7) -> 1/2, (2^7) -> 1/5040,
(1^3,2^3) -> 1/36.

## non-goals (unchanged)

- 11x11 board search, heavy root proofs (long lane)
- Lean formalization (disclosed as not implemented)
