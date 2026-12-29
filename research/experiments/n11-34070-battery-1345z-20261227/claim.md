claim (1345z): class-34070 battery - u62-band viable_rank 207 =
34070@62 from-scratch battery.

- Queue state at stake: rank 207 = 34070@62 per
  queue-prestage-r190-211.csv (2045z citation-xcheck kit; 62
  unknown, serves_closure {14846 29762 34070 34885 34922},
  dual_service_keys 4, dual_with_claimed 3). Rank 190 = 24707
  CLOSED (0215z, terminal 7/62, WIN child 773819); 191 = 26226
  CLOSED (0305z, 8f4b65a3, WIN child 561426); 192 = 26881
  CLOSED (0305z, 2e456c48, WIN child 556254); 194 = 26781 in
  flight by the 1130z takeover lane (ck16 32/62 at 13:17:04Z,
  runner r7); 196 = 29204 CLOSED (0305z, 971f4b93, WIN child
  495269); 197 = 29762 in flight by the 1104z lane (re-stake
  d95194d2/4d8197fd, 16/62, runner r6); 198 = 29951 CLOSED
  (0600z, closure 1fbccee6 + supp-60 addendum 2f879817,
  STOP_AT_WIN terminal 3/62, WIN child 892850); 200 = 30316
  CLOSED (0600z, closure b25f841f, STOP_AT_WIN terminal 3/62,
  WIN children 900125/896783); 201 = 30541 in flight by the
  1130z recovery lane (ck7 16/62 at 13:12:01Z, runner r3);
  204 = 32518 in flight by the 1245z takeover lane (ck2 4/62
  at 13:39:18Z); 205 = 33069 in flight by the 1104z lane
  (ck11 18/62 at 13:00:27Z, runner r3); 206 = 33779 in flight
  by the 1245z lane (ck4 10/62 at 13:39:04Z, runner r1);
  ranks 193/195/199/202/203 NOT staked - citation-closable
  (26779 via 816226, 29201 via 547154, 30158 via 529373,
  30613 via 556418, 31765 via 901588+923944, left for
  chain-owner citation adjudication per the 2045z
  consume-the-registry recommendation); ranks 208-211
  (34812/34848/34839/34849) unclaimed. No 34070 claim,
  experiment directory or battery commit existed at the
  pre-push re-check (code search "34070" 1 hit = the 2045z
  prestage keys file; commit search 0 stake hits).
- Keys: 62 keys from the 2045z prestage keys-34070.txt (sha256
  aec2d42413090f6adb51525b7d79428f8cb891ad51c0bfcc771135c98ba
  ead23, the prestage pin, verified on fetch byte-exact),
  legal mean 105.484 (min 94 max 113), 0 dup s5_index, 0 dup
  key, 0 winchild (registry cross-check: 0 hits vs the 0900z
  published-winchild-registry.csv 80 unique WIN kids, vs the
  post-registry closure WIN kids 532507/562542/556418/562551/
  529355/556378/556254/561426/495269/773819/892850/900125/
  896783, and vs the 15666/16562 closure verdict CSVs (WIN
  kids 529355/529373/546740/554782): 0 hits; queue row
  certifies 0 winchild).
- Serves-closure {14846 29762 34070 34885 34922}:
  dual_service_keys 4 per the queue row. Dual key identities
  CONFIRMED at stake via children-u62.csv (the 0900z
  measure-order-validation kit input, git blob
  102d34da47e23eb3fdfb9a5799f7139e14914aef fetched byte-exact;
  exactly 4 rows serve 34070, matching dual_service_keys 4):
  955799 serves {34070, 34922} (keyset priority 1), 956119
  serves {34070, 34885} (priority 2), 887633 serves {29762,
  34070} (priority 3), 496085 serves {14846, 34070} (priority
  4) - the first four keys of this keyset, so the runner's
  first waves measure all four dual keys.
- Prior-measurement disclosure (cross-kit sweep, all four
  partner kits checked): 955799 LOSS(2) @15M in
  costchild-verdict-34922.csv (verdict 2, nodes 3,011,380,
  third verdict 2, third nodes 3,507,777, cap 15M, pair
  identical; 34922 battery 2015z 2026-12-20); 887633 LOSS(2)
  @15M standard clean in the 29762 kit raws on main (gate
  pp1-pp4 node-exact 9,929,574 4/4 result=2, third A/B
  pair-identical 11,895,197 / ttHits 5,903,179 clean, legal
  98, done marker 04:59:10Z; 29762 battery in flight 16/62 by
  the 1104z lane); 496085 LOSS(2) @15M standard clean in the
  14846 kit raws on main (gate pp1-pp4 node-exact 4,059,173
  4/4 result=2, third A/B pair-identical 4,759,850 / ttHits
  2,520,140 clean, legal 102, done marker 14:11:17Z; 14846
  battery 1110z 2026-12-26); 956119 present in the 34885 kit
  keyset (2015z 2026-12-21, u59 band) but absent from its
  published raws (kit stalled at 29 raw files) - cold start.
  All prior rows are LOSS; no prior WIN row exists on this
  keyset. The cold re-measurements of 955799/887633/496085
  create same-engine cross-kit reproducibility records
  (562112/562139 same-engine precedent; 820235/532507
  cross-kit node-exact precedent; 937848 cross-kit node-exact
  record 2026-12-27).
- Kit: sed 33779 -> 34070 from the published 33779 kit state
  at HEAD (0 natural 34070 tokens in the 33779 script/keys
  originals - the only natural 34070 mention is claim.md line
  28, which is rewritten fresh for this kit; inverse
  roundtrip 9/9 byte-exact, engine pins unchanged: jsreplay
  845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...; the 33779 kit is a verified sed descendant
  of the 30541 kit, lineage 26226 -> 26781 -> 29951 -> 30316
  -> 30541 -> 33779 -> 34070).
- k18cal START PASS on this sandbox host 13:52:55Z (gate
  pp1/pp2 node-exact 2,794,769 result=2 both passes, third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean);
  fixed audit 0/0 PASS 0 FAIL (root-level copy invocation,
  disclosed in the battery log); runner per
  parallel_slice_34070.sh (maxpar 2, done-marker skip,
  STOP_AT_WIN, budget 100000s, setsid detached).
- 34070 measurement owned by this sandbox lane (1345z
  lineage, long-term lane); parallel instances should not
  duplicate; a foreign publish on this kit triggers yield
  per the first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover (1630z lane, 2026-12-27 16:38Z)

- Orphan takeover of the 1345z battery. The owning lane's last
  publish is the 15:41:43Z in-flight snapshot (3d8029e2); the
  ~15:57Z env-reset wave (4th documented wave, per the 1455z
  34812 recovery e067acfb) killed its sandbox with runners r2
  (34070) / r5 (33069) / r8 (29762); no recovery publish followed
  for 41+ min (the same lane recovered from the 14:45Z wave in 17
  min), so the lane is dead per the orphan precedent
  (12741/23766/20117/26781/29762/33069/30541/32518).
- Bridge: 73/73 kit files re-fetched from main, every file
  git-blob-sha1-exact against the main listing. Engine pins
  intact (jsreplay 845856175d..., third_impl 08ea958ff59c...,
  k18.csv ece228430fce..., keys-34070 aec2d424... prestage pin).
  Fixed audit 10/10 PASS 0 FAIL on the bridged state (root-level
  copy invocation, disclosed in the battery log). k18cal TAKEOVER
  bracket PASS 16:38:28Z (gate pp1/pp2 node-exact 2,794,769
  result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOv 66,792 clean).
- Runner r3 relaunched 16:38:39Z (maxpar 2, STOP_AT_WIN, budget
  100000s, setsid detached). In-flight resume per the 15:41:43Z
  snapshot: 947460 resumes at BATTERY30M b3 (snapshot partials
  preserved: gate pp1-pp4 INDET 0 @15M budget-exact x4 + b1/b2
  INDET 0 @30M budget-exact, skip-grep resume, no done marker -
  NOT a verdict); 956067 third A/B cold from the snapshot gate
  (pp1-pp4 node-exact 13,862,535 result=2 @15M). 10/62 done,
  10 LOSS(2), WIN 0 unchanged.
- 34070 measurement owned by this sandbox lane (1630z lineage,
  long-term lane) from this commit; a foreign publish on this kit
  triggers yield per the first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover 2 (2000z lane, 2026-12-27 20:3xZ)

- Second orphan takeover of this battery (1630z lane dead): the
  1630z lane's last publish on this kit is ck6 at 17:26:50Z
  (6b88c23e, +956067 LOSS(2) via third-escalation); its runner
  r3 was mid 329805 + 792865 (no done markers on main -
  resume-safe cold) and no publish followed for ~170 min vs its
  own 9-48 min ck cadence - the same hourly env-reset wave
  pattern that killed the 1345z lane. The 1907z lane census
  already flagged the 1630z lane's three batteries
  (33069/29762/34070) as orphan candidates at 19:50Z.
