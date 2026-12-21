# n11 measured-coverage census snapshot3 (2026-12-07 ~20:55Z): 1005 measured rows, INDET=0, true conflicts=0, all 10 census INDET@cap rows resolved at 100M with per-row sources

Experiment date: 2026-12-07 (~20:41-20:55Z session). Long-term
lane. This is a point-in-time census snapshot, not a host kit (no
host ordinal consumed; the dupkey-census precedent, commit
`a43b6057`).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only; nodes are df-pn bookkeeping.**

## What this census is

`census_snapshot3.py` scans every lane's raw `output/r*.done`
markers (plus three indef-100m battery dirs), merges the two
exploratory-100m kit sources that the earlier snapshot2 script
missed, and applies a supersession rule so that budget escalation
is not misread as a conflict:

- supersession: a lower-cap INDET record superseded by a
  higher-cap resolution is benign (budget escalation, the normal
  INDET@30M -> 100M battery path).
- true conflict: two nonzero verdicts that disagree, or same-cap
  records with different (result, nodes). Fail-closed: printed,
  counted, and would break the INDET=0/conflicts=0 claims.

## Sources merged (beyond lane .done markers)

1. `_n11-170th-indef100m-kit` (rows 735/750/985): parsed from the
   raw gate transcripts `output/gate/rNNN.100000000.pp{1-4}.out`,
   requiring 4/4 node-exact replay fields before admitting a row.
2. `_n11-180th-indef100m5690-shv` (rows 1079/1112/1119): parsed
   from the published mirror's `output/results.md` gate table
   (the SHV-verified copy of the exploratory battery kit).
3. `_n11-188th-r1254-indef100m-battery` (r1254),
   `_n11-189th-r818r847-indef100m-battery` (r818, r847),
   `_n11-211th-r1690-indef100m-battery` (r1690): raw `r*.done`
   markers, as in snapshot2.

## Snapshot results (2026-12-07 ~20:55Z, 7 lanes running)

- measured rows total: 1005 (WIN=260, LOSS=745, INDET=0)
- INDET rows still unresolved at their best cap: none
- true conflicts: 0
- dup groups with >=2 measurements: 10 checked, 10 PASS
  node-exact, 0 FAIL (cross-lane fresh-cold reproductions,
  including r668(143rd-gate)=r1136(34263) and
  r703(143rd-gate)=r1137(34263), the two pins the class-16513
  lane must reproduce for rows 668/703)
- unique keys with >=1 measurement: 995 of 59,962 (1.66%)
- the ten census INDET@cap rows, all resolved at 100M:
  - r735 WIN(1) @ 32,945,919 (170th kit)
  - r750 WIN(1) @ 40,378,802 (170th kit)
  - r985 WIN(1) @ 33,210,132 (170th kit)
  - r818 LOSS(2) @ 31,239,701 (189th battery)
  - r847 WIN(1) @ 33,154,651 (189th battery)
  - r1079 LOSS(2) @ 38,396,204 (180th SHV)
  - r1112 LOSS(2) @ 31,866,257 (180th SHV)
  - r1119 LOSS(2) @ 34,012,801 (180th SHV)
  - r1254 WIN(1) @ 40,839,599 (188th battery)
  - r1690 LOSS(2) @ 30,363,350 (211th battery)

The snapshot2 run (~20:41Z, `census-snapshot2-2041z.txt`) had
shown these rows as 6 INDET + 4 false "CONFLICT" lines; both were
artifacts of the script's source list and supersession rule, not
of the data. The raw lane/battery records were never in doubt;
the fix is entirely in the census layer and is disclosed here.

## Files

- `scripts/census_snapshot3.py` - the census script (fail-closed,
  supersession-aware)
- `output/census-snapshot3-2055z.txt` - the snapshot3 run capture
- `output/census-snapshot2-2041z.txt` - the earlier snapshot2 run
  capture (kept as the honest "before" record with its 4
  escalation-misread CONFLICT lines and 6 missing-source INDET
  rows)

## Honest limits

- Point-in-time: seven lanes were mid-run when the snapshot was
  taken (14295, 14338, 6040, 11641, 16686, 34912, 16513); their
  in-flight rows have no `.done` marker yet and are not counted.
- The 180th-source rows are parsed from the SHV kit's published
  results table (itself second-host-verified), not from raw
  transcripts on this mount; the raw transcripts live in the
  published exploratory battery kit on main.
- check.py/build.py not run (sandbox has no repo clone; customary
  disclosure).

## Epistemic state

11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only.
