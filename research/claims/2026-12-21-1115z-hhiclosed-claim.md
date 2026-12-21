# claim: 1115z h_hi O(1/j) closed form (K2763 next-task 3 / K2764 next-task 2)

- status: OPEN (2026-12-21 1115z session)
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
