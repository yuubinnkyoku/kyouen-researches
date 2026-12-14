# n11 pin-horizon forward side batch 5 claim (2026-12-14 long-term lane session 1620z, ~16:40Z)

## Scope (claim-before-measure)

Six more cheap future pin obligations from the 1515z dup-audit
pin-horizon decomposition (kit 454bcc55 / addendum 49d56e5a,
`output/pin-horizon.json`), selected as the next-cheapest by
partner gate node count among obligations not yet discharged
(1530z/1540z/1545z/1600z batches: 15 unique rows) and not claimed
by the 1615z batch 4 (r9629/r15030/r8024/r16683/r54091, claim
1f1f2565). Each target row is the UNMEASURED member of a
duplicate-key group of the pinned probe worklist (sha256
`202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
re-verified this session) whose partner is already measured by a
completed lane:

| row | partner | key | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|-------|----------------------|----------------------|
| r24342 | r2173 | 1152921504741244928:0 | 86 | 919 | 1016 (172nd) |
| r32524 | r2198 | 1297071877054791808:8 | 94 | 1088 | 1016 (172nd) |
| r44971 | r2198 | 1297071877054791808:8 | 94 | 1054 | 1016 (172nd) |
| r40247 | r935 | 1152921573594759172:16 | 91 | 21857 | 23482 (154th) |
| r13404 | r2245 | 1152923737989840896:262272 | 86 | 9176 | 6203 (173rd) |
| r12655 | r2197 | 3602914886268485632:8 | 90 | 6503 | 1016 (172nd) |

NOTE (disclosed): r32524, r44971 and r2198 share one key
(1297071877054791808:8) — a 3-member dup group, not exactly-2.
Both unmeasured members are measured here, making the group fully
cross-checked with three decisive members.

## Expected partner ledgers (pinned verbatim, re-read this session from the lane outputs on the knowledge mount; all partners verified 4-pass gate node-exact)

- r24342: gate fields4-8 = `86,0,15000000,2,2280500`; third fields3-8,10- =
  `5,86,86,2,2577372,1541920,1152921504741244928,0,clean,quads=95670,ttOverwrites=11796,memoPower=22`
- r32524: gate = `94,0,15000000,2,2280500`; third =
  `5,94,94,2,2577372,1541920,1297071877054791808,8,clean,quads=95670,ttOverwrites=11796,memoPower=22`
- r44971: same partner ledger as r32524 (same key)
- r40247: gate = `91,0,15000000,2,2297984`; third =
  `5,91,91,2,2610112,1551887,1152921573594759172,16,clean,quads=95670,ttOverwrites=12840,memoPower=22`
- r13404: gate = `86,0,15000000,2,2300626`; third =
  `5,86,86,2,2597000,1536871,1152923737989840896,262272,clean,quads=95670,ttOverwrites=11404,memoPower=22`
- r12655: gate = `90,0,15000000,2,2319350`; third =
  `5,90,90,2,2644378,1528750,3602914886268485632,8,clean,quads=95670,ttOverwrites=12759,memoPower=22`

## Protocol (identical to the 1530z series, kit 2aa7bc5a)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (pinned host_bin `36542394eb3f7ab0...`); third =
pinned third_impl.js `08ea958f...` A/B pair @15M node-identical on
fields 1-8,10- (wallS excluded). Caps match the partners' caps
(15M/15M). HARDENED (empty/short/corrupt output = hard error, never
INDET) and RESUME-SAFE. Source lane for the binaries:
`_n11-172nd-class1016-lane` (a partner lane; both pins re-verified
byte-exact this session). Bank on the knowledge mount:
`_n11-pinhorizon-side-1620z-20261214-bank`. Partner comparison is
IN-DRIVER against the pinned expected values above; disagreement
would be logged PINHZ_CONFLICT without aborting remaining rows.
Single-threaded, nice 19; fleet-wide briefly 5 single-threaded
processes (4 lane drivers in other containers + this batch), back
within the ~4-parallel guideline at completion.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no
repo checkout; standing disclosure).
