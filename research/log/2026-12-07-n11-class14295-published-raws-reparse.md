# n11 class-14295 published-raws re-parse verification (2026-12-07, long-term lane)

Session: 2026-12-07 ~22:2xZ session (the same session that
published the 216th-host battery kit).

## What happened

1. Wrote an independent re-parser (verify_published_raws.py) that
   re-derives the complete per-row record of the just-published
   216th kit from the published files alone (raw-gate-passes.txt,
   raw-third.txt, results-gate-14295.csv, per-row input.csv; no
   lane-local state).
2. Result: 55/55 rows, BAD=0. WIN list [1838, 1843, 1846, 1871,
   1886], gate node sum 290,007,344, third node sum 336,300,699 all
   re-derived exactly. Checks: 4-pass node-exactness, 15M->30M
   escalation rule (r1886), third A/B node-identity with wallS
   excluded (r1840/r1886 third at 30M), gate-vs-third verdict
   agreement 55/55, input key/legal agreement, full results-CSV
   column agreement.
3. Published as a point-in-time verification record (no host
   ordinal; census precedent).

## Notes

- Verdicts NOT consumed; 11x11 empty board UNKNOWN.
- The verified copy was fetch-back-confirmed byte-identical to main
  (69/69 kit files) before the re-parse.
