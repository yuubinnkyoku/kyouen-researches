# 2026-12-04 n11 118th host kit 6: RNG-algorithm robustness second-host verification of the 117th kit 6 (audit-only)

Long-term lane, 118th host execution, sixth kit of the session.
Audit-only host profile (no compiler, no git binary, direct
network 403, python3 only, GitHub via the connector API).
No measurements; machine-verified arithmetic on published bytes
only. **Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone
root {60,27}, third move {100,108}, and every closure class
(12643, 13758, 14103, 16513 included) are UNKNOWN at all times.
No verdict is consumed, all rows are adoption-pending scratch,
nodes/wall_s are df-pn bookkeeping.**

## What was done

Second-host verification of the 117th host's kit 6 (the RNG-
algorithm robustness second-host verification chain position).

- Input integrity: 46/46 git blob sha1 entries exact at current
  HEAD (the 117th's 43 inputs + the 117th kit-6 script/output/
  audit-log), the 117th md5/line-count self-claims, and the
  117th's [0]-line md5 cross-claims (116th/115th/114th/113th/
  111th/112th) all re-verified by recomputation.
- Unchanged re-execution of the 117th kit-6 script x2: both runs
  byte-identical to the published output (md5 e3b66cc5...); the
  cascade re-runs the 116th/115th/114th/113th/112th scripts
  4/8/16/32/64 more times, all byte-identical. RNG-stream lines
  verified transitively (the 82 KB sweep is NOT reimplemented
  here; this scope split is a disclosed design judgment).
- Sixteenth structural variant (exact-rational LDL^T-Cholesky
  normal-equation solve, csv-module ledger parsing, sorted-index
  exact medians, Decimal.ln() ingress at prec 60): every
  deterministic published number reproduces string-equal,
  including the 10-decimal envelopes 0.0191147529 / 0.0197344434,
  the 606-cell ledger anchor, the full lc model with both TS
  intercept conventions (10.3868 / 10.4341) and dual max-lc-shift
  (0.129 / 0.082), and the 16-row addendum lc anchor. The 117th's
  own new layers (36-row hat/PRESS identities, ANOVA R^2 0.7073,
  boundary audit 4.82e-07/3.95e-04) re-derived under the Cholesky
  core and regex-verified against its published text.
- New layers: exact lc-fit identities (hat trace == 2 EXACT, PRESS
  identity EXACT, SST == SSE + SSR EXACT for the 37-row
  legal-conditioned fit, R^2 0.2577), an exact-series audit of
  the chain's only transcendental ingress (max |Decimal.ln() -
  exact atanh-series ln| over the 41 distinct thirds 4.93e-59;
  prec-90 agreement 9.48e-82), and the exact-rational
  boundary-distance audit re-derived under the Cholesky core and
  extended to the new lc-fit anchor (R^2 4-decimal distance
  3.25e-05).
- Negative controls: eleven text controls A-K all fire;
  arithmetic sensitivity controls (gate replay +200000 nodes
  fires k18; a +4096-node dataset gate tamper moves the exact
  slope print to -0.01661; +4096 pre-measured as the smallest
  power-of-two tamper that moves the 5-decimal print, reproduced
  here).

## Result

FAILURES: 0. Two consecutive runs byte-identical (~156 s per
run). The 117th kit 6 is now two-host verified; the 116th kit 6
is three-host verified through the cascade. Kit artifacts:
research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-eighteenth-host/
(script md5 21ab265a06c0382de59b02f1b9dfe566, output md5
616bac181a109309a41e18e67ed4170e, 49 lines).

## Provenance note

This host's execution environment suffered two full workspace
resets during the session; an earlier draft of this kit was lost
with them. The published script is the reconstructed final
version; [0] recomputes every md5 it relies on, and the two
published runs are byte-identical.

## Verdict-neutral statement

These results qualify the published planning predictions
(battery q95, total CI) only. They are not evidence about any
verdict. No measurement was made on this host. The 11x11 empty
board remains UNKNOWN.
