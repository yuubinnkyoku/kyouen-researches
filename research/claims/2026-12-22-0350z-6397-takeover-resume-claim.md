# claim (0350z, 2026-12-22): class-6397 battery takeover-resume (from 0155z)

- Judgment basis: the 0155z session's last 6397 commit is 41690caf
  (rck11, 2026-12-22T03:56:44Z; 29/60 keys done, all LOSS(2) two-impl,
  gate 4/4 fresh-cold node-exact, third A/B pair-identical). No 6397
  commit has appeared since (~60 minutes of silence at stake time) and
  the 0155z hourly slot has long ended (session started 01:55Z, last
  activity 03:56:44Z). Claims listing re-checked at stake time: no 6397
  claim exists besides the 2325z battery claim and the 0155z
  takeover-resume claim; no parallel session is publishing 6397 raws
  (latest n11 commits are the 0250z session's 6475/11605 batches and
  this session's closed 6532 battery).
- Progress preserved on main: 29/60 keys done in published priority
  order (222945, 179267, 200643, 202659, 204509, 206233, 207870, 187539,
  190350, 222763, 222806, 222846, 222884, 222743, 222791, 222928, 222835,
  222871, 222919, 222201, 222555, 221833, 65980, 218630, 219388, 220043,
  221154, 221617), all LOSS(2) two-impl @15M, 0 WIN, 0 stop marker.
  147 published raw files (29 done markers, 29x gate/legal/third/
  slice-log, raw-k18cal-gate.txt with the START + recovery brackets,
  raw-k18cal-third.txt).
- Lost in-flight key (never published, fresh re-measurement required):
  220648 (prio 31), in flight when the 0155z session ended; no done
  marker exists for it on main. All engines are deterministic, so the
  fresh re-measurement reproduces any lost partial state exactly.
- Recovery staging (machine path, byte-exact): kit re-staged from
  published main into this session's host: 13 kit files git-blob-sha
  verified byte-exact against GitHub's SHA notifications, MANIFEST-sha256
  verified (engines jsreplay.js 845856175d3c... / third_impl.js
  08ea958ff59c... fail-closed pins unchanged); the 29 done markers and
  the 2 k18cal raw files re-staged git-blob-sha byte-exact. The
  remaining published per-key raws (gate/legal/third/slice-log of the 29
  done keys) stay on main and will be re-staged at closure time for the
  merge_raw/audit rebuild (they are not needed to resume measurement;
  the slice skips done keys by marker).
- Resume protocol (unchanged): k18cal rr bracket (recovery
  re-verification, pins gate `88,0,15000000,2,2794769` node-exact x2,
  third `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792)
  before any measurement; then resume slice launch budget=3000 maxpar=2
  STOP_AT_WIN=1 from the first unmeasured key in published priority
  order (220648, then 213651, 214852, ...; 31 keys remain). Per-key raws
  published at every key completion / small batch; a WIN child's raws
  published immediately at the stop marker.
- Dual-driver avoidance: if the 0155z session (or any other session) is
  found still measuring 6397, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
