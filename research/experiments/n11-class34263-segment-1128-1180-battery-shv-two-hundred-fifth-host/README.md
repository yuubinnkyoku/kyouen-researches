# n11 205th host: second-host verification of the 173rd kit (class-34263 segment 1128-1180 battery)

Experiment date: 2026-12-07 (~16:3x-17:xxZ session). The 173rd kit
(published by the 173rd-host session) measured probe-worklist rows
1128..1180 (53 rows, all serving_class 34263) with 4 fresh-cold gate
passes per row at 15M and a pinned third_impl A/B pair, resolving
53/53 rows with zero 30M escalations (the lightest segment of the
battery series): 4 WIN (r1136, r1137, r1170, r1180), 49 LOSS. This
kit re-verifies that publication on an independent host without
re-running any search: every published aggregate is re-derived from
the raw transcripts in a byte-exact mirror of the 173rd kit.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (34263
included) are UNKNOWN at all times. No verdict is consumed by this
verification; all rows remain adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.**

## Mirror intake (zero manual transcription)

- All 68 kit files fetched from live main via the GitHub App
  connector and written programmatically (fetch result written
  through the file-system write tool; no manual retyping).
  `MANIFEST-sha256`: 67/67 file hashes exact, README pinned hash
  exact; MANIFEST self-hash pinned
  `588c225117e7c36003e1b2bb3f95c37a849747682a3d76d7cf412fe1202ce0f5`.
- Working directory staged under the persistent knowledge mount from
  the start (202nd-kit lesson applied).

## Re-derivation from raw transcripts (18 gates, ALL PASS)

- k18cal: 2 passes node-exact `88,0,15000000,2,2794769`, third
  prefix `third,k18cal,5,88,88,2,3206199,1825665` with ttOverwrites
  66,792 and quads 95,670, k18 input pin exact.
- Gate transcripts: 848 tagged lines = 53 rows x 4 passes x 4 lines;
  per row the replay fields 4-8 are node-exact across the 4 passes;
  zero 30M lines (no escalations); every row decisive (result 1/2,
  nodes < budget); keys/legal vs facts 53/53.
- Third transcripts: 106 lines = 53 resolving A/B pairs, node-
  identical on fields 1-8,10- (wallS excluded), all `clean` at 15M,
  quads 95,670 throughout; keys/legal vs facts 53/53.
- Two-implementation agreement 53/53 (gate verdict == third verdict
  on every row).
- `results-gate-34263.csv` re-derived byte-exact (54 lines).
- `verify-report-34263.txt` re-derived byte-exact: win=4 loss=49
  indef=0, win_rows=[1136, 1137, 1170, 1180], two_impl 53/53,
  BAD=0.
- WIN rows node-exact vs the published pins (gate/third @15M):
  r1136 5,638,052/6,602,327; r1137 3,306,094/3,804,765; r1170
  9,024,422/10,600,882; r1180 3,443,598/3,874,483.
- Cross-segment duplicates re-measured fresh and node-exact vs the
  README pins: r1136=r668 (third 6,602,327 / exp 3,739,685 / ttO
  2,413,231), r1137=r703 (third 3,804,765 / exp 2,108,283 / ttO
  211,137), both WIN.
- Largest row r1164 (LOSS) node-exact vs the README pin (gate
  12,515,248 / third 14,478,356) and confirmed as the segment max on
  both implementations.
- Lane log: 7 driver-session banners (pids 461/255/385/545/215/192/
  216, bin/third pins on every banner), exactly one k18cal OK line
  (01:22:53, gate pin + third-pair-prefix-ok), 53 gate lines and 53
  third lines all matching the transcripts node-exactly, 59 row
  STARTs (53 unique + 6 restart duplicates r1144/r1149/r1151/r1155/
  r1156/r1172) with key/legal == facts, 159 SKIP lines, zero
  escalation lines, DONE 06:20:47Z. Honesty note: the single k18cal
  line is consistent with the driver's `k18cal.gate.ok` completion
  marker short-circuiting the guard on restarts (the README's
  "re-derived on every restart" phrasing overstates the restart
  behavior; the calibration itself was verified byte-exact at
  battery start and the marker survived the incidents).
- queue 1128..1180 in order; facts 53 rows; per-row input files
  key/legal vs facts 53/53.
- README protocol pins present (gate binary sha, third_impl sha,
  worklist sha, k18 calibration pins).
- Re-derivation record shipped as output/rederivation-data.json
  (deterministic JSON, byte-compared every run, gate 4.1).

## Tamper controls (live-measured, all fail-closed)

Each tamper was applied to a scratch copy of the mirror (T14: to the
kit's own shipped JSON, restored byte-exact afterwards) and the
driver was run against it; the listed gates failed in every case (no
false PASS). T2 appends a byte-identical duplicate line (semantically
inert; detected by the line-count gates; disclosed). T13 (third B
line deleted) additionally crashes fail-closed at gate 2.5 after
gates 2.3/2.4 fail (KeyError on the missing resolving pair; 157th-
convention crash disclosure). T1 appends a blank line to the mirror
MANIFEST: the 67 entry hashes still verify (gate 1.2 passes; blank
lines are stripped by the reader), the self-hash and the JSON's
pinned mirror hash catch it (gates 1.3/4.1).

- T1 (mirror MANIFEST blank-line append): {1.3, 4.1}
- T2 (duplicate gate line, inert, disclosed): {1.2, 2.2}
- T2b (duplicate third line): {1.2, 2.3}
- T3 (gate pp1 nodes bump r1128): {1.2, 2.2, 2.5, 3.1, 4.1}
- T3b (third A nodes bump r1129): {1.2, 2.3, 2.5, 3.1, 4.1}
- T4 (shipped CSV verdict flip r1128): {1.2, 2.5}
- T5 (verify-report win count): {1.2, 2.6}
- T5b (verify-report win_rows): {1.2, 2.6}
- T6 (lane log gate line removed): {1.2, 3.1}
- T7 (lane log banner pid): {1.2, 3.1}
- T8 (queue row dropped): {1.2, 3.2}
- T9 (facts legal bump r1128): {1.2, 2.2, 2.3, 2.5, 3.1, 3.2, 4.1}
- T10 (README worklist sha tamper): {1.2, 3.3}
- T11 (k18cal nodes bump): {1.2, 2.1}
- T12 (third A key tamper r1130): {1.2, 2.3}
- T13 (third B line deleted r1130): {1.2, 2.3, 2.4} + fail-closed crash at 2.5
- T14 (shipped rederivation-data.json +1B, restored): {4.1}

## Reproduction

```
python3 scripts/verify-34263-battery-shv-two-hundred-fifth-host.py <mirror-173>
```

The mirror is the published 173rd kit directory
(`research/experiments/n11-class34263-segment-1128-1180-battery-one-hundred-seventy-third-host`)
fetched byte-exact from main; the driver re-derives everything from
its raw transcripts. Capture convention: driver stdout plus the
`rc=0`/`rc=1` line; 3 consecutive runs byte-identical.

## Epistemic state

Standard 11x11 empty board UNKNOWN. Every 19 central-reply root,
both second stones {60, 27}, both third replies {100, 108}, and all
closure classes (34263 included) remain UNKNOWN. Nothing in this kit
adopts a verdict, flips a class status, or claims a board outcome.
All rows are adoption-pending scratch; WIN/LOSS adjudication belongs
to the chain owner. Node counts are df-pn bookkeeping, not distance
or depth claims. check.py/build.py not run (sandbox has no repo
clone; customary disclosure). Host computer unreachable (scheduled
task run).
