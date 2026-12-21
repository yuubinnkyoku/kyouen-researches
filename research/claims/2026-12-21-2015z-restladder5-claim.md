# claim: 2015z fast lane — restladder5 e32..e36 + e30-bias decision + L17 exhaustion (K2797) CLOSED

- status: CLOSED (staked 2026-12-21T20:32:33Z, closed 2026-12-21T20:36Z)
- session: 2015z fast lane (reconstruction of the lost 1900z
  restladder5 package)
- prior HEAD observed: a603f6e3 (n11-34885 battery kit+claim 2015z,
  20:31:52Z)
- scope: K2794 next-task 1 (second half: e32/e33) EXTENDED to e36;
  K2796 next-task 2 (e30-bias decision); K2794 next-task 2
  (Lambda_17/18 fit checks)
  - e32: 3 raised-n routes (18,14) k=15 / (19,13) k=14 / (20,12)
    k=13, spread-min adoption at jmax=10000
  - e33: 2 routes (19,14) / (20,13), cross-min adoption at 7000
  - e34: 2 routes (19,15) k=16 / (20,14) k=15, U-min at 5000
    (cleanest cross of the series, ~1e-7)
  - e35: route I (20,15) k=16 2-step only; (19,16) k=17 is 1-step
    (Lambda_19 gate) and diverges (disclosed, excluded)
  - e36: single 1-step route (20,16) k=17, U-min at 4000,
    COMPUTED-weak with a t^2-extrapolation bar ~7.6e-4
  - e37 IMPOSSIBLE with the current machine: (20,17) needs
    rung_18 = Lambda_19 even for the 1-step correction (KeyError),
    (19,18) violates R <= n-3, n >= 21 needs the e20 letter
  - e30-bias decision via a RECURSIVE corrected chain (each
    corrected value re-extracts with the previous corrected values
    in its known terms): x0.93 step-decline regime recovered
    (s29..s35 ratios 0.93/0.93/0.94/0.97/0.90/0.96/0.95,
    terminating at s36); e32 extrapolation test corrected chain
    rel 7.9e-5 vs adopted chain 4.0e-3 -> reading (a) DECIDED
  - Lambda_17 fit: n=15 17-param top, 1-step corrected, rel vs
    machine 0.45 FAIL (sign correct, 1.45x); degradation series
    L14 2e-5 -> L15 3.5e-3 -> L16 0.195 -> L17 0.45: the n=15
    extraction is exhausted. Lambda_18 fit Lambda_19-gated.
- preliminary results (prec130, deterministic byte-exact):
  e32 = 561259401.432810068 (3-route mean, pairwise cross
  5.3e-6/8.4e-6/1.4e-5), e33 = -1204099163.048211336 (cross
  4.5e-6), e34 = 2585717249.143747807 (cross 7e-8), e35 =
  -5561362418.832895279 (route I, window systematics ~4e-5), e36
  = 11990705857.33394814 (weak +-1e-3). Prior-session corroboration
  (1900z, outputs lost): rel 4.8e-8 .. 7.1e-5, inside the disclosed
  window systematics.
- grading: e32..e35 COMPUTED (multi-route + convergence + cross),
  e36 COMPUTED-weak; x0.93 recovery / reading (a) / map convergence
  / L17 exhaustion / e37 boundary are observations; no new
  PROVED-grade derivation (inherited from K2791/K2792/K2794)
- kit: research/experiments/restladder5-2015z-20261221/ (to be pushed)
- item: research/knowledge/items/K2797-restladder5-closed.md (to be
  pushed; K2797 verified free at stake time)
- verdicts: not consumed; 11x11 open-board UNKNOWN unchanged;
  check.py/build.py not run (no repo checkout, per convention)
- close (2026-12-21): ALL DELIVERED. Kit pushed at
  research/experiments/restladder5-2015z-20261221/ (commit 16abf8f9:
  verify_restladder5.py deterministic byte-exact run1/run2
  cmp-verified with fetch-back byte-exact checks, PROOF.md,
  README.md, MANIFEST-sha256.txt, 2 output files; 10 sections,
  K2796/K2794 verifications re-run internally, ~5 s). K2797 item
  published (CLOSED). K2794 item next-task progress notes appended
  (task 1 fully closed through e36, task 2 closed: L17 exhausted /
  L18 gated). Session log
  research/log/2026-12-21-restladder5-2015z.md. Results as staked:
  e32 = 561259401.432810068 (3 routes, cross 5.3e-6..1.4e-5),
  e33 = -1204099163.048211336 (cross 4.5e-6), e34 =
  2585717249.143747807 (cross 7e-8, cleanest of the series),
  e35 = -5561362418.832895279 (route I only, (19,16) 1-step
  divergence disclosed), e36 = 11990705857.33394814 (COMPUTED-weak,
  bar 7.6e-4), e37 impossible (e36 is the machine's last
  extraction), e30-bias DECIDED as reading (a) via the recursive
  corrected chain (x0.93 regime recovered, extrapolation 7.9e-5 vs
  4.0e-3), Lambda_17 fit FAIL rel 0.45 (n=15 exhausted), Lambda_18
  fit Lambda_19-gated. Prior 1900z values corroborated at rel
  4.8e-8..7.1e-5. All COMPUTED/COMPUTED-weak; no new PROVED-grade
  derivation.
