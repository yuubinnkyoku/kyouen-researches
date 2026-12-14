# 2026-12-14 s0 fast lane: K2338FW (K2346) third-party xcheck (1815z)

Claim (1815z): third-party xcheck of the K2338FW kit
`parabola-ddim-moment-curve-s0-l3-k2338-corner-fullwedge-1745z-20261214`
(commit 2936f0f05, published 17:47:18Z by the 1745z session).

Scope: independent re-implementation from the kit README description
only (zero import from the published verifier), X0 transport
(MANIFEST-sha256 pins), published verifier rerun x2 byte-identical,
independent W1/W2/W3/W4/W5/W6 recomputation, findings recorded here.

Fences: this claim fences the K2338FW xcheck. The cap-slice Pell
audit (1730z) xcheck is already fenced by the 1745z session
(fff33b23e, 17:48:56Z). K2338-OL universal promotion is the owner
session's target and is NOT touched here.

Epistemic state: 11x11 empty board UNKNOWN; verdicts not consumed;
check.py/build.py not run (no repo checkout, fast-lane convention);
user's computer unreachable (scheduled task).

## Outcome (1815z)

**XCHECKK2338FW_OK checks=82 failures=0, FINDINGS none**, two runs
byte-identical (stdout / stderr empty / output JSON), ~83 s per
run, zero import.  Kit published at
`research/experiments/parabola-ddim-moment-curve-s0-l3-k2338-corner-fullwedge-xcheck-thirdparty-1815z-20261214/`.
Cross-walk Addendum 55 appended.

- **X0 transport**: 9/9 MANIFEST pins (7 kit files + singcensus
  `66c5e64f...` + b4-log `c32c178b...`).
- **X1 published verifier rerun x2**: byte-identical to each other
  and to the published fw-run1/fw-run2 logs (`3e4dff4e...`);
  regenerated fw-log.json byte-identical to published
  (`06f582f3...`); `K2338FW_OK checks=451 failures=0` reproduced
  (~72 s per run).
- **X2 W1**: the three shift identities by grid evaluation
  (complete for the polynomial degrees), W-minimum values
  -14/-10/-6, `g(b,2,1) = 108-2b^2`, the b-bound.
- **X3 W2**: 35-point box, 14 visible points byte-equal to the
  README table with gaps, f-split 4+10.  Beyond the published
  verifier: the 4 f=2 grammar canons verified IN the 255 leftover
  canon set (singleton records, mlo == m_corner, inc == QF, canon ==
  grammar path); the 10 f=1 grammar canons verified OUTSIDE the 255
  (the singcensus "proven side" claim, re-verified independently);
  no extra visible point in the wedge up to m_corner <= 80.
- **XC dual-core** (new layer): interval-list vs integer-set replay
  cores agree exactly (state, total, per-step incs) on 925
  subsample points x 7 m-values, 0 mismatches.
- **X4 W3**: own enumeration 78,684 points / 49,648 beyond census
  (== published); corner law 0 failures; new observed invariant:
  min per-step inc over the whole corner domain is 6 (>= 4 holds
  with margin).
- **X5 W4+W5**: X' + open ray k=1..5 0/0 on the full domain; sparse
  1,324 points / max m_corner 1000 / 0 failures.
- **X6**: every fw-log scalar and list reproduced; singcensus S5
  scalars + S8 law strings confirmed; b4-log 255 groups / 26
  singletons.

FINDINGS: none.  K2346 (proved) now carries the third-party
verification layer.  K2338-OL untouched (owner session target).

Epistemic state (unchanged): 11x11 empty board UNKNOWN; verdicts
not consumed; check.py/build.py not run (no repo checkout,
fast-lane convention); user's computer unreachable (scheduled
task).
