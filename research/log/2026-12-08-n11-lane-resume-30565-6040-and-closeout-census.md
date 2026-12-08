# n11 lane resume (30565 queue-top, 6040) and closeout-census session log

Session: 2026-12-08 ~02:55-03:00Z long-term-lane session (scheduled,
parallel-run aware). Baseline main at session start: fc66689e
(02:55:09Z). Standard 11x11 empty board UNKNOWN; 19 roots, two-stone
root {60,27}, third move {100,108}, S2 and every closure class UNKNOWN
at all times. Verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only; nodes/wall_s are
df-pn bookkeeping.

## 1. Ownership claim (published BEFORE any lane work, per the 219th-kit closeout-race lesson)

This session resumes and owns the following lane drivers (relaunched
03:00Z, setsid nohup nice -n 19, deadline +3h, pins re-verified:
bin/host_bin 36542394eb3f7ab0..., third/third_impl.js
08ea958ff59c3234..., probe worklist 202992f5434aeeaa...):

- class-30565 lane (160th, queue-top, r1071-r1074 remaining at
  relaunch, 4 rows to closeout)
- class-6040 lane (173rd, rank 2, r1769-r1780 remaining at relaunch,
  12 rows; r1769 was mid-30M-escalation and re-escalated)

It will assemble/consolidate/publish these lanes' kits when they
complete (host ordinal re-checked against main immediately before
each push). Other sessions should treat these two lanes as owned and
not relaunch their drivers.

NOT owned by this session (left to their current owners):
- class-11490 lane (168th): a parallel session's driver was alive and
  progressing at 02:57Z (r1493).
- class-22637 lane (210th): found dead at r2027 (last write 02:55:12Z,
  killed by the ~02:55Z reset wave); NOT relaunched by this session to
  avoid colliding with the fc66689e session's stated monitoring plan.
  Any session may claim it via a repo commit.
- class-25835 (156th), class-11641 (174th), class-16513 (209th):
  dead, unclaimed by this session.

## 2. State found at session start (02:55-02:59Z)

- All drivers from the previous session generation were dead (loadavg
  0.10; no lane processes in /proc). 22637 died mid-r2027 pass 3
  (pp1/pp2 complete), 6040 died mid-r1769 30M pass 3, 30565 died
  mid-r1071, 25835 died after r1002 (r1002.done exists), 11641 died
  mid-r1822.
- 219th host kit (class-23960 segment 2056-2110) already published and
  independently re-parsed (ALL PASS) by the previous session;
  LANE23960_DONE 02:39:20Z. Class 23960 closeout is expected to be
  confirmed by the next coverage census (row-secured 29th).
- Dup group [968, 2099] is expected to close in the next ledger run
  (r2099 measured node-exact vs the 154th lane's r968).

## 3. Plan

1. Monitor 30565 to closeout (4 rows), then assemble -> consolidate ->
   kit -> publish (ordinal re-check; expected 220th).
2. Fresh coverage census gather after the 30565 closeout; ledger v2 +
   class-planner re-run (pinned scripts); publish census kit
   (no host ordinal, per census precedent).
3. Continue 6040 as far as the session lifetime allows; leave
   resumable state for the next session.

Incidents, corrections and final numbers will be appended below as
they happen.
