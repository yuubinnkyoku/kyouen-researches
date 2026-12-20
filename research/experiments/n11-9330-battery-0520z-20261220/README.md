# n11 class-9330 battery (0520z, 2026-12-20): direct df-pn measurement of
# the 58 unknown cost children of class 9330 - viable_rank 52 under
# ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after the
# 9274 WIN-excluded projection (0430z, adoption-pending) - long-lane start
# from scratch

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "9330 excluded_now" would be a PROJECTION conditional on
  measurement adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).

## Target and keys

Class 9330: viable_rank 52, unknown_now 58, u58 band (groups_served
4), per the published u58 worklist kit (0040z,
`n11-next-bracket-r6-u58-worklist-0040z-20261220`). Claimed by this
session under `research/claims/2026-12-20-0520z-9330-battery-claim.md`
(verified at stake time: no prior n11-9330 experiment dir, raw, or
claim on main).

Keys: the 58 class-9330 rows of
`output/next-bracket-children-r6-u58.csv` (worklist priorities
743..3694). Machine-checked at staging: all 58 rows serves_count 1
(class-exclusive; 9330 appears in NO dual-service pair of the
published u58 kit), 0 duplicate keys, 0 1500z winchild keys. Mean
legal 99.7 (min 84, max 108). Measuring these keys cannot disturb any
in-flight battery.

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  END bracket run manually at a stop-at-first-WIN halt (known
  2315z/2330z stop-exit gap).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields; 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET at
  the gate's resolving cap -> A30/B30 escalation @30M (mechanized
  in-driver).
- STOP_AT_WIN=1 only. Engines: same pins as all prior batteries
  (jsreplay.js 845856175d3c793a..., third_impl.js 08ea958ff59c3234...),
  staged from the published 22886 kit (0300z) via the 9274 kit
  (0430z) and sha-verified before any measurement.
- Resume-safe: per-key done markers, append-only per-key raw
  transcripts (`gate-<kid>.txt` / `third-<kid>.txt` are the
  append-only ground truth; the published `raw-gate-passes.txt` /
  `raw-third.txt` are deterministically rebuilt from them in
  published priority order at each checkpoint by
  `merge_raw_9330.sh`). Foreground slices with a wall budget
  (maxpar=1: the host is cgroup-limited to 1 CPU, 0430z lesson);
  checkpoint commits pushed every few keys. Partial completion is
  publishable as-is.
- Ordering disclosure: the k18cal START bracket was run AFTER the
  first 6 keys (the parallel slice driver does not embed the k18cal
  block; discovered mid-session). The bracket is an engine-global
  calibration against the same pinned engines, not per-key state:
  it PASSed both pins node-exact on the same engines that measured
  the first 6 keys, so the calibration claim is unchanged; the
  ordering deviation is disclosed here rather than hidden.

## Status (IN PROGRESS - checkpoint 5: 34/58 banked, all LOSS(2) two-impl)

- k18cal START bracket: PASS (both pins node-exact: gate 2 passes
  `88,0,15000000,2,2794769`, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792) into
  `output/raw/raw-k18cal-gate.txt` / `raw-k18cal-third.txt` (run
  after the first 6 keys; see the ordering disclosure above).
- 34 keys measured, all LOSS(2) two-impl @15M cap (verdict CSV 34
  rows, 0 gate==third verdict mismatches, 0 pair mismatches; node
  counts machine-generated from the verdict CSV):
  302939 gate 4/4 @3592184 / third pair-identical @4077405;
  304894 gate 4/4 @3573392 / third pair-identical @4104378;
  306672 gate 4/4 @3306175 / third pair-identical @3755528;
  308332 gate 4/4 @2170017 / third pair-identical @2457135;
  309830 gate 4/4 @4598471 / third pair-identical @5274003;
  199119 gate 4/4 @6196978 / third pair-identical @7202681;
  291519 gate 4/4 @11260122 / third pair-identical @13132866;
  277008 gate 4/4 @5426452 / third pair-identical @6343564;
  280324 gate 4/4 @2995250 / third pair-identical @3436005;
  294021 gate 4/4 @3520647 / third pair-identical @4018892;
  296436 gate 4/4 @2569996 / third pair-identical @2904166;
  298728 gate 4/4 @3346691 / third pair-identical @3808068;
  300929 gate 4/4 @3057358 / third pair-identical @3480117;
  322456 gate 4/4 @2603982 / third pair-identical @2950759;
  322437 gate 4/4 @6136263 / third pair-identical @7157173;
  322507 gate 4/4 @9407459 / third pair-identical @11042501;
  322550 gate 4/4 @3802093 / third pair-identical @4323186;
  322608 gate 4/4 @3248212 / third pair-identical @3699590;
  322657 gate 4/4 @5167092 / third pair-identical @5956058;
  322671 gate 4/4 @4247275 / third pair-identical @4906762;
  322163 gate 4/4 @5769473 / third pair-identical @6675839;
  322490 gate 4/4 @5890647 / third pair-identical @6786602;
  322538 gate 4/4 @3741259 / third pair-identical @4257681;
  322573 gate 4/4 @1535089 / third pair-identical @1726863;
  322590 gate 4/4 @3763068 / third pair-identical @4319956;
  322644 gate 4/4 @2778766 / third pair-identical @3166711;
  65249 gate 4/4 @1655386 / third pair-identical @1858337;
  313912 gate 4/4 @3605858 / third pair-identical @4115672;
  318789 gate 4/4 @4118152 / third pair-identical @4731857;
  319534 gate 4/4 @10094804 / third pair-identical @11628373;
  320152 gate 4/4 @2190892 / third pair-identical @2500620;
  320768 gate 4/4 @1167826 / third pair-identical @1310407;
  321312 gate 4/4 @3655280 / third pair-identical @4194540;
  322628 gate 4/4 @3760840 / third pair-identical @4312071.
- 0 WIN children so far. 0 legal mismatches, 0 INDET escalations.
- Environment-reset recovery (05:45Z): the sandbox reset lost the
  unpublished slice state after checkpoint 1 (2 slices, ~5 keys);
  the tree was re-staged from the published checkpoint-1 kit and
  the lost keys re-measured deterministically (identical verdicts;
  the per-key raw rows are byte-identical to the pre-reset values
  on every overlapping field). Disclosed per the 0300z lane lesson.
- Next unmeasured key: 315089 per keys-9330.txt priority order.
  Claim continues (no re-claim needed); resume from published raw
  state.
