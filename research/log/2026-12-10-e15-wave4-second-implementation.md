# e15 wave-4 second-implementation cross-validation (~09:21-11:30Z, 2026-12-10)

Second concurrent long-term-lane session (started 09:21Z from HEAD
49cbb140). The parallel session (started ~09:05Z) published the wave-4
amendment at 10:45-10:46Z (d1d9d57f scripts, ecaaceae outputs+docs,
8d2926a0 K2039 rev 3 + session log, 0bdace1d fetch-back record) while
this session's run8 was still executing. This session therefore pushed
no duplicate; what follows is the independent-implementation agreement
and the fetch-back verification of the published artifacts, plus one
environment failure record.

## Independent re-implementation, byte-identical output

This session re-staged all 18 kit files + 8 pinned inputs from their
publishing kits (18/18 sha256 pins verified; make_e15.py regenerated the
published wave-3 script byte-identically, 26a91c57, before any edit) and
re-implemented the streaming design **in place** (e15_main.js:
e15JudgeBranch split into a per-cycle judgment pass judgeOne/judgeGroup
plus class-ordered aggregation; cycle data released after each cycle's
classes are judged; cycle-walk step cap 400M -> 2B; pending-empty
toString skip), whereas the published amendment uses a separate driver
(e15_main_stream.js + e15_sections_w4.js + make_e15w4.py + a dedicated
gate run). The two implementations were written independently from the
same design description (the 33rd session's wave-3 amendment log); no
source was shared.

Both implementations produce the same wave-4 logs:

- this session: run7 (09:33-10:14Z, single run, embedded regression
  gate) and run8 (relaunched after the host restart below) are
  byte-identical, sha256
  5fcecbdfd12b5e7ef8fddfcad55947e2ee2e66a495156708015dfb20d2210a8f,
  56,638 B each, E15_TOTAL_BAD=0.
- published run7/run8 (fetched back from main after the parallel push)
  are byte-identical to this session's locally produced run7/run8
  (cmp-clean x2, same sha256; 4 files, all equal).

This is a two-implementation agreement on the wave-4 result: 28
branches, 24,051 classes, unres=0, diffAlg=0, boundD3 8,398 -> exact
neither 730 (pos(823021,1537)=24, pos(45901,40933)=44), neither-orbit
(class-level) bound 13,368 -> 12,764, one new neither-point certificate
(pos(45901,40933) class#416, fph=37).

This session's embedded regression gate: run7's first 174 lines are
byte-identical to the published wave-3 run5 (768d8369) except the S2
header line; the full run7-vs-run5 diff is exactly 6 output lines (S2
header, two new W lines, one new certificate line, two S3 lines). The
prefix was additionally monitored incrementally during the run (checked
identical at lines 152/154/167/171/174 as they appeared).

## Environment failure record

run8's first attempt was killed by an execution-host restart mid-walk
(frozen at 174 lines during the pos(823021,1537) walk; cgroup oom_kill=0
- not an OOM; the harness reported a remote-command infrastructure
failure and /proc/uptime showed a fresh boot). The durable stash under
knowledge/ survived the restart with all 18 pins re-verified before the
relaunch; the relaunched run8 reproduced the full kit byte-identically
to run7. Lesson (adds to the standing setsid lesson): setsid protects
against harness kills but not against host restarts; byte-pair runs
should be sized so a single run fits comfortably inside observed host
lifetimes, or checkpointed per branch.

## Epistemic status

11x11 empty-board outcome: **UNKNOWN**. This cross-validation changes no
verdict; verdicts are NOT consumed; WIN/LOSS adjudication is
chain-owner-only; pn/dn and solved counts are not distances or
outcomes. check.py/build.py not run (no repo checkout; standing
disclosure). Author computer unreachable this session (scheduled task).
K2039 remains a provisional number. 10 of 38 out-of-scope branches
remain unjudged (kept boundD3 11,622; 1 measurement timeout
pos(2062141,205), 9 unmeasured).
