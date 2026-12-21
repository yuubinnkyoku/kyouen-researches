# 2026-12-04 n11 117th host kit 6: RNG-algorithm robustness second-host verification of the 116th kit 6 (audit-only)

Long-term lane, 117th host execution, sixth kit of the session.
Audit-only host profile (no compiler, no git binary, direct
network 403, python3 only, GitHub via the connector API).
No measurements; machine-verified arithmetic on published bytes
only. **Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class
(12643, 13758, 14103, 16513 included) are UNKNOWN at all times.
No verdict is consumed, all rows are adoption-pending scratch,
nodes/wall_s are df-pn bookkeeping.**

## What was done

Second-host verification of the 116th host's kit 6 (the RNG-
algorithm robustness second-host verification chain position).

- Input integrity: 43/43 git blob sha1 entries exact at current
  HEAD (the 116th's 40 inputs + the 116th kit-6 script/output/
  audit-log), the 116th md5/line-count self-claims, and the
  116th's [0]-line md5 cross-claims (115th/114th/113th/111th/
  112th) all re-verified by recomputation.
- Unchanged re-execution of the 116th kit-6 script x2: both runs
  byte-identical to the published output (md5 8dde541d...); the
  cascade re-runs the 115th/114th/113th/112th scripts 4/8/16/32
  more times, all byte-identical. RNG-stream lines verified
  transitively (the 82 KB sweep is NOT reimplemented here; this
  scope split is a disclosed design judgment).
- Fifteenth structural variant (exact-rational fractions core,
  Decimal.ln() ingress at prec 60): every deterministic published
  number reproduces string-equal, including the 10-decimal
  envelopes 0.0191147529 / 0.0197344434, the 606-cell ledger
  anchor, the full lc model with both TS intercept conventions
  (10.3868 / 10.4341) and dual max-lc-shift (0.129 / 0.082), and
  the 16-row addendum lc anchor.
- New layers: exact hat-matrix identities (trace == 2 EXACT,
  PRESS identity EXACT), exact ANOVA partition (SST == SSE + SSR
  EXACT, R^2 0.7073), exact-rational boundary-distance audit
  (4.82e-07 / 3.95e-04, string-equal to the 116th's float audit).
- Negative controls: eleven text controls A-K all fire; arithmetic
  sensitivity controls (gate replay +200000 nodes fires k18; a
  +4096-node dataset gate tamper moves the exact slope print to
  -0.01661; +4096 pre-measured as the smallest power-of-two
  tamper that moves the 5-decimal print).

## Result

FAILURES: 0. Two consecutive runs byte-identical (~82 s per run).
The 116th kit 6 is now two-host verified; the 115th kit 6 is
three-host verified through the cascade. Kit artifacts:
research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-seventeenth-host/
(script md5 173ac54ae638abcda1d4073ee7e15d51, output md5
e3b66cc5833e58dac45a680a195aa874, 40 lines).

## Verdict-neutral statement

These results qualify the published planning predictions
(battery q95, total CI) only. They are not evidence about any
verdict. No measurement was made on this host. The 11x11 empty
board remains UNKNOWN.
