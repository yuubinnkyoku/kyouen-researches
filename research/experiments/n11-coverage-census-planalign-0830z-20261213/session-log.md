# Session log: 2026-12-13 0830Z plan-align census (0806Z long-term-lane session)

Session: the ~08:06Z long-term-lane session (launched the class-4137
lane, claim 955305ac; earlier this session: 19299 third-party xcheck
c6077c07, 20423 r6921 livecheck 3b747f49). NOTE: this session's
container was wiped ~08:17-08:25Z (lane driver died); the 4137 lane
was taken over, quarantined and resumed by the 0845Z session (commits
9978e209 / dd432e0f / b69fd0af). This census kit is read-only over
the lane outputs and does not interfere with the takeover.

- ~08:20-08:35Z: kit staged from the 0415Z census edition (scripts
  byte-copied, pinned external inputs re-staged). Gather v3 with
  DIRS = 0415Z (84) + 6 new marker-carrying dirs (90 entries);
  resume-safe runs (mount slowness, ~7s/dir); snapshot 15,543 lines /
  68 sections.
- ~08:35-08:40Z: pinned parsers run: measured rows 3,296 / keys 3,078,
  0 conflicts, 79 closed dup groups (0 FAIL), 58 row-secured classes
  (18683, 19299, 20417 newly secured). Fresh closeout queue: 20423
  (23) -> 4137 (50) -> 20418 (53) -> 4725...
- ~08:40-08:55Z: NEW plan_align.py written and run. Index space
  settled first (worklist s5_index == s5_masks index space, 63,758/63,758
  consistent; plan indices all parented). Headline: 5,102/31,859
  (16.0%) of the frozen update8 requirement is addressable by the
  worklist; 26,757 (84.0%) are not; 290/352 plan-selected classes
  unserved. Addressable progress: L516 / W288 / I2 / unmeasured 4,296.
  Per-root table written (union == R exact). Plan-aligned queue
  written (679 classes; top: 327:107, 33260:103, ...). Census-queue
  alignment: 4137 100% plan-aligned (this session's lane), 8816/7948/
  7791 fully plan-aligned next; 20423/4725/8247 mostly not.
- Determinism: parsers + plan_align run twice, all 9 output files and
  stdout logs byte-identical (verify/determinism-check.txt).
  Integrity: 65/68 sections byte-exact vs live dirs; 3 in-flight
  lanes (20423, 4137, 16513) appended markers after gather
  (verify/integrity-run.log) â snapshot is the pinned point-in-time
  record.
- No verdicts consumed; no lane started by this kit; the 4137 lane
  (this session) and 20423 lane (0755Z session) keep running
  independently. 11x11 empty board and all 19 roots: UNKNOWN.

Provenance of the plan JSON kit copy: staged from the local
b28-prep repo-tree copy (sha256 b658290a...); verified against the
live repo blob on 2026-12-13 (byte length 911,522 equal; parsed
schema/union_size/required_new_s5/roots/groups fields equal). The
canonical published copy remains
research/experiments/n11-night-plan-update8-20261016/output/repaired-joint-plan-update8.json.
