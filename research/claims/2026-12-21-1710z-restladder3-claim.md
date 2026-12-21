# claim: restladder3 (1710z fast lane, 4th package) — CLOSED

- date: 2026-12-21 18:30Z (stake) / 2026-12-21 18:32Z (close)
- lane: fast lane (high-speed rigorous results)
- task: K2792 next-task 1 (+ next-task 2) — two-route inversions of
  e28/e29/e30 (route I: N_16/O_16/P_16 = n=16 13/14/15-param tops
  with the exact 2-step bias correction; route II: J8_20/K9_20/L10_20
  de-biased = index 8/9/10 of the n=20 10/11/12-param fits) and the
  first fit-level verification of the post-sign-break constants
  Lambda_14/Lambda_15/Lambda_16 (n=15 14/15/16-param tops corrected,
  known terms via the r+1 rule with the newly inverted e28/e29/e30).
- stake: restladder3 kit (verify_restladder3.py = full K2792
  verification re-run + new sections (11)-(14); deterministic
  byte-exact run1/run2; 30 PASS / 0 FAIL).
- preliminary results (proto, prec130): e28 = +26973667.255616367
  (cross rel 9e-6, e28/e27 = -2.125787969 continuing the drift law),
  e29 = -57463971.391028523 (cross rel 9.7e-4), e30 =
  +122725316.981217921 (route I only; route II 12-param n=20 fit is
  past its conditioning, cross CHECK 5.4%); Lambda_14 extraction
  rel 2e-5 PASS, Lambda_15 rel 3.5e-3 PASS, Lambda_16 rel 0.196 WEAK
  (sign correct, 16-param fit at the edge of extractability).
- K number: K2794 (K2793 is taken by the 1800z n7-all-maximal
  publication; K2794 verified free at stake time; will be
  re-verified before push).
- base HEAD at stake: 46ff8d85 (n11-29892 env-reset addendum; n11
  long-lane commits interleaving).
- parallel-lane note: no restladder3/e28 claim exists in
  research/claims at stake time (verified by listing + direct
  fetches).
- expected outputs: research/experiments/restladder3-1710z-20261221/
  (kit), K2794 item, K2792 next-task 1 (+2) inline close, session
  log, this claim updated to CLOSED.
- close (2026-12-21): ALL DELIVERED. Kit pushed at
  research/experiments/restladder3-1710z-20261221/ (commit 1bf507c9:
  verify_restladder3.py 30 PASS / 0 FAIL byte-exact, PROOF.md,
  README.md, MANIFEST-sha256.txt, 2 output files). K2794 item
  published (CLOSED). K2792 next-tasks 1 and 2 closed inline;
  next-task 3 progress note. Session log
  research/log/2026-12-21-restladder3-1710z.md. Results as staked:
  e28 = +26973667.255616367 (cross rel 9e-6), e29 =
  -57463971.391028523 (cross rel 9.7e-4), e30 = +122725316.981217921
  (route I only; route II 12-param n=20 fit past conditioning,
  CHECK 5.4% disclosed), Lambda_14 rel 2e-5 PASS, Lambda_15
  rel 3.5e-3 PASS (residual tracks e30 uncertainty), Lambda_16
  rel 0.196 WEAK (sign correct, extractability edge). Additional:
  drift law 17 steps continuing; Lambda_19 machine generation
  declared impossible without the e20 letter (range statement,
  PROOF.md section 4).

