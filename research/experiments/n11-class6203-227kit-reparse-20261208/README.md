# n11 class-6203 227th-kit independent raw-level re-parse (2026-12-08)

Second-host independent re-parse of the published 227th host kit
(`research/experiments/n11-class6203-segment-2221-2275-battery-two-hundred-twenty-seventh-host/`,
kit commits 13a532bf..aa7460df + MANIFEST correction d2378cf0,
published 2026-12-08 12:00-12:18Z by the 10:37Z session).

Performed by the 2026-12-08 ~13:49Z long-term-lane session (the same
session that reclaimed the 16008 and 34912 lanes, claims 097a1188),
while its two lane drivers were running. No lane-local files were
used: every input is a published blob fetched from main via
`get_file_contents` (byte-exact path; the open_url line-folding
artifact is avoided).

## Method

`scripts/verify_227kit_reparse.py` (self-contained, stdlib only)
re-derives every verdict from the published raw transcripts and
compares against the published results CSV:

- G1: the 9 load-bearing fetched files (raw-gate-passes 2 parts,
  raw-third, raw-k18cal, results CSV, verify report, lane log,
  facts, queue) sha256-match the published MANIFEST pins
  byte-exact.
- G2: gate verdicts re-derived from the raw transcript lines
  (`r{row},{cap},pp{n},replay,...`): 4 passes per (row, cap),
  node-exactness on fields legal,is_or,budget,result,nodes; 15M
  4/4 INDET -> 30M escalation re-derivation; 55/55 rows derived.
- G3: third A/B pairs re-parsed; node-identity on all fields except
  wallS; resolving cap re-derived.
- G4: derived (verdict, nodes, cap) and (third_verdict,
  third_nodes, third_cap) match the published results CSV for all
  55 rows, zero mismatches.
- G5: headline counts re-derived: 4 WIN [2241, 2249, 2267, 2268] /
  51 LOSS / 0 INDET.
- G6: two-implementation agreement 52/52 (the 3 gate-only rows
  r2225/r2263 and the two gate-only WIN rows r2267/r2268 with third
  30M INDET are correctly excluded; r2241/r2249 are two-impl WIN).
- G7: k18cal gate pin `88,0,15000000,2,2794769` (2 passes
  node-exact) and third pin prefix
  `third,k18cal,5,88,88,2,3206199,1825665` exact.
- G8: queue (55 rows) and facts (55 rows) well-formed and
  row-complete.
- G9: lane log contains LANE6203_DONE; log-derived WIN rows match
  the raw-derived WIN rows.

## Result

**ALL PASS (24 checks, 0 failures)** - see
`output/verify-227kit-reparse.txt`. Determinism: two consecutive
runs byte-identical (`cmp` clean).

The published 227th-kit verdicts (4 WIN / 51 LOSS / 0 INDET,
two-impl 52/52, BAD=0) are hereby independently confirmed at the raw
transcript level by a second host. This corroborates the 1140Z
coverage census conclusion that class 6203 is the 34th row+key
secured class (a1224825).

## Reproduction

```
# fetch the 9 pinned files from the published 227th kit into a dir D
# (paths as listed in G1; sha256 pins are hardcoded in the script)
python3 scripts/verify_227kit_reparse.py D
```

## Epistemic state

Coverage bookkeeping only; verdicts NOT consumed. Standard 11x11
empty board UNKNOWN. All rows remain adoption-pending scratch;
WIN/LOSS adjudication is chain-owner only. nodes/wall_s are df-pn
bookkeeping. check.py/build.py not run (no repo checkout in
sandbox; n11-lane convention).