- Bridge: 100/100 kit files re-fetched from main, every file
  git-blob-sha1-exact against the main listing (4 budget-trunc
  writes detected by the listing-sha diff and re-fetched -
  zero-transfer-loss protocol held); engine pins unchanged
  (jsreplay 845856175d / third_impl 08ea958ff59c sha256-verified
  before the bracket). Fixed audit 16/16 PASS 0 FAIL on the
  bridged state.
- k18cal TAKEOVER2 bracket PASS 20:31:54Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOv 66,792 clean; wall_s 59/63 gate, 25.69 third
  - inflated by the co-running 33069 runner r7 on this host,
  node counts unaffected).
- In-flight state at takeover: 329805 + 792865 were the r3
  in-flight keys (no raws on main - full cold re-measure);
  947460 is the kit's first INDET-at-30M key (supp60 candidate,
  487549/301307 precedent caution - a supp60 addendum is
  scheduled this session). 16/62 done, 15 LOSS(2) + 1
  INDET-at-30M, WIN 0.
- Runner r4 relaunched 20:32:01Z (maxpar 1, STOP_AT_WIN, budget
  100000s, setsid detached; this host also runs the 33069
  runner r7 at maxpar 2 - 3 node processes on 2 cores, within
  the lane guideline).
- 34070 measurement ownership moves to the 2000z lane; a
  foreign publish on this battery triggers yield. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Takeover 3 (0000z lane, 2026-12-28 00:35Z)

- Third orphan takeover of this battery (2000z lane dead): the
  2000z lane's last publish on this kit is ck10 89093ef0
  22:06:14Z (20/62, +956121); its runner r5 (maxpar 1) was mid
  956122 (launched 22:05:41Z per the published runner-r5.log)
  and the 947460 gate60 battery was mid c3/c4 (c1+c2 LOSS(2)
  @60M node-exact 37,536,881 2/4 published in gate-947460.txt),
  and no publish followed for ~115 min vs its own 5-50 min ck
  cadence; the same 9th-wave env-reset basis as the 33069
  takeover6 stake (recovery publishes for the wave's other
  batteries landed 23:35-23:40Z, none for 34070) - the host is
  gone. In-flight 956122 has no done marker on main
  (resume-safe cold re-measure); the gate60 battery resumes at
  c3 (skip-grep; the c1/c2 rows are already on main).
- Bridge: 124/124 kit files fetched from main, every file
  git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch); engine pins unchanged and sha256-verified before
  the bracket (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce). Fixed audit 20/20 PASS 0 FAIL on the
  bridged state (root-level copy invocation).
- k18cal TAKEOVER3 bracket PASS 00:33:10Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean).
- Runner r6 relaunch after this stake (parallel_slice_34070.sh,
  maxpar 1 initially - this host runs the 33069 runner r9 at
  maxpar 2 plus the 947460 gate60 c3/c4 battery, 4 node
  processes on 2 cores within the lane guideline; r6 bumps to
  maxpar 2 at the gate60 completion boundary per the
  key-boundary kill/relaunch precedent); 956122 cold
  re-measured first.
- 34070 measurement ownership moves to the 0000z lane; a
  foreign publish on this battery triggers yield. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover 4 (0505z lane, 2026-12-28 05:34Z)

- Fourth orphan takeover of this battery (0000z lane dead): the
  0000z lane's last publish on this kit is the ~00:57Z
  10th-wave recovery 3b6ebd03 01:35:11Z (runner r7 maxpar 1
  relaunched 01:34:37Z, 956122 cold + gate60 c3/c4 rerun in
  flight) and no publish followed for 4h at the 05:32Z
  pre-stake re-check vs its own 5-50 min ck cadence; the
  11th/12th-wave env resets (~03:24Z/~04:5xZ, per the 0220z and
  0345z lane recovery commits) killed the co-running sandboxes
  with no 34070 recovery publish - the host is gone. In-flight
  956122 has no raws on main (resume-safe cold re-measure);
  the 947460 gate60 battery resumes at c3 (c1/c2 LOSS(2) @60M
  node-exact 37,536,881 already on main, skip-grep).
- Bridge: 125/125 kit files fetched from main (124 prior +
  anomaly-955799-956052-resolution.md), every file
  git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch); engine pins unchanged and sha256-verified before
  the bracket (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce). Fixed audit 20/20 PASS 0 FAIL on the
  bridged state (root-level copy invocation).
- k18cal TAKEOVER4 bracket PASS 05:32:55Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; wall_s inflated by the
  co-running 33069 r11 runner - node counts unaffected).
- Runner r8 relaunch after this stake (parallel_slice_34070.sh,
  maxpar 1 initially - this host runs the 33069 runner r11 at
  maxpar 2 plus the 947460 gate60 c3/c4 rerun, 4 node
  processes on 2 cores within the lane guideline; r8 bumps to
  maxpar 2 at the gate60 completion boundary per the
  key-boundary kill/relaunch precedent); 956122 cold
  re-measured first (legal probe 95=95 PASS at launch). The
  ad-hoc gate60-resume.sh (0505z rewrite, same command shape
  as measure_one gate_pass with cap=60M, skip-grep) is
  published at kit root for reproducibility.
- 34070 measurement ownership moves to the 0505z lane; a
  foreign publish on this battery triggers yield. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Recovery (0505z lane, 2026-12-28 06:36Z)

- ~06:05Z ENV RESET (13th wave) recovery: container re-provisioning
  killed runner r8's in-flight 956122 measurement (gate pp1-pp2
  kit-local unpublished - full cold, zero evidence loss) and the
  gate60 c3 pass (done 05:49:58Z LOSS(2) node-exact 37,536,881
  kit-local unpublished - deterministic rerun, c1/c2/c3
  node-exact reproduction precedent) mid-c4. Kit rebuilt from
  main: 130/130 files git-blob-sha1-exact (engine pins
  sha256-verified), fixed audit 20/20 PASS 0 FAIL. k18cal
  RECOVERY2 bracket PASS 06:34:44Z (gate 2,794,769 node-exact,
  third 3,206,199/1,825,665/66,792 clean). Runner r9 maxpar 1
  relaunched 06:34:44Z (956122 cold, legal 95=95 PASS) + gate60
  c3/c4 rerun launched 06:34:44Z (published gate60-resume.sh,
  skip-grep; r9 bumps to maxpar 2 at the gate60 completion
  boundary). Published tally stays 20/62, 19 LOSS(2) + 1
  INDET-at-30M (947460), WIN 0.
- Closure-pipeline fix (disclosed kit change, merge_raw newline
  fix precedent): build_verdict_34070.py now handles the gate-side
  60M battery escalation (947460 supp60 pattern) - when the gate
  was INDET at the 30M resolving cap and the supplementary
  gate60 battery (c1-c4 @60M) resolved, the c1 pass is used as
  the gate resolving pass so the concordance check compares
  gate@60M vs third@60M; NOTE discloses both escalations
  (third-INDET-at-30M-escalated-60M-supp;
  gate-INDET-at-30M-escalated-60M-supp). Without this fix the
  947460 row is flagged BAD forever (gate@30M INDET vs
  third@60M LOSS) and the closure dry-run fails on a sound
  record. Post-fix dry-run on the bridged state: 20 rows,
  0 gate==third mismatches, 0 pair mismatches (947460
  gate@60M c1 LOSS(2) node-exact 37,536,881 == third@60M
  A60/B60 LOSS(2) node-exact 44,721,403 pair-identical).
- 34070 measurement ownership stays with the 0505z lane; a
  foreign publish on this battery triggers yield. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover 5 (1215z lane, 2026-12-28 12:28Z)

- Fifth orphan takeover of this battery (0505z lane dead): the
  0505z lane's last publish on this kit is the 13th-wave recovery
  674e94be 06:35:38Z (runner r9 maxpar 1 relaunched 06:34:44Z,
  956122 cold + gate60 c3/c4 rerun in flight) and no publish
  followed for ~5h50m at the 12:26Z pre-stake re-check vs its own
  5-50 min ck cadence; the 14th/15th/16th-wave env resets
  (~07:21Z/~08:38Z/~09:21Z, per the 0738z/0930z lane recovery
  commits) killed the co-running sandboxes with no 34070 recovery
  publish - the host is gone. In-flight 956122 has no raws on
  main (resume-safe cold re-measure); the 947460 gate60 battery
  resumes at c3 (c1/c2 LOSS(2) @60M node-exact 37,536,881
  already on main, skip-grep).
- Bridge: 134/134 kit files fetched from main, every file
  git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch); engine pins unchanged and sha256-verified before the
  bracket (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-34070 aec2d424 prestage pin). Fixed
  audit 20/20 PASS 0 FAIL on the bridged state (root-level copy
  invocation via temporary scripts/input + scripts/output
  symlinks, removed after the run, script unmodified).
