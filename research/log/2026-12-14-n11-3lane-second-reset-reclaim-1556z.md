# n11 3-lane second-reset reclaim claim (2026-12-14 long-term lane session, ~15:56Z)

## What happened: second hosting-container reset at ~15:53Z

The 1450z session's container (which hosted the three drivers
relaunched at 14:54Z after the 14:37Z reset, plus the 1545z
pin-horizon batch driver) was reset again at ~15:53Z. Evidence
(machine-read 15:54-15:56Z):

- lane4725.log mtime frozen at 15:52:58 (START r2357), no advance
  over a 45s observation window.
- lane6239.log and lane8247.log are GONE (the drivers held them
  open in append mode; the reset lost the unsynced tail). Same for
  the batch driver's fwdpin1545.log.
- All measurement files survived (written once and closed):
  lane4725 50 .done files (r2332-r2356 gate+third), lane6239
  r2451-r2456 done (r2457 mid-gate pp2-3), lane8247 through r2573
  done (r2575 mid-gate pp1-2), batch bank r23952/r23933/r40461/
  r30820/r34849/r31507 fully done + r21162 gate done (third
  pending), r48489 untouched.
- LESSON (reset mortality, refines the 14:37Z diagnosis): files
  held open for append across a container reset can be LOST
  entirely, while once-written-and-closed files survive. Lane logs
  are therefore NOT durable evidence; the .done / .third.done /
  per-pass .out files are. Nothing in the measurement record was
  lost.
- lane5596 (1505z session's container) is UNAFFECTED and
  progressing (r2406 done 15:54:51Z, new files at 15:56Z).

## Orphan observations (recorded, no action taken here)

- The 1530z session's bank (_n11-pinhorizon-side-1530z-20261214-bank,
  claim b4e0172d for r52025/r19133/r3625) has an EMPTY output dir
  as of 15:55Z, 22 minutes after its claim, while its container
  appears alive (lane5596 progressing). Its measurement is not
  visible on the mount; flagged for that session's own recovery.
- Empty bank dirs _n11-pinhorizon-side-1540z-20261214-bank and
  _n11-pinhorizon-side-1600z-20261214-bank exist with no content
  (unknown provenance; no facts.txt, no output). No conflict with
  this session's 1545z batch (disjoint rows by construction).

## Takeover scope (this session, which already holds the lanes)

Relaunch lane4725 / lane6239 / lane8247 under this session's new
container (same pinned scripts, setsid nohup nice -n 19, deadline
+7200s safety stop) and resume the 1545z batch driver (claim
370db849; resume-safe: done rows/passes/sides skipped, r21162
resumes at third, r48489 full row). Pins unchanged and re-verified
byte-exact before relaunch (worklist 202992f5, host_bin 36542394,
third_impl 08ea958f, k18 40a6aa78). The SKIP scans re-verify all
done rows on relaunch. 4 single-threaded processes in this
container, within the ~4-parallel guideline.

## Epistemic state (unchanged)

Standard 11x11 empty board remains UNKNOWN. result=1/2 values are
per-row df-pn gate results, not board verdicts; verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. check.py/build.py not run (no
repo checkout; standing disclosure).
