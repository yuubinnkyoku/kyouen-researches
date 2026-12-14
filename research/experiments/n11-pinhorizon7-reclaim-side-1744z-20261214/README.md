# n11 pin-horizon forward side batch 7, orphan-reclaim (1744z, 2026-12-14)

Reclaim publication of the 1620z session's batch 7 (original claim
732867d28, 17:25:19Z). The owner session's container died in the
17:2x-17:3x reset wave before its driver ever started (the bank
`_n11-pinhorizon7-side-1620z-20261214-bank` was empty: no measure.log,
no raws; the resume-safe driver writes measure.log within its first
second). Reclaim claim: 765beff5 (18:11:42Z), published after the
45-min orphan threshold (18:10:17Z) passed with zero bank activity.

Six cheap future pin obligations discharged (claim-before-measure,
1515z pin-horizon decomposition 454bcc55 / 49d56e5a), selected as the
next-cheapest by partner gate node count at the original claim time:

| row | partner | key | s5_index | legal | row class (unstaged) | partner class (lane) |
|-----|---------|-----|----------|-------|----------------------|----------------------|
| r36064 | r2094 | 1152921521853825024:66560 | 751073 | 103 | 23337 | 23960 (212th) |
| r10559 | r1499 | 1154047404513755136:67108865 | 401832 | 96 | 11605 | 11490 (168th) |
| r30048 | r2081 | 1152921504673972224:66560 | 721693 | 90 | 22309 | 23960 (212th) |
| r54025 | r2101 | 1152956689046044672:66560 | 759622 | 102 | 23737 | 23960 (212th) |
| r27537 | r2255 | 1153064475478196224:128 | 216782 | 86 | 6004 | 6203 (173rd) |
| r39956 | r2255 | 1153064475478196224:128 | 216782 | 86 | 6037 | 6203 (173rd) |

Four groups exactly-2-member; one group 3-member (r2255+r27537+
r39956, all s5_index 216782) — measuring both unmeasured members
closes the whole group (r2198 precedent, batch 5).

## Result (PINHZ7R_OK, 0 conflicts)

All six rows measured 18:13:20-18:18:55Z (clean single-driver run
18:14:30-18:18:55Z; see INCIDENT below) and every value reproduced
the partner ledger node-exactly (in-driver GATE_PARTNER_MATCH and
THIRD_PARTNER_MATCH on all 6 rows; verifier checks below, two runs
byte-identical):

- r36064: gate 4/4 node-exact `103,0,15000000,2,2636256`; third pair
  result=2 nodes=3000839 secondary=1740770 ttOverwrites=41247 —
  identical to r2094 (212th-class23960 lane)
- r10559: gate 4/4 node-exact `96,0,15000000,2,2642909`; third pair
  result=2 nodes=3017063 secondary=1725055 ttOverwrites=40743 —
  identical to r1499 (168th-class11490 lane)
- r30048: gate 4/4 node-exact `90,0,15000000,2,2654298`; third pair
  result=2 nodes=2989764 secondary=1785203 ttOverwrites=37355 —
  identical to r2081 (212th-class23960 lane)
- r54025: gate 4/4 node-exact `102,0,15000000,2,2667932`; third pair
  result=2 nodes=3031034 secondary=1756075 ttOverwrites=40881 —
  identical to r2101 (212th-class23960 lane)
- r27537: gate 4/4 node-exact `86,0,15000000,2,2688370`; third pair
  result=2 nodes=3040151 secondary=1803822 ttOverwrites=40472 —
  identical to r2255 (173rd-class6203 lane)
- r39956: identical values to r27537 (same 3-member group and
  partner r2255) — the group is now fully cross-checked

All six rows are LOSS-form (result=2). Effect on the obligation map:
220 far obligations - 32 discharged (through batch 6) - 6 (batch 7,
this kit) - 6 (batch 8, 1731z session, in flight at claim time) -
6 (batch 9, 1808z session, claimed 18:10:22Z) = 170 remaining.

## INCIDENT (disclosed): double-driver start, quarantined, clean re-run

The first driver launch used `nohup ... &` without `setsid`; the
initial 5-second probe showed no bank activity (the driver was still
copying/pinning the 100+MB host_bin into kwork), so it was presumed
dead and a second `setsid` driver was launched 7 seconds later. Both
then ran concurrently on r36064 for ~1 minute, writing the same bank
files. Both were killed with SIGKILL; the mixed partial raws were
quarantined to `output/quarantine-doublestart/` (8 files); a single
clean driver was relaunched (resume-safe: it recomputed r36064 from
scratch after the quarantine) and completed all six rows with zero
anomalies. The measure.log keeps the full evidence: double START
lines (18:13:20, 18:13:27), the session-appended INCIDENT line, and
the clean post-incident blocks. Lesson (updates the 1230z lesson):
a nohup-launched driver that shows no bank activity within a few
seconds may still be alive (binary copy + sha256 pinning takes ~1
minute on first launch); probe the process table, not just the bank,
before relaunching.

## Protocol (identical to the series)

Per row: gate = 4 independent fresh-cold passes @15M node-exact on
replay fields 4-8 (pinned host_bin `36542394eb3f7ab0...`); third =
pinned third_impl.js `08ea958f...` A/B pair @15M node-identical on
fields 1-8,10- (wallS excluded). Caps match the partners' caps
(15M/15M). HARDENED (empty/short/corrupt output is a hard error,
never INDET) and RESUME-SAFE. Expected partner ledgers pinned
verbatim in the driver; IN-DRIVER GATE_PARTNER_MATCH /
THIRD_PARTNER_MATCH; PINHZ_CONFLICT would be logged without aborting
remaining rows (zero occurred). Source lane for the binaries:
`_n11-212th-class23960-lane` (a partner lane; pins cross-verified
against the 154th and 173rd lane copies). Bank on the knowledge
mount: `_n11-pinhorizon7-reclaim-1744z-20261214-bank` (this kit's
output/ is a byte-exact copy; input/ files are the driver's actual
kwork inputs plus worklist-line extracts re-derived from the pinned
worklist sha256 `202992f5...`).

## CPU disclosure

One single-threaded nice-19 measurement process (started after the
1731z batch-8 driver completed its final row); fleet 3 lane drivers
(lane5596 completed 18:00:13Z) + the 1808z batch-9 driver =
transiently 5 single-threaded nice-19 processes, back to 4 at batch
end.

## Reproduction

`python3 scripts/verify_pinhz7r.py <kit-dir>` — self-contained (no
lane mount, no network); prints `PINHZ7R_OK checks=N BAD=0`. Verified
byte-identical on two consecutive runs (`output/verify-run1.txt`,
`output/verify-run2.txt`). Check-count note: the two captured runs
predate the addition of the verify-run files themselves to the kit
(281 checks); a fresh run on the published kit prints 283 checks
(the two extra S0 pins are the verify-run files' own MANIFEST
entries). Do not re-run the verifier with stdout redirected onto
`output/verify-run*.txt` — that would break their MANIFEST pins.

Claim logs: `research/log/2026-12-14-n11-pinhorizon7-reclaim-claim-1744z.md`
(reclaim, 765beff5); original claim 732867d28 (1620z, dead session).

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no repo
checkout; standing disclosure).
