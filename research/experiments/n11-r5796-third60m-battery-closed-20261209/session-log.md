# session-log: r5796 third-60M battery CLOSED kit (2026-12-09)

Session: 2026-12-09 long-term-lane session (~08:46Z-09:2xZ), owner of
the 14165 lane per reclaim claim `4c3f8189` (08:33Z) and of the
14170/8583 lanes per reclaim claim `7d38da26` (08:57Z).

## Timeline (all UTC)

- 08:52:06Z dup-partner-predictions.txt pinned in the 14165 lane output
  (before the driver reached rows r5830+).
- ~08:53Z preverify_14165.py prepared (adapted from the 14171 closeout
  preverify b9e44c92, plus new S8 dup-partner machine check) and run
  mid-lane over the 31 gate-done rows: PREVERIFY_OK=100 / BAD=0; S5
  flags r5796 as the only gate-decided/third-INDET row so far (gate
  WIN(1) @25,477,263 @30M, third A runlimit:cap @30M @16,009,827).
- 08:56:11Z prereg `e373b101` pushed BEFORE launch
  (research/log/2026-12-09-n11-r5796-third60m-prereg-0900z.md). The
  prereg's session label "~09:10Z" is a forward-looking estimate; the
  commit timestamp is the primary record.
- 08:56:22Z BATTERY_START (engine pin 08ea958ff59c3234 verified,
  deadline 1796816700 = 11:45Z, NO nice, --wallcap=10800).
- 09:01:09Z A done: third WIN(1) @30,404,725 @60M, clean
  (second 16,228,333, wall 286.38s).
- 09:06:58Z B done: node-identical on fields 1-8,10- (wall 345.13s
  excluded); pair line and BATTERY_END logged. Single generation.
- ~09:10Z this kit assembled from the knowledge-mount primary files;
  verify-third60m-r5796.py run twice, byte-identical outputs.

## Result

r5796 (key 1297036692682702880:65538, legal 87, class 14165, worklist
probe_order 81616) is two-impl closed: gate WIN(1) @25,477,263 @30M
(4/4 node-exact, re-derived in V5) + third WIN(1) @30,404,725 @60M
(A/B pair node-identical). Third/gate node ratio 1.193, consistent
with the family (r1016 1.19, r2774 1.179, r2746 1.18). r5796 is the
first WIN(1)-gate third-60M battery in the recorded family; the WIN(1)
prediction in the prereg held. No dupkey partner exists for the key.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third-move {100,108}, S2, and all closure classes (14165 included)
remain UNKNOWN at all times; verdicts not consumed; nodes/wall_s are
df-pn bookkeeping, not game outcomes or distances; check.py /
build.py not run (no repo checkout, customary disclosure); computer
unreachable (scheduled-task run).
