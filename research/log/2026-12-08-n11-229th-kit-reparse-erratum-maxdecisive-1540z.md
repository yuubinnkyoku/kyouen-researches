# 2026-12-08 n11 229th-kit re-parse (this session) + ERRATUM: README "max decisive" line is wrong

Session: 2026-12-08 ~14:52Z long-term-lane session (owner of the
5160/5746 lane relaunches; author of the 230th-kit re-parse
cb6b4932 and the 228th-kit re-parse 4e5c7147).

## Race disclosure

A parallel session published its own 229th-kit re-parse
(research/experiments/n11-229th-kit-reparse-20261208/, commit
f28e1b43) while this session's re-parse was in flight. Both runs
fetched the same 70 kit files and verified 70/70 sha pins
byte-exact, and both re-derived the 55/55 verdicts identically
(20 WIN / 34 LOSS / gate-INDET [1816]; in-lane two-impl 52/52;
third-indef [1814, 1816, 1827]). Their run additionally verified
the external battery resolutions (r1814/r1816/r1827 across-budget
two-impl 55/55). This session's run is published as an EXTENDED
addendum (n11-229th-kit-reparse-20261208-extended/) because it
verifies claims their output does not cover, and because it found
one erratum their ALL PASS did not catch.

## What this run adds beyond the parallel re-parse

- G3: the 12 decisive gate-30M escalation node counts re-derived
  exactly (r1792 17,482,321 / r1803 16,313,267 / r1808 22,595,283 /
  r1813 20,836,472 / r1814 27,612,566 / r1818 15,196,130 /
  r1824 16,163,671 / r1825 23,864,779 / r1827 27,491,322 /
  r1828 19,424,864 / r1830 17,234,299 / r1835 18,392,002), plus
  r1816 INDET @30M cap (30,000,000).
- G4: the 7 third-only 30M escalation node counts re-derived
  exactly (r1781/r1795/r1801/r1809/r1821/r1823/r1829).
- G9: the 9 forward dup-key partners re-derived from the
  sha-pinned probe worklist (r1785=r10896, r1787=r11142,
  r1788=r13336, r1793=r14400, r1796=r63269, r1797=r49556,
  r1807=r11366, r1810=r44499, r1834=r11440); the 5 WIN-keyed dups
  (r1785/r1787/r1788/r1807/r1834) flagged; intra-segment 0;
  cross vs rows 1..1780 = 0.
- G10: gate node-sum re-derived **609,190,851 exact** (resolving-
  pass accounting, r1816 at its 30M cap) - the README sum claim
  is correct.
- G11: lane log terminal is the DISCLOSED stale token
  "LANE6040_DONE (queue complete)" - confirmed cosmetic.

## ERRATUM (machine-verified): 229th README "max decisive" line

The 229th kit README says:

> Gate node totals: sum 609,190,851 (resolving-pass accounting;
> the in-lane INDET r1816 counted at its 30M cap), max decisive
> 27,491,322 (r1827).

The "max decisive 27,491,322 (r1827)" part is WRONG. The largest
gate node count among decisive rows is **r1814: 27,612,566**
(gate 30M 4/4 node-exact WIN), which exceeds r1827's 27,491,322.
Evidence, all machine-checked from the kit's own raw files:

- raw-gate-passes r1814 @30M: 4/4 passes all
  `99,0,30000000,1,27612566`.
- the kit's own results-gate-11641.csv row 1814: cap=30000000,
  verdict=1, nodes=27612566.
- the README's own WIN-detail line: "r1814 gate 30M @27,612,566".

No consistent definition of "decisive" separates r1814 from
r1827 here (both are gate-decisive @30M WIN rows whose third
resolution lives in an external battery kit), so the summary line
is a plain error, not a definitional subtlety. Impact: cosmetic
documentation error in one summary line; every per-row value in
the README, the CSV, and the raw transcripts is internally
consistent and verified; no verdict, no node count, and no
epistemic state is affected. The published 229th README is NOT
edited (historical-record convention); this log is the correction
record. Future readers of the 229th kit README should read
"max decisive 27,612,566 (r1814)".

The published reparse-output.txt keeps the honest REPARSE_BAD=1:
the single FAIL is this README-claim discrepancy; all raw-data
checks (G1-G9, G11) PASS. Two consecutive runs byte-identical.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2, all closure classes (11641
included) UNKNOWN at all times. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes/wall_s are df-pn bookkeeping. check.py/build.py not run (no
repo checkout in sandbox; n11-lane convention).
