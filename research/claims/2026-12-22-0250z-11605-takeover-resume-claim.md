# claim (0250z, 2026-12-22): class-11605 battery takeover-resume (from 2235z)

- Judgment basis: the 2235z session's last 11605 commit is 045cb8c7
  (ck0, 2026-12-21T23:11:55Z; k18cal START bracket PASS, 0/60 keys
  measured). No 11605 commit has appeared since (more than 3 hours 20
  minutes of silence at stake time, 02:33Z) and the 2235z hourly slot
  ended ~23:35Z. The 0155z session's 6419 claim (01:55Z) already
  records 11605 as "under the 2235z session", but the 2235z session has
  been dead for over three hours with zero per-key output. Claims
  listing re-checked at stake time: no 11605 claim exists besides the
  2235z battery claim; no parallel session is publishing 11605 raws.
- Progress preserved on main: k18cal START bracket raws only
  (raw-k18cal-gate.txt pp1/pp2, gate blob 97bdfc60; raw-k18cal-third.txt,
  blob b582a495; pins gate `88,0,15000000,2,2794769` node-exact, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792).
  0 done markers, 0 per-key raws; all 60 keys unmeasured.
- Recovery staging (machine path, byte-exact): kit re-staged from
  published main into this session's host: kit files git-blob-sha
  verified byte-exact against GitHub's SHA notifications, MANIFEST-sha256
  verified (engines jsreplay.js 845856175d3c... / third_impl.js
  08ea958ff59c... fail-closed pins unchanged); both k18cal raw files
  re-staged git-blob-sha byte-exact.
- Resume protocol (unchanged): k18cal rr bracket (recovery
  re-verification, same pins) before any measurement; then slice launch
  budget=3000 maxpar=2 STOP_AT_WIN=1 from the first key in published
  priority order. Per-key raws published at every key completion / small
  batch; a WIN child's raws published immediately at the stop marker.
  Closure per the 13811 pattern when the battery terminates.
- CPU budget note: this host also runs this session's 5947 resume slice
  (maxpar=2); the two resume slices together are 4 node workers on a
  2-core host, at the ~4-parallel guideline.
- Dual-driver avoidance: if a parallel session is found already measuring
  class 11605, this session yields immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
