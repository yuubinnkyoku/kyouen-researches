# session-log: r5950 indef-100M battery CLOSED kit (2026-12-09)

Session: 2026-12-09 long-term-lane session (~08:46Z onward), owner of
the 14165/14170/8583 lanes per reclaim claim `7d38da26` (08:57Z).

## Timeline (all UTC)

- ~09:05Z preverify_14170.py mid-lane run machine-flagged r5950 as
  the 14170 lane's only full-INDET row (gate+third both runlimit
  @30M).
- 09:16:46Z prereg `818ab425` pushed BEFORE launch
  (research/log/2026-12-09-n11-r5950-indef100m-prereg-0935z.md),
  expecting a decisive gate at 100M with third agreement.
- 09:16:57Z BATTERY_START generation 1; k18cal OK 09:19:09Z
  (outputs survive byte-exact); gate pp1 launched.
- ~09:27Z execution-environment reset (the session's 3rd; a sleep
  300 exhausted its own 300s command timeout) killed gate pp1.
  The battery log was lost; reconstructed 09:29Z with an in-log
  banner (timestamps exact, pid not recoverable).
- 09:28:40Z BATTERY_START generation 2 (resume-safe): gate pp1
  done 09:37, pp2 done 09:42.
- ~09:44Z execution-environment reset (the session's 4th; a
  knowledge-mount stall hit a 30s command timeout) killed pp3
  mid-flight. The reconstructed log survived this reset.
- 09:45:07Z BATTERY_START generation 3: pp1-pp2 SKIP (replay_done),
  pp3 done 09:49, pp4 done ~09:54.
- 09:54:14Z gate 100M 4/4 node-exact: **LOSS(2) @36,145,025**
  (r5950.done `109,0,100000000,2,36145025`). Third pair launched.
- 10:01Z third A done: **LOSS(2) @42,860,613 @100M**, clean
  (second 20,952,517, wall 451.81s).
- 10:0xZ third B done: node-identical on fields 1-8,10- (wall
  excluded); pair line and ALL_COMPLETE logged.
- ~10:1xZ this kit assembled from the knowledge-mount primary
  files; verify-r5950-100m.py run twice, byte-identical outputs.

## Result

r5950 (key 1152939096792891424:68719476738, legal 109, class 14170,
worklist probe_order 477369) is two-impl closed: gate LOSS(2)
@36,145,025 @100M (4/4 node-exact, re-derived in V5) + third
LOSS(2) @42,860,613 @100M (A/B pair node-identical). Third/gate
node ratio 1.186, consistent with the family (r5796 1.193, r5931
1.197, r5952 1.213). The prereg's expectation held; the row that
was full-INDET at 30M resolved decisively at 100M, so no
indef-100m record is created. No dupkey partner exists for the
key. With r5919 (237th kit), r5931/r5952 (60M battery kits) and
r5950 (this kit), all four of the 14170 lane's third-INDET rows
now have published two-impl closure evidence.

## Epistemic state

Standard 11x11 empty board, 19 roots, two-stone root {60,27},
third-move {100,108}, S2, and all closure classes (14170 included)
remain UNKNOWN at all times; verdicts not consumed; nodes/wall_s
are df-pn bookkeeping, not game outcomes or distances; check.py /
build.py not run (no repo checkout, customary disclosure);
computer unreachable (scheduled-task run).
