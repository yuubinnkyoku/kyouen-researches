# n11 measured-coverage census snapshot3 (2026-12-07 ~20:55Z): 1005 measured rows, INDET=0, true conflicts=0, all 10 census INDET@cap rows resolved at 100M with per-row sources

Date: 2026-12-07 (~20:41-20:55Z session). Long-term lane.
Point-in-time census snapshot (no host ordinal consumed; the
dupkey-census precedent, commit `a43b6057`).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only; nodes are df-pn bookkeeping.**

## What was done

The earlier census script (snapshot2, ~20:41Z) reported 6 INDET
rows (735, 750, 985, 1079, 1112, 1119) and 4 "CONFLICT" lines
(1690, 1254, 818, 847). Both were artifacts of the census layer,
not the data: the 100M resolutions of those rows live in kit
sources the script did not scan, and its conflict check misread
budget escalation (INDET@30M superseded by a 100M resolution) as
a conflict. `census_snapshot3.py` fixes both:

1. Adds the two missing sources: the 170th indef100m kit (rows
   735/750/985, parsed from the raw gate transcripts with a
   4/4 node-exact requirement) and the 180th indef100m5690 SHV
   published results (rows 1079/1112/1119).
2. Replaces the conflict check with a supersession rule:
   lower-cap INDEF superseded by higher-cap resolution is benign;
   true conflicts are only two nonzero verdicts that disagree or
   same-cap records with different (result, nodes). Fail-closed.

## Snapshot results (~20:55Z, 7 lanes mid-run)

- measured rows total: 1005 (WIN=260, LOSS=745, INDET=0)
- true conflicts: 0
- dup groups >=2 measured: 10 checked, 10 PASS node-exact, 0
  FAIL (cross-lane fresh-cold reproductions, incl. the
  r668=r1136 / r703=r1137 pins the class-16513 lane must
  reproduce)
- unique keys with >=1 measurement: 995 of 59,962 (1.66%)
- all ten census INDET@cap rows resolved at 100M with per-row
  sources: r735 WIN @32,945,919 / r750 WIN @40,378,802 / r985
  WIN @33,210,132 (170th kit); r818 LOSS @31,239,701 / r847 WIN
  @33,154,651 (189th battery); r1079 LOSS @38,396,204 / r1112
  LOSS @31,866,257 / r1119 LOSS @34,012,801 (180th SHV); r1254
  WIN @40,839,599 (188th battery); r1690 LOSS @30,363,350 (211th
  battery).

The snapshot2 capture is kept in the kit as the honest "before"
record.

## Honest limits

- Point-in-time: in-flight rows of the 7 running lanes have no
  `.done` marker yet and are not counted.
- The 180th-source rows are parsed from the SHV kit's published
  results table (itself second-host-verified), not from raw
  transcripts on this mount.
- check.py/build.py not run (sandbox has no repo clone; customary
  disclosure).

## Epistemic state

11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only.
