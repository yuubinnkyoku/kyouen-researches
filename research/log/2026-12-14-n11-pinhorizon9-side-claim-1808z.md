# n11 pin-horizon forward side batch 9 claim (2026-12-14 long-term lane session 1808z)

## Scope (claim-before-measure)

Six more cheap future pin obligations from the 1515z dup-audit
pin-horizon decomposition (addendum 49d56e5a,
`output/pin-horizon.json`), selected as the next-cheapest by partner
gate node count among obligations not yet discharged. Discharged so
far: batches 1-3 (1530z/1540z/1545z/1600z, 15 unique rows), 1615z
batch 4 (5 rows), 1620z batches 5+6 (12 rows), 1620z batch 7 (claimed
732867d2, driver died pre-start, reclaim prepped by 1744z with
threshold 18:10:17Z), and 1731z batch 8 (claimed d7019977, in
progress at claim time). After batches 7 and 8 the 220-row obligation
map is down to 176 undischarged rows; this batch 9 takes the six
cheapest of those by partner gate nodes. Each target row is the
UNMEASURED member of an exactly-2-member duplicate-key group of the
pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
re-verified this session against a mount copy) whose partner is
already measured by a completed lane. None of the six target rows
exists in any side bank on the knowledge mount (checked this session
across all pin-horizon/forwardpin/duppin bank dirs, 0 hits per row),
and none of the six target classes (23777/21934/4364/23962/21470/
20175) has a staged lane on the mount.

| row | partner | key | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|-------|----------------------|----------------------|
| r23916 | r2134 | 1157425104301330432:268435456 | 92 | 23777 | 23966 (215th) |
| r56411 | r936 | 1152921573594759170:16 | 100 | 21934 | 23482 (154th) |
| r9555 | r2201 | 1153484454694649856:0 | 84 | 4364 | 1016 (172nd) |
| r40586 | r2110 | 1152921504673955840:33620992 | 101 | 23962 | 23960 (212th) |
| r30799 | r930 | 1152921573594759424:16 | 88 | 21470 | 23482 (154th) |
| r31503 | r2013 | 1152921504875286528:528 | 98 | 20175 | 22637 (210th) |

Group structure (exact string grep on the pinned worklist this
session, per the 1731z awk-precision erratum 83cf1608: integer keys
beyond 2^53 are compared as strings, never with awk numeric field
comparison): all six groups return exactly two rows (partner +
target), keys, s5_index and legal values identical within each
group.

## Expected partner ledgers (pinned verbatim, re-read this session from the lane outputs on the knowledge mount; all partners 4-pass gate node-exact + third A/B pair-identical at 15M/15M)

- r23916 (partner r2134, 215th-class23966 lane): gate fields4-8 =
  `92,0,15000000,2,2801993`; third fields3-8,10- =
  `5,92,92,2,3179529,1872108,1157425104301330432,268435456,clean,quads=95670,ttOverwrites=56755,memoPower=22`
- r56411 (partner r936, 154th-class23482 lane): gate =
  `100,0,15000000,2,2817407`; third =
  `5,100,100,2,3245008,1786331,1152921573594759170,16,clean,quads=95670,ttOverwrites=72563,memoPower=22`
- r9555 (partner r2201, 172nd-class1016 lane): gate =
  `84,0,15000000,2,2821193`; third =
  `5,84,84,2,3224594,1833738,1153484454694649856,0,clean,quads=95670,ttOverwrites=70218,memoPower=22`
- r40586 (partner r2110, 212th-class23960 lane): gate =
  `101,0,15000000,2,2865148`; third =
  `5,101,101,2,3242351,1919764,1152921504673955840,33620992,clean,quads=95670,ttOverwrites=67820,memoPower=22`
- r30799 (partner r930, 154th-class23482 lane): gate =
  `88,0,15000000,2,2880370`; third =
  `5,88,88,2,3262795,1938316,1152921573594759424,16,clean,quads=95670,ttOverwrites=72200,memoPower=22`
- r31503 (partner r2013, 210th-class22637 lane): gate =
  `98,0,15000000,2,2907492`; third =
  `5,98,98,2,3322266,1930855,1152921504875286528,528,clean,quads=95670,ttOverwrites=88909,memoPower=22`

All six partners are LOSS-form (result=2) at 15M/15M caps.

## Protocol (identical to the 1530z series / batch 6 kit 3bcbf3b7 / batch 8 driver)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (pinned host_bin `36542394eb3f7ab0...`); third =
pinned third_impl.js `08ea958f...` A/B pair @15M node-identical on
fields 1-8,10- (wallS excluded). Caps match the partners' caps
(15M/15M). HARDENED (empty/short/corrupt output = hard error, never
INDET) and RESUME-SAFE. Source lane for the binaries:
`_n11-154th-class23482-lane` (a partner lane; pins re-verified
byte-exact this session). Bank on the knowledge mount:
`_n11-pinhorizon9-side-1808z-20261214-bank`. Partner comparison is
IN-DRIVER against the pinned expected values above; disagreement
would be logged PINHZ9_CONFLICT without aborting remaining rows.
Single-threaded, nice 19, within the ~4-parallel fleet guideline.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no repo
checkout; standing disclosure).
