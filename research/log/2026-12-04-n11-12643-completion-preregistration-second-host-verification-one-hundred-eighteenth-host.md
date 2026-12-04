# 2026-12-04 n11 118th host kit 2: 12643-completion second-host verification of the 117th kit 2

Long-term lane, 118th host execution, second kit of the session.
Audit-only profile identical to hosts 104-117 (no compiler, no git
binary, direct network 403, python3 only, GitHub via the connector
API). **No measurements were made. Standard 11x11 empty board:
UNKNOWN.** 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed; all rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner; nodes/wall_s are df-pn bookkeeping.

## What was done

Second-host verification of the 117th host's kit 2
(12643-completion pre-registration second-host verification):

1. 22/22 input git blob sha1 checks exact (22 unique), the 117th
   script/output md5 self-claims and the 39-line output claim
   machine-checked.
2. The 117th kit-2 script was re-executed UNCHANGED twice in-kit
   (and twice more out-of-kit): all runs byte-identical to the
   published output (md5 86489b1a4281ed0a16b99fc3e9a4dafd); each
   run re-fires the 116th/115th/114th/113rd/112th chains once
   more.
3. Sixteenth structural variant rebuild: integer-domain core (csv
   module reader, pure-rational artanh-series ln with base-2 range
   reduction as the only transcendental ingress, fraction-free
   Bareiss-style OLS, quickselect medians) plus a
   downward-recurrence route for the exact binomial tails. The
   117th published model line reproduced under print-convention
   string equality (OLS 1.1229 -0.01657 env 0.0191, r529 rank
   30/37), the exact-tail fractions (P(X>=5) =
   13968080116759094678125/333446267951815307088493 et al.), the
   splitmix64 10000-trial band line and the boundary-distance
   line all match. Domain anchors: provenance closed (23-row
   overlap, capped 504, single-pass 529), ranks 30/37 + 16/37,
   16-row ledger block, cap-count 5/37.
4. New layers: xoshiro256** tenth generator (10000-trial band P5
   77.1M P50 100.5M P95 126.7M P0.5 65.3M P99.5 141.7M; core dev
   0.311M, tail dev 1.184M); five-route exact identity of
   P(X>=5/6/7); ingress cross-audit (rational-series ln vs
   Decimal prec-60 ln, max |delta| 3.41e-49); rounding-boundary
   audit (min 1.05e-06, above the 1e-7 threshold, matching the
   published value).
5. Negative controls A/B/C/D re-fired; new published-text controls
   E/F/G (splitmix64 band endpoint, exact-tail fraction,
   boundary-distance min tampers) all detected by the kit's own
   reverifier.

FAILURES: 0. The kit is deterministic (two consecutive runs
byte-identical; one run takes about 2 minutes on this 2-core host
under CPU sharing). The 117th kit 2 is now a two-host-verified
publication.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only. The pre-registration verified here is a falsifiable planning
prediction and is not evidence about any verdict. The 11x11
empty board remains UNKNOWN.

## Artifacts

- `research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-eighteenth-host/`
  (README, script, output, audit log)
- This log entry.
