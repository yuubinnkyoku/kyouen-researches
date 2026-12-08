# 2026-12-08 n11 r5919 third-60M battery pre-registration (BEFORE launch)

Session: 2026-12-08 ~18:35Z long-term-lane session (owner of the 14170
lane, claim 22706145, gen-4 relaunch record published alongside this
prereg).

## Row

r5919 (class 14170, probe worklist row within segment 5912-5969):
gate 15M 4/4 INDET -> 30M 4/4 node-exact WIN(1) @24,981,947
(r5919.done "1 24981947 30000000", 18:30:17Z gen-3 host), third A INDET
at 30M runlimit:cap (r5919.third.A.30000000
"third,5919,5,97,97,0,30000001,15222405,84.47,1152921504606847009,
68719476738,runlimit:cap,quads=95670,ttOverwrites=25805687,memoPower=22",
18:32:25Z; r5919.third.done "0 30000001 30000000 indef"). This is the
lane's first gate-decisive-WIN / third-indef row - exactly the r1016
pattern (class 25835): r1016's 30M third showed the identical signature
(runlimit:cap, field8 ~14.9M, ttOverwrites ~25.8M) and resolved WIN(1)
@30,333,867 at the 60M cap (236th host kit fa8e3e81, A/B pair
node-identical). No 60M attempt exists for r5919 anywhere, so this
battery is the FIRST - protocol: pinned third_impl.js pair (A/B
independent runs) at the 60M cap. A/B node-identical WIN(1) closes the
two-impl gap; the 14170 closeout kit will cite this battery (r1016 /
236th-kit precedent).

## WIN-keyed consistency obligation (r5954-style)

The gate side is WIN(1) @30M node-exact. If the third-60M pair resolves
LOSS(2), or the A/B pair disagrees, that is a two-implementation conflict
on a WIN row and must be flagged immediately (never silently adopted).
A 60M runlimit:cap INDEF leaves the row gate-decisive/third-indef
(recorded, no further escalation here).

## Pins (staged on the mount, sha256)

- third/third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
  (fleet pin, cmp-copied from the 14170 lane third/)
- scripts/third60m_r5919.sh (bash -n OK; adapted from the 236th-kit
  third60m.sh, commit fa8e3e81; row params lo=1152921504606847009,
  hi=68719476738, legal=97, stones=5, cap=60000000)
- No host_bin (third-only battery; the gate side is already 4/4
  node-exact on the lane, r5919.done pinned by the lane kit at closeout)

## Launch plan (disclosed BEFORE launch)

Launches immediately after this prereg push, on the session's second
core (the 14170 lane driver occupies the first; fleet CPU modesty 2
drivers this session). Expected wall ~7-15 min (r1016: A 439.91s /
B 199.73s). Deadline +1h. Resume-safe per-side .out guards; DEADLINE_STOP
leaves partial sides resumable. Verdicts are NOT consumed; the row
remains adoption-pending scratch. Standard 11x11 empty board and all
closure classes remain UNKNOWN.
