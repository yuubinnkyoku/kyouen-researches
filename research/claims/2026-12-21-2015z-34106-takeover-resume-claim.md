# claim (2015z): class-34106 battery takeover resume (1725z silent ~68 min since ck0, 0/59 published)

- Silence evidence: the 1725z session published the class-34106 kit+claim at
  19:21:38Z (d0156961) and ck0 (k18cal START PASS + slice1 launch) at
  19:22:39Z (17387815), then went entirely silent: no ck1+, no per-key raws,
  no BUDGET_STOP ck for 34106 as of 20:30Z (~68 min). Its slice1 was launched
  with budget=3000 (~50 min), so a live owner session would have published a
  BUDGET_STOP ck around 20:12Z exactly as the parallel 1915z session did for
  its own 33301 slice1 (00fb0730 at 20:14:31Z). No such publication exists:
  the 1725z session instance is dead and the battery is orphaned with 0/59
  keys published (no done markers in the tree beyond k18cal START raws).
  ~68 min of post-ck0 silence exceeds the ~65 min takeover threshold of the
  lane convention (same rule as 1550z->1850z->1915z for 30208,
  1400z->1705z for 28003, 1530z->1725z for 29892).
- Claims listing re-checked at stake time: the only 34106 claim is the 1725z
  from-scratch claim (2026-12-21-1725z-34106-battery-claim.md, OPEN). No
  other session has staked a 34106 resume.
- Restoration context: the 20:05:12Z full-tree restoration (6146e796) and
  the union restore (54addefc) left the 34106 kit intact in the tree
  (verified this session: kit root, scripts, input, k18cal START raws all
  present). This session audited the restoration completeness for all n11
  lanes and re-published the files the union restore missed (35 files:
  1915z 30208 takeover claim, 33301 ck4 raws, 29892 closure slice logs;
  commits ad08114b/268cdf34/781f17e8, fetch-back byte-exact).
- Kit re-staged before measurement from the published kit commits
  (d0156961 + 17387815, SHA-specified fetch): engines sha-pinned byte-exact
  (jsreplay 845856175d3c..., third_impl 08ea958ff59c..., input/k18.csv
  ece228430fce...), fail-closed in the drivers; 0 done markers re-staged
  (none were ever published).
- k18cal rr bracket on this host instance before any measurement (gate
  pp1/pp2 node-exact 88,0,15000000,2,2794769 + third pin 3206199/1825665
  ttOv=66792 expected; result to be published in ck0 of this takeover).
- Takeover scope: full 59 keys from input/keys-34106.txt in published
  priority order (0 done markers exist, so this is a from-publication
  restart; any results the dead 1725z instance computed in its lost local
  FS are gone and will be re-measured deterministically).
- maxpar=2. This session may also start the next unclaimed class battery
  (rank 93 = 34885) at maxpar=2; total 4 node workers on this host,
  within the lane's ~4-parallel guideline. Node counts are deterministic
  under contention; wallS is not and is excluded from pair-identical checks.
- Protocol unchanged: per key legal probe -> gate 4 fresh-cold passes @15M
  -> 4/4 INDET -> 30M battery (b1..b4) -> third A/B pair at the resolving
  cap -> third INDET at cap -> A30/B30 escalation @30M, STOP_AT_WIN=1.
- Publication policy (env-reset lessons): per-key raws published at every
  key completion / small batch; a WIN child's raws published immediately
  at the stop marker before any supplementary measurement.
- Dual-driver avoidance: if the 1725z session (or any parallel session) is
  found already measuring class 34106 again, this session yields
  immediately.
- Verdicts are NOT consumed. Every row is adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's only. 11x11 empty board: UNKNOWN
  (unchanged).
