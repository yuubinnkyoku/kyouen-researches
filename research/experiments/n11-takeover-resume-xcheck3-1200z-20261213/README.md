# n11 takeover-resume xcheck #3 (2026-12-13 1200z long-term lane session): ~12:05Z fleet-wide wipe zero-loss, all 4 lanes machine-verified

## Context

At ~12:05Z a container reclaim killed four n11 lane drivers at once:
the three 1100z-owned lanes (4137 / 7791 / 20418, documented in the
1100z reclaim #3 claim, commit 60158faf, log
`research/log/2026-12-13-n11-reclaim3-fleet-relaunch-claim-1212z.md`)
and the 1000z-owned class-4725 lane (driver pid 5351, launched 11:53:04Z
per claim 96b54b5b; last write 12:05:56Z, mid third-pair of r2336).
The 1100z session relaunched its three lanes at 12:07-12:10Z and did
not touch 4725; this session took over 4725 (claim 6a4d3cc6, log
`research/log/2026-12-13-n11-4725-takeover-resume-claim-1218z.md`)
and relaunched it resume-safe at 12:18:35Z (LANE4725_START pid=380,
deadline 1797178715 = 16:18:35Z, pins re-verified byte-exact).

This kit machine-verifies, read-only, that the wipe + relaunch cycle
lost ZERO completed passes on all four lanes, and records the 4725
lane state at takeover.

## Method

- `scripts/resume_xcheck_4725.py` (new, adapted from the published
  takeover-resume xcheck kit
  `research/experiments/n11-takeover-resume-xcheck-1000z-20261213/`):
  parses lane4725.log for every completed gate battery line and third
  pair line, re-derives each from the raw output files only (per-pass
  replay fields 4-8 node-exactness, .done/.third.done markers, third
  A/B identity on fields 1-8,10- wallS excluded), verifies the
  12:18:35Z relaunch SKIP scan (every SKIPped row fully done; subset
  check, since later rows complete as the lane progresses), and checks
  that every gate pass file on disk carries its "# replay_done"
  completion marker (interrupted passes are detectable).
- The published `resume_xcheck.py` (referenced kit above, verbatim
  re-run, output in `output/xcheck-1100z-lanes-recheck.log`) covers
  the three 1100z lanes with the same log-vs-raw re-derivation.
- `output/assembler-midflight-dryrun-1219z.log`: the pinned lane
  assembler `scripts/assemble_lane4725.py` run read-only-mid-flight
  at 12:19Z on the takeover state (generated CSV/report captured to
  the kit, then removed from the lane output dir to keep it
  driver-only; the lane output dir was restored and verified clean).

## Results

- 4725 lane (state at 12:27Z, 6 rows fully done incl. r2336 completed
  post-relaunch at 12:21:02Z, third pair node-identical cap=30M
  result=1 nodes=24769206, third/gate ratio 1.1801 in-band):
  **MATCH=15 BAD=0**. The 12:05Z wipe + 12:18Z relaunch lost zero
  completed passes; r2336's interrupted third pair (third.A.15000000
  INDET record kept, B/30M absent at death) resumed correctly at
  cap 30M per the pinned driver logic.
- 1100z lanes recheck (12:26Z): lane 4137 MATCH=35 BAD=0, lane 7791
  MATCH=80 BAD=0, lane 20418 MATCH=64 BAD=0, **TOTAL MATCH=179 BAD=0**.
  This independently machine-verifies the 1100z reclaim #3 claim's
  "zero completed-pass loss" statement for its three lanes (the claim
  itself argued from the guard design; this is the raw-level
  re-derivation).
- 4725 assembler mid-flight at 12:19Z: rows_total=56 measured=5
  pending=51, win=2 (r2333, r2336) loss=3 indef=0, two_impl_measured=4
  agree=4, **BAD=0**.

## Re-runnability

Both scripts are read-only against the lane output dirs and can be
re-run at any time; MATCH counts grow as the lanes progress. The
assembler dry-run regenerates results-gate-4725.csv /
verify-report-4725.txt inside the lane output dir and must be followed
by removal of those two files (driver-only convention).

## Epistemics

Standard 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes are df-pn ledger counts, not distances. check.py/build.py not
run (no repo checkout; n11-lane convention). Scheduled task; user's
computer not reachable.
