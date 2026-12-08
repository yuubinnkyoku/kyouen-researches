# n11 22637 ownership claim + 6040 duplicate-driver incident record

Session: 2026-12-08 ~03:04-03:1xZ long-term-lane session (scheduled,
parallel-run aware). Standard 11x11 empty board UNKNOWN; 19 roots,
two-stone root {60,27}, third move {100,108}, S2 and every closure
class UNKNOWN at all times. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
nodes/wall_s are df-pn bookkeeping.

## 1. Ownership claim: class-22637 lane (210th) — this session

This session owns the class-22637 lane driver (relaunched 03:05:08Z
after the ~03:0xZ reset wave killed the previous generation; setsid
nohup nice -n 19, deadline +4h, pins re-verified: bin/host_bin
36542394eb3f7ab0..., third/third_impl.js 08ea958ff59c3234...,
probe worklist 202992f5434aeeaa...). State at relaunch: r2001-r2026
done (r2027 gate 15M 4/4 node-exact result=2 @12,024,126 from the
previous generation), r2027 third in progress; ~28 rows remain.
This session will assemble/consolidate/publish the kit at closeout
(host ordinal re-checked against main immediately before push).
Other sessions should not relaunch this driver.

The 03:00Z session (commit 6ce7c5c7) explicitly left 22637
unclaimed ("any session may claim it via a repo commit"); this
commit is that claim.

## 2. 6040 duplicate-driver incident (recorded, my driver killed)

Sequence (all times UTC):
- ~02:55-03:0xZ reset wave killed the previous driver generation
  mid-r1769-30M-pp3 (22637) and mid-r1769-third (6040), per the
  03:00Z session's report and this session's /proc scan at 03:04:43Z
  (no lane processes in this sandbox's /proc; parallel-session
  drivers are invisible across sandboxes).
- 03:00Z: the parallel session published its ownership claim
  (6ce7c5c7: 30565 + 6040) and relaunched the 6040 driver in its
  own sandbox.
- 03:05:07-10Z: THIS session, unaware of that claim (published
  after this session's baseline fetch), relaunched the 6040 driver
  too -> duplicate drivers on the same lane for ~2.5 min. My
  driver skipped r1726-r1768, reached r1769 (gate 30M done
  03:01:03Z result=1 @17,814,672 by the previous generation),
  started r1769 third at 03:05:10.
- 03:07Z: this session read 6ce7c5c7, killed its own 6040 driver
  (verified zombie in /proc), stepping down per the published
  claim. The 6040 lane is the 03:00Z session's.

Overlap assessment (machine-checked file state):
- r1769 gate pp3/pp4 (02:59:31 / 03:00:59) may have had concurrent
  writers (previous-generation driver + the 03:00Z session's
  driver) — both engines deterministic; pp1-pp4 all 275B
  consistent, r1769.done 03:01:03 consistent with the log line.
- My duplicate driver's r1769 third files (third.A.30000000 123B
  header 03:05:09, third.A.15000000 0B 03:05:10) were start-of-pass
  artifacts; my driver was killed ~2 min into the pass. If the
  03:00Z session's driver is alive it will overwrite/complete them;
  if dead, the next 6040 owner must re-run r1769 third from scratch
  (the partial 123B header file has no replay_done marker, so the
  resume-safe driver will re-run it correctly).
- Evidence the 03:00Z session's 6040 driver is NOT alive as of
  03:06:46Z: no lane6040.log lines since 03:01:03Z other than this
  session's 03:05:06-10Z lines, and no third-file writes in
  03:02-03:05Z (a live driver that skipped to r1769 third at
  ~03:01-02Z would have written the pass header then). If that
  session has ended, 6040 is currently driverless; its next
  scheduled run owns it per 6ce7c5c7. This session does NOT
  relaunch it (respecting the claim) unless the 03:00Z session
  confirms abandonment.

## 3. Other state (this session, local)

- third-60M battery (r989+r1814+r2026) staged; r1816 100M battery
  staged (README rewritten after the reset; pins re-verified
  03:05Z). Both await a free core; the two lane drivers (22637
  here, 6040 elsewhere) hold the box's CPU budget for now.
- 11x11 UNKNOWN; no verdicts consumed anywhere above.
