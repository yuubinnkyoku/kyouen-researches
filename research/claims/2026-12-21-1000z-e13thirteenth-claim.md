# claim: 1000z e13 closed form (K2772 next-task 1)

- status: CLOSED (2026-12-21 1000z session, K2773 item published)
- session: fast lane 0905z continuation (after K2772 e12 publication)
- kit: `research/experiments/e13thirteenth-1000z-20261221/` (published,
  11 files, git blob SHA fetch-back verified byte-exact)
- K item: K2773-e13thirteenth-closed (CLOSED)

## result

**e13 = -467.8943983748430931686658966683191189999502812586662412700296955
3553354594634699134550234069824536859916780692658786438476257645695…**
[PROVED-level derivation, prec130 ~120 digits]

- thirteenth-order expansion, new letter V(c) at position 13 (degree-13
  poly in b), j^-13 coefficient comparison; V(c0) constant term
- survival table (rest side): H:6 K:14 L:18 M:18 N:14 P:11 Q:7 R:5 S:3
  T:2 U:1 V:1 = 100 terms; machine-generated equation and display
  formula (no hand transcription anywhere)
- survival per K2772 prediction: ALL confirmed (V(c0), U'd1, T''d1^2/2,
  S3rd d1^3/6, R4th d1^4/24, Q5th d1^5/120 first-alive (Q deg 8),
  P6th d1^6/720 first-alive (P deg 7)); **N7th = 0 identically** (N is
  degree 6; degree rule r <= min(pos, 13-pos) kills r=7 at pos=6:
  first predicted vanishing, now structurally confirmed)
- observation target e13 ~ -467.894 (K2772 prec130 3-point flat)
  matched to 3.98e-4 (within observation rounding)
- byproducts: **e14 ~ +937.295** [COMPUTED, prec130 2-point flat
  (j=1e9 point excluded: j^12 amplification of Newton tolerance)],
  **successive ratio e_{n+1}/e_n crossed -2** (e14/e13 = -2.0032;
  structural interpretation: dominant singularity of the 1/j series at
  t = -1/2, i.e. j = -2 where (j+2)u = 0; observation + interpretation,
  unproven), R13(c0) = +36.23 ~= V(c0) = 36.2365 (structural law
  quantitatively confirmed), R14(c0) = -54.48 previews W(c0),
  R13 = V + W/j quantitatively (0.0054 ~= 54.5/1e4)

## scope (executed as planned)

- two-path G..V agreement (worst V reldiff 3.0e-60), regression 53 items
  (K2764..K2771 + 8 K2772 constants, prefix PASS)
- dbg_a13 float64 series checker: worst 1.523e-15 (a13/b13/w13/V_poly
  re-synthesis, order-12 regression also PASS)
- dbg_eq13: prec130 rest method (d truncated k=11, rest = j^13(T_lo-1),
  Richardson(1e7,1e8) = -467.8943983748 matching the closed form to
  12 digits) + Newton e13_j end-to-end (deviation = e14/j, 1/j
  proportional at 3 points) + **route (b) per-letter Decimal
  convolution** (ordered-tuple d-array with 1/r! Taylor convention,
  partition-table-free; sum C_p = G'*e13 = +34.8093727454, |diff|
  2.73e-59) + K2772 cross-validation (17 constants prefix, e13 obs
  3.98e-4, e12 published 2.6e-51) + determinism byte-exact

## methodological advance (core value of this item)

After K2771 (display-formula sign bug) and K2772 (D-form half bug in
both routes), the E13 equation (100 terms) and the verifier display
formula were **machine-generated from the multiset table** by
build_e13.py, removing hand transcription entirely. Generator
correctness is guaranteed by two walls:

- **wall (a)**: the same generator run at n=12 must reproduce the
  published E12 D-form exactly (random Fraction values, 2 rounds,
  bit-exact). This wall worked live and caught 3 test-side bugs
  (random value into half term, Gp=0 division, set iteration order
  nondeterminism).
- **route (b)**: per-letter contributions recomputed independently via
  Decimal convolution of the d array (no partition table), agreeing
  with the D-form to 2.73e-59. Note: the convolution must carry /r!
  (d-multiset coefficient = perm/r! correspondence).

No transcription bug occurred this session (first time since e10).

## non-goals (unchanged)

- 11x11 board search, heavy root proofs (long lane)
- Lean formalization (disclosed as not implemented)
