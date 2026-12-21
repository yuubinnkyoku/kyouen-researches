# 2026-12-07 n11 class-5535 segment 1671-1725 battery (213th host)

Lane battery for probe-worklist rows 1671..1725 (55 rows, serving_class
5535, legal 78..101), run on the shared host as the tail of the staged
lane queue. Standard 11x11 empty board: UNKNOWN at all times; no
verdict consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping.

## Timeline (all times UTC, 2026-12-07)

- ~12:4xZ: lane staged by the long-term-lane session (segment facts,
  dup checks: intra 0, backward cross vs rows 1..1670 = 0; boundary
  checks vs 16008/6040 segments; per-row input CSVs from the pinned
  worklist sha 202992f5...).
- 12:48:51: LANE5535_START (pid 917), killed ~12:51Z by a sandbox
  environment reset; resume-safe relaunch 12:52:40 (pid 228).
- Through the afternoon: repeated sandbox-reset waves killed the
  driver; relaunches at 13:02:26, 13:06:33, 13:49:32, 14:08:59,
  15:11:35, 16:27:35, 17:26:45 (various sessions), each honoring the
  SKIP/replay_done resume guards. Progress accumulated monotonically.
- ~18:0xZ: the dupkey census session (a43b6057) discovered the
  FORWARD duplicate r1717 = r1895 (class-14338 lane, measured 16:47Z),
  creating a free cross-check pin obligation for this lane.
- 18:28:12: relaunch by the census session after the 17:4xZ reset
  wave (pid 229).
- 18:41Z: that session's own environment reset (a recursive grep over
  the mount timed out; lesson re-confirmed: no wide find/grep over
  lane outputs on the mount) killed the live driver; relaunch
  18:42:58 (pid 187). r1716's in-flight 30M passes were redone by the
  resume guard.
- 18:54:30: r1717 gate 4/4 node-exact result=2 nodes=1,738,765 @15M;
  18:55:00 third pair node-identical result=2 nodes=1,964,626.
  **Pin reproduction PASS**: byte-for-byte agreement with r1895
  (gate 2 @1,738,765; third 2 @1,964,626 pair-identical) — a
  cross-lane, cross-session, two-implementation node-exact
  reproduction of key 1152921504606847008:672. Third PASS group in
  the dup-group ledger (after r1298=r1841 and r1732=r1893).
- 18:48:09: r1716 resolved at the 30M escalation cap (4/4 node-exact
  result=2 nodes=15,980,376; third pair node-identical at 30M) — the
  lane's first escalated row (10 further gate escalations followed: 1673, 1677, 1682, 1683, 1688, 1690, 1701, 1702, 1704, 1724).
- ~19:30Z: driver death wave at the hourly session boundary (the
  19:2xZ census-session environment ended; the same wave killed the
  6040/14338/14295/22637 drivers on parallel hosts). Last completed:
  r1722 gate 15M 4/4 node-exact result=1 nodes=12,906,459 (19:25:44);
  r1722 third A@15M INDET (15,000,001 nodes, 276.50 s, 19:30:22).
- 19:45:0xZ: relaunch (resume-safe, SKIP/replay_done guards honored)
  by the ~19:33Z long-term-lane session (213th nominal) on its own
  host core, sharing it with the class-16513 lane it launched at
  19:35:05Z. r1718-r1721 SKIP (done); r1722 third pair resumed at
  the 30M cap.
- 20:14:36Z: r1725 third pair completed (result=2 nodes=5,028,151
  pair-identical @15M); LANE5535_DONE (queue complete). r1724 had
  resolved at the 30M gate escalation (result=2 nodes=19,886,797;
  third 23,593,911 pair-identical @30M).
- 20:16Z: assemble_lane5535.py re-derived everything from raw
  transcripts: BAD=0, rows_total=55, measured=55, pending=0,
  indef=1; WIN=9, LOSS=45; two-implementation agreement 54/54
  resolved rows (r1690 INDET at 30M in both impls; resolved LOSS at
  100M by the published 211th battery, commit 5f408dd3); r1717 pin
  check PASS (node-exact vs r1895: gate 2 @1,738,765, third 2
  @1,964,626 pair-identical).

## Results summary

- 9 WIN ([1672, 1692, 1693, 1694, 1696, 1703, 1704, 1709, 1722]),
  45 LOSS, 1 INDET-at-30M (r1690; LOSS at 100M per the 211th battery).
- Two-implementation agreement 54/54 resolved rows; k18 calibration
  byte-exact at every launch.
- Forward cross-check r1717=r1895 PASS node-exact (third PASS group
  in the dup-group ledger).
- With the 211th battery publication (19:59:23Z), the census's entire
  INDET-at-cap backlog (735, 750, 818, 847, 985, 1079, 1112, 1119,
  1254, 1690) is closed — every row has a published 100M resolution.
- Bookkeeping: gate resolving node sum 503,984,326, third resolving
  node sum 590,621,573 (df-pn bookkeeping only).
- Full kit: research/experiments/n11-class5535-segment-1671-1725-
  battery-two-hundred-thirteenth-host/ (README, MANIFEST-sha256,
  input/, output/, queue.txt, scripts/).

## Lane fleet context at publication

Parallel lanes at push time: 16513 (rows 651-703, launched 19:35:05Z
by the publishing session, running), 16686 (1946-2000) and 11641
(1781-1835) alive on the 212th-nominal session's host, 22637
(2001-2055) relaunched 19:15:07Z (r2001 in flight, slow row).
Stalled in the ~19:30Z death wave, awaiting relaunch: 6040 (34/55
done), 14338 (~42/55), 14295 (~46/55). Staged not started: 23960
(2056-2110). The r1690 indef-100m battery completed and was
published as the 211th host (19:59:23Z). Host ordinal re-checked
against main immediately before push (213th; latest main at push:
5f408dd3 -> K1827 series).
