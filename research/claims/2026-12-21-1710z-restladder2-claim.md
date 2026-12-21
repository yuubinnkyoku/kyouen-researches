# claim: restladder2 (1710z fast lane, 3rd package) — CLOSED

- date: 2026-12-21 17:58Z (stake) / 2026-12-21 18:1xZ (close)
- lane: fast lane (high-speed rigorous results)
- task: K2791 next-task 1 (+ next-task 3, route II) — closed form and
  verification of Lambda_10 (the K-rung letter coefficient of T_lo_x),
  machine generation of Lambda_11..Lambda_18 (all needed letter
  derivatives S'/R''/Q'''/P''''/N^(5)/M^(5)/... are already in the e19
  kit namespace), the 10-param de-biased fit at n=15 (J_15 de-bias ->
  Lambda_9 upgraded verification; K_15 top rung -> Lambda_10
  extraction), and the e24 inversion by two routes (route I: G_19
  6-param top rung at n=19 with all-exact knowns; route II: J_16
  9-param fit at n=16).
- stake: restladder2 kit (gen_lambdas.py multiset machine with the
  r+1 rule, regression vs published Lambda_3..Lambda_9, verify
  extension of verify_restladder.py: 10-param n=15, 9/10-param n=16,
  6-param n=19 fits; deterministic byte-exact run1/run2).
- preliminary machine output (proto, prec130): L10 =
  +3.003472750635379107109201868298, L11 = -3.723530003134269517...
  and the NEW OBSERVATION that the sign alternation of the Lambda
  series BREAKS at s=13 (L12 = +3.229..., L13 = +1.5417... both
  positive), |L| ratio dips below 1 at L12/L11 and the series turns
  strongly growing for s >= 14 (factorial-like).
- K number: K2792 (verified free via search at stake time; re-verified
  absent before push).
- base HEAD at stake: a504266f (own pkg2 commit; n11 long-lane
  commits interleaving).
- parallel-lane note: no restladder2/Lambda10 claim exists in
  research/claims at stake time.
- expected outputs: research/experiments/restladder2-1710z-20261221/
  (kit), K2792 item, K2791 next-task 1 (+3) inline close, session log
  addendum, this claim updated to CLOSED.
- close (2026-12-21): ALL DELIVERED. Kit pushed at
  research/experiments/restladder2-1710z-20261221/ (gen_lambdas.py,
  verify_restladder2.py 29 PASS / 0 FAIL byte-exact, PROOF.md,
  README.md, MANIFEST-sha256.txt, 4 output files). K2792 item
  published (CLOSED). K2791 next-task 1 and 3 closed inline;
  next-task 4 progress note; F_20 corrigendum (published
  -180378.915541328 was a G'e_19 index bug, correct value
  -282498.956665) and drift-extrapolation sign fix (+1.34e6, not
  -1.34e6) appended. Session log
  research/log/2026-12-21-restladder2-1710z.md. Beyond the staked
  scope: Lambda_11..Lambda_18 generated, Lambda_9 verification
  upgraded to rel 9.2e-7 (about 7500x), e25/e26/e27 inverted by two
  routes (cross rel 9.4e-6 / 1e-6 / 3e-6), n=20 verdicts A/C/D/E/F
  all PASS, and the exact identity w^(k)_{k-1} = sum(1/j_i) proved
  (PROVED-grade, one-line via leading-coefficient comparison of the
  u^k interpolant).
