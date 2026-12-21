# claim: 1115z h_hi O(1/j) closed form (K2763 next-task 3 / K2764 next-task 2)

- status: CLOSED (2026-12-21 1115z session; results appended below)
- session: fast lane
- target: closed form of the h_hi-side O(1/j) relative correction constant.
  bandwin-0630z observations: rel_hi*j -> -1.762 (K_lo' even) / -1.381 (odd),
  frac-dependent (-1.461 at frac~0.697, -1.641 at frac->0, -1.390 at
  frac=0.958). Route: second-order expansion of T_hi (G_hi, H_hi polynomials),
  the T_hi crossing constant gamma_hi (x_hi = alpha*j+chi0-gamma_hi/j+...),
  exact-step/margin assembly against the bandwin-0630z 18-event census +
  fresh random-j spot checks. Closes K2763 next-task 3 (= K2764 next-task 2).
- kit: research/experiments/hhiclosed-1115z-20261221/ (planned)
- K item: K2778 provisional (verified free before push; K2777 is the 1055z
  e17 session's provisional number)

## non-goals

- e17 closed form (1055z claim staked, parallel session - not touched)
- 11x11 board search, heavy root proofs (long lane)
- Lean formalization (disclosed as not implemented)

## results (2026-12-21 1115z, CLOSED)

- T_hi second-order expansion T_hi(j,aj+c) = 1+G_hi(c)/j+H_hi(c)/j^2+O(j^-3);
  three exact identities: H_hi(chi0) = -2*sqrt(2)*tau^2, H_hi_b(-1) = -2*tau*S
  (=> H_hi'(chi0) = C_step exactly), H_hi_bb = 4*tau*(S+tau*(sqrt(2)-1)).
- gamma_hi = pi/(2*sqrt(2)*S) = pi/(4*sqrt(sqrt(2)-1))
  = 1.22033122553794584751261489259089047433620911704239846019121...
  x_hi = alpha*j+chi0-gamma_hi/j+O(j^-2) (K2756 addendum-2 next term;
  K_hi birth-point prediction now second-order).
- MAIN: rel_hi*j -> Lambda_hi(frac, parity) = (gamma_hi-gamma)/D - 1 - kappa*D
  - Phi/(C_step*D), D = c0-chi0+1-frac, kappa = (S+tau*(sqrt(2)-1))/(alpha*S)
  = 0.24671227469601909530946359195996690909113922185031470655863...,
  Phi = 2*tau^2 (even) / tau^2/2 (odd); the constant -1 is exact.
  Parity gap exact: -(3*tau^2/2)/(C_step*D) = -0.38128 at frac->1
  (observed -0.381). Limits: even frac->1 = -1.761925, odd frac->1 =
  -1.380643, odd 0.697373 = -1.461072, odd frac->0 = -1.641487
  (bandwin-0630z observed -1.762/-1.381/-1.461/-1.641 fully reproduced).
- CORRIGENDUM: the "-1.754 even" recorded in K2763/K2764 is the j=375
  finite-j value (frac 0.9984); the true even limit is -1.7619.
- Absolute form: m_hi*j = C_step*D + R/j + O(j^-2),
  R = C_step*(gamma_hi-gamma-D) - H_hi_bb*D^2/(2*alpha^2) - Phi
  (two-term rigidity bound for K2763 next-task 1; worst D=2.697 even
  R = -0.3775 => positive for j >= 3 modulo O(j^-3) control).
- Byproduct [COMPUTED]: (gamma_hi_j-gamma_hi)*j -> -1.220331 ~ -gamma_hi
  => d2_hi = +gamma_hi candidate (third-order expansion, next task).
- Verification: 5 modes, 60-digit Decimal, ALL OK (11 exact identities,
  2-path G_hi/H_hi Richardson, Newton x_hi 5 pts, 18 census events
  dev*j in [+2.14,+3.20] and |dR| <= 0.0011, 12 random-j frac 0.0097..0.87),
  determinism byte-exact (md5 7a0644804704dfb418d7453935994a18).
- K item: K2778-hhiclosed.md (number verified free before push; K2777 is
  the 1055z e17 session's provisional number). Kit:
  research/experiments/hhiclosed-1115z-20261221/ (6 files).
