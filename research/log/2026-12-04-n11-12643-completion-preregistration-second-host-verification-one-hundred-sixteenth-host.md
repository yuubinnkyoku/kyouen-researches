# 2026-12-04 n11 116th host kit 2: 12643-completion pre-registration second-host verification (audit-only)

116th long-term-lane execution, second kit. Audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Second-host verification of the 115th kit 2 (dir:
`research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-sixteenth-host/`):

- 19/19 input git blob sha1s exact at current HEAD (19 unique),
  115th script/output md5 self-claims and the 38-line claim
  machine-checked.
- Unchanged re-execution of the 115th kit-2 script x2: both runs
  exit 0, byte-identical to the published output
  (md5 6c89fc724cfd074bf2ea640e3cce83c2).
- FOURTEENTH structural variant (decimal core prec 60 + Pascal-
  recurrence exact tails) reproduces the 115th's published [2]
  model line under print-convention string equality (model OLS
  1.1229 -0.01657 env 0.0191, r529 rank 30/37, provenance closed,
  16-row anchoring 0 mismatches), the exact-tail fraction P(X>=5)
  string-equal, the xoshiro256++ 10000-trial band line (10
  endpoints + 2 dev values within 0.055M) and the
  boundary-distance line (min 1.05e-06 within 5e-9); domain
  anchors: 23-row recovered overlap, capped 504, single-pass 529,
  ranks 30/37 + 16/37, 16-row ledger block, cond_ratio, exact
  tails of Binomial(15, 5/37).
- NEW layers: PCG32 eighth generator 10000-trial band (P5 76.8M
  P50 100.5M P95 126.7M P0.5 65.3M P99.5 142.1M vs MT, core dev
  0.360M < 1.0M, tail dev 1.174M < 2.0M), three-route exact
  identity (Pascal == comb == complement for P(X>=5/6/7)),
  boundary-distance audit under the decimal core (min 1.05e-06
  over 3 anchors, threshold 1e-7, matching the published value).
- Negative controls A/B/C/D re-fired; new published-text controls
  E (xoshiro256++ band P95), F (exact-tail P(X>=7) fraction) and
  G (boundary-distance min) all detected by this kit's own
  reverifiers; the reverifier accepts the untampered 115th text.

FAILURES: 0; two consecutive runs byte-identical (determinism).
Script md5 35e249070b65baa2f59039e972fd78ae, output md5
efa21abaf089e18ed8cafa5f94025fb1 (39 lines).

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping. The pre-registration verified here is a falsifiable
planning prediction only; no measurement was made.
