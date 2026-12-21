# claim: 1055z e17 closed form (K2776 next-task 1)

- status: CLOSED (2026-12-21 1055z session; published ~1200z)
- session: fast lane 1105z continuation (after K2776 e16 publication)
- target: seventeenth-order crossing constant e17 via the j^-17
  coefficient comparison (new letter Z(c) at position 17, degree-17
  poly in b), per the K2776 next-task-1 survival prediction:
  Z(c0), Y'd1 first-alive (Y deg 16), X''d1^2/2, W3rd d1^3/6,
  V4th d1^4/24, U5th d1^5/120, T6th d1^6/720, S7th d1^7/5040
  (S deg 10, r <= min(10,7) = 7), R8th d1^8/40320 first-alive
  (R deg 9, r <= min(9,8) = 8), Q8th d1^7 d2 * 8/40320 (second
  appearance of Q8th, d-multiset (1^7,2)), P8th = 0 identically
  continues, N7th = 0 identically continues
- observation target: e17 ~ -7873.96 (K2776 prec130 e17_j 3-point
  flat at j = 1e6/3e6/1e7; prec62/prec130 residual previews both
  unusable at order 17, so the j^-17 equation route is the only
  channel)

## RESULT (CLOSED)

- **e17 = -7873.9603652101009731537661135035012597510139512746425...**
  [PROVED-level derivation, prec130 ~120 digits]. Matches the
  K2776 recorded observation -7873.96 to 3.65e-4.
- K2776 survival predictions ALL hit: Z(c0) = +175.95778...,
  Y'(c0) = -255.72393..., X''(c0) = +274.49688..., W3rd = -190.65071...,
  V4th = +49.30272..., U5th = +42.77978..., T6th = -44.13210...,
  S7th = +13.96535..., R8th = -1.20854... first-alive;
  Q8th second appearance (d-multiset (1^7,2), constant reused);
  P8th = 0, N7th = 0 identically continue.
- Survival table: H:8 K:24 L:39 M:47 N:44 P:38 Q:29 R:22 S:15 T:11
  U:7 V:5 W:3 X:2 Y:1 Z:1 = 296 rest-side terms + G'd16 = 297 = p(17).
- 9 verifications ALL PASS (two-path, regression K2764..K2776,
  residuals R6..R18, Newton cross-kit agreement with e16 kit,
  dbg_a17 float64 worst 9.098e-16, dbg_eq17 prec130
  Richardson(1e6,1e7) 7.7e-7 + route (b) 1.19e-58 + K2776
  cross-validation 26 constants, determinism byte-exact,
  dbg_dform17 2342-token wall).
- Byproducts: e18 ~ +16197.6 [COMPUTED, e18_j 3-point flat j<=3e6
  AND drift-law extrapolation +16196 agree to 0.01%]; ratio
  e17/e16 = -2.045939 confirmed; noise-window law 3rd quantitative
  confirmation (Richardson (1e6,1e7) flips truncation-limited ->
  noise-limited at order 17, (3e6,3e7) pure garbage); C ~ -2070
  sign flip in rest(j) = G'e17 + C/j.
- K item: K2777 (research/knowledge/items/K2777-e17seventeenth-closed.md)
- kit: research/experiments/e17seventeenth-1055z-20261221/
  (13 files, machine-generated equation policy per K2773..K2776,
  wall (a) n=16 exact reproduction, route (b) per-letter Decimal
  convolution, dbg_dform token wall, determinism)

## non-goals (unchanged)

- 11x11 board search, heavy root proofs (long lane)
- Lean formalization (disclosed as not implemented)
