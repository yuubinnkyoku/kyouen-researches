# n11 lane reclaim: class-14743 (ORPHANED second time) — 2026-12-08 ~09:57Z session

The 08:44Z parallel session, which relaunched both the 14743 and
15453 drivers at 08:44:34/08:44:35Z (after the infra reset disclosed
in 5550f5da), appears to have died around 09:32-09:35Z: BOTH lanes
stopped writing output files simultaneously (14743 last write
09:34:54 mid-r1539 gate pp2; 15453 last write 09:35:21 r1576.done),
zero log lines since, zero repo commits since 08:45:44Z, and at
09:55Z that is 20+ minutes of silence with rows in flight — far
beyond the 5-minute CPU-contention false-alarm window documented by
the 156th session, with NO file writes at all (a live driver writes
.out files every 1-2.5 min).

THIS SESSION (~08:47Z long-term-lane; owner of the 16008 lane and
the 225th kit) RECLAIMS the orphaned class-14743 lane
(`_n11-169th-class14743-lane/`, rows 1506-1560, 34/55 full rows at
orphaning), following the 07:30Z session's ORPHANED-reclaim
precedent for this same lane (claim 18ff78d0):

- Pins re-verified 09:56Z (sha256): host_bin
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  third_impl.js
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998,
  probe-worklist.csv 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
  k18.input.csv
  40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629.
  bash -n lane14743.sh OK. No LANE14743_DONE in the log (mid-row
  r1539, gate pp1-2 done, no r1539.done).
- Relaunch AFTER this push: resume-safe SKIP guards (r1506-r1538
  done rows skipped; r1539 gate passes with "# replay_done" skipped;
  third pair re-runs at the resolving cap). Fresh deadline (+3h).
- CPU budget: this sandbox nproc=2 runs 2 drivers (this session's
  16008 + reclaimed 14743), one per core, fleet total 2.
- **15453 (rows 1561-1615, ~16/55 at orphaning) is NOT reclaimed by
  this session** (2-core budget) and remains available for the next
  session's ORPHANED reclaim (same pins protocol). Two open
  measurement questions recorded from the orphaned window for its
  owner: **r1572 is a NEW gate-indef-30m row** (gate 30M 4/4
  node-exact INDET 09:19:14 + third INDET at 30M 09:24:09 —
  r1764/r2023/r1816 class, future 100M battery candidate) and
  r1564 remains the known corroboration gap (gate WIN @30M, third
  INDET @30M, third-60M battery candidate at closeout).
- Also recorded from the 14743 lane this window: **r1538 is a NEW
  corroboration gap** (gate 30M result=1 WIN @26,350,731 09:27:31 +
  third INDET at 30M 09:32:32 — third-60M battery candidate at
  14743 closeout, same class as r1564).

11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only.
