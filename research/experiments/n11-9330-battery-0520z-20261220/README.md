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

## Status (IN PROGRESS - checkpoint 6: 38/58 banked, all LOSS(2) two-impl)

- k18cal START bracket (0520z): PASS (both pins node-exact: gate 2
  passes `88,0,15000000,2,2794769`, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792) into
  `output/raw/raw-k18cal-gate.txt` / `raw-k18cal-third.txt` (run
  after the first 6 keys; see the ordering disclosure above).
- k18cal re-calibration (0730z resume, new environment, post-reset
  convention tags rp1/rp2 + third2): PASS, appended to the same
  k18cal raws - gate rp1/rp2 both `88,0,15000000,2,2794769`
  node-exact vs the START bracket, third2
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792
  node-exact (wall 9.78s vs 9.57s, wall excluded per convention).
  Run BEFORE any resume measurement (correct ordering).
- 38 keys measured, all LOSS(2) two-impl @15M cap (verdict CSV 38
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
  322628 gate 4/4 @3760840 / third pair-identical @4312071;
  315089 gate 4/4 @4733894 / third pair-identical @5468441;
  316130 gate 4/4 @1373222 / third pair-identical @1538596;
  317087 gate 4/4 @2249278 / third pair-identical @2518555;
  318002 gate 4/4 @4268876 / third pair-identical @5008708.
- 0 WIN children so far. 0 legal mismatches, 0 INDET escalations.
- 0730z resume disclosure (takeover after 0520z stall): the 0520z
  session went quiet after checkpoint 5 (last push 3996d6c9,
  06:37:44Z; 2.4h stall). This session re-staged the kit from
  published main (audit-first: scripts byte-exact vs MANIFEST-sha256,
  engine sha pins verified before any measurement), reconstructed the
  34 per-key raw files from the published merged raws by kid-prefix
  split (round-trip byte-exact: re-merge reproduces the published
  merged raws exactly; the rebuilt 34-row verdict CSV is
  sha256-identical to the published one, f9ae4033...), synthesized
  local done markers from the published verdict rows (functional
  skip markers only, not republished), and resumed under claim
  c7a01805 (08:57:14Z). Pre-stall partial disclosure: the published
  merged raws already contained 315089 gate pass pp1 (res=2 @4733894,
  published by 0520z before the stall despite the checkpoint-5 README
  saying "next unmeasured 315089"); the resume measured pp2-pp4 and
  the third pair, all node-identical to that pp1. In-flight partials
  at this checkpoint (append-only, resume via skip-grep, no done
  marker, not verdict rows): 176220 gate pp1-pp3 (all res=2,
  node-identical @6682946), 311213 gate pp1-pp4 (all res=2,
  node-identical @2538364, third A in flight when the slice was
  killed).
- Environment note (0730z): this host has 2 CPUs (not cgroup-limited),
  so slices run maxpar=2 within the user's modest-parallelism
  guidance. Sandbox background processes are killed at each shell
  call boundary (nohup does not survive), so measurement runs in
  foreground slices with a wall budget; killed in-flight passes
  write no rows and are simply re-run (append-only ground truth).
- Next unmeasured: 176220 (pp4 + third pair remaining), then 311213
  (third pair remaining), then the remaining keys in keys-9330.txt
  priority order. Claim continues (no re-claim needed).

## Status update (1100z takeover, checkpoint 7: 40/58 banked, all LOSS(2) two-impl)

- 0730z second-task stall: last push ck6 09:19:40Z (38/58), ~2h
  silence. 1100z takeover under claim
  `research/claims/2026-12-20-1100z-9330-resume-claim.md`
  (dc991691); the 0730z claim c7a01805 stays as the chain root.
- Audit-first re-parse (all PASS): 132 published files fetched,
  131 byte-exact vs MANIFEST-sha256 (the exception is the verdict
  CSV, a CRLF-vs-LF transport artifact; content string-identical,
  remote byte-exact CRLF per the 0300z lesson). 38 done keys
  re-parsed from the merged raws: all LOSS(2) two-impl @15M, gate
  4/4 node-exact, third A/B pair-identical, gate==third 38/38,
  0 WIN, 0 INDET escalation. k18cal START pp1/pp2 + re-cal
  rp1/rp2 and third + third2 all pin-exact.
- MANIFEST gap repaired: input/gate-315089.csv and
  output/raw/legal-315089.txt were listed in the published
  MANIFEST-sha256 but absent from main (the 0730z ck6
  markers/manifest push appears to have dropped the file contents
  while updating the MANIFEST - the known push effects-cap failure
  mode). Both regenerated deterministically and byte-exact vs
  their MANIFEST sha256 entries (6d2a62a4..., a01b95b3...); the
  315089 measurement rows were never missing (present in the
  merged raws and the verdict CSV). Republished with this
  checkpoint.
- k18cal re-calibration (1100z, run BEFORE any resume
  measurement): rp3/rp4 both `88,0,15000000,2,2794769`
  node-exact, third3
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792,
  appended to the k18cal raws.
- Resume progress at this checkpoint: 176220 DONE - LOSS(2)
  two-impl @15M (gate pp4 fresh + third A/B pair-identical
  @7716230/4330666; the pre-stall pp1-pp3 partials from the
  published merged raws and the fresh pp4 are node-identical
  @6682946 across environments). 311213 DONE - LOSS(2) two-impl
  @15M (third A/B re-run fresh after the 0730z in-flight kill;
  pair-identical @2908723/1631167). 40/58 banked, 0 WIN, 0 legal
  mismatch. In flight: 312543, 65200.
- Environment note (1100z): this host's setsid-detached drivers
  survive across shell calls, so the slice driver runs detached
  (maxpar=2) and is polled. Per-key raw files were reconstructed
  from the published merged raws by kid-prefix split (round-trip
  byte-exact: merge_raw_9330.sh rebuild reproduced the published
  merged raws exactly before the resume).

## Status update (1425z takeover, checkpoint 10: 51/58 banked, all LOSS(2) two-impl)

- 1100z stall: last push ck9-fix 12:29:21Z (48/58), ~2h silence
  (zero kit commits 12:30Z-14:23Z). 1425z takeover under claim
  `research/claims/2026-12-20-1425z-9330-resume-claim.md`
  (fff30b02); the 0520z claim stays as the chain root, 0730z/1100z
  as prior resumes.
- Audit-first re-parse (all PASS): 158 published files fetched,
  157 byte-exact vs MANIFEST-sha256 (the exception remains the
  verdict CSV CRLF-vs-LF transport artifact; content
  string-identical). Engines sha-verified vs the lane pins. 50
  keys with gate rows / 49 with third rows re-parsed from the
  published merged raws: 48 done all LOSS(2) two-impl @15M, gate
  4/4 node-exact, third A/B pair-identical, gate==third 48/48,
  0 WIN, 0 INDET. k18cal pp1/pp2/rp1..rp6 and
  third/third2/third3/third4 all pin-exact. Per-key raw files
  reconstructed by kid-prefix split; merge_raw_9330.sh rebuild
  reproduced both published merged raws byte-exact before the
  resume.
- In-flight state at the stall, banked by the resume driver's
  skip-grep without re-measurement: 233941 was fully measured in
  the published merged raws (gate 4/4 @3288511 + third A/B
  pair-identical @3752970, LOSS(2)) but its done marker was never
  pushed; banked 14:24:50Z. 283215 had gate pp1 only
  (@5208621, LOSS(2)); pp2-pp4 measured fresh node-identical
  @5208621, third A/B pair-identical @5979810, LOSS(2), DONE
  14:29:27Z. 263980 measured fresh: gate 4/4 @5247858, third A/B
  pair-identical @6096607, LOSS(2), DONE 14:30:33Z. 51/58 banked,
  0 WIN, 0 legal mismatch. In flight: 286250, 267904.
- k18cal re-calibration (1425z, run BEFORE any resume
  measurement): rp7/rp8 both `88,0,15000000,2,2794769`
  node-exact, third5
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792,
  appended to the k18cal raws.
- input/gate-233941.csv was absent (the driver skips writing it
  when all passes are banked from the reconstructed per-key
  file); regenerated deterministically from keys-9330.txt in the
  lane CSV format and published with this checkpoint.
- Verdict CSV rebuilt at this checkpoint: 51 rows, 0 gate==third
  verdict mismatches, 0 pair mismatches (deterministic
  build_verdict_9330.py; CRLF preserved).

## Status update (1425z takeover, CLOSURE: 58/58 COMPLETE, all LOSS(2) two-impl, 0 WIN)

- **Battery COMPLETE 58/58, no STOP_AT_WIN**: every one of the 58
  class-9330 cost children measured LOSS(2) two-impl @15M (gate
  4/4 fresh-cold node-exact + third A/B pair-identical at the
  resolving cap, gate==third verdict match 58/58, 0 WIN, 0 INDET
  escalation, 0 legal mismatch). Under the lane convention this is
  an all-LOSS cost-child set: verdicts are NOT consumed; whether
  this takes class 9330 out of the r6 fail-closed queue is the
  chain owner's adjudication only. **11x11 empty board: UNKNOWN
  (unchanged).**
- Environment reset disclosure: the execution environment reset
  at 14:47Z, ~25 min after ck10 (51/58). Five keys measured after
  ck10 (267904, 286250, 244191, 288989, 271792, all LOSS(2)
  observed pre-reset) and the then-in-flight 249105/322759 were
  lost locally before their checkpoint push. The kit was
  re-staged from the published ck10 state (65 files, all sha-exact
  vs MANIFEST), k18cal re-calibrated for the new environment
  (rp9/rp10 + third6, all pin node-exact), and all 7 remaining
  keys re-measured fresh 14:52-15:07Z. Cross-environment
  node-exactness: the 4 keys with in-session recorded pre-reset
  node counts (267904 gate @4188730/third @4820964, 286250 gate
  @6643613, 288989 gate @1492213/third @1677497, 244191 gate
  @6582915) reproduced their pre-reset counts exactly on the
  post-reset re-measurement (3rd distinct host environment for
  this battery).
- k18cal END bracket (run manually at natural completion, no
  stop-at-WIN halt): end1/end2 both `88,0,15000000,2,2794769`
  node-exact, third7
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792,
  appended to the k18cal raws. Full k18cal chain on main after
  closure: START pp1/pp2, re-cal rp1..rp10 (0730z/1100z/1425z
  pre- and post-reset), third..third7 - all pin node-exact.
- Final merged raws: 232 gate rows (58 keys x 4 passes), 116
  third rows (58 keys x A/B), rebuilt deterministically from the
  per-key transcripts by merge_raw_9330.sh in published priority
  order. Verdict CSV rebuilt: 58 rows, 0 gate==third verdict
  mismatches, 0 pair mismatches, deterministic byte-exact x2
  (md5 aff2360bf61637a4d65b5d0f51bfd572 both runs; CRLF
  preserved). MANIFEST rebuilt: 188 entries.
- Resume keys this session (post-ck10, all LOSS(2) two-impl
  @15M): 267904 gate @4188730 / third @4820964; 286250 gate
  @6643613 / third @7726285; 244191 gate @6582915 / third
  @7713295; 288989 gate @1492213 / third @1677497; 271792 gate
  @4128998 / third @4733939; 249105 gate @3801006 / third
  @4334456; 322759 gate @2159504 / third @2453497.
