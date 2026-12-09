# n11 r5967==r5910 dup reproduction CONFIRMED (third-party machine check, 2026-12-09 ~12:27Z)

The 14170 driver reached r5967 at 12:09-12:19Z. The row was a pinned
dup obligation and it reproduced byte-exact:

- gate: `r5967.done = "2 14766033 15000000"` — LOSS(2) @ 14,766,033
  @15M, 4/4 node-exact (fields 4-8 `104,0,15000000,2,14766033`), key
  `1152921504606847008:68786585602` — byte-exact equal to the pinned
  prediction (dup-partner-predictions.txt, preregistered
  2026-12-09T09:04:00Z, partner r5910, 14168 lane).
- third: `r5967.third.done = "2 17614366 30000000 pair-identical"` —
  third A runlimit:cap at 15M, escalated; A/B pair @30M node-identical
  LOSS(2) @ 17,614,366, clean, quads=95670 — byte-exact equal to the
  pinned prediction.
- two-impl agreement: gate LOSS(2) == third LOSS(2).

`check_r5967_dup.py` (this dir) is the third-party machine check:
**CHECK_R5967_OK=24 / BAD=0, two runs byte-identical**
(`output/check-output.txt`, `output/check-output-run2.txt`). It also
verifies pin provenance (the predictions file itself carries the
09:04Z timestamp and the r5910 pairing).

Supplementary observation (S-block, same script): r5966 closed as
gate LOSS(2) @ 27,783,895 @30M (4/4 node-exact, key
`1152921504606847008:68753031170`, 15M runlimit escalated to 30M) but
third runlimit:cap at both 15M and 30M -> `r5966.third.done = "0
30000001 30000000 indef"`. r5966 is therefore a two-impl-open row
(gate decisive, third indefinite at 30M) pending future escalation;
no verdict is consumed.

With r5967, five pinned dup obligations are closed node-exact today
(r5830==r588, r5838==r641, r5844==r5791, r5960==r5794, r5967==r5910).
Zero WIN/LOSS conflicts, zero node-exact violations across the entire
pinned set checked to date. Remaining PENDING: 14165 r5850==r5906,
r5851==r2775, r5853==r5964 reverse (check-r5853-dup.py f181dcc5);
14170 r5969==r2779.

11x11 empty board: **UNKNOWN**. Verdicts NOT consumed; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts.
