# n11 223rd-kit (class-6040 segment 1726-1780) independent re-parse verification from published raw transcripts: ALL PASS

Experiment date: 2026-12-08 (~04:2x-05:1xZ UTC, long-term-lane session).
Point-in-time verification record; **no host ordinal** (same convention
as the class-14338 / class-14295 / class-16686 / class-5535 /
class-23960 published-raws re-parses).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## What was verified

The 223rd host kit (`research/experiments/n11-class6040-segment-1726-1780-battery-two-hundred-twenty-third-host/`,
published 2026-12-08 by the parallel session as commits
`688b60a1`/`c59a091c`/`8af87a6e` after LANE6040_DONE 04:37:58Z) claims:
55/55 rows measured (queue rows 1726-1780), **33 WIN / 21 LOSS / 1
INDET [r1764]** (r1764 gate INDET 4/4 node-exact at both 15M and 30M,
third INDET at both caps), 14 gate 30M escalations, 21 third 30M
escalations (third_cap), two-implementation agreement 54/54, BAD=0,
k18 calibration exact, and one cross-segment duplicate r1751=r1703
(string-compared at prep).

This experiment re-derives every per-row verdict **from the kit's
published blobs only**, with a verifier written from scratch for this
purpose (`reparse_223kit_published.py`; single-pass dict-based
parser, deliberately different in structure from the kit's own
`assemble_lane6040.py`, which is neither imported nor re-run), and
cross-checks the re-derivation against the kit's published results
CSV, verify report and MANIFEST pins.

A second, independent from-scratch verifier (`reparse_223kit.py`, run
in the session workspace) re-derives the same 55 verdicts from the
**lane-local raw per-pass files** (`r*.pp*.out`, `r*.third.A/B.*`,
`k18cal.*`) instead of the published concatenated transcripts, and
reaches the identical ALL PASS result. Earlier in the same session the
kit's MANIFEST pin coverage was verified 69/70 against the lane-local
staging copies (core 12/12, raw parts 2/2, per-row inputs 55/55; the
70th line is the kit README itself), so published-blob == lane-local
content under the kit's own sha256 pins.

## Method

1. Fetch 8 published files from main (fetched at `cfd3c1ed`,
   2026-12-08 ~05:0xZ): the two `raw-gate-passes.txt` parts,
   `raw-third.txt`, `raw-k18cal.txt`, `results-gate-6040.csv`,
   `verify-report-6040.txt`, `input/rows1726-1780-facts.txt`,
   `queue.txt`. Re-compute sha256 of each fetched copy and compare
   against the kit's own MANIFEST-sha256 pins: **8/8 exact**
   (pins embedded in the verifier; it exits nonzero on any pin
   mismatch before parsing).
2. Parse all gate replay lines from the two published parts
   (concatenation order part1+part2; 276 replay lines = 220 15M
   passes + 14 escalation rows x 4 30M passes).
3. Per (row, cap): require a 4-pass set (pp1..pp4), node-exact on
   legal,is_or,budget,result,nodes (wall_s excluded); a 15M INDET
   verdict must escalate to a 4/4 node-exact 30M set; gate legal must
   equal the published facts legal.
4. Parse `raw-third.txt` independently: per row, first cap where side
   A resolves 1/2 must have a B side; A/B identical on all fields
   except elapsed; third legal/key must match the published facts;
   third result must agree with the gate result (two-implementation
   agreement).
5. Re-derive the k18 calibration from `raw-k18cal.txt`: gate pp1/pp2
   both `88,0,15000000,2,2794769`; third prefix
   `third,k18cal,5,88,88,2,3206199,1825665`.
6. Cross-check all 55 rows field-by-field against the published
   `results-gate-6040.csv` (sha `bd745d0e...`): cap, verdict, nodes,
   third_verdict, third_cap, key, legal.
7. Re-tally WIN/LOSS/INDET and compare with the published
   verify-report claims (rows_total=55 measured=55 pending=0,
   win=33 loss=21 indef=1, win_rows list, indef_rows=[1764],
   two_impl_measured=54 agree=54, BAD=0).

## Result: ALL PASS (rc=0)

- [1] MANIFEST pins: 8/8 fetched published files sha256-exact.
- [2] gate re-parse: **55/55** rows resolved with 4/4 node-exact
  passes; 276 replay lines parsed; **14 gate 30M escalations**
  [1727, 1733, 1739, 1743, 1745, 1760, 1763, 1764, 1769, 1770,
  1771, 1773, 1774, 1777], each 15M 4/4 INDET -> 30M 4/4 node-exact.
- [3] k18cal: gate 2 passes exact; third prefix exact.
- [4] third re-parse: **54/54** resolved rows A/B node-identical at
  the resolving cap with result agreeing with the gate (two-impl
  agreement 54/54); **21 third 30M escalations** (third_cap), i.e.
  13 of the 14 gate-escalated resolved rows plus 8 rows whose gate
  resolved at 15M but whose third needed 30M [1731, 1740, 1744,
  1746, 1749, 1754, 1755, 1768]; r1764 third INDET at both caps
  (runlimit:cap), so it is excluded from the two-impl tally exactly
  as published.
- [5] tally: win=33 loss=21 indef=1; indef_rows=[1764];
  win_rows/loss_rows lists byte-identical to the CSV-derived lists
  and to the verify report.
- [6] results CSV cross-check: **55/55** rows agree with the
  independent re-derivation on all compared fields; 0 mismatches.
- [7] verify report claims: all reproduced (`rows_total=55
  measured=55 pending=0`, `win=33 loss=21 indef=1`, `indef_rows=[1764]`,
  `two_impl_measured=54 agree=54`, `BAD=0`).
- [8] lane-local mirror (separate verifier, separate source files):
  same 55 verdicts, same lists, ALL PASS.

Full machine output: `reparse-output.txt`. Verifier:
`reparse_223kit_published.py`.

## Scope and honest disclosures

- This is a re-parse of published bytes (plus one lane-local mirror
  re-parse), not a re-run of the searches: it verifies internal
  consistency, cross-implementation agreement and publish-integrity
  of the record, not the df-pn implementations themselves (those are
  covered by the pinned k18cal calibration inside the kit and by
  prior SHV kits).
- The kit's 55 per-row input CSVs were not fetched in this
  experiment; their pin coverage (55/55 lane-local sha256-exact) was
  verified earlier in the same session and recorded in the session
  log. This experiment pins the facts file, queue, all raw
  transcripts, results CSV and verify report directly.
- r1764 remains gate-INDET at 30M; the parallel session has claimed
  a 100M battery for it (commit `fcef6d43`). Nothing in this
  re-parse adjudicates r1764; it stays INDET/adoption-pending.
- The cross-segment duplicate r1751=r1703 noted in the verify report
  was not re-measured here (it is a string comparison recorded at
  prep; both rows' raws are inside the pinned transcripts).
- Files were fetched from main at `cfd3c1ed` (2026-12-08 ~05:0xZ);
  the kit itself was published 04:37-04:41Z. No republishing or
  modification of the kit was done.
- Standard 11x11 remains UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