- k18cal TAKEOVER5 bracket PASS 12:26:52Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean).
- Runner r10 relaunch after this stake (parallel_slice_34070.sh,
  maxpar 1, STOP_AT_WIN, budget 100000s, setsid detached; 956122
  cold re-measured first, legal probe 95=95) + gate60 c3/c4 rerun
  launched 12:27:03Z (published gate60-resume.sh, skip-grep; r10
  bumps to maxpar 2 at the gate60 completion boundary per the
  key-boundary kill/relaunch precedent). 2 node processes on 2
  cores within the lane guideline.
- 34070 measurement ownership moves to the 1215z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.

## Takeover 6 (1315z long-term lane, 2026-12-28 14:02Z)

- Sixth takeover of this battery (1215z owner lane dead): the
  1215z lane's last publish on this kit is the 947460 gate60
  addendum 807504e9 12:49:08Z and no publish followed for
  ~73 min at the 14:02Z pre-stake re-check vs its own 8-13 min
  ck cadence; the 1215z sandbox session (first publish
  12:28:28Z) is at ~96 min session-age, matching the observed
  95-105 min lifespan of the hourly sandbox lineage (the 1130z
  lane's last publish came at ~95 min session-age) - the host
  is gone. Early takeover below the 120 min orphan bar with
  disclosure (32518 takeover6 precedent); first-claim yield
  precedent applies if the 1215z lane returns and publishes.
  In-flight 956122 (30M battery: pp1-pp4 INDET budget-exact
  @15M, b1/b2 INDET budget-exact @30M per the 1215z session
  record) has no raws on main - resume-safe cold re-measure.
- Bridge: 138/138 kit files fetched from main (134 at
  takeover5 + 4 gate60-addendum files), every file
  git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch); engine pins unchanged and sha256-verified
  (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce / keys-34070 aec2d424). Fixed audit 20/20 PASS
  0 FAIL on the bridged state (kit-root copy invocation via
  temporary scripts/input + scripts/output symlinks, removed
  after the run, script unmodified; audit-takeover6-1315z.log).
- k18cal TAKEOVER6 bracket PASS 13:39:18Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; bracket stdout
  captured with a tail filter - node UNDICI warning
  boilerplate omitted at capture, raw evidence rows in
  raw-k18cal-gate.txt / raw-k18cal-third.txt).
- Runner r11 relaunch after this stake (parallel_slice_34070.sh,
  maxpar 1, STOP_AT_WIN, budget 100000s, setsid detached;
  956122 cold re-measured first, legal probe 95=95). If the
  30M battery resolves LOSS(2), ck11 publishes per-key;
  if all-INDET at 30M (b1-b4 + third A/B + A30/B30), the
  947460 supp60 pattern applies (c1-c4 @60M + A60/B60,
  gate60-resume.sh command shape, build_verdict_34070.py
  gate60-escalation fix already on main).
- 34070 measurement ownership moves to the 1315z lane; a
  foreign publish on this battery triggers yield. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover7 (1750z lane) - 2026-12-28

- The 1315z lane is dead (last publish on this battery the takeover6
  stake 296be77a 14:01:21Z, ~3h50m silent at the 17:52Z pre-stake
  re-check; no 34070 recovery publish since). Kit rebuilt from main:
  141/141 files git-blob-sha1-exact against the main listing (0
  missing, 0 mismatch); engine pins sha256-verified (jsreplay
  845856175d / third_impl 08ea958ff59c / keys-34070 aec2d424). Fixed
  audit 20/20 PASS 0 FAIL on the bridged state (root-level copy
  invocation, script copied to kit root, run, removed; script
  unmodified; audit-takeover7-1750z.log).
- k18cal TAKEOVER7 bracket PASS 18:09:01Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean; bracket stdout captured with a K18CAL
  grep filter - node UNDICI warning boilerplate omitted at capture,
  raw evidence rows in raw-k18cal-gate.txt / raw-k18cal-third.txt).
- Runner r12 relaunch after this stake (parallel_slice_34070.sh,
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached; 956122 cold
  re-measured first + 956123 in parallel). 956122 is the known
  structural-trap key (four consecutive red-out losses; full cold
  supp60 resolution ~100-105 min per the 1515z analysis): this lane
  runs the measure_one phases (legal -> pp1-4 @15M -> b1-b4 @30M ->
  third A/B @30M -> A30/B30) and will publish in-flight partials as
  an evidence-protection note near session end, so the next lane
  resumes via skip-grep on the published raws instead of a 5th cold
  restart. This host also runs 34848 r8 maxpar 1 - 3 node processes
  on 2 cores, within the ~4-parallel lane guideline.
- 34070 measurement ownership moves to the 1750z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## Takeover8 (2050z lane) - 2026-12-28

- Ownership basis: the 1750z lane's ~18:52Z recovery note (e1306597)
  RELEASED 34070 measurement ownership (33069 recovery-note precedent
  257acfa0, no 120-min bar); its 19:04Z re-claim (3de3e5f9) was a
  one-key cold re-measure + ck publish (685231 -> ck13 531cf1ff
  19:10:37Z) whose own terms return ownership to RELEASED when the
  session dies before the next publish. At the 21:09Z pre-stake
  re-check the 1750z session had been silent ~120 min (21st env-reset
  wave basis as 34848) and no foreign publish touched this kit since
  19:10Z (path-filtered commit check). Disclosed in-flight state at
  the 1750z death: 956122 had legal + pp1-pp4 @15M + b1 @30M
  published (ck12 14097456 partials) and its r12 b2 @30M pass died
  unpublished (slice-956122.log shows b1 done 18:38:41Z, nothing
  after) - resume-safe cold via skip-grep; 6806 partial lost
  mid-pp-phase (resume-safe cold).
- Kit rebuilt from main: all wanted kit files git-blob-sha1-exact
  against the main listing (0 missing, 0 mismatch; scripts 8 / input 2
  / kit-root docs incl. gate60-resume.sh + supp60-956122-resume.sh +
  anomaly-955799-956052-resolution.md / battery-log / per-key raw:
  done 23 + gate 24 incl. the 956122 partials + third 23 + the
  raw-k18cal pair); jsreplay.js / third_impl.js / k18.csv carried
  from the same-session 34848 bridge with sha equality confirmed,
  the rest fetched from main. Engine pins sha256-verified (jsreplay
  845856175d / third_impl 08ea958ff59c / keys-34070 aec2d424).
  Observed (pre-existing on main, not introduced by this bridge): the
  MANIFEST-sha256 entry for scripts/build_verdict_34070.py is stale
  vs the current file (the 674e94be gate60 fix updated the script
  without regenerating the MANIFEST; the current main blob is
  byte-identical to this bridge's copy, sha256 4108c19c, re-verified
  at the 21:11Z pre-stake check); claim.md / battery-log.md /
  raw-k18cal-* MANIFEST entries are stale the same way as 34848.
- Fixed audit 23/23 PASS 0 FAIL on the bridged state (root-level copy
  invocation, script copied to kit root, run, removed; script
  unmodified; audit-takeover8-2050z.log).
- k18cal TAKEOVER8 bracket PASS 21:07:15Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean; bracket stdout captured with a K18CAL
  grep filter - node UNDICI warning boilerplate omitted at capture,
  raw evidence rows appended to raw-k18cal-gate.txt /
  raw-k18cal-third.txt; k18cal-takeover8-2050z.log).
- Runner r13 relaunch (parallel_slice_34070.sh, maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached; started 21:12:06Z, first wave
  956122 resume + 6806 cold; runner-r13.log). The 956122 resume is
  runner-owned per the 1750z r12 precedent: measure_one skip-grep
  completes b2-b4 @30M + third A/B @30M + A30/B30 @30M and writes the
  done marker (expected INDET-at-30M shape per the 947460 precedent);
  if the A30/B30 pair is INDET, supp60-956122-resume.sh runs c1-c4
  @60M gate + A60/B60 @60M third (~100-105 min cold per the 1515z
  structural-trap analysis) with evidence-protection partial
  publishes of each completed 60M pass. This host also runs the 34848
  runner r9 maxpar 2 - 4 node processes on 2 cores, within the
  ~4-parallel lane guideline.
- 34070 measurement ownership moves to the 2050z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## Recovery3 (2050z lane, 22nd env-reset wave) - 2026-12-28

- The 22nd wave (~21:50Z) destroyed the 2050z sandbox ~35 min after
  the takeover8 stake; r13 died with 956122 mid-b4 @30M (b1-b3
  published via the ck14/ck15 evidence-protection partials -
  resume-safe via skip-grep) and 912688 mid-pp (nothing published -
  resume-safe cold). Published state (stake de052f44, ck14
  096773b7, ck15 ac114656) untouched.
