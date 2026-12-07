# n11 206th host: second-host verification of the 175th kit (class-5690 segment 1075-1127 battery)

Experiment date: 2026-12-07 (evening session). The 175th kit (published by
the 175th-host session) measured probe-worklist rows 1075..1127 (53 rows,
all serving_class 5690) with 4 fresh-cold gate passes per row at 15M and a
pinned third_impl A/B pair, resolving 50/53 rows decisively: **19 WIN,
31 LOSS, 3 gate-indef-30m** (r1079, r1112, r1119: 4/4 node-exact INDET at
the 30M cap on both implementations), with **18 gate escalations to 30M**
(the heaviest escalation share of the battery series; 35 rows resolved at
15M) and 5 third-only escalation rows (gate decisive at 15M, third pair
resolving only at 30M: r1078, r1084, r1095, r1114, r1117). This kit
re-verifies that publication on an independent host without re-running
any search: every published aggregate is re-derived from the raw
transcripts in a byte-exact mirror of the 175th kit. With this kit the
contiguous second-host-verified frontier interval extends to rows
1075..1341 (267 rows).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (5690
included) are UNKNOWN at all times. No verdict is consumed by this
verification; all rows remain adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.**

## Mirror intake (zero manual transcription)

- All 68 kit files fetched from live main via the GitHub App
  connector and written programmatically (fetch result written
  through the file-system write tool; no manual retyping).
  `MANIFEST-sha256`: 67/67 file hashes exact, README pinned hash
  (`bcab9ef8818ddf0ad440ce7f61b737217b3ce5ab1cae87509825db1111dcbd62`)
  exact; MANIFEST self-hash pinned
  `35c593b1b101a381d1ca76e5fe94267ed0d7cb8da9fbd3b6ab6084bd6c174697`.
- Working directory staged under the persistent knowledge mount from
  the start (202nd-kit lesson applied).

## Re-derivation from raw transcripts (17 gates, ALL PASS)

- k18cal: 2 passes node-exact `88,0,15000000,2,2794769`, third
  prefix `third,k18cal,5,88,88,2,3206199,1825665` with ttOverwrites
  66,792 and quads 95,670, k18 input pin exact.
- Gate transcripts: 1,136 tagged lines = 53 rows x 4 passes x 4
  lines at 15M plus 18 escalated rows x 4 passes x 4 lines at 30M;
  per row the replay fields 4-8 are node-exact across the 4 passes
  at each cap; 15 escalated rows decisive at 30M, the 3 indef rows
  (r1079/r1112/r1119) node-exact INDET with nodes == budget+1;
  keys/legal vs facts 53/53.
- Third transcripts: 126 lines; 50 resolving A/B pairs node-identical
  on fields 1-8,10- (wallS excluded); 5 third-only escalation rows
  (pair resolving at 30M after a decisive 15M gate); the 3 indef
  rows A-only `runlimit:cap` at both caps (nodes 15,000,001 /
  30,000,001); keys/legal vs facts.
- Two-implementation agreement 50/50 decisive rows (gate verdict ==
  third verdict); the 3 indef rows are INDET on both implementations.
- `results-gate-5690.csv` re-derived byte-exact (54 lines; indef rows
  carry the disclosed `30000000,0,30000000,None...` form).
- `verify-report-5690.txt` re-derived byte-exact: win=19 loss=31
  indef=3, indef_rows=[1079, 1112, 1119], two_impl 50/50, BAD=0.
- README pins node-exact: largest decisive row r1099 (LOSS, gate
  22,033,675 / third 26,296,016 @30M), indef third A-side expansion
  15,172,778 / 15,424,986 / 15,296,022, segment node sums
  656,847,387 (gate) / 669,173,584 (third).
- Third-only escalation rows exactly [1078, 1084, 1095, 1114, 1117]
  (gate decisive @15M, third pair resolving @30M).
- Lane log forensics: 8 driver-session banners (pids
  460/254/384/482/302/3257/251/11574, bin/third pins on every
  banner), exactly one k18cal OK line (01:22:53, gate pin +
  third-pair-prefix-ok), 53 gate lines == transcripts node-exactly
  (35 @15M + 15 @30M + 3 gate-indef-30m), 20 escalation lines (18
  rows + the disclosed duplicate lines r1093/r1119), 52 third-pair
  lines (49 rows + disclosed duplicates r1090/r1095/r1118; r1093's
  third line lost to the disclosed clobber), 3 third-INDET lines,
  62 STARTs (52 unique rows; r1094's START lost to the clobber; 10
  duplicated rows r1080/r1084/r1085/r1093/r1098/r1099/r1111/r1112/
  r1119/r1124) all key/legal == facts, 174 SKIP lines, DONE
  09:45:34Z.
- queue 1075..1127 in order; facts 53 rows; per-row input files
  key/legal vs facts 53/53.
- README protocol pins present (gate binary sha, third_impl sha,
  worklist sha, k18 calibration pins, largest row, indef third
  nodes, segment sums).
