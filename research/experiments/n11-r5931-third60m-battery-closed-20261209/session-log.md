# session-log: r5931 third-60M battery CLOSED kit (2026-12-09)

Session: 2026-12-09 long-term-lane session (~08:46Z onward), owner of
the 14165/14170/8583 lanes per reclaim claim `7d38da26` (08:57Z).

## Timeline (all UTC)

- 09:04Z dup-partner-predictions.txt pinned in the 14170 lane output
  (before the driver reached rows r5960+).
- ~09:05Z preverify_14170.py prepared and run over the 47-done
  mid-lane state: PREVERIFY_OK=143 / BAD=0; third-INDET rows
  machine-flagged: r5919 (externally closed by the 237th kit),
  r5931/r5952 (60M battery candidates), r5950 (full-INDET, 100M
  battery candidate).
- 09:08:16Z prereg `50e3bdec` pushed BEFORE launch
  (research/log/2026-12-09-n11-r5931-r5952-third60m-prereg-0920z.md,
  joint prereg for both rows).
- 09:08:25Z BATTERY_START generation 1 (engine pin 08ea958ff59c3234
  verified, deadline 1796816700 = 11:45Z, NO nice, --wallcap=10800).
- 09:16:26Z A done: third WIN(1) @31,921,560 @60M, clean
  (second 16,071,825, wall 478.89s). B launched.
- ~09:27Z execution-environment reset (the session's 3rd; a sleep
  300 exhausted its own 300s command timeout) killed the in-flight
  B run. The A raw and .err survived byte-exact; the generation-1
  battery.log was lost; the 0-byte B output was lost.
- 09:28Z battery.log RECONSTRUCTED from the session record with an
  explicit in-log banner (timestamps/verdict lines exact, pid not
  recoverable); B side relaunched resume-safe.
- 09:28:39Z BATTERY_START generation 2; A SKIP (done); B fresh.
- 09:3xZ B done: node-identical on fields 1-8,10- (wall excluded);
  pair line and BATTERY_END logged.
- ~09:4xZ this kit assembled from the knowledge-mount primary files;
  verify-third60m-r5931.py run twice, byte-identical outputs.

## Result

r5931 (key 1152921504606851104:68719476738, legal 104, class 14170,
worklist probe_order 442274) is two-impl closed: gate WIN(1)
@26,656,768 @30M (4/4 node-exact, re-derived in V5) + third WIN(1)
@31,921,560 @60M (A/B pair node-identical). Third/gate node ratio
1.197, consistent with the family (r5796 1.193, r1016 1.19, r2774
1.179, r2746 1.18). r5931 is the second WIN(1)-gate third-60M
battery in the recorded family (r5796 the first, earlier the same
day); the prereg's WIN(1) prediction held. No dupkey partner exists
for the key.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third-move {100,108}, S2, and all closure classes (14170 included)
remain UNKNOWN at all times; verdicts not consumed; nodes/wall_s are
df-pn bookkeeping, not game outcomes or distances; check.py /
build.py not run (no repo checkout, customary disclosure); computer
unreachable (scheduled-task run).
