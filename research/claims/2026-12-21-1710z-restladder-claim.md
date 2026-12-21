# claim: restladder (1710z fast lane, 2nd package) — CLOSED

- date: 2026-12-21 17:55Z (stake) / 2026-12-21 (close)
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
- K number: K2791 (verified free at stake time; re-verified before push).
- base HEAD at stake: 66a33bc6 (long-lane commit; no fast-lane
  interference; e19 kit published at 325a0091, K2790 at 2564e9f7).
- parallel-lane note: no ladder/rung claim exists in research/claims
  at stake time (checked: only unrelated 2026-12-20 rung-witness /
  fjladder claims).
- expected outputs: research/experiments/restladder-1710z-20261221/
  (kit), K2791 item, K2789/K2790 next-task 2 inline close, session
  log addendum, this claim updated to CLOSED.

## CLOSE (2026-12-21, K2791)

ALL stake and bonus targets delivered, plus two scope extensions:

- Ladder theorem (PROVED-grade): rung_R(rest_n) =
  Sum_{s=1..R+1} L_s * e_{n+R+1-s} for R <= n-3; E_n..J_n closed.
- Lambda closed forms L4..L9 (six new constants; L9 needed only
  e19-kit letter derivatives, no e20 kit). L7 required a bug fix:
  the -L''''*g^3/6 term was initially omitted (r+1 derivative-order
  rule), detected via sign-inconsistency of the H7_15 top-rung
  residual against the rung-bias law and confirmed by the 8-param
  de-biased fit (4e-8 PASS with the fix, FAIL without).
- Verification: 23 PASS / 0 FAIL, deterministic byte-exact
  (run1/run2 cmp). E_15/F_15 machine-precision match; de-bias
  ladder G_15 4.8e-5->1e-9, H7_15 5.5e-5->4e-8, I_15 1.4e-4->1.1e-8;
  second L7 check H7_16 at 1.2e-4 with quantitatively matching bias.
- e20 = +69517.090141538326861 (2 routes <1e-8), e21 =
  -144902.468397464429 (2 routes <1e-8), e22 = +303121.547181381204
  (E_19/F_18 2.4e-7 + weak G_17), e23 = -636175.9799988668
  (F_19 + weak G_18) — all four COMPUTED, drift series extended
  (e23/e22 = -2.09874879), C_20 prediction upgraded to +18413.13.
- Noise window quantified: top rung (n,R) needs
  j < (|rung_R|/7.2e-127)^(1/(n+R)); empirical error ~ 0.1/S/N.

Outputs published at research/experiments/restladder-1710z-20261221/,
K2791 item, K2789/K2790 next-task 2 inline-closed, session log
research/log/2026-12-21-restladder-1710z.md.
