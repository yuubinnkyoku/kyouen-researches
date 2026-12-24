# n11 u62-band secured coverage accounting (2030z, 2026-12-24)

Snapshot census of all n11 class batteries on main (~21:15Z), run by the
2030z long-lane session. No new measurements; accounting only.

## Headline

- 14/211 u62 classes have measurements; 409/12,082 distinct band keys
  measured (3.4%). 2 classes fully measured: 3984 (closed via
  STOP_AT_WIN, WIN child 145989, adoption-pending) and 6653 (62/62,
  all LOSS(2), third identical 62/62).
- 420 done rows / 414 distinct keys / 6 cross-battery duplicates, all
  6 verified value-exact (no WIN/LOSS conflict).
- 3 WIN children total (145989; 198774 and 309408 in pre-u62 9274).
- 274934 (7626) remains INDET-at-30M (60M lane candidate).

## Files

- coverage.json: per-battery status, totals, determinism pairs,
  WIN children, epistemic state.
- Log: research/log/2026-12-24-n11-u62-secured-coverage-2030z.md

11x11 empty board remains UNKNOWN. Verdicts are NOT consumed.
