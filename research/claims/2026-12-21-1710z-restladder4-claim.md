# claim: 1710z fast lane 6th package — restladder4 e31 (K2796 stake)

- status: OPEN (staked 2026-12-21T18:45Z)
- session: 1710z fast lane (6th package of this session)
- prior HEAD observed: af266833 (1845z class-32198 battery claim, 18:45:30Z)
- scope: K2794 next-task 1 (first half) — e31 inversion
  - K2794-planned route I (Q_16 = n=16, k=16) quantified as PAST
    CONDITIONING (3-subset spread 141%): fixed-n param deepening is
    dead at n=16 (mirrors the k=12 n=20 boundary of K2794)
  - replacement structure: RAISE n with grids strictly inside the
    noise window. route I = n=17 R=14 (n-3 boundary) k=15 top,
    2-step exact bias correction; route II = n=18 R=13 k=14 top
  - calibration: known e30/e29 re-extracted at n=17..20 maps the
    viable (n,k) region; out-of-window grids give sign-flipped
    garbage (failure mode quantified)
  - j_max convergence scan: converged for j_max <= 16000
    (j_max=20000 sits on the window edge, S/N ~ 6, showing the
    K2791 noise law 0.1/S/N)
- preliminary results (prec130, deterministic byte-exact):
  e31 = -261977882.602451950 (mean of two routes; route I median
  -261973175.57 spread 2e-5, route II median -261982589.63 spread
  1.1e-4, cross-agreement rel 3.6e-5). e31/e30 = -2.134668616.
  Drift step +0.001022914 breaks the monotone decline
  (-0.004585, -0.005319); e30 controls at n=17/n=18 BOTH give
  1.22608e8 (-0.096% vs the adopted route-I e30), pointing to a
  ~0.1-0.3% bias in the adopted e30 as the likelier explanation
  (OPEN, disclosed).
- grading: e31 is COMPUTED (two independent routes + convergence +
  calibration); no new PROVED-grade derivation (ladder theorem /
  Lambda machine / w-identity / 2-step correction inherited from
  K2791/K2792/K2794)
- kit: research/experiments/restladder4-1710z-20261221/ (to be pushed)
- item: research/knowledge/items/K2796-restladder4-closed.md (to be
  pushed; K2796 verified free at stake time)
- verdicts: not consumed; 11x11 open-board UNKNOWN unchanged;
  check.py/build.py not run (no repo checkout, per convention)
