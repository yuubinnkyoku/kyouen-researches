# n11 esc4725 battery lane re-confirmation (1530z, 2026-12-14)

Long-term-lane session (the 1455z reclaim session). The relaunched
lane4725 driver re-measured all seven esc4725 battery rows
(r2348-r2354) as it progressed through its queue (14:54-15:29Z),
completing the independent re-confirmation of the esc4725 harvest
kit (research/experiments/n11-4725-residue-esc-harvest-1340z-20261214,
claim 876f21f9, ESC4725HARVEST_OK 754 checks) that the 1320z session
listed as pending (r2312 precedent: esc row later lane-closed with
node-exact mutual confirmation).

## Result (ESCRECONFIRM_OK, 29 checks BAD=0)

Machine comparison (scripts/esc_reconfirm.py, output/esc-reconfirm-report.txt)
of the lane4725 fresh-context re-measurements against the published
esc.done values of the harvest kit:

- **5/7 rows node-exact two-context confirmed on BOTH gate and
  third** (verdict also agrees across lane gate, lane third, esc
  gate, esc third):
  - r2349 WIN-form: gate 1@17,645,335, third pair 1@21,298,718
  - r2351 LOSS-form: gate 2@2,905,006, third pair 2@3,279,600
  - r2352 WIN-form: gate 1@11,205,156, third pair 1@13,118,150
  - r2353 WIN-form: gate 1@13,439,694, third pair 1@15,791,476 @30M
    (15M third hit runlimit: 15,791,476 > 15M cap, escalated)
  - r2354 LOSS-form: gate 2@2,682,463, third pair 2@3,019,966
- 2/7 rows consistent-pending (NOT node-comparable, no conflict):
  - r2348: lane INDET@30M (gate + third); esc resolved @60M with
    34,048,432 / 40,628,988 nodes — both exceed the lane's 30M
    protocol cap, so lane INDET is the consistent outcome.
  - r2350: lane INDET@30M; esc resolved @60M with 45,536,595 /
    53,482,469 nodes — same situation.
- WIN/LOSS conflict: 0. Two-implementation disagreement: 0.

## Epistemic state

result=1/2 values are per-row df-pn gate results for specific probe
positions, NOT board verdicts; verdicts are NOT consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner-only. Standard 11x11 empty board remains UNKNOWN.
check.py/build.py not run (no repo checkout; standing disclosure).

## Reproduction

python3 scripts/esc_reconfirm.py — reads the lane4725 output .done /
.third.done files (knowledge mount) and compares against the
published esc.done values (transcribed from the harvest kit raws,
listed in the script header); deterministic, byte-identical on
re-run.
