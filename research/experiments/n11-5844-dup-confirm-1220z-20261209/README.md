# n11 r5844==r5791 dup reproduction CONFIRMED (third-party machine check, 2026-12-09 ~12:20Z)

The 14165 driver reached r5844 at 12:06-12:15Z. The row was the most
important open dup obligation — the only WIN(1) reproduction in the
pinned set — and it reproduced byte-exact:

- gate: `r5844.done = "1 14107041 15000000"` — WIN(1) @ 14,107,041
  @15M, 4/4 node-exact (fields 4-8 `104,0,15000000,1,14107041`), key
  `1152921504606847008:65602` — byte-exact equal to the pinned
  prediction (dup-partner-predictions.txt, preregistered
  2026-12-09T08:52:00Z, partner r5791, 14161 lane).
- third: `r5844.third.done = "1 16848100 30000000 pair-identical"` —
  third A runlimit:cap at 15M, escalated; A/B pair @30M
  node-identical WIN(1) @ 16,848,100, clean, quads=95670 — byte-exact
  equal to the pinned prediction.
- two-impl agreement: gate WIN(1) == third WIN(1).

`check_r5844_dup.py` (this dir) is the third-party machine check:
**CHECK_R5844_OK=16 / BAD=0, two runs byte-identical**
(`output/check-output.txt`, `output/check-output-run2.txt`). It also
verifies pin provenance (the predictions file itself carries the
08:52Z timestamp and the r5791 pairing).

With r5844, all four 14165-side dup obligations reachable so far are
closed node-exact (r5830==r588, r5838==r641, r5844==r5791; r5850/r5851
pending), and 14170's r5960==r5794 gate+third. Zero WIN/LOSS conflicts,
zero node-exact violations across the entire pinned set checked to
date. The r5964==r5853 key's third side is closed by the r5964 battery
(5228ca2f, re-parsed at bd41bfd5); r5853's own gate reproduction
check (f181dcc5) remains pending until the driver reaches it.

11x11 empty board: **UNKNOWN**. Verdicts NOT consumed; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts.
