# 14165 lane dup-partner preregistration: third-party verification (2026-12-09 ~09:35Z)

## What is verified

The 14165 lane pinned its dup-partner node-exact predictions at
2026-12-09T08:52:00Z (`_n11-176th-class14165-lane/output/dup-partner-predictions.txt`,
owner session) BEFORE the driver reached those rows. This kit is an
independent second-session verification of that preregistration,
executed ~09:35Z while the driver was still on r5828 (all prediction
rows r5830+ unmeasured in this lane).

## Method

`verify_14165_dup_predictions.py` recomputes the dup-partner map from
scratch out of the pinned probe-worklist
(`_coverage-census-20261208-2230z/input/probe-worklist.csv`,
sha256 `202992f5...fdb0aa`, re-verified) and re-reads the partner
lanes' `.done` files byte-exact on the knowledge mount. No use of the
pinning session's computation; expectations are the literal strings
pinned in the predictions file.

## Result

**VERIFY_OK=19 / BAD=0, two runs byte-identical (exit 0 both).**

- D1 worklist sha256 pin re-verified.
- D2 all 7 claimed dup-partner pairs key-equal by independent
  recomputation (r5830==r588, r5838==r641, r5844==r5791, r5850==r5906,
  r5851==r2775, r5853==r5964, r5813==r1285).
- D3 **completeness**: the dup map for queue rows r5828..r5853 contains
  exactly the 6 pinned rows and no unlisted dup rows. The prediction
  list is exhaustive, not just correct on the listed pairs.
- D4 r5828 (in progress) has a unique key: fresh measurement justified,
  no reproduction obligation.
- D5 all 8 partner `.done` files byte-match the pinned expectation
  strings (5 gate + 3 third).
- D6 r5964 (the open prediction) still unmeasured on the 14170 lane
  mount at verify time; the open status itself is confirmed.

Worklist stats recorded as machine facts: 63,758 data rows,
59,962 unique (lo,hi) keys, 3,597 keys with more than one row.

## Driver context observed at verify time (machine facts)

- 08:55:46Z START r5828, then lane-log silence until 09:29:20Z
  (~33.5 min; previous driver death window, consistent with the
  08:00Z env-death pattern of 14170/8583 reclaimed in 7d38da26).
- 09:29:20-24Z a fresh driver pass appears (r5826/r5827 SKIP (done),
  START r5828), i.e. someone relaunched the 14165 driver; no 14165
  reclaim commit was found on main between 08:57Z and 09:31Z. The
  relauncher is not this session. A retroactive reclaim note by the
  relauncher would close the protocol gap; the SKIP-guarded resume
  itself was safe (no double driver observed at 09:31Z).

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third-move {100,108}, S2, and all closure classes remain UNKNOWN at all
times; no verdicts consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn bookkeeping, not game
outcomes or distances; check.py / build.py not run (no repo checkout,
customary disclosure); computer unreachable (scheduled-task run).

## Files

- `verify_14165_dup_predictions.py` - pinned verifier (D1-D6)
- `output/verify-output.txt` - run 1 (exit 0)
- `output/verify-output-run2.txt` - run 2 (exit 0, byte-identical)
- `MANIFEST-sha256`

## Publication

- research/experiments/n11-14165-dup-predictions-verify-20261209/ (README.md, verify_14165_dup_predictions.py, output/verify-output.txt, output/verify-output-run2.txt, MANIFEST-sha256)
- research/log/2026-12-09-n11-14165-dup-predictions-verify-0935z.md (same content as README)

Same session as the 14171 kit re-parse (94497b79), the 15601 kit re-parse (87b001a1) and the r5796 kit re-parse (07335f59).