- Re-derivation record shipped as output/rederivation-data.json
  (deterministic JSON, byte-compared every run, gate 4.1; the indef
  rows carry `third_*: null` fields by design, so their transcript
  details live only in the transcript-pinning gates).

## Honesty / incident notes

- The 175th kit's lane log carries the disclosed cross-environment
  duplicate-driver incident (2026-12-07 09:07:39-09:20:24Z, fully
  disclosed in the 175th kit README and session log). The clobber
  losses this driver pins (r1093's third-pair line, r1094's START
  line) and the duplicate lines it whitelists (escalation dups
  r1093/r1119, third dups r1090/r1095/r1118, 10 duplicated START
  rows) are the machine-checked footprint of that same incident:
  the 175th README describes it as absent 09:07:56Z SKIP/START
  lines and interleaved r1118-r1120 lines. The raw per-pass files
  and .done records are the ground truth and are unaffected; every
  verdict here is re-derived from the raw transcripts, not the log.
- The single k18cal OK line is consistent with the driver's
  `k18cal.gate.ok` completion marker short-circuiting the guard on
  restarts (the 175th README's "re-derived on every restart"
  phrasing overstates the restart behavior, the same honesty note
  as the 205th kit; the calibration itself was verified byte-exact
  at battery start and re-derived byte-exact here).
- The 3 gate-indef rows (r1079/r1112/r1119) remain INDET within this
  kit's records; their 100M resolution belongs to the 177th kit
  (itself verified by the 180th/188th hosts) and is not consumed
  here.

## Tamper controls (live-measured, all fail-closed)

Each tamper was applied to a scratch copy of the mirror (T14: to the
kit's own shipped JSON, restored byte-exact afterwards) and the driver
was run against it; the listed gates failed in every case, rc=1, no
false PASS. T2/T2b append byte-identical duplicate lines
(semantically inert; detected by the line-count gates; disclosed).
Unlike the 205th kit's T13, this driver treats a deleted third B
line as a data mismatch rather than an exception: T13 fails closed
across 8 gates without crashing. T15/T16 (indef third transcript
node bumps) do not trip 4.1 because the indef rows' third details
are intentionally absent from the JSON record (disclosed above).

- T1 (mirror MANIFEST blank-line append): {1.3, 4.1}
- T2 (duplicate gate line, inert, disclosed): {1.2, 2.2}
- T2b (duplicate third line): {1.2, 2.3}
- T3 (gate pp1 nodes bump r1075): {1.2, 2.2, 2.5, 2.7, 3.1, 4.1}
- T3b (third A nodes bump r1076): {1.2, 2.3, 2.5, 2.7, 3.1, 4.1}
- T4 (shipped CSV verdict flip r1075): {1.2, 2.5}
- T5 (verify-report win count): {1.2, 2.6}
- T5b (verify-report win_rows): {1.2, 2.6}
- T6 (lane log gate line removed): {1.2, 3.1}
- T7 (lane log banner pid): {1.2, 3.1}
- T8 (queue row dropped): {1.2, 3.2}
- T9 (facts legal bump r1075): {1.2, 2.2, 2.3, 2.5, 3.1, 3.2, 4.1}
- T10 (README worklist sha tamper): {1.2, 3.3}
- T11 (k18cal nodes bump): {1.2, 2.1}
- T12 (third A key tamper r1077): {1.2, 2.3}
- T13 (third B line deleted r1077): {1.2, 2.3, 2.4, 2.5, 2.6, 2.7, 3.1, 4.1} (fail-closed, no crash)
- T14 (shipped rederivation-data.json +1B, restored): {4.1}
- T15 (indef third A expansion bump r1079 @30M): {1.2, 2.7}
- T16 (indef third A nodes-field bump r1079 @30M): {1.2, 2.3, 2.7}
- T17 (verify-report indef count): {1.2, 2.6}
- T18 (lane log escalation gate line removed r1093): {1.2, 3.1}

## Reproduction

```
python3 scripts/verify-5690-battery-shv-two-hundred-sixth-host.py <mirror-175>
```

The mirror is the published 175th kit directory
(`research/experiments/n11-class5690-segment-1075-1127-battery-one-hundred-seventy-fifth-host`)
fetched byte-exact from main; the driver re-derives everything from
its raw transcripts. Capture convention: driver stdout plus the
`rc=0`/`rc=1` line; 3 consecutive runs byte-identical.

## Epistemic state

Standard 11x11 empty board UNKNOWN. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (5690 included) remain UNKNOWN. Nothing in this kit
adopts a verdict, flips a class status, or claims a board outcome.
All rows are adoption-pending scratch; WIN/LOSS adjudication belongs
to the chain owner. Node counts are df-pn bookkeeping, not distance
or depth claims. check.py/build.py not run (sandbox has no repo
clone; customary disclosure). Host computer unreachable (scheduled
task run).
