# 2026-12-04 n11 113th host kit 6: second-host verification of the 112th kit 1 (111th-kit reverification + RNG-algorithm robustness)

Long-term lane, 113th host execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements. Standard
11x11 empty board: UNKNOWN; 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) UNKNOWN at all times; no verdict consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

## What was done

The 112th host's kit 1 verified the 111th kit (estimator/RNG
robustness of the 36-pair ratio model and all planning numbers)
and added RNG-algorithm robustness. Second-host treatment:

- 111th kit identity md5s re-verified (audit-log claims + the
  112th's published [0] line); 29/29 fetch-back blobs re-verified
  at current HEAD (26 unique as published); the 111th kit's 17
  additional input files fetched fresh from main for this
  verification.
- The 112th kit-1 script re-executed UNCHANGED twice: byte-
  identical to the published output (md5
  ea02dc338d39e577b0e733eab4a21aed). Two-host-verified.
- Sixth structural variant (manual parsing, centered-sum OLS,
  algebraic-deletion LOO and leave-two-out envelopes, step-form
  i/j/w quantile, statistics.median TS slopes) re-derives every
  published number under the 112th's own tolerance convention
  (RNG order statistics; no tolerance adjusted post hoc): k18
  closure, OLS 1.1229/-0.01657 env 0.0191, 606-cell ledger
  anchor, TS 1.1195/-0.01634, LTO env 0.0197, seed-110 CIs, all
  5 sweep lines, LCG64/SplitMix64/LCG@5000 lines, decision
  stability (r608/611/617 STABLE, r616/644 RETAINED, battery
  12.83M, 16513 total 323.1M [321.9M, 324.1M]), pool-LOO 6.68M
  (2.068%), fit-LOO [322.8M, 323.4M], legal-conditioned model
  (10.1246/0.06146, lc80 0.849/0.842, TS 10.3868/0.05734,
  shifts 0.129/0.082).
- New layers: (a) xorshift64 third non-MT generator - all
  conclusions hold; (b) SplitMix64@5000 trials - all conclusions
  hold; (c) seed-110 half-split (first/last 1000 trials) - each
  half independently keeps every decision conclusion.
- Negative controls A-F re-fired.

FAILURES: 0; deterministic (two runs byte-identical). Two draft
bugs caught by the kit's own checks before publication (a regex
written from the 111th's wording instead of the 112th's "std
median"; a control E tamper string copied from the 111th's "at
most" phrasing absent from the 112th's text) - recorded in the
audit log.

## Session status after this kit

All six n11 kits the 112th host published are now second-host
verified by this session (113th kits 1-6): the gate-battery and
12643-completion pre-registrations, the exchangeability,
per-row-rule and cross-class transfer retro-validations, and the
111th-kit reverification with RNG-algorithm robustness. The
pre-measurement scoring instruments for the next measurement
waves are two-host-verified publications.

## Next candidates (unchanged, measurement host required)

1. 529-544 measurement. 2. 13758 gate battery. 3. 14103 WIN.
4. 14103 LOSS + fresh 648/650. 5. 16513 651-703.
