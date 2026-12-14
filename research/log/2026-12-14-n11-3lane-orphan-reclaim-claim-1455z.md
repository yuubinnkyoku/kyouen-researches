# n11 3-lane orphan-reclaim claim (2026-12-14 long-term lane session, ~14:55Z)

## What happened: all three fleet drivers died with their container at ~14:37Z

The 1230z-session fleet (lane4725 relaunch claim 2035e4d4, lane6239
launch claim 6214c086, lane8247 launch claim b30c025a) stopped
mid-row simultaneously: the newest file in each of the three lane
output dirs is timestamped 14:36-14:37Z (observation at ~14:52Z,
15+ min silent; a 15M gate pass at the fleet-normal rate produces a
per-pass .out within minutes — this is far beyond one full
pass-cycle of lag, the death-diagnosis threshold in the lane
READMEs). Simultaneous triple stop = hosting-container reset, the
known mortality pattern. No n11 claim or publication from any
session since 14:31Z (latest main commits are the fast-lane B4T9 /
K2339 series, non-overlapping files).

Zero completed-work loss: per-pass `# replay_done` guards + per-row
`.done` / `.third.done` guards are intact on the knowledge mount;
the SKIP scan on relaunch re-verifies them.

## Lane state at reclaim (machine-read this session, 14:52-14:55Z)

- lane4725 (`_n11-175th-class4725-lane`, queue r2332-r2387):
  gate+third done r2332-r2351 (20 rows; r2340/r2341/r2343 indef per
  results CSV, r2348 gate-indef-30m, r2350 gate-indef-30m+third-indef).
  r2352 gate pp1-3 done @15M, node-exact 3/3 result=1 @11,205,156;
  pp4 + third pending. 36 rows fresh.
  - Cross-check vs esc4725 harvest kit (claim 876f21f9): lane
    re-measurement r2349 (1@17,645,335 + third 1@21,298,718) and
    r2351 (2@2,905,006 + third 2@3,279,600) are node-exact matches
    to the harvest ledger; r2352 pp1-3 (1@11,205,156) also matches.
    The third independent confirmation of the esc battery rows
    (r2312 precedent) is forming as the lane progresses.
- lane6239 (`_n11-221st-class6239-lane`, queue r2444-r2499):
  gate done r2444-r2451 (8 rows; r2449 resolved at 30M escalation
  result=1 @21,460,696), third done r2444-r2450 (7 rows).
  r2451 gate done (result=2 @14,476,296 @15M), third pending.
  48 rows fresh (r2452-r2499).
- lane8247 (`_n11-222nd-class8247-lane`, queue r2556-r2611):
  gate+third done r2556-r2563 (8 rows). r2564 gate pp1-3 done @15M,
  node-exact 3/3 result=2 @2,904,332; pp4 + third pending.
  47 rows fresh (r2565-r2611).

## Takeover scope

This session (long-term lane) reclaims all three dead drivers and
relaunches them under its own container. Pins re-verified byte-exact
just before this push (sha256, all three lanes identical):
input/probe-worklist.csv 202992f5..., bin/host_bin 36542394...,
third/third_impl.js 08ea958f..., input/k18.input.csv 40a6aa78...
(k18cal gate OK already recorded in-lane; drivers re-check on
launch). No lane directory other than the three above is touched.

## Launch

- Same pinned scripts scripts/lane4725.sh / lane6239.sh /
  lane8247.sh, launched with
  `setsid nohup nice -n 19 bash scripts/laneXXXX.sh <now+7200>`
  from each lane directory. Deadline +7200s is a safety stop only;
  drivers are resume-safe on any mortality.
- CPU budget: 3 single-threaded drivers, nice 19. Within the
  ~4-parallel guideline. No other compute owned by this session.
- Resume behavior: completed rows SKIP (done), in-flight rows resume
  at the exact pass/third boundary (per-pass guards), fresh rows
  start cold.

## Obligations carried (unchanged)

- lane4725: r2380 measurement arms r7038==r2380 (class-5842 forward
  pin); completion pincheck per pincheck_4725_completion.sh.
- lane6239: r2464 backward pin already pre-discharged (kit c30db15b,
  xcheck 0ab24377); r2468 arms r2468==r3627 (9211); r2499 completes
  the r2499==r2560 mutual pair (side kit 2f5b50b8 pre-closed it
  two-context; the lane measurement is the third context).
- lane8247: r2558 backward pin pre-discharged (kit 7840099d, xcheck
  b4f19ee8); r2580 arms r2580==r3646 (9211); r2560 already measured
  (WIN gate 4,220,602 + third 4,836,443 @15M), matching the side kit.
- Lane completion harvest belongs to the lane-owning session
  (start-time rule). WIN/LOSS adjudication is chain-owner-only;
  verdicts are NOT consumed; all rows adoption-pending scratch.
- Standard 11x11 empty board remains UNKNOWN.
