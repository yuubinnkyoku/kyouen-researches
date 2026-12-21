# claim (1505z): three orphan-lane resume reclaims — 4725 / 8816 / 6239 (post mount-drop)

- Context: the knowledge mount dropped ~14:49-14:50Z (1420z session log,
  commit 434d9c2c, §4); the 1420z relaunches (claims a793fc2d, 14:37:58Z)
  died with the mount. Mount restored and verified readable at 15:00Z
  (lane dirs, pins, scripts all readable; this session).
- Orphan evidence (b13 precedent — documented death, cause established,
  no generic silence threshold needed):
  - 4725 (175th): last write 14:48:24Z (r2378.30000000.pp3.out), silent
    ~17 min at claim; 46/56 rows done+third; r2378 mid 30M escalation
    (pp3/4 recorded, pp4 missing).
  - 8816 (184th): last write 14:49:17Z (r2650.15000000.pp2.out), silent
    ~16 min; 38/56 rows done+third by .third.done count (the 1420z log
    said 39/56 counting in-flight r2650; observed file count is 38);
    r2650 gate pp2/4 in flight.
  - 6239 (221st): last write 14:48:10Z (r2485.15000000.pp3.out), silent
    ~17 min; 41/56 rows done+third; r2485 gate pp3/4 in flight.
- Pins re-verified this session (4/4 per lane, sha256): host_bin
  36542394eb3f7ab0..., third_impl.js 08ea958ff59c3234...,
  k18.input.csv 40a6aa78..., probe-worklist.csv 202992f5....
  Driver scripts unmodified: lane4725.sh 8fadc4a1..., lane8816.sh
  849ca63d... (matches the 1420z claim pin), lane6239.sh 42b68b89...;
  all resume-safe (per-pass "# replay_done" skip, .done row skip,
  k18cal.gate.ok skip).
- Relaunch: setsid nohup nice -n 19, 4h deadline, immediately after this
  claim. Fleet load: the farrow6 lane completed 15:00:38Z
  (FARROW6_DONE), so this relaunch keeps the fleet at 3 single-worker
  drivers (within the ~4-parallel guideline).
- Forward dup births expected per lane READMEs (X5 accounting at
  harvest): 8816 r2651=r5494 (class 8661), r2667=r12397 (class 8825);
  4725 r2380=r7038; 6239 r2468=r3627.
- Environment note: api.github.com returned repo-scoped 404 for this
  repository ~15:01-15:05Z (octocat control repo readable, search API
  OK); transient, recovered before this push. Recorded as an
  environment fact, no work lost.
- claim-before-relaunch; verdicts NOT consumed; all rows
  adoption-pending scratch; 11x11 empty board UNKNOWN.
