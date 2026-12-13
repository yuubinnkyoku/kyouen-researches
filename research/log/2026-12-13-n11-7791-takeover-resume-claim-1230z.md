# n11 class-7791 lane takeover + resume claim (2026-12-13 1200z long-term lane session, 12:30Z)

## What happened: the 1100z container died again (4th wipe of that lineage)

The 1100z session's reclaim #3 relaunches (12:07-12:10Z, claim 60158faf,
log research/log/2026-12-13-n11-reclaim3-fleet-relaunch-claim-1212z.md)
did not survive: all three of its lane drivers stalled immediately and
its session has been silent since 12:10:40Z (60158faf is still its last
commit). Evidence (three observations, 12:15-12:29Z, full reads + mtime
scans):

- lane7791 r2540: START 12:07:13, r2540.15000000.pp1.out is 181 bytes
  header-only since 12:07 (23+ min for a 15M-budget pass that takes
  ~107s at the fleet-normal ~140K nodes/s);
- lane20418 r8226: START 12:07:41, pp1.out header-only since 12:07;
- lane4137 r2297: pp3.out header-only since 12:07 (pp2 completed 12:05
  under the pre-wipe driver);
- 0 files modified in the last 12 minutes in all three lanes' output
  dirs (vs 41 in the same window in this session's live 4725 lane,
  which is progressing at the fleet-normal ~140K nodes/s per row --
  so the host has CPU capacity and the 1100z drivers are not merely
  starved: they are gone).

Zero completed-pass loss by the per-pass "# replay_done" guards +
per-row .done guards (and the 12:07 relaunch SKIP scans are intact).

## Takeover scope

This session (1200z long-term lane, owner of the 4725 lane) takes over
the class-7791 lane ONLY (closest to completion: 40/56 rows fully
done, 16 remaining; a completed lane closes class 7791 outright).
20418 (32/59) and 4137 (21/56) are left for the next sessions with
their stall recorded here. The 4137 watcher's r2292 thirdonly 60M
re-dispatch (12:10Z) died with the 1100z container again; its raws
were mortal kwork files (1100z disclosure pattern applies; the durable
trigger line "r2292 third INDET at 30M" remains in lane4137.log and
the re-dispatch remains repeatable).

## Resume plan

- Same pinned script scripts/lane7791.sh; all four pins re-verified
  byte-exact just before this push: probe-worklist.csv 202992f5...,
  bin/host_bin 36542394..., third/third_impl.js 08ea958f...,
  input/k18.input.csv 40a6aa78... (k18cal gate pin already recorded
  OK in-lane).
- Launch: setsid nohup nice -n 19 bash scripts/lane7791.sh
  $(( $(date +%s) + 7200 )) < /dev/null > /tmp/d7791.log 2>&1 &
  from the lane directory. Deadline +7200s (safety stop only;
  resume-safe relaunch on any mortality).
- Resume behavior: r2500-r2539 SKIP (done), r2540 resumes fresh
  (header-only pp1 has no replay_done marker, will be re-run),
  r2541-r2555 fresh.
- Fleet accounting: 2 CPU-bound drivers in this 2-core container
  (4725 + 7791), both nice 19 single-threaded; 20418/4137 not
  relaunched here (next sessions). Within the ~4-driver guideline.

## Obligations carried (unchanged)

- r2504 = r3550 (class 6372): ARMED pin recorded by the 1000z
  session -- r3550 must reproduce gate 2 @2,589,016 (15M) + third 2
  @2,964,101 (30M) node-exact when the class-6372 lane runs.
- r2549 = r7149 (class 9330, partner unmeasured): when r2549 is
  measured this lane creates the node-exact reproduction obligation
  for r7149 (r1717 precedent).
- Completion path: complete_7791.sh one-shot (assembler ->
  consolidate -> gather -> parse-exact verify -> pincheck -> kit
  staging), pre-staged by the 1100z/1000z sessions; this session or
  the next run publishes the completion kit on LANE7791_DONE.

Epistemics unchanged: standard 11x11 empty board UNKNOWN; verdicts
NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
chain-owner only; nodes are df-pn ledger counts, not distances.
check.py/build.py not run (no repo checkout; n11-lane convention).
Scheduled task; user's computer not reachable.

## ERRATUM (2026-12-13 12:33Z, same session)

The obligations section originally said "r2549 = r7149 (class 6372)";
the correct partner class is 9330 (r2504 = r3550 is the class-6372
pair). Fixed in place above; machine-verified against the pinned
probe-worklist.csv (row 7149: s5_index 281367, key
1152921780575272960:262144, legal 88, serving_class 9330; identical
to row 2549's key/legal). The pincheck_7791_completion.sh prose was
correct all along.