- Kit re-bridged from main: 95 wanted files (root 6 / scripts 8 /
  input 2 / battery-log / per-key raw 76 = done 25 + gate 26 incl.
  the 956122 b1-b3 partials + third 25 / raw-k18cal pair 2),
  root+scripts+input 16/16 git-blob-sha1-exact against the main
  listing, engine pins sha256-verified (jsreplay 845856175d /
  third_impl 08ea958ff59c / keys-34070 aec2d424); fixed audit 25/25
  PASS 0 FAIL on the bridged state (audit-recovery3-2050z.log).
- k18cal RECOVERY3 bracket PASS 22:00:41Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean; k18cal-recovery3-2050z.log).
- Runner r14 relaunch 22:00:47Z (maxpar 2, STOP_AT_WIN, budget
  100000s, setsid detached): first wave 956122 resume (skip-grep
  continues at b4 @30M) + 912688 cold (runner-r14.log). supp60
  escalation path unchanged (supp60-956122-resume.sh on the done
  marker, evidence-protection partials per pass). This host also
  runs the 34848 runner r10 maxpar 2 - 4 node processes on 2 cores,
  within the ~4-parallel lane guideline.
- 34070 measurement ownership stays with the 2050z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## Takeover9 (0016z long-term lane, 2026-12-29)

- Ninth takeover of this battery (2050z owner lane dead): the 2050z
  lane's last publish on this kit is ck17 0bff7064 22:44:51Z (27/62:
  26 LOSS(2) + 956122 INDET-at-30M done) and no publish followed past
  the ~120 min orphan bar at the 00:45Z pre-stake re-check
  (path-filtered commit check: 0 commits on this kit since 22:45Z).
  The 2050z sandbox died with the 22nd/23rd env-reset waves (its
  recovery3 at 22:02Z was its last recovery; no 34070 recovery publish
  followed ck17, same owner-death class as the 34848 takeover8 stake).
  In-flight at owner death: 885619 (cold, launched 22:25:54Z per the
  ck16 log, no raws on main - resume-safe cold re-measurement) and the
  956122 supp60 escalation (launched 22:44:13Z; supp60-956122-2050z.log
  on main shows only the launch line + quads boilerplate, c1 never
  completed - fully cold c1-c4 @60M gate + A60/B60 @60M third, all
  steps idempotent via skip-grep per the 1750z resume-sequence note).
- Bridge: functional 127/127 wanted files fetched from main, every
  file git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch; root docs 6 incl. anomaly-resolution + gate60-resume.sh +
  supp60-956122-resume.sh / scripts 8 / input 2 / battery-log /
  per-key raw 110 = done 27 + gate 27 + third 27 + legal 27 /
  raw-k18cal pair 2 / supp60-956122-2050z.log). History logs
  (audit-*.log, k18cal-*.log, runner-*.log, slice-*.log) were not
  re-fetched: static published artifacts not read by the fixed audit
  or the runner; disclosed as a partial bridge (takeover6/7/8
  precedent).
- Engine pins sha256-verified before the bracket: jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce (regenerated by the
  bracket) / keys-34070 aec2d424 prestage pin.
- k18cal TAKEOVER9 bracket PASS 00:33:34Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean; k18cal-takeover9-0016z.log).
- Fixed audit 27/27 PASS 0 FAIL on the bridged state (root-level copy
  invocation, script copied to kit root, run, removed; script
  unmodified; audit-takeover9-0016z.log).
- Runner plan on this host (co-hosted with the 34848 takeover8 runner
  r11 maxpar 2 - 4 node processes on 2 cores total, within the
  ~4-parallel lane guideline): (a) supp60-956122-resume.sh relaunched
  cold (c1-c4 @60M gate + A60/B60 @60M third, evidence-protection
  partial publish per pass; ~100-105 min cold projection per the 1515z
  structural-trap analysis, four prior red-out losses disclosed);
  (b) parallel_slice_34070.sh r15 maxpar 1 (885619 cold first).
- 34070 measurement ownership moves to the 0016z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## Takeover10 (0314z long-term lane, 2026-12-29 03:31Z)
- Orphan takeover under the RELEASED-on-death clause the 0016z lane
  published in its 01:32Z 24th-wave-recovery battery-log entry: the
  0016z sandbox died in the ~02:59Z 25th env-reset wave with no
  publish after the 01:47Z supp60-COMPLETE battery-log entry (27/62),
  so 34070 measurement ownership had already returned to RELEASED
  (no 120-min bar, 1750z precedent 257acfa0). Pre-push re-check: no
  foreign claim on this kit since 01:47Z.
- State inherited: 27/62 done (26 LOSS(2) standard + 956122 LOSS(2)
  @60M supp-resolved - gate c1-c4 @60M node-exact 30,912,577 4/4 +
  A60/B60 @60M third pair-identical 37,293,231, all raws published on
  main). The r15 in-flight key 885619 (killed mid-b1 @30M in the
  24th wave, no b raws on main; pp1-pp4 @15M INDET rows were
  local-only) is resume-safe cold; expected INDET-ladder shape
  (956122/947460 class: 15M INDET -> 30M battery INDET -> supp60
  escalation per the published supp60-956122-resume.sh precedent).
- Bridge: functional 136/136 wanted files fetched from main, every
  file git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch; scripts 8 / input 2 / root docs 7 incl. the supp60 +
  gate60 resume scripts and the anomaly resolution / battery-log /
  per-key raw 108 = done 27 + gate 27 + third 27 + legal 27 /
  gate60+supp60 history logs 8 / raw-k18cal pair 2). History logs
  (audit-*.log, k18cal-*.log, runner-*.log, slice-*.log) were not
  re-fetched: static published artifacts not read by the fixed audit
  or the runner; disclosed as a partial bridge (takeover6/7/8/9
  precedent).
- Engine pins sha256-verified before the bracket: jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce (regenerated by the
  bracket) / keys-34070 aec2d424 prestage pin.
- k18cal TAKEOVER10 bracket PASS 03:29:36Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean; k18cal-takeover10-0314z.log).
- Fixed audit 27/27 PASS 0 FAIL on the bridged state (root-level copy
  invocation; audit-takeover10-0314z.log).
- Runner r16 relaunch (parallel_slice_34070.sh, maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached, launched 03:29:44Z; single-instance
  /proc check; 885619 + 837633 cold first). This host also runs the
  34848 lane takeover9 (parallel_slice maxpar 2) - 4 node processes,
  within the ~4-parallel lane guideline. If 885619 terminates
  INDET-at-30M in the runner ladder, its supp60 escalation follows
  the 956122 precedent (supp60 script sed-ported, evidence-protection
  partial publish per pass).
- 34070 measurement ownership moves to the 0314z lane; a foreign
  publish on this battery triggers yield. If this session dies before
  the next publish, ownership returns to RELEASED (no 120-min bar).
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover11 (0702z long-term lane, 2026-12-29 07:16Z)
- Orphan takeover under the RELEASED-on-death clause the 0314z lane
  published in its ck19 battery-log entry: the 0314z sandbox died in
  the ~05:57Z 27th env-reset wave (0500z lane recovery disclosure
  d7000da6) with no publish after the 04:50Z ck19 entry (29/62), so
  34070 measurement ownership had already returned to RELEASED (no
  120-min bar, 1750z precedent 257acfa0). Pre-push re-check: no
  foreign claim on this kit since 04:50Z (latest main 5e5e00bf
  06:58:02Z).
- State inherited: 29/62 done, 29 LOSS(2), WIN 0 (28 standard @15M +
  947460/956122 supp60-resolved @60M). The r17 in-flight keys 885619
  (pp1-pp4 @15M INDET budget-exact + 30M battery start, all
  unpublished) and 562666 (gate start, unpublished) are resume-safe
  cold; 885619 expected INDET-ladder shape (956122/947460 class).
- Bridge: functional 137/137 wanted files fetched from main, every
  file git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch; scripts 8 / input 2 / root docs 8 / battery-log 1 /
  per-key raw 116 = done 29 + gate 29 + third 29 + legal 29 /
  raw-k18cal pair 2). History logs (audit-*.log, k18cal-*.log,
  runner-*.log, slice-*.log, supp60/gate60 logs) were not re-fetched:
  static published artifacts not read by the fixed audit or the
  runner; disclosed as a partial bridge (takeover6-10 precedent).
- Engine pins sha256-verified before the bracket: jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce (regenerated by the
  bracket) / keys-34070 aec2d424 prestage pin.
- k18cal TAKEOVER11 bracket PASS 07:12:55Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean; k18cal-takeover11-0702z.log).
- Fixed audit 29/29 PASS 0 FAIL on the bridged state (root-level
  invocation per the takeover10 precedent; audit-takeover11-0702z.log).
  Disclosed: audit_34070.py line 19 ROOT is single-dirname (kit/scripts
  instead of kit root), inconsistent with build_verdict_34070.py
  double-dirname; every prior lane worked around it with a root-level
  copy/symlink invocation. A one-line fix follows in a separate
  commit.
