# claim: 1105z e16 closed form (K2775 next-task 1)

- status: CLOSED (2026-12-21 1105z session, K2776 item published)
- session: fast lane 1011z continuation (after K2775 e15 publication)
- kit: `research/experiments/e16sixteenth-1105z-20261221/` (published,
  13 files, git blob SHA fetch-back verified byte-exact)
- K item: K2776-e16sixteenth-closed (CLOSED)

## result

**e16 = +3848.5800362478504184376431867164103738407762859447173935618
305817409088306060909315414402554136525915906287745122182305953652204
79…** [PROVED-level derivation, prec130 ~120 digits]

- sixteenth-order expansion, new letter Y(c) at position 16 (degree-16
  poly in b), j^-16 coefficient comparison; Y(c0) constant term
- survival table (rest side): H:8 K:21 L:34 M:37 N:35 P:28 Q:22 R:15
  S:11 T:7 U:5 V:3 W:2 X:1 Y:1 = 230 terms (+ G'd15 = 231 = p(16));
  machine-generated equation and display formula (no hand
  transcription anywhere)
- survival per K2775 prediction: ALL confirmed (Y(c0), X'd1
  first-alive (X deg 15), W''d1^2/2, V3rd d1^3/6, U4th d1^4/24,
  T5th d1^5/120, S6th d1^6/720 first-alive (S deg 10), R7th d1^7/5040
  first-alive (R deg 9)); **Q8th d1^8/40320 first-alive (Q deg 8):
  r <= min(8, 8) = 8 exactly allows Q's TOP derivative — the LAST
  order that ever carries a new Q derivative**; P8th = 0 identically
  continues (P deg 7), N7th = 0 identically continues (N deg 6)
- observation target e16 ~ +3848.58 (K2775 prec130 4-point flat)
  matched to 3.6e-5; dbg_eq16 prec130 rest method Richardson
  (1e6,1e7) = +3848.5800362442 (3.6e-9, truncation-limited) and
  (3e6,3e7) = +3848.5800395120 (3.3e-6, noise-limited) match the
  closed form to 6-10 digits; rest(j) = G'e16 + C/j with C ~ +1.008
  consistent over j = 1e6..3e7
- **noise-window order structure (new methodological finding)**:
  noise(T-1) ~ 7.2e-59 (prec62) / 7.2e-127 (prec130) is
  order-independent (the same noise field the K2774 X(c0) incident
  measured). At order 15 the Richardson(3e6,3e7) rest pair was
  truncation-limited (2e-10); at order 16 the same pair is
  noise-limited (predicted 3.9e-6, observed 3.26e-6, gate 2e-5).
  The j=1e8 rest point was a noise edge (~5e-6) at order 15 but is
  pure garbage at order 16 (noise ~72 vs |rest| ~286, observed
  -337.16). Newton e16_j clean window is j <= 3e7 and the e17_j
  window is 10x narrower at j <= 1e7. **General law: the direct
  estimation window of e_n narrows by one power of j per order**
  (consequence of the tolerance j-amplification rule; the K2773
  j^13 lesson generalized). R17@1e4 = +7.215e9 matches the noise law
  7.2e-59 * 1e68 quantitatively, confirming the prec62
  residual-preview channel closure at n = 16 as K2775 predicted
  (recurring garbage mantissa "7.214e" signs the noise field again)
- byproducts: **e17 ~ -7873.96** [COMPUTED, prec130 e17_j 3-point
  flat at j = 1e6/3e6/1e7 (-7873.9442/-7873.9550/-7873.9587); the
  3e7 point is marginal (deviation +88); monotone decreasing so
  e18 > 0], **successive ratio drift past -2 continues**:
  -2.0032(e14/e13), -2.0193(e15/e14), -2.0334(e16/e15), -2.0459
  (e17/e16, provisional); differences -0.0184 -> -0.0161 ->
  -0.0141 -> -0.0125 (~x0.87/step for 4 consecutive steps) while
  moving away from -2 (observation + provisional interpretation,
  unproven), Newton e16_j deviation = e17/j quantitatively
  (-7.87e-4 @ 1e7 = -7874/1e7), prec62 residual table extended to
  E16 (+1.33e-54, ~x2.4/order noise amplification law continues)

## scope (executed as planned)

- two-path G..Y agreement (worst Y reldiff 2.8e-59), regression 97
  items (K2764..K2775 all published constants incl. the 9 new K2775
  constants, prefix PASS)
- dbg_a16 float64 series checker: worst 7.623e-15 (a16/b16/w16/Y_poly
  re-synthesis, order-15 regression also PASS)
- dbg_eq16: prec130 rest method (d truncated k=14, rest = j^16
  (T_lo-1), Richardson(1e6,1e7) truncation-limited and (3e6,3e7)
  noise-limited, both matching the closed form to 6-10 digits; the
  j=1e8 rest point is pure garbage at order 16 and excluded) +
  Newton e16_j end-to-end (deviation = e17/j) + e17_j 3-point flat
  (j <= 1e7 only) + route (b) per-letter Decimal convolution
  (ordered-tuple d-array with 1/r! Taylor convention,
  partition-table-free; sum C_p = G'*e16 = -286.3181467602, |diff|
  2.36e-58) + K2775 cross-validation (22 constants prefix, e16 obs
  3.6e-5, e15 published 9.7e-50) + prec62 residual table extended to
  E16 + determinism byte-exact
- **PROOF.md transcription wall (dbg_dform16.py)**: the d-notation
  D-form published in PROOF.md was machine reverse-converted and
  verified to match the generated E16 expression as an exact token
  sequence (1772 tokens). The PROOF.md D-form block was injected
  mechanically from the generator output (byte-identity asserted).
  Section 1 group texts are also cut mechanically from the D-form.
  Third consecutive session with the permanent verifier shipped.

## methodological note (K2773..K2775 machine-generation approach reapplied)

The E16 equation (230 terms) and the verifier display formula were
machine-generated from the multiset table by build_e16.py, with wall
(a) (n=15 exact reproduction of the published E15 D-form, random
Fraction values, 2 rounds) passing. Fourth consecutive session with
zero transcription bugs. Composition table: n=16 = 2^4 is a prime
power, so the new named power polynomials are p1_16, p2_8, p4_4,
p8_2 (four) plus the monomial p16 (uniform splits 16 = 2x8 = 4x4 =
8x8); selftest fingerprints 1/16! = 1/20922789888000, (2^8) ->
1/8!, (8,8) -> 1/2, (4^4) -> 1/24, sign_cos(16) = +1, sign_sin(15)
= -1.

## non-goals (unchanged)

- 11x11 board search, heavy root proofs (long lane)
- Lean formalization (disclosed as not implemented)
