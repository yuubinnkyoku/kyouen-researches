# n11 pin-horizon forward side batch 10 claim (2026-12-14 long-term lane session 1808z, second batch)

## Scope (claim-before-measure)

Six more cheap future pin obligations from the 1515z dup-audit
pin-horizon decomposition (addendum 49d56e5a,
`output/pin-horizon.json`), continuing the next-cheapest-by-partner-
gate-nodes selection after this session's batch 9 (claim d1860eda,
kit 3fcd7e1d + 074cbf8c, PINHZ9_OK). Cumulative discharged before
this batch 10: batches 1-3 (15 rows), batch 4 (5), batches 5+6 (12),
batch 7 (reclaim in progress by 1744z, claim 765beff53), batch 8
(kit 8437110dc + 8f428802d by 1731z), batch 9 (6). After batch 9 the
220-row obligation map is at 170 undischarged rows; this batch 10
takes the six cheapest of those by partner gate nodes. Each target
row is the UNMEASURED member of an exactly-2-member duplicate-key
group of the pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
re-verified this session against a mount copy) whose partner is
already measured by a completed lane. None of the six target rows
exists in any side bank on the knowledge mount (checked this
session, 0 hits per row), and none of the six target classes
(23283/21934/23965/34306/22239/20080) has a staged lane on the
mount.

| row | partner | key | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|-------|----------------------|----------------------|
| r54440 | r2093 | 1152921513263890432:66560 | 107 | 23283 | 23960 (212th) |
| r56425 | r2077 | 1152921504673956352:66560 | 108 | 21934 | 23960 (212th) |
| r54236 | r2106 | 1157425172953694210:268435456 | 104 | 23965 | 23960 (212th) |
| r9030 | r1613 | 1153202979583557888:4311744512 | 88 | 34306 | 15453 (170th) |
| r44425 | r2080 | 1152921504673964032:66560 | 103 | 22239 | 23960 (212th) |
| r48495 | r926 | 1155173373408444416:16 | 96 | 20080 | 23482 (154th) |

Group structure (exact string grep on the pinned worklist this
session, per the 1731z awk-precision erratum 83cf1608): all six
groups return exactly two rows (partner + target), keys, s5_index
and legal values identical within each group.

## Expected partner ledgers (pinned verbatim, re-read this session from the lane outputs on the knowledge mount; all partners 4-pass gate node-exact + third A/B pair-identical at 15M/15M)

- r54440 (partner r2093, 212th-class23960 lane): gate fields4-8 =
  `107,0,15000000,2,2915752`; third fields3-8,10- =
  `5,107,107,2,3327426,1901285,1152921513263890432,66560,clean,quads=95670,ttOverwrites=88620,memoPower=22`
- r56425 (partner r2077, 212th-class23960 lane): gate =
  `108,0,15000000,2,2929917`; third =
  `5,108,108,2,3354211,1912806,1152921504673956352,66560,clean,quads=95670,ttOverwrites=93078,memoPower=22`
- r54236 (partner r2106, 212th-class23960 lane): gate =
  `104,0,15000000,2,2975005`; third =
  `5,104,104,2,3398943,1937457,1157425172953694210,268435456,clean,quads=95670,ttOverwrites=96596,memoPower=22`
- r9030 (partner r1613, 170th-class15453 lane): gate =
  `88,0,15000000,1,2985233`; third =
  `5,88,88,1,3434613,1897423,1153202979583557888,4311744512,clean,quads=95670,ttOverwrites=99264,memoPower=22`
- r44425 (partner r2080, 212th-class23960 lane): gate =
  `103,0,15000000,2,2991377`; third =
  `5,103,103,2,3401547,1968255,1152921504673964032,66560,clean,quads=95670,ttOverwrites=96068,memoPower=22`
- r48495 (partner r926, 154th-class23482 lane): gate =
  `96,0,15000000,2,3007142`; third =
  `5,96,96,2,3452407,1948523,1155173373408444416,16,clean,quads=95670,ttOverwrites=115566,memoPower=22`

Five partners are LOSS-form (result=2); r1613 (r9030's partner) is
WIN-form (result=1). All at 15M/15M caps.

## Protocol (identical to batch 9 / the 1530z series)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (pinned host_bin `36542394eb3f7ab0...`); third =
pinned third_impl.js `08ea958f...` A/B pair @15M node-identical on
fields 1-8,10- (wallS excluded). Caps match the partners' caps
(15M/15M). HARDENED (empty/short/corrupt output = hard error, never
INDET) and RESUME-SAFE. Source lane for the binaries:
`_n11-154th-class23482-lane` (a partner lane; pins re-verified
byte-exact this session). Bank on the knowledge mount:
`_n11-pinhorizon10-side-1808z-20261214-bank`. Partner comparison is
IN-DRIVER against the pinned expected values above; disagreement
would be logged PINHZ10_CONFLICT without aborting remaining rows.
Single-threaded, nice 19, within the ~4-parallel fleet guideline.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no repo
checkout; standing disclosure).