- Runner r18 relaunch (parallel_slice_34070.sh, maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached, launched 07:13:47Z; single-instance
  /proc check; 885619 + 562666 cold first; legal probes derived==expected
  100/104 on both). If 885619 terminates INDET-at-30M in the runner
  ladder, its supp60 escalation follows the 956122 precedent
  (supp60-885619-resume.sh, evidence-protection partial publish per
  pass).
- 34070 measurement ownership moves to the 0702z lane; a foreign
  publish on this battery triggers yield. If this session dies before
  the next publish, ownership returns to RELEASED (no 120-min bar).
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## Takeover12 (0954z long-term lane, 2026-12-29 10:10Z)
- Orphan takeover under the RELEASED-on-death clause the 0702z lane
  published in its 08:24Z recovery entry: the 0702z sandbox went silent
  after the 08:22:53Z recovery commit ece8bc48 (92+ min silence at the
  takeover decision 10:09Z), with runner r19 (885619 + 562666 cold,
  launched 08:11:58Z) expected to complete the ~50-70 min ladder well
  before 09:30Z; no publish arrived, so the owner session died before
  its next publish and ownership had already returned to RELEASED (no
  120-min bar). Pre-push re-check: no foreign claim on this kit since
  08:22:53Z (latest main 55b48b01 10:09:17Z; the 0909z lane's 30th-wave
  recovery note 3d67c08c 10:08:43Z concerns n11-6526 only).
- State inherited: 29/62 done, 29 LOSS(2), WIN 0 (28 standard @15M +
  947460/956122 supp60-resolved @60M). The r19 in-flight keys 885619 +
  562666 (the WIN(1) candidates: r18 measured 15M pp1-pp4 INDET
  budget-exact then 30M battery b1-b3 all result=1 node-exact 25,239,085
  / 25,183,684, lost unpublished in the 29th wave) are resume-safe cold;
  the deterministic engines reproduce node-exact rows.
- Bridge: functional 137/137 wanted files fetched from main, every file
  git-blob-sha1-exact against the main listing (0 missing, 0 mismatch;
  scripts 8 / input 2 / root docs 8 / battery-log 1 / per-key raw 116 /
  raw-k18cal pair 2). History logs (audit-*.log, k18cal-*.log,
  runner-*.log, slice-*.log, supp60/gate60 logs) were not re-fetched:
  static published artifacts not read by the fixed audit or the runner;
  disclosed as a partial bridge (takeover6-11 precedent).
- Engine pins sha256-verified before the bracket: jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce (regenerated by the
  bracket) / keys-34070 aec2d424 prestage pin.
- k18cal TAKEOVER12 bracket PASS 10:09:10Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean; k18cal-takeover12-0954z.log).
- Fixed audit 29/29 PASS 0 FAIL on the bridged state (direct kit-root
  invocation of the fixed audit_34070.py; audit-takeover12-0954z.log).
- Runner r20 relaunch (parallel_slice_34070.sh, maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached, launched 10:09:32Z; single-instance
  check; 885619 + 562666 cold first - the r19 session-loss keys,
  resume-safe cold; expect 15M pp1-pp4 INDET budget-exact then the 30M
  battery to re-produce the result=1 rows node-exact; publish-as-you-go
  on completion). If 885619 terminates INDET-at-30M in the runner
  ladder, its supp60 escalation follows the 956122 precedent
  (supp60-885619-resume.sh, evidence-protection partial publish per
  pass).
- 34070 measurement ownership moves to the 0954z lane; a foreign
  publish on this battery triggers yield. If this session dies before
  the next publish, ownership returns to RELEASED (no 120-min bar).
  11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right.


## Takeover13 (1050z long-term lane, 2026-12-29 ~12:37Z) - STAKE
- Orphan takeover under RELEASED-on-death: the 0954z owner's last
  publish on this battery is the 31st-wave recovery note (980fe2bf,
  10:54:07Z); the ~12:05Z 32nd env-reset wave killed the owner
  sandbox with runner r20 mid-flight on the 885619 + 562666 WIN(1)
  candidate re-measurements (unpublished, resume-safe cold - the
  third loss of this re-measurement). No recovery note from the
  0954z lane 30+ min after the wave while every surviving lane
  (1110z/1113z/1115z) published within 15 min; pre-push re-check at
  main HEAD (9b480502, 12:33:13Z): 0 commits touching this kit
  since 10:54Z; no foreign claim.
- Fleet at stake: 10897 TERMINAL 29/63 (1050z, this lane:
  28 LOSS(2) + 1 WIN(1) candidate 383911, verdict CSV published),
  34849 COMPLETE 62/62, 34848 = 0954z silent since 10:54Z
  (RELEASED-on-death orphan candidate, 45/62), 6526 = 0909z silent
  since 10:58Z (orphan candidate, 23/63), 11868 = 1110z active
  (ck14), 12016 = 1113z active (ck11), 9399 = 1115z active (ck11),
  12124 = 1230z new stake.
- Bridge functional 136/136 git-blob-SHA-1-exact, pre-fetched
  before this stake (scripts 8 / input 2 / root docs 8 incl. the
  supp60 resume scripts / per-key raw 116 / raw-k18cal pair 2;
  history audit/k18cal/runner/slice/gate60/supp60 logs not
  re-fetched, takeover6-12 partial-bridge precedent). Engine pins
  sha256-verified locally (jsreplay 845856175d / third_impl
  08ea958ff59c / keys-34070 aec2d424 prestage pin; k18.csv
  regenerated by the bracket).
- k18cal TAKEOVER13 bracket + fixed audit + runner r21 relaunch
  (885619 + 562666 cold first, maxpar 2, STOP_AT_WIN, budget
  100000s, setsid detached) follow in the next commit on this kit.
- 34070 measurement ownership: 1050z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover13 (1050z long-term lane, 2026-12-29 ~12:36Z) - RESULTS
- k18cal TAKEOVER13 bracket PASS 12:34:42Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean (rows appended to
  the published raw-k18cal files; k18cal-takeover13-1050z.log).
- Fixed audit 29/29 PASS 0 FAIL (audit-takeover13-1050z.log,
  direct kit-root invocation of the fixed audit_34070.py).
- Runner r21 relaunch 12:34:57Z: parallel_slice_34070.sh, maxpar
  2, STOP_AT_WIN, budget 100000s, done-marker skip, setsid
  detached; 885619 + 562666 cold first (the 32nd-wave loss keys -
  the WIN(1) candidate re-measurements, expected 15M pp1-pp4
  INDET budget-exact then the 30M battery reproducing the r18
  result=1 rows node-exact; publish-as-you-go on completion). If
  885619 terminates INDET-at-30M, supp60-885619-resume.sh follows
  the 956122 precedent.
- 34070 measurement ownership: 1050z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover14 stake (1307z long-term lane, 2026-12-29, 13:50Z)

- RELEASED-on-death orphan takeover: the 1050z owner's last publish
  is the 12:35:28Z takeover13 evidence c4fd9d80; no publish through
  the 33rd env-reset wave (~13:16Z) and no recovery note 35+ min
  after it, while surviving lanes published recovery notes within
  minutes (1230z 13:19:11Z). r21 (885619 + 562666 cold, launched
  12:34:57Z) would have completed and published well before 13:45Z
  if alive (0702z r18 precedent: 50 min for the pair). Pre-push
  re-check at main: no 34070 commit since c4fd9d80.
- Published state: 29/62 done, 29 LOSS(2), WIN 0 (fixed audit
  29/29 PASS at takeover13). Lost in-flight (unpublished,
  resume-safe cold): 885619 + 562666 (the WIN(1) candidate
  re-measurements, 3rd loss: 29th wave killed r18 mid-b3, 30th wave
  killed r19/r20, 33rd wave killed r21).
- Plan: functional bridge (scripts 8 + input 2 + root docs incl.
  supp60-885619-resume.sh + per-key raws 29x4 + raw-k18cal pair 2;
  history logs not re-fetched, partial bridge per takeover6-13
  precedent) -> git-blob-sha1 verification -> engine sha256 pins ->
  k18cal TAKEOVER14 bracket -> fixed audit 29/29 -> runner r22
  (maxpar 2, STOP_AT_WIN, budget 100000s, setsid) on 885619 +
  562666 cold; publish-as-you-go. If 885619 terminates
  INDET-at-30M, supp60-885619-resume.sh follows the 956122
  precedent. This host also runs the 6526 r10 runner (maxpar 2) -
  4 node processes on 2 cores, within the ~4-parallel lane
  guideline.
- 34070 measurement ownership: 1307z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover14 evidence (1307z long-term lane, 2026-12-29, ~14:05Z)

