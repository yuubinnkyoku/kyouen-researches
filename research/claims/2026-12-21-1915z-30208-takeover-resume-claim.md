# claim (1915z): class-30208 battery takeover resume (1850z takeover silent ~71 min, 36/59 published)

- Silence evidence: the 1850z session claimed the 30208 takeover at 18:42:19Z
  (654e247f, "1550z silent ~67 min since ck9 17:34:07Z, 36/59 published;
  remaining 23 keys, skip-grep resume, k18cal rr bracket first") but has
  published nothing since: no ck10, no measurement raws, no addendum touching
  the 30208 kit as of 19:57Z (main tip includes this session's n11-33301
  ck4 accaac53 at 19:38Z; no 30208 commit after 654e247f). ~71 min of
  post-claim silence with zero keys measured exceeds the ~65 min takeover
  threshold of the lane convention (same rule as 1550z->1850z, 1400z->1705z,
  1530z->1725z). The 1550z origin session remains silent since ck9 at
  17:34:07Z. The battery is double-orphaned; this session resumes it.
- Claims listing re-checked at stake time (commit history on
  research/claims, tip tree unreliable during the 19:05Z wipe incident):
  the only 30208 claims are the 1550z from-scratch claim (OPEN) and the
  1850z takeover claim (654e247f, stale). No other session has staked a
  30208 resume after 18:42Z.
- Incident context: main tree was wiped at 19:05:03Z (a55f337c, Freebuff);
  git history intact, last full tree 85aab98b11155585cc92f2055979ecc1516d73aa
  (19:04:42Z). All kit files, the 36 published done markers and the raws
  lineage were fetched by commit SHA from the intact history (85aab98b),
  not from the wiped tip tree. Restoration plan for the tree itself is
  owned by the local-clone lanes (incident log dc9e67c6); this session
  only appends new files.
- Kit re-staged before measurement from 85aab98b:
  research/experiments/n11-30208-battery-1550z-20261221, engines
  sha-pinned byte-exact (jsreplay
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
  third_impl
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998,
  input/k18.csv ece228430fce...), fail-closed in the drivers; the 36 done
  markers re-staged from the published raws (all res15=2, 0 WIN among
  them, matching ck1-ck9 messages).
- k18cal rr bracket on this host instance: PASS 19:58:05Z (rr1): gate
  pp1/pp2 both node-exact `88,0,15000000,2,2794769` (wall 50/58 s under
  contention with this session's 33301 slice), third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792 clean —
  cross-host-instance determinism confirmed (same pins as the 1550z
  START/END and the 1725z 29892 recovery rr).
- Takeover scope: resume the remaining 23 keys in published priority order
  (675762, 562474, 898360, 898352, 898355, 898357, 898356, 898354,
  898353, 898359, 898358, 898350, 882398, 833864, 765559, 674223, 532525,
  539588, 159676, 489704, 410280, 110648, 219377) from
  input/keys-30208.txt, skip-grep resume on the 36 re-staged done markers.
  maxpar=2 (this session also runs its own n11-33301 battery at maxpar=2;
  total 4 node workers on the 2-core host, within the lane's ~4-parallel
  guideline; node counts are deterministic under contention, wallS is not
  and is excluded from the pair-identical checks).
- Protocol unchanged: per key legal probe -> gate 4 fresh-cold passes @15M
  -> 4/4 INDET -> 30M battery (b1..b4) -> third A/B pair at the resolving
  cap -> third INDET at cap -> A30/B30 escalation @30M, STOP_AT_WIN=1.
- Publication policy (env-reset lessons): per-key raws published at every
  key completion / small batch; a WIN child's raws published immediately
  at the stop marker before any supplementary measurement.
- Dual-driver avoidance: if the 1850z session (or any parallel session) is
  found already measuring class 30208 again, this session yields
  immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only. 11x11 empty board: UNKNOWN
  (unchanged).
