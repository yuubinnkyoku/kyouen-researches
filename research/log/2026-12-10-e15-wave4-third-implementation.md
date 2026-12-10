# e15 wave-4 third-implementation cross-validation (~09:22-11:2xZ, 2026-12-10)

Third concurrent long-term-lane session (started 09:22Z from HEAD
49cbb140). The parallel session (started ~09:05Z) published the wave-4
amendment at 10:45-10:46Z (d1d9d57f scripts, ecaaceae outputs+docs,
8d2926a0 K2039 rev 3 + session log, 0bdace1d fetch-back record), and a
second concurrent session recorded its independent in-place
re-implementation agreement at 11:01Z (deea427b,
2026-12-10-e15-wave4-second-implementation.md). This session likewise
pushes no duplicate wave-4 artifact; what follows is a third
independent implementation's agreement, its distinct optimization
evidence, and the shared host-restart failure record.

## Independent re-implementation (in place, plus a different matching optimization)

This session re-staged all 18 kit files + 9 pinned inputs from their
publishing kits (18/18 sha256 pins verified; make_e15.py regenerated
the published wave-3 script byte-identically, 26a91c57, before any
edit) and re-implemented the streaming design **in place**
(e15_main.js: e15JudgeBranch split into a per-cycle judgment pass
judgeOne plus a class-ordered aggregation pass; the walked group and
the walk-matched groups are judged immediately after each cycle's
walk and the cycle data is released before the next walk), from the
same published design description (the 33rd session's wave-3
amendment log); no source was shared with either parallel session.
Two further output-invariant changes distinguish this implementation
from the second session's: (a) the per-step pending matching uses a
**nested BigInt Map** (Map<P, Map<Q, group>>) instead of string keys -
removing the two per-step BigInt toStrings entirely rather than only
skipping them when pending is empty - and (b) the cycle-walk cap
became E15_WALK_CAP = 800M (vs 2B in the second implementation).

## Regression gate (standalone, byte-identical)

Before any wave-4 parameter change, the streaming rewrite re-executed
the full published wave-3 kit and its stdout is byte-identical to the
published run5 (sha256
768d8369f6b08588450c577b7de42016dd7dedb4c82e4af87263f15ed140c56b,
55,936 B, E15_TOTAL_BAD=0) in **~8.5 min on 1 core** (09:29-09:38Z) -
against ~27 min for the 33rd session's non-optimized streaming gate.
The per-step BigInt toString in the pending matching was therefore
the dominant walk cost on this workload (~3.2x), which is the relevant
speed lever for any future walk-based measurement of the 10 remaining
unjudged branches.

## Wave-4 runs and the shared host restart

First attempt: a concurrent run7/run8 pair launched 09:40Z was killed
by the execution-host restart at ~10:14Z (the same restart recorded by
the second-implementation session; cgroup oom_kill=0 - not an OOM).
**New environment lesson: the pair's log files, open for writing by
the killed processes, were lost entirely, while every closed file in
the same durable stash survived** - only closed files survive host
restarts. Countermeasure adopted here: the byte-pair was rerun
sequentially (single process, full core), so each completed run's log
is closed and restart-safe.

- run7: 10:27-10:50Z (~23 min), run8: 10:52-11:18Z (~26 min),
  byte-identical pair, sha256
  549ff4fb34400d1f38ce18bef57788943d2962c86e0b26fa78102d56966445d6,
  56,629 B each, 181 lines, exit 0 x2, stderr empty, E15_TOTAL_BAD=0.
  (These locally produced logs are recorded here by sha256 only; no
  duplicate artifact is pushed.)

## Agreement with the published wave-4 artifacts

This session's run7 differs from the published run7 (5fcecbdf...,
56,638 B) in **exactly one line** - the S2 header wording
("per-cycle streaming" vs "streaming per-cycle judgment"); all 180
other lines are byte-identical (S0-S6, S7pre, S1 57/57, all 28 W
lines, the new neither-point certificate line, and the S3 arithmetic).
Together with the published byte-pair and the second implementation's
byte-identical reproduction, the wave-4 result now rests on **three
independently written implementations** agreeing byte-for-byte on
every judgment line:

- 28 branches judged, 24,051 classes, unres=0, diffAlg=0 everywhere;
- boundD3 8,398 -> exact neither 730 (pos(823021,1537)=24,
  pos(45901,40933)=44; the wave-3 probe's V8-heap OOM branch
  pos(823021,1537) judges completely under per-cycle streaming,
  maxlam 136,920,706; pos(45901,40933) maxlam 171,635,414);
- neither-orbit (class-level) bound 13,368 -> **12,764** = 412 + 730 +
  kept boundD3 11,622 on the 10 remaining unjudged out-of-scope
  branches;
- one new explicit neither-point certificate (pos(45901,40933)
  class#416, g=3, z=46992144606375075, alpha/gamma printed in the run
  logs, fph=37, four in-machine checks passing) - the first
  neither-point construction on any wave-3/4 large-lambda branch.

## Epistemic status

11x11 empty-board outcome: **UNKNOWN**. This cross-validation changes
no verdict; verdicts are NOT consumed; WIN/LOSS adjudication is
chain-owner-only; pn/dn and solved counts are not distances or
outcomes. check.py/build.py not run (no repo checkout; standing
disclosure). Author computer unreachable this session (scheduled
task). K2039 remains a provisional number. 10 of 38 out-of-scope
branches remain unjudged (kept boundD3 11,622; 1 measurement timeout
pos(2062141,205), 9 unmeasured - largest boundD3 pos(2026009,53353)
3,216, pos(471745,99793) 2,144, neg(1338397,1020548) 1,770).