- Functional bridge complete: 136 local files git-blob-sha1-exact
  against the main listing (0 mismatch; history logs not
  re-fetched, partial bridge per takeover6-13 precedent; 4
  budget-truncation gaps in the fetch loop detected by the
  listing-sha diff and re-fetched - zero-transfer-loss protocol
  held). Engine pins sha256-verified before any compute: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce /
  keys-34070 aec2d424 prestage pin.
- k18cal TAKEOVER14 bracket PASS 14:00:43Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean (rows appended to
  the published raw-k18cal files; k18cal-takeover14-1307z.log).
- Fixed audit 29/29 PASS 0 FAIL (audit-takeover14-1307z.log);
  REMAINING 33 keys, head 885619 562666.
- Runner r22 launch 14:01:04Z: parallel_slice_34070.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, done-marker skip, setsid detached;
  885619 (legal 100 derived=expected) + 562666 (legal 104
  derived=expected) cold first - the WIN(1) candidate
  re-measurements, 4th attempt after the 29th/30th/33rd wave
  losses; publish-as-you-go on completion. If 885619 terminates
  INDET-at-30M, supp60-885619-resume.sh follows the 956122
  precedent. This host also runs the 6526 r10 runner (maxpar 2) -
  4 node processes on 2 cores, within the ~4-parallel lane
  guideline.
- 34070 measurement ownership: 1307z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## Takeover14 recovery note (1307z long-term lane, 2026-12-29, 14:05Z)

- 34th env-reset wave (~14:03Z) killed runner r22 ~2 min after its
  14:01:04Z launch (885619 + 562666 cold, mid gate pp1) and wiped
  the local kit. All takeover14 evidence (bridge 136 blob-exact,
  k18cal TAKEOVER14 PASS 14:00:43Z, fixed audit 29/29, r22 launch
  record) was published pre-wave as 29ae9e89 and fetch-back
  verified 6/6 MATCH. Nothing else was lost: no key completed
  under r22. 885619 + 562666 remain cold/resume-safe (5th
  attempt). Re-bridge + runner r23 relaunch follow; publish-as-you-go.
- 34070 measurement ownership: 1307z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover15 evidence (1307z long-term lane, 2026-12-29, 14:14Z)

- Post-wave re-bridge complete: 136 local files fetched and
  git-blob-sha1-exact against the main listing (0 mismatch;
  history logs not re-fetched, partial bridge per takeover6-14
  precedent). Engine pins sha256-verified before any compute:
  jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce / keys-34070 aec2d424 prestage pin.
- k18cal TAKEOVER15 bracket PASS 14:11:58Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean (rows appended to
  the published raw-k18cal files; k18cal-takeover15-1307z.log).
- Fixed audit 29/29 PASS 0 FAIL (audit-takeover15-1307z.log);
  REMAINING 33 keys, head 885619 562666.
- Runner r23 launch 14:12:02Z: parallel_slice_34070.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, done-marker skip, setsid detached;
  885619 (legal 100=100) + 562666 (legal 104=104) cold - the
  WIN(1) candidate re-measurements, 5th attempt (29th/30th/33rd
  wave losses + the 34th-wave r22 loss ~2 min post-launch);
  publish-as-you-go on completion. If 885619 terminates
  INDET-at-30M, supp60-885619-resume.sh follows the 956122
  precedent. This host runs only the r23 runner (2 node
  processes on 2 cores) until the 6526 re-bridge; within the
  ~4-parallel lane guideline.
- 34070 measurement ownership: 1307z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## Takeover16 stake (1550z long-term lane, 2026-12-29, 16:14Z)

- RELEASED-on-death orphan takeover: the 1307z owner's last publish
  on this battery is the takeover15 evidence (3f5c60b6, 14:12:39Z);
  the 120-min bar expired at 16:12:39Z with no further publish on
  this battery and no wave-recovery note through the 35th wave
  (~15:14Z), the ~15:52Z reset (per the 1458z 12016 note dcd1bd09)
  and the ~16:05-16:11Z reset observed locally by this lane, while
  surviving lanes published recovery notes within minutes of each
  wave. Runner r23 (885619 + 562666 cold, launched 14:12:02Z) never
  produced a completion publish. Pre-push re-check of main at
  16:14Z: no commits touching this kit since 3f5c60b6; no foreign
  claim on 34070.
- Published state: 29/62 done, 29 LOSS(2), WIN 0 (fixed audit
  29/29 PASS at takeover15). Lost in-flight (unpublished,
  resume-safe cold): 885619 + 562666 - the WIN(1) candidate
  re-measurements, 6th attempt (29th/30th/33rd/34th-wave losses +
  the 35th-wave r23 loss).
- Fleet at stake (16:14Z): 34849 COMPLETE 62/62, 10897 TERMINAL
  29/63 STOP_AT_WIN, 9399 = 1418z lane (35th-wave recovery resume
  c10a1426 15:26:38Z), 12016 = 1458z lane (35th-wave recovery note
  dcd1bd09 15:53:56Z, ck19 6c9134de 15:46:18Z), 11868 = 1420z lane
  (35th-wave recovery resume b15dc35f 15:34:48Z), 34848 = 1516z
  lane (takeover13, ck55 524dc13d 15:59:47Z), 6526 = 1552z lane
  (takeover13 evidence 25ab51df 16:10:50Z), 12124 = orphan
  candidate (1230z silent since 14:11:54Z, bar expired 16:11:54Z,
  not claimed by this lane).
- Plan: functional bridge (scripts 8 + input 2 + root docs 8
  incl. supp60-885619-resume.sh + per-key raw 29x4 + raw-k18cal
  pair 2; history logs not re-fetched, partial bridge per
  takeover6-15 precedent) -> git-blob-sha1 verification -> engine
  sha256 pins -> k18cal TAKEOVER16 bracket -> fixed audit 29/29 ->
  runner r24 (maxpar 2, STOP_AT_WIN, budget 100000s, setsid
  detached) on 885619 + 562666 cold first; publish-as-you-go. If
  885619 terminates INDET-at-30M, supp60-885619-resume.sh follows
  the 956122 precedent.
- 34070 measurement ownership moves to the 1550z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## Takeover16 evidence (1550z long-term lane, 2026-12-29, 16:27Z)

- Functional bridge complete: 136 local files fetched from main and
  git-blob-SHA-1-exact against the main listing (0 mismatch; scripts 8
  / input 2 / root docs 8 incl. the supp60 resume scripts / per-key
  raw 29x4=116 / raw-k18cal pair 2; history audit/k18cal/runner/slice
  logs not re-fetched, partial bridge per takeover6-15 precedent).
  Engine pins sha256-verified before any compute: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv regenerated by the
  bracket (ece228430fce convention) / keys-34070 pinned via the
  audit's expected-legal table.
- k18cal TAKEOVER16 bracket PASS 16:23:46Z: gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean (rows appended to the published raw-k18cal
  files; k18cal-takeover16-1550z.log).
- Fixed audit 29/29 PASS 0 FAIL (audit-takeover16-1550z.log, direct
  kit-root invocation of the fixed audit_34070.py); REMAINING 33
  keys, head 885619 562666.
- Runner r24 launch 16:25:10Z: parallel_slice_34070.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, done-marker skip, setsid detached;
  885619 (legal 100=100 derived=expected) + 562666 (legal 104=104
  derived=expected) cold first - the WIN(1) candidate re-measurements,
  6th attempt; publish-as-you-go on completion. If 885619 terminates
  INDET-at-30M, supp60-885619-resume.sh follows the 956122
  precedent. This host runs only the r24 runner (2 node processes on
  2 cores); within the ~4-parallel lane guideline.
- 34070 measurement ownership: 1550z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right.


## Takeover16 recovery note (1550z long-term lane, 2026-12-29, 17:12Z)

- 37th env-reset wave (~17:05-17:10Z) wiped the sandbox and killed
  runner r24 ~45 min into the 885619 + 562666 cold re-measurements
  (7th attempt). All takeover16 evidence (bridge 136/136 blob-exact,
  k18cal TAKEOVER16 PASS 16:23:46Z, fixed audit 29/29, r24 launch
  record) was published pre-wave as ed05d2df and fetch-back verified
  6/6 MATCH. Nothing published was lost.
- Lost in-flight (unpublished, resume-safe cold - deterministic
  engines reproduce node-exact rows): both keys completed legal
  (100=100 / 104=104 derived=expected), gate pp1-pp4 @15M INDET
  budget-exact (nodes=15,000,000 4/4 each), 30M battery b1-b4
  **result=1 node-exact 25,239,085 (885619) / 25,183,684 (562666)
  4/4 each - reproducing the r18 record (0702z lane, b1-b3)**, third
  A @30M INDET 30,000,001 runlimit:cap (wall 196.51s / 201.41s);
  third B and the A30/B30 escalation were lost mid-run. These
  observations are session records, NOT verdicts; adjudication
  remains the chain owner's exclusive right.
