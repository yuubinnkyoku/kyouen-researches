# 2026-12-04 n11 110th host (audit-only): 109th/108th kit verifications, k18 source closure, ratio-model estimator robustness

Host: 110th long-term-lane execution. Audit-only profile (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub via
the connector API). Session-start HEAD `fe1798ec`; the two commits since
the 109th publication (`a820a4f7`, `fe1798ec`) touch only w37/K1647/K1648
paths, zero n11-lane movement.

**Epistemic state (unchanged): standard 11x11 empty board UNKNOWN. 19
roots, two-stone root {60,27}, third move {100,108}, and every closure
class (12643, 13758, 14103, 16513 included) are UNKNOWN at all times.
No verdict consumed, all rows adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## What was done

1. **109th kit second-host verified**: script blob `f3f2f22e` re-run
   UNCHANGED twice; stdout byte-identical to the published
   `independent-recheck-report.txt` (md5 `a47e763b` reproduced);
   deterministic. The 109th kit was single-host.
2. **108th kit third-host verified**: script blob `291f9f62` re-run
   UNCHANGED twice; report md5 `629f761c` and regenerated addendum md5
   `76f83610` both byte-identical; deterministic. Chain: 108th ->
   109th -> 110th.
2b. **106th ledger script fourth-host verified** (same-session
   addendum): script blob `f729998b` re-run UNCHANGED twice;
   regenerated ledger CSV md5 `3e57e863` and stdout ledger-report
   both byte-identical; deterministic. Chain: 106th -> 107th ->
   108th -> 110th. The ledger is the scoring instrument for the next
   measurement host.
3. **k18 calibration source closure (new)**: the hardcoded pair
   `third[-1]=3206199, gate[-1]=2794769` in the 108th/109th scripts is
   now verified against its primary sources (96th `calibration-k18.txt`
   pair node-identical clean + 93rd copy as second source; 97th
   `calibration-k18-gate.txt` 4/4 node-exact + the four `k18cal.pp*.out`
   raws). This closes the last implicit-source loop the 109th recorded
   (it had verified the r529 watch value but not the k18 pair).
4. **Estimator robustness of the ratio model (new analysis)**,
   published as
   `research/experiments/n11-ratio-estimator-robustness-one-hundred-tenth-host/`:
   - Ledger anchor: a third structural OLS variant (normal equations)
     reproduces the 106th ledger's prediction columns on all 101
     MEASURED_THIRD rows exactly (606 cells, 0 mismatches).
   - Theil-Sen (630 pairwise slopes): a=1.1195 b=-0.01634, inside the
     pairs-bootstrap CI of the OLS fit (seed 110, 2000 trials):
     a in [1.0831, 1.1649], b in [-0.01938, -0.01390]. Estimator choice
     is not a hidden systematic.
   - Leave-two-out envelope 0.0197 vs LOO 0.0191 (sane).
   - Decision stability: robust-30M {608,611,617} STABLE under TS
     point / TS LOO-lower / bootstrap q05; borderline {616,644}
     RETAINED (point<15M, TS LOO-upper>15M). New observation: the
     bootstrap fit-CI q95 for 616/644 is BELOW 15M (14.91M/14.86M) -
     the borderline flag is residual-driven (row-level noise), not
     fit-driven, so a 15M-cap escalation there does not falsify the
     model.
   - 13758 battery: no row reaches 15M under any band (TS LOO-upper max
     13.12M = the 106th's published value).
   - 16513 battery total: 323M under both estimators; bootstrap
     fit-CI [322M, 324M] inside the pre-registered [264M, 414M]. The
     414M falsification threshold is robust to estimator choice and
     fit-parameter uncertainty.
   - Legal-conditioned 12643 model (529-544 scoring secondary): OLS
     reproduces the addendum's 16 lc points exactly; lc80 0.849
     replicated; TS shifts lc points by <=0.129 log (= 15% of the
     lc80 band) -> the scoring band absorbs the estimator systematic.
   - Negative controls (tampered k18 gate pass / tampered ledger r608
     third / tampered pool median) all fire. FAILURES: 0; the script
     is deterministic across two runs.

## Lessons

- The pairs-bootstrap fit-parameter CI and the LOO residual envelope
  answer different questions: the fit CI is much narrower and must not
  be used alone for per-row escalation decisions. For 616/644 the two
  bands disagree about "borderline" vs "safely under 15M" - the honest
  reading is that the escalation risk there is row-level noise (the
  residual envelope), which the 106th already said would not falsify
  the model. This distinction is now published explicitly.
- Theil-Sen on the legal-conditioned model must skip same-legal pairs
  (28 of 666 pairs share a legal value; zero-division otherwise).
- The k18 closure pattern generalizes the 109th's r529 lesson: every
  hardcoded constant in a published script should eventually be
  verified against the file it came from. After this session, all
  hardcoded constants in the 108th/109th scripts have verified primary
  sources.

## Next candidates (unchanged, measurement-host-bound, run order preserved)

1. rows 529-544 measurement (12643 completion; the lc scoring secondary
   is now estimator-robust)
2. 13758 gate battery 50 rows (r580 = determinism checkpoint)
3. 14103 WIN candidates 11 rows (30M reserved for 608/611/617; 616/644
   at 15M first, escalate only on cap)
4. 14103 LOSS + fresh 648/650
5. 16513 rows 651-703 (battery pre-registration [264M, 414M] is now
   third-host-verified and estimator-robust; >414M falsifies the
   transfer)
