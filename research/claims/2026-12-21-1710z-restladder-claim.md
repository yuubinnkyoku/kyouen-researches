# claim: restladder (1710z fast lane, 2nd package) — OPEN

- date: 2026-12-21 17:55Z
- lane: fast lane (high-speed rigorous results)
- task: K2789 next-task 2 / K2790 next-task 2 — closed form and
  verification of the NEXT rungs of the rest ladder: E_n (j^-3
  coefficient of rest_n) = G'e_{n+3} + H'e_{n+2} + L3*e_{n+1} +
  L4*e_n with L4 = L' - K''*gamma - H''*delta (H is degree-2 in b so
  H''' = 0), and F_15 (j^-4 rung) with L5 = M' - L''*gamma - K''*delta
  + K'''*gamma^2/2 - H''*e4. Verification by prec130 exact-function
  rest fits at n=15 (all-exact A/C/D/E/F) and n=16 (all-exact
  A/C/D/E), plus regression of C_n/D_n against K2789 published values.
- stake: restladder kit (verify_restladder.py, machine fits of
  rest_n(j) = j^n*(T_lo(j, x_trunc_{n-2}) - 1) via exact tLoX at
  prec130, exact Vandermonde solves, multi-subset stability).
- bonus targets (fit-quality permitting): e20 inversion from the
  n=17 E-rung and the n=19 C-rung (independent x2), e21 from n=18
  E-rung and n=19 D-rung, e22 from n=19 E-rung; drift-law extension.
- K number: K2791 (verified free at stake time; re-verify before push).
- base HEAD at stake: 66a33bc6 (long-lane commit; no fast-lane
  interference; e19 kit published at 325a0091, K2790 at 2564e9f7).
- parallel-lane note: no ladder/rung claim exists in research/claims
  at stake time (checked: only unrelated 2026-12-20 rung-witness /
  fjladder claims).
- expected outputs: research/experiments/restladder-1710z-20261221/
  (kit), K2791 item, K2789/K2790 next-task 2 inline close, session
  log addendum, this claim updated to CLOSED.