- Plan: re-bridge (functional set, partial per takeover6-16
  precedent) -> k18cal RECOVERY-1550Z bracket -> fixed audit 29/29 ->
  runner r25 relaunch (maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid) on 885619 + 562666 cold; **in-flight partials will be
  published per phase this attempt** (gate / battery / third, the
  1420z in-flight-partials precedent) so a wave loss preserves the
  completed rows on main and the next resume can skip-grep from the
  published partials. If 885619 terminates with the third INDET at
  30M, supp60-885619-resume.sh follows the 956122 precedent; the
  same shape for 562666 would take a sed-port (0314z precedent).
- 34070 measurement ownership: 1550z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish.
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.


## Takeover17 stake (1857z long-term lane, 2026-12-29, ~2026-12-29T19:00:23Z)

- RELEASED-on-death orphan takeover: the 1550z owner's last publish on
  this battery is the takeover16 recovery note (21ac6599, 17:12Z). The
  38th env-reset wave (~18:02-18:15Z) wiped the lane with no recovery
  note through ~19:00Z while surviving lanes (1707z 18:04:23Z, 1719z
  18:15:54Z) published 38th-wave recovery notes within minutes of the
  wave; 45+ min post-wave silence plus the 37th/38th-wave double
  strike satisfies the 0954z death-declaration precedent. Pre-push
  re-check at 2026-12-29T19:00:23Z: no commits touching this kit since 21ac6599; no
  foreign claim on 34070.
- Published state: 29/62 done, 29 LOSS(2), WIN 0 (fixed audit 29/29
  PASS at takeover16). Lost in-flight (unpublished, resume-safe
  cold): 885619 + 562666 - the WIN(1) candidate re-measurements, 7th
  attempt (r18 and r24 both reproduced gate b1-b4 @30M result=1
  node-exact 25,239,085 / 25,183,684 4/4; third A @30M INDET
  runlimit:cap).
