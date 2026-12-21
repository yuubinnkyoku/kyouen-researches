# session-log: r5952 third-60M battery CLOSED kit (2026-12-09)

Session: 2026-12-09 long-term-lane session (~08:46Z onward), owner of
the 14165/14170/8583 lanes per reclaim claim `7d38da26` (08:57Z).

## Timeline (all UTC)

- 09:04Z dup-partner-predictions.txt pinned in the 14170 lane output
  (before the driver reached rows r5960+).
- ~09:05Z preverify_14170.py prepared and run over the 47-done
  mid-lane state: PREVERIFY_OK=143 / BAD=0; r5952 machine-flagged as
  a gate-decided/third-INDET row (gate LOSS(2) @29,529,339 @30M,
  third A runlimit:cap @30M @15,062,552 nodes).
- 09:08:16Z prereg `50e3bdec` pushed BEFORE launch
  (research/log/2026-12-09-n11-r5931-r5952-third60m-prereg-0920z.md,
  joint prereg for r5931+r5952).
- 09:08:26Z BATTERY_START generation 1 (engine pin 08ea958ff59c3234
  verified, deadline 1796816700 = 11:45Z, NO nice, --wallcap=10800).
- 09:17:22Z A done: third LOSS(2) @35,827,250 @60M, clean
  (second 17,991,619, wall 535.16s). B launched.
- ~09:27Z execution-environment reset (the session's 3rd; a sleep
  300 exhausted its own 300s command timeout) killed the in-flight
  B run. The A raw and .err survived byte-exact; the generation-1
  battery.log was lost; the 0-byte B output was lost.
- 09:28Z battery.log RECONSTRUCTED from the session record with an
  explicit in-log banner (timestamps/verdict lines exact, pid not
  recoverable); B side relaunched resume-safe.
- 09:28:40Z BATTERY_START generation 2; A SKIP (done); B fresh.
- 09:3xZ B done: node-identical on fields 1-8,10- (wall excluded);
  pair line and BATTERY_END logged.
- ~09:4xZ this kit assembled from the knowledge-mount primary files;
  verify-third60m-r5952.py run twice, byte-identical outputs.

## Result

r5952 (key 1152991873351024672:68719476738, legal 108, class 14170,
worklist probe_order 480368) is two-impl closed: gate LOSS(2)
@29,529,339 @30M (4/4 node-exact, re-derived in V5) + third LOSS(2)
@35,827,250 @60M (A/B pair node-identical). Third/gate node ratio
1.213, consistent with the family (r5796 1.193, r5931 1.197, r1016
1.19, r2774 1.179). The prereg's LOSS(2) prediction held (the common
family pattern). No dupkey partner exists for the key.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third-move {100,108}, S2, and all closure classes (14170 included)
remain UNKNOWN at all times; verdicts not consumed; nodes/wall_s are
df-pn bookkeeping, not game outcomes or distances; check.py /
build.py not run (no repo checkout, customary disclosure); computer
unreachable (scheduled-task run).
