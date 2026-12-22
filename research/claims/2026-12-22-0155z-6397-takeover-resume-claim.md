# claim (0155z, 2026-12-22): class-6397 battery takeover-resume (from 2325z)

- Judgment basis: the 2325z session's last 6397 commit is 9f621f96
  (ck6, 2026-12-22T00:41:16Z; 13/60 keys done, all LOSS(2) two-impl @15M,
  gate 4/4 fresh-cold node-exact, third A/B pair-identical). No 6397
  commit has appeared since (more than 60 minutes of silence at stake
  time, now ~84 minutes) and the 2325z hourly slot has ended. Claims
  listing re-checked at stake time: no 6397 claim exists besides the
  2325z battery claim; no parallel session is publishing 6397 raws
  (latest commits are the 3717 battery under the 0045z session, this
  session's new 6419 battery, and the fast-lane e23/e24 kits).
- Progress preserved on main: 13/60 keys done in published priority
  order (222945, 179267, 200643, 202659, 204509, 206233, 207870, 187539,
  190350, 222763, 222806, 222846, 222884), all LOSS(2) two-impl @15M,
  0 WIN, 0 stop marker. 67 published raw files (13 done markers, 13x
  gate/legal/third/slice-log, raw-k18cal-gate.txt with the START bracket
  pp1/pp2, raw-k18cal-third.txt).
- Lost in-flight keys (never published, fresh re-measurement required):
  222928 (prio 14) and possibly 222743 (prio 15), in flight when the
  2325z session ended; no done markers exist for them on main.
- Recovery staging (machine path, byte-exact): kit re-staged from
  published main into this session's host: 13 kit files git-blob-sha
  verified byte-exact against GitHub's SHA notifications, MANIFEST-sha256
  verified (engines jsreplay.js 845856175d3c... / third_impl.js
  08ea958ff59c... fail-closed pins unchanged); all 67 published raw files
  re-staged git-blob-sha byte-exact. Done markers re-staged: 13, all
  res15=2.
- Resume protocol (unchanged): k18cal rr bracket (recovery
  re-verification, pins gate `88,0,15000000,2,2794769` node-exact x2,
  third `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792)
  before any measurement; then resume slice launch budget=3000 maxpar=2
  STOP_AT_WIN=1 from the first unmeasured key in published priority
  order (222928). Per-key raws published at every key completion / small
  batch; a WIN child's raws published immediately at the stop marker.
  Closure per the 13811 pattern (k18cal END bracket -> merge_raw ->
  build_verdict md5 x2 -> audit -> README COMPLETE -> closure claim)
  when the battery terminates.
- CPU budget note: this host also runs this session's 6419 battery slice
  (maxpar=2); the 6397 resume slice adds maxpar=2, for 4 node workers on
  a 2-core host, at the ~4-parallel guideline. Co-slice wall inflation is
  expected (2015z precedent); replay pins are node-exact and unaffected.
  The 5947 battery (2345z session, last commit 01:07:58Z) is NOT taken
  over: its silence is under the 60-minute threshold at stake time; it is
  left for the managing session or a later takeover.
- Dual-driver avoidance: if a parallel session is found already measuring
  class 6397, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
