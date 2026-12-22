# claim (0250z, 2026-12-22): class-5947 battery takeover-resume (from 2345z)

- Judgment basis: the 2345z session's last 5947 commit is cde23f76
  (ck5, 2026-12-22T01:07:58Z; 6/60 keys done, all LOSS(2), 0 WIN, 0 stop
  marker). No 5947 commit has appeared since (~85 minutes of silence at
  stake time, 02:33Z) and the 2345z hourly slot ended long ago. The 2345z
  session already lost its host once (env reset ~00:12Z, resume ck0
  b11becbc) and recovered; this second silence window has no recovery.
  The 0155z session explicitly left 5947 for a later takeover at 02:02Z
  ("its silence is under the 60-minute threshold at stake time; it is
  left for the managing session or a later takeover"). Claims listing
  re-checked at stake time: no 5947 claim exists besides the 2345z
  battery claim; no parallel session is publishing 5947 raws (latest
  commits are the 3717 battery under the 0045z session, the 6419 battery
  and the 6397 takeover under the 0155z session).
- Progress preserved on main: 6/60 keys done in published priority order
  (119795 prio 1, 125464 prio 2, 131090 prio 3, 136505 prio 4, 141706
  prio 5, 144774 prio 6), all LOSS(2): five two-impl @15M (gate 4/4
  fresh-cold node-exact, third A/B pair-identical, two keys with the
  disclosed third_cap=30M escalation), plus 119795 with the full 30M
  battery (b1-b4 res=2 node-exact 26574825) and third A/B/A30/B30 @30M
  all runlimit:cap INDET (30000001 nodes, ttOv 15014277, four runs
  pair-identical). 32 published raw files (6 done markers, 6x
  gate/legal/third/slice-log, raw-k18cal-gate.txt with the START bracket
  pp1/pp2 plus the post-reset recovery bracket rr1/rr2, raw-k18cal-third.txt).
- Pending disclosed addendum: 119795's 60M supplementary A60/B60
  escalation (announced in ck5, required by build_verdict_5947.py's
  disclosed 60M rule because the 30M third pair is INDET) was never
  published; it remains pending and will be run before closure.
- Lost in-flight keys (never published, fresh re-measurement required):
  148815 and 153085, in flight at the slice2 BUDGET_STOP 01:05:43Z
  (elapsed=3002, next=157357); no done markers exist for them on main.
- Recovery staging (machine path, byte-exact): kit re-staged from
  published main into this session's host: kit files git-blob-sha
  verified byte-exact against GitHub's SHA notifications, MANIFEST-sha256
  verified (engines jsreplay.js 845856175d3c... / third_impl.js
  08ea958ff59c... fail-closed pins unchanged); all 32 published raw
  files re-staged git-blob-sha byte-exact. Done markers re-staged: 6,
  all res15=2.
- Resume protocol (unchanged): k18cal rr bracket (recovery
  re-verification, pins gate `88,0,15000000,2,2794769` node-exact x2,
  third `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792)
  before any measurement; then resume slice launch budget=3000 maxpar=2
  STOP_AT_WIN=1 from the first unmeasured key in published priority
  order (148815). Per-key raws published at every key completion / small
  batch; a WIN child's raws published immediately at the stop marker.
  Closure per the 13811 pattern (k18cal END bracket -> merge_raw ->
  build_verdict md5 x2 -> audit -> README COMPLETE -> closure claim)
  when the battery terminates, with the 119795 A60/B60 supplementary run
  before build_verdict.
- CPU budget note: this host also runs this session's 11605 resume slice
  (maxpar=2); the two resume slices together are 4 node workers on a
  2-core host, at the ~4-parallel guideline. Co-slice wall inflation is
  expected (2015z/0155z precedent); replay pins are node-exact and
  unaffected.
- Dual-driver avoidance: if a parallel session is found already measuring
  class 5947, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
