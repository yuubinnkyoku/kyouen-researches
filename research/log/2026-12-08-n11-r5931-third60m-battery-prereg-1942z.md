# 2026-12-08 n11 r5931 third-60M battery pre-registration (BEFORE launch)

Session: 2026-12-08 ~19:21Z long-term-lane session, THIRD-PARTY: this
session owns neither live lane (14170 owner claim 22706145, 14168
reclaimer 5ed64288) and is the publisher of the 19:40Z cross-lane
preverify (aecbdcfd + parser 3966b8d1, PREVERIFY_BAD=0 both). The
14170 driver was alive and writing during staging (r5934 third in
progress at 19:40Z).

## Row

r5931 (class 14170, probe worklist row, segment 5912-5969): gate 15M
4/4 INDET -> 30M 4/4 node-exact WIN(1) @26,656,768 (r5931.done
"1 26656768 30000000"), third A INDET at 30M runlimit:cap
(r5931.third.A.30000000
"third,5931,5,104,104,0,30000001,15069742,194.78,1152921504606851104,
68719476738,runlimit:cap,quads=95670,ttOverwrites=25805686,memoPower=22";
r5931.third.done "0 30000001 30000000 indef"). This is the lane's
SECOND gate-decisive-WIN / third-indef row (after r5919) - the same
r1016 pattern (class 25835): runlimit:cap signature with field8
~15.07M and ttOverwrites ~25.8M. r1016 resolved WIN(1) @30,333,867
at the 60M cap (236th kit fa8e3e81); r5919 resolved WIN(1)
@30,483,305 (237th kit 59b7128c). No 60M attempt for r5931 exists
anywhere, so this battery is the FIRST - protocol: pinned
third_impl.js pair (A/B independent runs) at the 60M cap. A/B
node-identical WIN(1) closes the two-impl gap; the 14170 closeout
kit will cite this battery (r1016 / r5919 precedents).

## WIN-keyed consistency obligation

The gate side is WIN(1) @30M node-exact. If the third-60M pair
resolves LOSS(2), or the A/B pair disagrees, that is a
two-implementation conflict on a WIN row and must be flagged
immediately (never silently adopted). A 60M runlimit:cap INDEF
leaves the row gate-decisive/third-indef (recorded, no further
escalation here; 100M escalation would follow the r1019/r2802
pre-registration pattern if ever warranted).

## Pins (staged on the mount, sha256)

- third/third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (fleet pin, cmp-copied from the 14170 lane third/)
- scripts/third60m_r5931.sh (bash -n OK; sha256
  de7682534fd39b94c91b5113a73e57a4ebf4a006c623e766048fbfe4756682b0;
  adapted from the 237th-kit third60m_r5919.sh; row params
  lo=1152921504606851104, hi=68719476738, legal=104, stones=5,
  cap=60000000)
- No host_bin (third-only battery; the gate side is already 4/4
  node-exact on the lane, r5931.done pinned by the lane kit at
  closeout)

## Launch plan (disclosed BEFORE launch)

Launches immediately after this prereg push, in this session's
execution environment (node v22.23.5), single process with
nice -n 19 (fleet CPU modesty: the 14170/14168 drivers run
elsewhere; this adds one nice-19 node process). Expected wall
~3-8 min per side (r1016: A 439.91s / B 199.73s under driver
contention; r5931's own 30M A-side was 194.78s). Deadline +1h.
Resume-safe per-side .out guards; DEADLINE-STOP leaves partial
sides resumable; outputs on the knowledge mount. Publication
target: 239th host kit (236th fa8e3e81, 237th 59b7128c, 238th
38808395 class-16008 closeout published meanwhile). Verdicts are
NOT consumed; the row remains adoption-pending scratch. Standard
11x11 empty board and all closure classes remain UNKNOWN.
