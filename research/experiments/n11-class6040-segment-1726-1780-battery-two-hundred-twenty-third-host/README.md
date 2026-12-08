# n11 class-6040 segment 1726-1780 battery complete (223rd host kit: 55 rows, 33 WIN / 21 LOSS / 1 INDET [r1764 gate-indef-30m]; two-implementation agreement 54/54; assembler BAD=0)

Experiment window: lane 2026-12-07 15:05:13Z - 2026-12-08
04:37:58Z (`LANE6040_DONE`); assemble, consolidate and this
publication by the 2026-12-08 long-term-lane session that owned the
lane from 03:00Z (claim 6ce7c5c7) and drove the final rows
r1771-r1780 across two driver generations (04:01:28Z relaunch after
the census-gather sandbox reset; SKIP guards confirmed both times).
Host ordinal: this kit publishes as the **223rd host** (re-checked
against main immediately before push: published kits are the 219th,
220th, this session's 222nd, and three parallel kits labeled 221st
(9a700df3, 32e8738d, e28de25b) - the 221st triple collision is on
the parallel side, disclosed in the 220th kit README and the session
log; 223rd is the next free number above the highest published).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed by this experiment; all
rows remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## Segment and result

- Probe worklist rows 1726..1780, 55 rows, all serving_class 6040
  (worklist sha256-pinned copy `202992f5434aeeaa...`, byte-identical
  to all prior lanes' copies; boundary rows 1725=34912-adjacent /
  1781=next segment).
- Gate battery: 4 independent fresh-cold passes @15M per row
  (node-exact on replay fields 4-8, wall_s excluded); 4/4 INDET
  escalates to a 30M battery. Third: pinned third_impl.js A/B pair
  at the resolving cap, node-identical (wall_s excluded).
- **55/55 rows measured: 33 WIN, 21 LOSS, 1 INDET [r1764].**
  Two-implementation agreement 54/54 (r1764 has no decisive pair:
  gate 4/4 node-exact INDET at 30M, third A/B INDET at 30M - the
  gate-indef-30m class handled by dedicated 100M batteries
  elsewhere, e.g. the r2023/r1816 precedent; left for a future
  battery, verdict NOT consumed). Assembler BAD=0.
- Gate 30M escalations: 14 rows (r1727, r1733, r1739, r1743, r1745,
  r1760, r1763, r1764(INDET), r1769, r1770, r1771, r1773, r1774,
  r1777). Third pairs at the 30M cap: 21 rows (list in the lane
  log; all node-identical). Gate resolving node sum 630,041,861;
  third node sum 707,993,243.
- k18 calibration byte-exact at battery start: gate
  `88,0,15000000,2,2794769` (pp1/pp2), third prefix
  `third,k18cal,5,88,88,2,3206199,1825665` (raw-k18cal.txt).
- Duplicate keys: intra-segment 0; cross vs rows 1..1725 = 1
  (r1751 = r1703, string-compared, machine-checked at preparation
  2026-12-07 by awk and python independent derivations, re-derived
  by the assembler at closeout). The [1703,1751] dup group is
  already closed PASS node-exact in the published coverage census
  (aa6fd033, 14 closed groups).

## Coverage consequence (bookkeeping only, verdict not consumed)

With all 55 rows measured, class 6040 is row-secured AND
key-secured per the coverage-census convention (a measured row
counts even when its own result is INDET); the 04:04Z census
(aa6fd033) already counted 6040 at 6 remaining with r1774 gate
done. This closeout makes class 6040 the 32nd secured class, to be
machine-confirmed by the next census run. r1764 remains the lane's
only open measurement question (INDET at 30M, both
implementations; future 100M battery candidate).

## Lane operational history (honest record)

- 16 driver generations in the lane log (15:05 Dec 7 through
  04:01 Dec 8), every death caused by inter-session
  environment-reset waves; every relaunch resume-safe (SKIP guard
  on .done/.third.done and per-pass `# replay_done` skip; 483 SKIP
  lines total). One duplicate-driver incident on this lane
  (02:55-03:05Z window, recorded and resolved in the session log
  07a80f3b / 0decb581; no measurement affected, SKIP guards
  absorbed the overlap).
- This session's generations: 03:00Z (claim 6ce7c5c7; drove
  r1769-r1773 and the r1774 gate), and 04:01:28Z (relaunch after
  the census-gather 290s-timeout sandbox reset killed the driver
  mid-r1774-third-pair; re-ran the r1774 third pair and drove
  r1775-r1780 to the closeout). No measurement loss: partial
  passes without a `# replay_done` marker restart from scratch by
  design.
- Verdicts NOT consumed; all rows adoption-pending scratch.

## Kit contents

- `README.md`, `queue.txt` (55 rows), `MANIFEST-sha256` (all
  published kit files pinned; the manifest itself excluded).
- `input/`: k18.input.csv + 55 per-row input CSVs +
  rows1726-1780-facts.txt (staging facts; facts-vs-input 55/55
  field-exact, machine-checked at preparation). The 3.6MB probe
  worklist is NOT included (same convention as the 213th-222nd
  kits; its sha256 pin `202992f5434aeeaa...` is re-derivable from
  any lane).
- `output/`: lane6040.log, raw-gate-passes.txt (2 LINE-ALIGNED
  parts: part1of2 = lines 1-552, part2of2 = lines 553-1104; direct
  concatenation reconstructs the original byte-exact, cmp-verified
  at assembly), raw-k18cal.txt, raw-third.txt,
  results-gate-6040.csv, verify-report-6040.txt.
- `scripts/`: lane driver, assembler, consolidator, MANIFEST
  generator (all sha-pinned in MANIFEST-sha256).

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed by the kit itself; the session
log records the operational facts.
