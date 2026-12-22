# claim (0045z, 2026-12-22): class-3717 battery takeover-resume (from 2250z)

- Judgment basis: the 2250z session's last 3717 commit is 3fd055c2
  (per-key raws batch4, 2026-12-21T23:45:29Z; 6/60 keys done, all LOSS(2)
  two-impl @15M). Its slice1 was launched 23:25:38Z with budget=3000
  (budget stop expected ~00:15:38Z); no ck was published after the budget
  stop and the 2250z hourly slot has ended (last activity 23:45:29Z, more
  than 60 minutes of silence at stake time). Claims listing re-checked at
  stake time: no 3717 claim exists besides the 2250z battery claim; no
  parallel session is publishing 3717 raws (latest commits are 6397/5947
  batteries under the 2325z/2345z sessions and the F2/F3 cubic lane).
- Lost in-flight keys (never published, fresh re-measurement required):
  132578 (prio 7) and 132555 (prio 8), in flight when the 2250z session
  ended; no done markers exist for them on main.
- Recovery staging (machine path, byte-exact): kit re-staged from
  published main into a fresh host: 13 kit files git-blob-sha verified
  byte-exact against GitHub's SHA notifications, MANIFEST-sha256 12/12 OK
  (engines jsreplay.js 845856175d3c... / third_impl.js 08ea958ff59c...
  fail-closed pins unchanged); all 32 published raw files (6 done markers,
  6x gate/legal/third/slice-log, raw-k18cal-gate.txt with the START
  bracket pp1/pp2, raw-k18cal-third.txt) re-staged git-blob-sha
  byte-exact. Done markers re-staged: 6, all res15=2.
- Resume protocol (unchanged): k18cal rr bracket (recovery re-verification,
  pins gate `88,0,15000000,2,2794769` node-exact x2, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792) before any
  measurement; then slice2 launch budget=3000 maxpar=2 STOP_AT_WIN=1 from
  the first unmeasured key in published priority order (132578). Per-key
  raws published at every key completion / small batch; a WIN child's raws
  published immediately at the stop marker. Closure per the 13811 pattern
  (k18cal END bracket -> merge_raw -> build_verdict md5 x2 -> audit ->
  README COMPLETE -> closure claim) when the battery terminates.
- CPU budget note: maxpar=2 on this 2-core host, within the ~4-parallel
  guideline; the 6397/5947 batteries belong to parallel sessions on
  separate hosts.
- Dual-driver avoidance: if a parallel session is found already measuring
  class 3717, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
