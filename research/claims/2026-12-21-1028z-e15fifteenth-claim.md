# claim: 1028z e15 closed form (K2774 next-task 1)

- status: CLOSED (2026-12-21 1028z session, K2775 item published)
- session: fast lane 1011z continuation (after K2774 e14 publication)
- kit: `research/experiments/e15fifteenth-1028z-20261221/` (published,
  13 files, git blob SHA fetch-back verified byte-exact)
- K item: K2775-e15fifteenth-closed (CLOSED)

## result

**e15 = -1892.6669678060564502447955897048963883372200611341461969882925
63997086711090467011085504377190050596814028157914661582714287953180…**
[PROVED-level derivation, prec130 ~120 digits]

- fifteenth-order expansion, new letter X(c) at position 15 (degree-15
  poly in b), j^-15 coefficient comparison; X(c0) constant term
- survival table (rest side): H:7 K:19 L:27 M:30 N:26 P:21 Q:15 R:11
  S:7 T:5 U:3 V:2 W:1 X:1 = 175 terms (+ G'd14 = 176 = p(15));
  machine-generated equation and display formula (no hand
  transcription anywhere)
- survival per K2774 prediction: ALL confirmed (X(c0), W'd1
  first-alive (W deg 14), V''d1^2/2, U3rd d1^3/6, T4th d1^4/24,
  S5th d1^5/120, R6th d1^6/720 first-alive (R deg 9)); **Q7th
  d1^7/5040 first-alive (Q deg 8): the first order at which Q's TOP
  derivative survives** (r <= min(8, 7) = 7); **P8th = 0 identically
  is a NEW vanishing** (P deg 7, r <= min(7, 8) = 7), N7th = 0
  identically continues (N deg 6)
- observation target e15 ~ -1892.667 (K2774 prec130 2-point flat)
  matched to 3.2e-5; dbg_eq15 prec130 rest method Richardson
  (1e6,1e7)/(3e6,3e7) match the closed form to 9-10 digits
- **K2774 X(c0) ~ +153.4 preview CORRECTED**: the closed form gives
  X(c0) = +81.22609630979419248542805815540… The two "independent"
  estimates (R15(c0) = +153.372 and the R14 = W + X/j excess) derive
  from the SAME prec62 tLoX evaluation at j=1e4, so their noise is
  perfectly correlated: excess14*j = +72.153 and excess15 = +72.146
  agree to 1e-4 relative (= the same noise field rescaled;
  noise(T-1) ~ 7.2e-59, R15 noise = 7.2e-59 * 1e60 = 72). The
  recurring garbage mantissa "7.214e" is the noise-field signature.
  General lesson: two routes derived from one numerical evaluation
  are NOT independent; residual-preview "quantitative agreement" can
  be a correlated-noise false positive. e15 itself is unaffected
  (independent prec130 newton_crossing observation agrees to 3.2e-5)
- **prec62 residual-preview channel closes at n = 15**: R16@1e4 =
  +7.2e5 is pure noise (7.2e-59 * j^16 quantitative match). No
  next-letter preview from prec62 residuals for n >= 16; use the e16
  closed form only
- byproducts: **e16 ~ +3848.58** [COMPUTED, prec130 e16_j 4-point
  flat at j = 1e6/3e6/1e7/3e7 (3848.5722/3848.5774/3848.5792/
  3848.5798); the j=1e8 point (+4532.54) is Newton-tolerance j^14
  amplification garbage, excluded], **successive ratio drift past -2
  continues**: -2.0032(e14/e13), -2.0193(e15/e14), -2.0334(e16/e15,
  provisional); differences shrink (-0.0184 -> -0.0161 -> -0.0141,
  ~x0.87/step) while moving away from -2 (observation + provisional
  interpretation, unproven), Newton e15_j deviation = e16/j
  quantitatively (+3.85e-4 @ 1e7), prec62 residual table extended
  to E15 (-5.59e-55, ~x2.6/order noise amplification law continues)

## scope (executed as planned)

- two-path G..X agreement (worst X reldiff 9.2e-59), regression 88
  items (K2764..K2774 all published constants, prefix PASS)
- dbg_a15 float64 series checker: worst 8.782e-16 (a15/b15/w15/X_poly
  re-synthesis, order-14 regression also PASS)
- dbg_eq15: prec130 rest method (d truncated k=13, rest = j^15
  (T_lo-1), Richardson(1e6,1e7) and (3e6,3e7) matching the closed
  form to 9-10 digits; the j=1e8 rest point sits at the order-15
  noise edge ~5e-6 and is excluded from gates; j=1e9 is pure
  garbage) + Newton e15_j end-to-end (deviation = e16/j) + e16_j
  4-point flat (j <= 3e7 only) + **route (b) per-letter Decimal
  convolution** (ordered-tuple d-array with 1/r! Taylor convention,
  partition-table-free; sum C_p = G'*e15 = +140.8064516140, |diff|
  2.87e-59) + K2774 cross-validation (28 constants prefix, e15 obs
  3.2e-5, e14 published 7.9e-53) + **X(c0) noise-incident machine
  closure** (excess14*j = excess15 to 1e-4 relative) + prec62
  residual table extended to E15 + determinism byte-exact
- **PROOF.md transcription wall, now permanent (dbg_dform15.py)**:
  the d-notation D-form published in PROOF.md was machine
  reverse-converted and verified to match the generated E15
  expression as an exact token sequence (1308 tokens). The PROOF.md
  D-form block was injected mechanically from the generator output
  (byte-identity asserted). Section 1 group texts are also cut
  mechanically from the D-form. (e14 did this ad hoc; e15 ships the
  verifier in the kit.)

## methodological note (K2773/K2774 machine-generation approach reapplied)

The E15 equation (175 terms) and the verifier display formula were
machine-generated from the multiset table by build_e15.py, with wall
(a) (n=14 exact reproduction of the published E14 D-form, random
Fraction values, 2 rounds) passing on the first attempt. Third
consecutive session with zero transcription bugs. Composition table:
n=15 = 3x5 is neither prime nor a prime power, so the new named power
polynomials are p5_3, p3_5, p1_15 (three, same shape as n=14);
selftest fingerprints 1/15! = 1/1307674368000, (1^13,2) -> 14/14!,
(5,5,5) -> 1/6, (3^5) -> 1/120, (1^3,2^3) -> 1/36.

## non-goals (unchanged)

- 11x11 board search, heavy root proofs (long lane)
- Lean formalization (disclosed as not implemented)
