# claim: 1710z fast lane 5th package — lambda-lobes (K2795) CLOSED

- status: CLOSED (staked 2026-12-21T18:35Z, closed 2026-12-21T18:38Z)
- session: 1710z fast lane (5th package of this session)
- prior HEAD observed: 40359ea5 (n11-28003 closure, 18:34:56Z)
- scope: Λ series r-lobe decomposition (K2791 next-task 4 first step)
  - r-lobe decomposition Lb_r(s) = Σ_{|ms|=r} T(ms) of the K2792 Λ machine
  - r0 lobe = X_s′(c₀): strict sign alternation, growth ratio monotone decreasing 1.8186→1.5662
  - r1 lobe: growth ratio → ~2.0-2.1, dominant term small-weight factor × largest X_p″(c₀) (X_{s−1}″·(−γ) single largest for s ≥ 16), numerically matches e-drift ratio ~2.13 (inheritance vs coincidence unresolved)
  - s=12 near-cancellation: Lb_0(12) + Lb_2(12) = −0.00085 (rel 2.6e-5) — mechanism of the |Λ| dip below 1
  - s=13 sign-break mechanism: phase relation of r0 vs r1/r2 lobes quantified; alternation resumes with common phase for s ≥ 14
  - |Λ| ratio asymptote: 12.08→3.65→2.91→2.64→2.50 decreasing toward ~2.1
- grading: all COMPUTED observations (s = 10..18, prec130); no new PROVED-grade derivation; lobe decomposition is a regrouping identity
- kit: research/experiments/lambda-lobes-1710z-20261221/ (to be pushed)
- item: research/knowledge/items/K2795-lambda-lobes-closed.md (to be pushed)
- verdicts: not consumed; 11×11 open-board UNKNOWN unchanged; check.py/build.py not run (no repo checkout, per convention)
- close (2026-12-21): ALL DELIVERED. Kit pushed at
  research/experiments/lambda-lobes-1710z-20261221/ (commit 0fb15b4e:
  lambda_lobes.py deterministic byte-exact run1/run2 cmp-verified,
  PROOF.md, README.md, MANIFEST-sha256.txt, 2 output files;
  fetch-back MATCH on README.md / lambda_lobes.py / run1.txt).
  K2795 item published (CLOSED). K2794 item next-task 3 progress
  note appended (r-lobe decomposition findings; theorization itself
  remains open). Session log research/log/2026-12-21-lambda-lobes-1710z.md.
  Results as staked: r0 lobe = X_s-prime(c0) strict alternation
  growth 1.8186->1.5662; r1 growth ->2.03 dominated by
  X_{s-1}-double-prime * (-gamma) for s >= 16, numerically matching
  e-drift ~2.13 (equivalence unresolved, disclosed); s=12
  near-cancellation Lb_0+Lb_2 = -0.00085 (rel 2.6e-5); s=13
  sign-break mechanism via r0/r1 phase relation, alternation
  resumes with common phase for s >= 14; |Lambda| ratio
  12.08->3.65->2.91->2.64->2.50 toward ~2.1. All COMPUTED
  observations (s = 10..18, prec130), no new PROVED-grade
  derivation; lobe decomposition is a regrouping identity.