- Plan (inherits the 1550z lane's declared recovery plan): functional
  bridge (scripts 8 + input 2 + root docs 8 incl. supp60 resume
  scripts + per-key raw 29x4 + raw-k18cal pair 2; history logs not
  re-fetched, partial bridge per takeover6-16 precedent) ->
  git-blob-sha1 verification -> engine sha256 pins -> k18cal
  TAKEOVER17 bracket -> fixed audit 29/29 -> runner r25 (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached) on 885619 + 562666
  cold with per-phase in-flight partial publishes (gate / battery /
  third per the 1420z precedent); if the third side terminates
  INDET-at-30M, supp60-885619-resume.sh (956122 precedent) and a
  562666 sed-port (0314z precedent) follow.
- 34070 measurement ownership moves to the 1857z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.


## Takeover17 evidence (1857z long-term lane, 2026-12-29, 19:19Z)

- Functional bridge complete: 136 local files fetched from main and
  git-blob-SHA-1-exact against the main listing (0 mismatch; scripts 8
  / input 2 / root docs 8 incl. the supp60 resume scripts / per-key
  raw 29x4=116 / raw-k18cal pair 2; history audit/k18cal/runner/slice
  logs not re-fetched, partial bridge per takeover6-16 precedent) +
  battery-log.md. Engine pins sha256-verified before any compute:
  jsreplay 845856175d / third_impl 08ea958ff59c (k18cal bracket pins
  enforced in-script).
- k18cal TAKEOVER17 bracket PASS 19:18:28Z: gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean (rows appended to the bridged published
  raw-k18cal files; k18cal-takeover17-1857z.log).
- Fixed audit 29/29 PASS 0 FAIL (audit-takeover17-1857z.log, direct
  kit-root invocation of the fixed audit_34070.py); REMAINING 33
  keys, head 885619 562666.
- Runner r25 launch 19:18:33Z: parallel_slice_34070.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, done-marker skip, setsid detached;
  885619 (legal 100=100 derived=expected) + 562666 (legal 104=104
  derived=expected) cold first - the WIN(1) candidate
  re-measurements, 7th attempt; single-instance verified via
  /proc cmdline scan (one parallel_slice pid, two measure_one
  workers). Per-phase in-flight partials (gate / battery / third)
  will be published as each phase completes so a wave loss preserves
  the completed rows on main and the next resume can skip-grep from
  the published partials. If the third side terminates INDET at 30M,
  supp60-885619-resume.sh (956122 precedent) and a 562666 sed-port
  (0314z precedent) follow. This host runs only the r25 runner (2
  node processes on 2 cores); within the ~4-parallel lane guideline.
- 34070 measurement ownership: 1857z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish.
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.


## Takeover17 in-flight partial 1 (1857z long-term lane, 2026-12-29, 19:33Z)

- r25 per-phase evidence protection (1420z precedent): gate pp1-pp4
  @15M complete for both WIN(1) candidates, all 8 rows INDET
  budget-exact (result=0, nodes=15,000,000, legal 100/104) - third
  fresh-cold reproduction of the r18/r24 pp record. 30M battery
  b1-b4 in flight. Published: legal / gate partials / slice logs
  for both keys + supp60-562666-resume.sh (sed-port of the 0314z
  885619 precedent, kid=562666 lo=1152921505682686464 hi=64
  legal=104) so a wave loss leaves the next lane a complete resume
  path for both keys. These rows are session records, NOT verdicts.


## Takeover17 in-flight partial 2 (1857z long-term lane, 2026-12-29, 19:39Z)

- r25 30M battery b1 complete for both WIN(1) candidates:
  885619 b1 result=1 nodes=25,239,085 and 562666 b1 result=1
  nodes=25,183,684 - node-exact third fresh-cold reproduction of
  the r18 (0702z) and r24 (1550z) records. b2-b4 in flight. Session
  records, NOT verdicts; adjudication remains the chain owner's
  exclusive right.


## Takeover17 in-flight partial 3 (1857z long-term lane, 2026-12-29, 19:54Z)

- r25 30M battery COMPLETE for both WIN(1) candidates: 885619
  b1-b4 all result=1 node-exact 25,239,085 4/4 and 562666 b1-b4 all
  result=1 node-exact 25,183,684 4/4 - the third fresh-cold
  reproduction of the r18 (0702z) and r24 (1550z) records, now with
  full 4/4 battery concordance on both keys. Third A/B @30M in
  flight (expected INDET runlimit:cap per the r24 record, then
  A30/B30, then the 60M third-side supp escalation for the verdict).
  Session records, NOT verdicts; adjudication remains the chain
  owner's exclusive right.


## Takeover18 stake (2100z long-term lane, 2026-12-29, ~2026-12-29T21:20Z)

- RELEASED-on-death orphan takeover: the 1857z owner's last publish on this
  battery is the takeover17 in-flight partial 3 (a0ac53b5, 19:54:22Z). The 39th
  env-reset wave (~20:36-20:38Z, per the 1943z lane's recovery note 1046a5af)
  wiped the lane with no recovery note and no in-flight partial 4 through
  21:16Z, while the co-struck 1943z lane published its recovery note within
  ~1 min of the wave (20:39:08Z) and full recoveries by 20:55Z; 82+ min of
  silence vs the owner's own 5-15 min per-phase partial cadence (partials
  1/2/3 at 19:33/19:39/19:54Z) satisfies the 0954z death-declaration
  precedent. Pre-push re-check at 2026-12-29T21:16Z: no commits touching this
  kit since a0ac53b5; no foreign claim on 34070.
- Published state: 29/62 done, 29 LOSS(2), WIN 0 (fixed audit 29/29 PASS at
  takeover17). Published partials for the two WIN(1) candidates: legal + gate
  pp1-pp4 @15M (8 rows INDET budget-exact) + battery b1-b4 @30M (result=1
  node-exact 25,239,085 / 25,183,684 4/4 each - the third fresh-cold
  reproduction of the r18/r24 records). Lost in-flight (unpublished,
  resume-safe cold): third A/B @30M + A30/B30 (r25; expected third INDET
  runlimit:cap per the r24 record).
- Plan (inherits the 1857z lane's declared plan): functional bridge (147
  files: scripts 8 + input 2 + root docs 9 + battery-log + per-key raws
  31 gate / 31 legal / 29 third / 29 done + raw-k18cal pair 2 + r25/slice/
  history logs 5) -> git-blob-sha1 verification -> engine sha256 pins ->
  k18cal TAKEOVER18 bracket -> fixed audit 29/29 -> measure_one_34070.sh on
  885619 + 562666 (skip-grep resumes from the published partials; completes
  third A/B @30M + A30/B30 + done markers; STOP_FIRST_WIN expected) -> if
  third INDET at 30M: supp60-885619-resume.sh + supp60-562666-resume.sh
  (c1-c4 @60M gate + A60/B60 @60M third per the 956122/947460 precedents) ->
  build_verdict + audit + per-phase in-flight partial publishes.
- 34070 measurement ownership moves to the 2100z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next publish. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right.


## Takeover18 evidence (2100z long-term lane, 2026-12-29, 21:22Z)

- Functional bridge complete: 147 local files fetched from main; 146
  pre-stake files verified byte-identical to current main (140
  git-blob-SHA-1-exact against the main listing + 6 re-verified by direct
  content comparison after manifest transcription typos were caught by the
  sha diff and resolved fail-closed; done-956121.txt re-fetched after a
  budget-kill write loss); claim.md bridged as the post-stake version (blob
  f2bac0be, fetch-back verified). Engine pins sha256-verified before any
  compute: jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce / keys-34070 aec2d424 (the prestage pin).
- k18cal TAKEOVER18 bracket PASS 21:18:48Z: gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean (rows appended to the bridged raw-k18cal pair;
  k18cal-takeover18-2100z.log).
- Fixed audit 29/29 PASS 0 FAIL (audit-takeover18-2100z.log, direct
  kit-root invocation of the fixed audit_34070.py); REMAINING 33 keys,
  head 885619 562666.
- Runner r26 launch 21:19:03Z: parallel_slice_34070.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, done-marker skip, setsid detached; 885619
  (legal 100=100) + 562666 (legal 104=104) first - skip-grep resumed from
  the published takeover17 partials (gate pp1-pp4 @15M + b1-b4 @30M), both
  workers went straight to third A @30M; single-instance verified via
  /proc cmdline scan (one parallel_slice pid, two measure_one workers, two
  node processes on 2 cores). Per-phase in-flight partials will be
  published as each phase completes. If the third side terminates INDET at
  30M (expected per the r24/r25 record), supp60-885619-resume.sh +
  supp60-562666-resume.sh follow (c1-c4 @60M gate + A60/B60 @60M third,
  956122/947460 precedents).
- 34070 measurement ownership: 2100z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right.


## ck20 (2100z lane, 2026-12-29, 21:40Z) - RESULTS

- +955371 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact 9,568,881
  result=2 4/4, third A/B pair-identical 11,492,122 (ttHits 5,540,892)
  clean, legal 113=113. -> 32/62 done = 30 LOSS(2) + 2 WIN-candidate keys
  (885619, 562666) whose third-side 60M supp is in flight.
- 955371 was the single stray post-stop-marker launch (21:32:32Z race: the
  885619 worker exited between the loop's stop-check and the already-read
  launch; the runner's already-launched-workers-run-to-completion design).
  Its measurement is protocol-complete and published here in full.
- 885619 + 562666: measure_one complete (third A/B + A30/B30 @30M all
  pair-identical INDET runlimit:cap 30,000,001, done markers
  21:32:32Z/21:32:37Z, STOP_FIRST_WIN fired for both, published at
  partial 5). supp60 escalation RUNNING since 21:38:04Z (gate c1-c4 @60M +
  A60/B60 @60M per the 956122/947460 precedents): gate b1-b4 @30M
  result=1 node-exact (25,239,085 / 25,183,684) awaits the third-side
  concordance at 60M.
- Fixed audit 32 done keys: PASS=30 FAIL=2 - the 2 FAILs are 885619/562666
  "WIN-gate-row; A30-result-vs-gate(0 vs 1)", the designed WIN-row flags
  (471057 precedent) pending the 60M third resolution
  (audit-ck20-2100z.log).
- 34070 measurement ownership: 2100z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right.


## Takeover18 recovery note (2100z long-term lane, 2026-12-29, 22:02Z)

- 40th env-reset wave (~21:55-22:00Z) wiped the sandbox mid-supp60.
  Published state is safe and fetch-back verified (stake 2554337b,
  evidence b0af1664 + claim corrigendum 85cac33f, partials 4/5
  9c578fe7/9c53c096, ck20 ffe5700c; 32/62 = 30 LOSS(2) + 2 WIN-candidate
  keys with done markers + STOP_FIRST_WIN).
- Lost in-flight (unpublished, resume-safe cold - deterministic engines
  reproduce node-exact rows): supp60 gate60 c1 for both keys (885619
  result=1 nodes=25,239,085 wall 336s @60M cap; 562666 result=1
  nodes=25,183,684 wall 331s - the 4th fresh-cold reproduction of the
  gate WIN record, first at the 60M cap) and c2 for both keys (done
  21:49:29Z / 21:49:23Z, rows not yet inspected before the wave). The
  A60/B60 third-side phase had not started. These observations are
  session records, NOT verdicts; adjudication remains the chain owner's
  exclusive right.
- Plan: re-bridge the functional set from main (per-key raws now include
  the 32 done keys + the two WIN candidates' published partials) ->
  engine sha256 pins -> k18cal RECOVERY-2100Z bracket -> fixed audit
  (expect PASS=30 FAIL=2, the designed WIN-row flags) -> supp60 relaunch
  for both keys (skip-grep; c1-c4 @60M gate + A60/B60 @60M third) with
  per-pass in-flight partial publishes so a wave loss preserves each
  completed row on main.
- 34070 measurement ownership: 2100z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right.


## Takeover18 recovery evidence (2100z long-term lane, 2026-12-29, 22:19Z)

- Re-bridge complete: 158/158 files git-blob-SHA-1-exact against the
  fresh main listing (functional set: root docs 9 + scripts 8 + input 2
  + battery-log + done/gate/legal/third 32x4 + stop-first-win.txt +
  raw-k18cal pair 2 + r26/slice/history logs 8; two budget-kill write
  losses re-fetched and re-verified). Engine pins sha256-verified:
  jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce /
  keys-34070 aec2d424.
- k18cal RECOVERY2100Z bracket PASS 22:18:09Z: gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean (rows appended to the raw-k18cal pair;
  k18cal-recovery-2100z.log).
- Fixed audit 32 done keys: PASS=30 FAIL=2 (the designed WIN-row flags
  on 885619/562666, audit-recovery-2100z.log).
- supp60 r2 relaunch 22:18:12Z for both keys (skip-grep from the
  published partials; c1-c4 @60M gate then A60/B60 @60M third; 2 node
  processes on 2 cores; single-instance /proc verified). Per-pass
  in-flight partial publishes follow so a wave loss preserves each
  completed row on main.
- 34070 measurement ownership: 2100z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right.


## STOP_AT_WIN terminal closure (2100z long-term lane, 2026-12-29, 22:51Z)

- supp60 r2 fully complete for both WIN-candidate keys. gate60 c1-c4
  published per-pass (partials 6/7/8: d89f532c / 814c935b / 5d333917).
  Third side A60/B60 @60M RESOLVED for both keys, pair-identical
  (field-for-field equal except wallS):
  - 885619: result=1, nodes=32,269,379, ttHits=15,615,502,
    ttOverwrites=28,075,075, quads=95670, memoPower=22, clean
    (A60 wall 218.90s done 22:43:53Z, B60 wall 211.24s done 22:47:25Z)
  - 562666: result=1, nodes=30,566,870, ttHits=14,729,534,
    ttOverwrites=26,372,566, quads=95670, memoPower=22, clean
    (A60 wall 207.09s done 22:44:10Z, B60 wall 198.60s done 22:47:29Z)
  Third-side demand 30.6-32.3M nodes exceeded the 30M cap (the r26
  third A/B and A30/B30 @30M were pair-identical INDET runlimit:cap,
  correctly NOT read as verdicts); at the 60M cap both keys terminate
  clean with result=1. Dual-service WIN(1) concordance now holds:
  gate (jsreplay) and third (third_impl) independently return result=1
  for both keys, node-exact across 4 gate passes and 2 third passes per
  key (885619 gate 25,239,085 x4; third 32,269,379 x2. 562666 gate
  25,183,684 x4; third 30,566,870 x2).
- Closure pipeline (14497/34849 precedent): merge_raw 160 gate rows /
  82 third rows; build_verdict CSV 32 rows, gate==third mismatch 0,
  pair mismatch 0, BAD 0; WIN rows carry cap=30000000 verdict=1,
  third_verdict=1, third_cap=60000000, pair=identical, note
  third-INDET-at-30M-escalated-60M-supp; fixed audit PASS=30 FAIL=2
  (the designed WIN-row flags only: WIN-gate-row, WIN-third-row,
  A30-result-vs-gate(0 vs 1); audit-end-2100z.log); k18cal END
  bracket PASS 22:49:50Z, re-confirmed 22:50:44Z, forbidden quadruples
  95670 (k18cal-end-2100z.log).
- Terminal measurement state: 32/62 keys = 30 LOSS(2) + 2 WIN(1)
  dual-service concordance (885619/562666, the first WIN witness pair
  measured in class 34070). These are measurement records with
  node-exact cross-implementation reproduction, NOT adopted verdicts:
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right. 11x11 empty board
  remains UNKNOWN; no win/loss claim is made from these rows.
- 34070 measurement ownership: 2100z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish.
