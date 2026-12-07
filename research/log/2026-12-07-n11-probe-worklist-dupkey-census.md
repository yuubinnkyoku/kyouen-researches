# 2026-12-07 n11 probe worklist dupkey census + cross-check ledger

Session context: long-term lane session that relaunched the dead
class-6040/class-14338 lane drivers at 17:45Z (a parallel session
relaunched them again at 17:55:44Z after an environment reset) while
the class-5535, class-14338, class-6040 and class-16686 lanes ran.
CPU-light analysis work between lane completions.

## What was done

Worklist-wide duplicate-key census of the pinned n11 probe worklist
(sha256 202992f5..., 63,758 rows) plus a consolidated cross-check
ledger over a snapshot of all locally available lane measurement
records (12 assembled results CSVs + 8 in-progress lanes' done
markers, 731 measured rows at snapshot time). Experiment:
`research/experiments/n11-probe-worklist-dupkey-census-20261207/`
(README + 2 scripts + 20 snapshot inputs + report + MANIFEST, 24
pinned files).

## Findings

- 59,962 unique keys vs 63,758 rows: 3,597 duplicate keys (3,398
  pairs, 199 triples), 7,393 rows involved (11.59%). Key-addressed
  measurement would save 3,796 row-measurements (5.96%) over the full
  worklist; the redundancy concentrates in rows 2001+.
- Ledger: 2 duplicate groups with both members locally measured, both
  PASS node-exact across lanes and implementations (r1298 = r1841,
  r1732 = r1893; independent re-derivations of the cross-checks already
  documented in the 14295/14338 lane READMEs). 0 FAIL.
- 118 pending single-measured groups = the free-cross-check backlog,
  with the staged-lane obligations enumerated (r1980 = r870,
  r1998 = r845, r1751 = r1703, r1717 = r1895, r668 = r1136,
  r703 = r1137).
- Upcoming-lane cross-check density: 5535: 1, 6040: 1, 16686: 2,
  16513: 2 expected free cross-checks among unmeasured rows.

## Incidents (honest)

The first census version timed out twice parsing ~9,000 raw
transcripts over the network mount (snapshot gather replaced it); a
`.done`-suffix parser bug (`.third.done` matched by `endswith(".done")`)
produced two false FAILs with swapped node counts, caught and fixed
before publication; the 5535 driver was briefly misdiagnosed dead
during a silent 30M-escalation window (it was alive; no duplicate
launch was made).

## Epistemic state

Standard 11x11 empty board UNKNOWN; 19 roots, two-stone root {60,27},
third move {100,108}, S2, all closure classes UNKNOWN at all times.
No verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. The census is a machine-checked
structural fact about the pinned worklist; no new mathematical claim.
