# n11 session log: r2774 third-60M battery closed two-impl LOSS(2) (0805Z)

Session: 2026-12-09 ~07:43-08:05Z long-term-lane session (owner of
the 14171/15601/5160 lanes per the 3-lane reclaim claim `109e3e17`
07:43Z; this session does not consume verdicts).

## Context and ownership

The 3-lane owner session (claim 1dd81a4d 06:00Z, 06:25Z relaunch,
deadline 08:41Z) died ~07:01Z with all three streams stopping inside a
2-minute window (14171: 07:01:49 after the r2779 gate closure; 15601:
07:01:02 after the r2826 30M gate closure; 5160: 07:01 mid r1436 gate
pp2). This session verified 40+ min of all-stream silence with every
next obligated artifact absent, published the reclaim claim 109e3e17
BEFORE relaunch, and relaunched the three drivers 07:46-07:47Z
(nice 19, deadline 1796812860 = 10:41Z, DEADLINE_STOP resume-safe).

Launch mechanics disclosure (honest history): the first relaunch
attempt at 07:43:20Z (pid 1164, no setsid) was torn down with the
launching bash call after logging SKIPs through r2768 - background
processes do not survive the bash tool call without setsid in this
environment. The second attempt at 07:46:38Z used setsid and
persisted; a relative-path variable-scoping bug in that command also
prevented the 15601/5160 drivers from starting (wrong cwd), fixed by
re-launching them with absolute paths at 07:47:08Z. All three drivers
then resumed correctly (SKIP guards verified in the logs).

## Lane progress this session (all machine-checked on the mount)

- **14171: LANE14171_DONE 07:49:27Z (queue complete, 56/56 rows).**
  Final row r2779 closed two-impl LOSS(2) @15M (gate 4/4 node-exact
  @7,147,849 07:01:49Z by the dead owner's driver + third pair
  node-identical @8,417,208 07:49:26Z by this session's driver).
- 15601: r2826 third pair @30M in progress at log time (gate WIN(1)
  @22,303,664 @30M closed 07:01:02Z by the dead owner's driver);
  remaining rows r2827..r2835.
- 5160: r1436 gate closed 4/4 node-exact WIN(1) @11,802,261 @15M
  07:49:36Z (pp1/pp2 preserved from the dead owner's driver with
  replay_done, pp3/pp4 fresh by this session's driver); third pair
  next; remaining rows r1437..r1450.

## r2774 third-60M battery (prereg 640b90e3 BEFORE launch)

r2774 (key 1152921504606847008:70368744210434, legal 106, class
14171, no dupkey partner) was the lane's second third-INDET row:
gate 30M 4/4 node-exact LOSS(2) @26,832,817 + third A runlimit:cap
at 15M and 30M (second 15,145,137). Prereg 640b90e3 pushed 07:48:39Z
(main re-checked for existing r2774 resolutions: none); battery
launched 07:51:26Z (pid 2244, un-niced, --wallcap=10800, engine
fleet pin 08ea958f... sha-verified at start) after LANE14171_DONE.

**Result: third A/B pair node-identical LOSS(2) @31,625,655 @60M
cap, clean (second 15,961,504, ttOverwrites 27,431,351, walls
213.18/210.92 excluded). A done 07:55:00Z, B done 07:58:34Z,
BATTERY_END 07:58:35Z, single generation, no incidents.** Two-impl
agreement with the gate LOSS(2). Family ratio gate->third 1.18
(r2770 LOSS precedent 1.19; WIN precedents r1016/r5919/r5778/
r3029/r2773 1.17-1.20). After this battery the 14171 lane's
third-INDET set is empty; with the queue complete, all 56 rows of
class 14171 have two-impl closures from primary raws (53 in-lane +
r2770 via 302e4d70 + r2773 via the 250th kit + r2774 via this kit).

## Kit publication

Host kit `research/experiments/n11-r2774-third60m-battery-closed-
20261209/` (no ordinal assigned: the 249th/250th collision is still
awaiting the chain owner's E1 effective-ordinal ruling; content-based
name only). verify-third60m-r2774.py V1-V7 ALL PASS,
VERIFY_R2774_BAD=0 (12 checks), two runs byte-identical (both sha256
228d0495995434b8...; the verify-output files are run artifacts and
are not MANIFEST-pinned, 250th-kit convention). MANIFEST-sha256 pins
the 9 primary kit files byte-exact.

## Epistemic state

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (14171 included) are
UNKNOWN at all times. No verdict consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication chain-owner only;
nodes/wall_s are df-pn bookkeeping, not win/loss distance. check.py /
build.py not run (no repo checkout; customary disclosure). User's
computer unreachable (scheduled task run).
