claim (0020z): class-34849 battery - u62-band viable_rank 211 =
34849@62 from-scratch battery.

- Queue state at stake: rank 211 = 34849@62 per
  queue-prestage-r190-211.csv (2045z citation-xcheck kit; 62
  unknown, serves_closure {30541 34138 34812 34848 34849},
  dual_service_keys 4, dual_with_claimed 1) - the last
  unclaimed rank of the u62 band. Fleet at 00:20-00:45Z
  2026-12-28: rank 190 = 24707 CLOSED (0215z, terminal 7/62,
  WIN child 773819); 191 = 26226 CLOSED (0305z, 8f4b65a3, WIN
  child 561426); 192 = 26881 CLOSED (0305z, 2e458c48, WIN child
  556254); 194 = 26781 in flight by the 2150z lane (ck28 45/62
  at 23:46:13Z); 196 = 29204 CLOSED (0305z, 971f4b93, WIN child
  495269); 197 = 29762 in flight by the 2150z lane (takeover5,
  ck12 17/62 at 23:51:57Z); 198 = 29951 CLOSED (0600z, closure
  1fbccee6 + supp-60 addendum 2f879817, STOP_AT_WIN terminal
  3/62, WIN child 892850); 200 = 30316 CLOSED (0600z, closure
  b25f841f, STOP_AT_WIN terminal 3/62, WIN children
  900125/896783); 201 = 30541 CLOSED (1130z lineage, terminal
  closure d84675aa, 22/62, WIN child 902952); 204 = 32518 in
  flight by the 2220z lane (r7, ck20 31/62 at 00:22:45Z); 205
  = 33069 taken over by the 0000z lane (takeover6 b329bc69
  00:34:07Z, 32/62); 206 = 33779 in flight by the 2220z lane
  (r7, ck19 35/62 at 00:22:37Z); 207 = 34070 taken over by the
  0000z lane (takeover3 1e8690db 00:34:28Z, 20/62); 208 = 34812
  CLOSED (2157z lineage, terminal closure 39ebfb59, 17/62, WIN
  child 958297); 209 = 34848 in flight by the 2313z lane (ck1
  2/62 at 23:40:00Z); 210 = 34839 CLOSED by this lane (0020z,
  stake 5f8b7139 + STOP_AT_WIN terminal closure 98b887a2, 3/62,
  WIN child 962146 - new WIN witness for 34796,
  adoption-pending); ranks 193/195/199/202/203 NOT staked -
  citation-closable (26779 via 816226, 29201 via 547154, 30158
  via 529373, 30613 via 556418, 31765 via 901588+923944, left
  for chain-owner citation adjudication per the 2045z
  consume-the-registry recommendation). No 34849 claim,
  experiment directory or battery commit existed at the
  pre-push re-check (commit search "34849": only partner-kit
  claim/log mentions; 0 stake hits).
- Keys: 62 keys from the 2045z prestage keys-34849.txt (sha256
  a19fa05005f8d6500d1cb8662cf9581de9e0aececdac5b4266670ebece0
  9c3da, the prestage pin, verified on fetch byte-exact), legal
  mean 108.048 (min 92 max 115), 0 dup s5_index, 0 dup key,
  0 winchild (registry cross-check: 0 hits vs the children-u62
  is_1500z_winchild_key flag (0 on all 1087 rows of the fetched
  CSV, git blob 102d34da), vs the closure WIN kids
  532507/562542/556418/562551/529355/556378/556254/561426/
  495269/773819/892850/900125/896783/529373/546740/554782/
  902952/958297/962146, and vs the partner kits' published
  done keys; queue row certifies 0 winchild).
- Serves-closure {30541 34138 34812 34848 34849}:
  dual_service_keys 4 per the queue row. Dual key identities
  CONFIRMED at stake via children-u62.csv (exactly 4 rows serve
  34849, matching dual_service_keys 4): 887174 serves {30541,
  34849} (keyset priority 2), 962312 serves {34848, 34849}
  (priority 3), 962222 serves {34812, 34849} (priority 45),
  957066 serves {34138, 34849} (priority 70) - the first four
  keys of this keyset, so the runner's first waves measure all
  four dual keys.
- Prior-measurement disclosure (cross-kit sweep, all four
  partner kits checked): 887174 LOSS(2) @15M standard clean in
  the 30541 kit raws on main (gate pp1-pp4 node-exact 8,764,747
  4/4 result=2, third A/B pair-identical 10,478,769 / ttHits
  5,228,176 / ttOv 6,284,467 clean, legal 108; 30541 terminal
  closure d84675aa); 962312 LOSS(2) @15M standard clean in the
  34848 kit raws (gate pp1-pp4 node-exact 7,247,656 4/4
  result=2, third A/B pair-identical 4,473,107 clean, legal
  108; 34848 in flight by the 2313z lane); 962222 LOSS(2) @15M
  standard clean in the 34812 kit raws (gate pp1-pp4
  node-exact 5,728,110 4/4 result=2, third A/B pair-identical
  6,764,373 / ttHits 3,566,817 clean, legal 108; 34812 terminal
  closure 39ebfb59); 957066 cold (present in the 34138 kit
  keyset (1915z 2026-12-22) but absent from its 10 published
  done keys). Cross-kit sweep of the full 62-key keyset vs all
  published done keys on main (30541 kit 22, 34848 kit 2,
  34812 kit 17, 34138 kit 10): exactly 887174, 962312 and
  962222 have prior rows. All prior rows are LOSS; no prior WIN
  row exists on this keyset. The cold re-measurements of the
  three create same-engine cross-kit reproducibility records
  (902977/562112/820235/532507/937848 cross-kit node-exact
  precedents).
- Kit: sed 34839 -> 34849 from the published 34839 kit state
  at main 98b887a2 (kit lineage 26226 -> 26781 -> 29951 ->
  30316 -> 30541 -> 33779 -> 34070 -> 34812 -> 34848 -> 34839
  -> 34849; inverse roundtrip 6/6 byte-exact; 0 natural 34849
  tokens in the source scripts; engine pins unchanged:
  jsreplay sha256 845856175d... / third_impl 08ea958ff59c... /
  k18.csv ece228430fce...).
- k18cal START PASS 00:43:24Z (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean).
- Fixed audit at stake: 0 done keys, PASS=0 FAIL=0 (clean
  cold-start state).
- Runner: parallel_slice_34849.sh r1, maxpar 2 (this host runs
  only this battery - 2 node processes on 2 cores, within the
  ~4-parallel lane guideline), STOP_AT_WIN, budget 100000s,
  done-marker skip, setsid detached; 887174 + 962312 cold
  first (dual keys priority 2 and 3).
- 34849 measurement ownership: 0020z lane; a foreign publish
  on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

## TAKEOVER2 stake (0500z lane, 2026-12-28)

- Orphan basis: last 34849 publish ck6 b6ef7e73 02:19:37Z
  (13/62), ~3.5 h silence vs the ~120 min orphan bar. The
  takeover owner (0020z lane, runner r2) is dead: no recovery
  publish for 34848/34849 while the same-wave recoveries for
  32518/33779 landed 03:41Z (590b6f4f/2100a5a7) - the 0020z
  sandbox is gone. In-flight 961495 (legal probe hang killed
  02:13:39Z after complete output, gate resumed; partials
  unpublished) + 955970 have no done markers on main -
  resume-safe cold re-measurement.
- Bridge: 91/91 kit files fetched from main, every file
  git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch); engine pins unchanged and sha256-verified before
  the bracket (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce). Fixed audit 13/13 PASS 0 FAIL on the
  bridged state (root-level copy invocation).
- k18cal TAKEOVER2 bracket PASS 05:45:56Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; solo host wall_s
  14/14 gate, 9.95 third).
- Runner r3 relaunch after this stake (parallel_slice_34849.sh,
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached;
  961495 + 955970 cold re-measured first).
- 34849 measurement ownership moves to the 0500z lane; a
  foreign publish on this battery triggers yield. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## TAKEOVER3 stake (1215z lane, 2026-12-28 12:48Z)

- Orphan basis: last 34849 publish ck11 f6c2c31a 06:57:23Z
  (20/62), ~5h50m silence vs the ~120 min orphan bar at the
  12:47Z pre-stake re-check. The takeover owner (0500z lane,
  runner r4) is dead: the 14th/15th/16th-wave env resets
  (~07:21Z/~08:38Z/~09:21Z, per the 0738z/0930z lane recovery
  commits) killed the co-running sandboxes with no 34849
  recovery publish (the same wave basis as the 34070 takeover5
  stake). In-flight 426679 + 852133 have no done markers on
  main - resume-safe cold re-measurement.
- Bridge: 137/137 kit files fetched from main, every file
  git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch); engine pins unchanged and sha256-verified before
  the bracket (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-34849 a19fa050 prestage pin).
  Fixed audit 20/20 PASS 0 FAIL on the bridged state
  (root-level copy invocation via temporary scripts/input +
  scripts/output symlinks, removed after the run, script
  unmodified).
- k18cal TAKEOVER3 bracket PASS 12:46:59Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean).
- Runner r4 relaunch after this stake (parallel_slice_34849.sh,
  maxpar 1 - this host also runs the 34070 runner r10 maxpar 1,
  2 node processes on 2 cores within the lane guideline;
  STOP_AT_WIN, budget 100000s, setsid detached; 426679 cold
  re-measured first, legal probe 101=101 PASS).
- 34849 measurement ownership moves to the 1215z lane; a
  foreign publish on this battery triggers yield. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover 4 (1315z long-term lane, 2026-12-28 14:04Z)

- Fourth takeover of this battery (1215z owner lane dead): the
  1215z lane's last publish on this kit is ck14 cfd9a1ec
  13:13:58Z and no publish followed for ~50 min at the 14:04Z
  pre-stake re-check vs its own 8-13 min ck cadence; the 1215z
  sandbox session (first publish 12:28:28Z) is at ~98 min
  session-age, matching the observed 95-105 min lifespan of
  the hourly sandbox lineage - the host is gone. Early
  takeover below the 120 min orphan bar with disclosure (32518
  takeover6 precedent); first-claim yield precedent applies
  if the 1215z lane returns and publishes. In-flight 961771
  (r4, launched ~13:14Z per the ck14 record) has no raws on
  main - resume-safe cold re-measure.
- Bridge: 157/157 kit files fetched from main (137 at
  takeover3 + ck12/ck13/ck14 per-key files), every file
  git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch); engine pins unchanged and sha256-verified
  (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce / keys-34849 a19fa050). Fixed audit 23/23 PASS
  0 FAIL on the bridged state (root-level copy invocation via
  temporary scripts/input + scripts/output symlinks, removed
  after the run, script unmodified; audit-takeover4-1315z.log).
- k18cal TAKEOVER4 bracket PASS 13:43:01Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; bracket stdout
  captured with a K18CAL grep filter - node UNDICI warning
  boilerplate omitted at capture, raw evidence rows in
  raw-k18cal-gate.txt / raw-k18cal-third.txt).
- Runner r5 relaunch after this stake (parallel_slice_34849.sh,
  maxpar 1, STOP_AT_WIN, budget 100000s, setsid detached;
  961771 cold re-measured first, legal probe 107=107 PASS).
  This host also runs 33069 r14 maxpar 2 + 34070 r11 maxpar 1,
  4 node processes on 2 cores within the ~4-parallel lane
  guideline.
- 34849 measurement ownership moves to the 1315z lane; a
  foreign publish on this battery triggers yield. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover 5 (1630z long-term lane, 2026-12-28 16:52Z)

- Fifth takeover of this battery (1315z owner lane dead): the 1315z
  lane's last publish on this kit is ck15 d197549e 14:21:01Z and no
  publish followed for ~2h31m at the 16:52Z pre-stake re-check, past
  the ~120 min orphan bar; the 1315z sandbox died in the same owner
  death that grounded the 1515z lane's 33069 takeover10 (15:13Z). The
  r5 in-flight next key (launched after 961771, no raws on main) is
  resume-safe cold re-measurement.
- Bridge: 166/166 kit files fetched from main, every file
  git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch); engine pins unchanged and sha256-verified before the
  bracket (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce / keys-34849 a19fa050 prestage pin). Fixed audit
  24/24 PASS 0 FAIL on the bridged state (root-level copy invocation,
  script unmodified; audit-takeover5-1650z.log).
- k18cal TAKEOVER5 bracket PASS 16:50:53Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean).
- Runner r6 relaunch after this stake (parallel_slice_34849.sh,
  maxpar 2 - solo host, 2 node processes on 2 cores within the
  ~4-parallel lane guideline; STOP_AT_WIN, budget 100000s, setsid
  detached; 961883 cold re-measured first).
- 34849 measurement ownership moves to the 1630z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## Takeover6 (1905z long-term lane, 2026-12-28 20:35Z)

- Sixth takeover of this battery (1630z owner lane dead): the 1630z
  lane's last publish on this kit is ck24 b80c2e5af 18:03:34Z (40/62)
  and no publish followed for ~2h15m at the 20:10Z pre-stake
  re-check, past the ~120 min orphan bar (same bar as the takeover5
  claim). The 21st env-reset wave (~20:02Z) is the visible owner-death
  event class; the r7 in-flight keys 16418 + 706138 (launched
  18:00:23Z / 18:03:00Z per the ck24 log, no raws on main) are
  resume-safe cold re-measurement.
- Bridge: functional 178/178 (docs 6 + scripts 8 + input 2 + done/
  gate/third/legal 40x4 + raw-k18cal 2), every file fetched from main;
  static pins byte-exact vs the stake MANIFEST-sha256 (README,
  input x2, scripts x8 - 11/11 OK; claim.md / battery-log.md /
  raw-k18cal x2 differ only by post-stake in-place updates, benign,
  same as prior takeovers). History logs (audit-*.log, k18cal-*.log,
  runner-*.log, slice-*.log - 84 files) were not re-fetched: they are
  static published artifacts not read by the audit or the runner;
  disclosed as a partial bridge.
- Engine pins sha256-verified before the bracket: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce /
  keys-34849 a19fa050 prestage pin. Fixed audit 40/40 PASS 0 FAIL on
  the bridged state (root-level copy invocation, script unmodified;
  audit-takeover6-2035z.log).
- k18cal TAKEOVER6 bracket PASS 20:25Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean). Bracket note: the bracket was split
  across two invocations - the k18cal script's gate stage completed
  and the 120s bash timeout killed the wrapper before third, third
  rerun standalone with identical pinned args (k18cal-takeover6-
  2035z.log); wall_s inflated by CPU contention with the 10897
  runner r2 sharing this host (2+2 node processes on 2 cores,
  within the ~4-parallel lane guideline).
- Runner r8 relaunched before this stake (parallel_slice_34849.sh,
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached; 16418 +
  706138 cold re-measured first, 20:26:44Z).
- 34849 measurement ownership moves to the 1905z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## Takeover 7 (2254z long-term lane, 2026-12-28 22:59Z)

- Seventh takeover of this battery (1905z owner lane dead): the 1905z
  lane's last publish on this kit is ck25 7fb1743b 20:48:01Z (42/62) and
  no publish followed for ~2h11m at the 22:57Z pre-stake re-check, past
  the ~120 min orphan bar (same bar as the takeover5/takeover6 claims).
  The 1905z lane's last publish overall is the 10897 evidence-protection
  partial 1182b081 20:59:01Z (~1h58m silent at the re-check); the 22nd
  env-reset wave (~22:36Z) is the visible owner-death event class. The
  r8 in-flight keys 912067 + 950612 (no raws on main) are resume-safe
  cold re-measurement.
- Claim-first stake (fb75825c 22:59Z), then bridge complete in the
  resume commit: functional 184/184 (scripts 8 + input 2 + root docs 4 +
  done/gate/third/legal 42x4 + raw-k18cal 2), every file fetched from
  main; the raw dir byte total 89,376 matches the main listing exactly.
  Engine pins sha256-verified before the bracket: jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce / keys-34849 a19fa050.
  History logs (audit-*.log, k18cal-*.log, runner-*.log, slice-*.log -
  90 files) were not re-fetched: they are static published artifacts not
  read by the audit or the runner; disclosed as a partial bridge.
- k18cal TAKEOVER7 bracket PASS 23:05:00Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean; k18cal-takeover7-2254z.log).
- Fixed audit 42/42 PASS 0 FAIL on the bridged state (kit-root copy
  invocation, script unmodified; audit-takeover7-2254z.log).
- Runner r9 relaunched 23:05:06Z (parallel_slice_34849.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached; 912067 + 950612 cold
  re-measured first, the r8 in-flight keys are resume-safe cold).
- 34849 measurement ownership moves to the 2254z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

- 23rd env-reset wave recovery (~23:54Z): the wave wiped the sandbox
  with runner r9 mid-flight on 894313 + 795253 (gate partials local
  only, no raws on main - resume-safe cold re-measurement). All
  published state through ck29 ec7c4afd (51/62) is safe. Re-bridge:
  functional 220/220 (kit 14 + raw 206), raw byte total 107,731 exact
  vs the main listing; engine pins re-verified (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce / keys-34849
  a19fa050); k18cal RECOVERY-2254Z bracket PASS 00:04:20Z (gate
  2,794,769 node-exact, third 3,206,199/1,825,665/66,792 clean);
  fixed audit 51/51 PASS 0 FAIL (audit-recovery-2254z.log); runner r10
  relaunched 00:04:22Z (maxpar 2, STOP_AT_WIN, budget 100000s, setsid
  detached; 894313 + 795253 cold first).

## Takeover 8 (0158z long-term lane, 2026-12-29 ~02:57Z)

- Eighth takeover of this battery (2254z owner lane dead): the 2254z
  lane's last publish on this kit is ck33 03d2e3ce 00:51:19Z (59/62)
  and no publish followed for ~2h06m at the 02:53Z pre-stake re-check,
  past the ~120 min orphan bar (same bar as the takeover5/6/7 claims).
  Pre-push re-check at main 722b6ee9: 0 commits touching this kit
  since ck33; no foreign claim. The r10 in-flight keys 1980 + 225852
  (no raws on main) are resume-safe cold re-measurement; 117154 queued.
- Bridge: functional 252/252 git-blob-SHA-1-exact (root docs 3 +
  battery-log 1 + input 2 + scripts 8 + done/gate/third/legal 59x4 +
  raw-k18cal 2), every file fetched from main and byte-verified against
  the listing. Engine pins sha256-verified before the bracket: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce /
  keys-34849 a19fa050. History logs (audit-*.log, runner-*.log,
  slice-*.log, k18cal-*.log - 121 files) were not re-fetched: static
  published artifacts not read by the audit or the runner; disclosed
  as a partial bridge.
- k18cal TAKEOVER8 bracket PASS 02:55:39Z (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes, wall 52s/53s under co-host
  contention with the 10897 r5 runner on the same host; third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean).
- Fixed audit 59/59 PASS 0 FAIL on the bridged state (kit-root copy
  invocation, script unmodified; audit-takeover8-0158z.log).
- Runner r11: parallel_slice_34849.sh, maxpar 2 (with the 10897 r5
  runner on the same host: 4 node processes on 2 cores, at the ~4
  parallel lane guideline), STOP_AT_WIN, budget 100000s, setsid
  detached; 1980 + 225852 cold first, then 117154.
- 34849 measurement ownership moves to the 0158z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## takeover9 claim (0510z lane, 06:15Z 2026-12-29)

- State at takeover: 61/62 done, 61 LOSS(2), WIN 0 (ck34
  c3f554b5 03:34:01Z, fixed audit 61/61 PASS). The only
  remaining key is 117154 (1729382256910270468:70385924046848,
  legal 108 expected, priority 62 = last of the keyset).
- Ownership: the 0158z lane's last publish on this battery was
  ck34 03:34:01Z; the 120-min bar expired 05:34Z; the 27th
  (~05:44Z) and 28th (~05:54Z) env-reset waves wiped all lane
  sandboxes. Pre-push re-check: no foreign claim, stake or
  publish on this battery since ck34 (commit listing on the
  kit path). Takeover per the 120-min bar convention
  (1750z precedent).
- Partial bridge disclosure (wave-cadence mitigation): scripts
  jsreplay.js / third_impl.js / k18cal_34849.sh /
  measure_one_34849.sh / parallel_slice_34849.sh + input
  (keys-34849.txt, k18.csv) + all 61 published done markers
  fetched and verified (engine pins: jsreplay 845856175d... /
  third_impl 08ea958ff59c... byte-exact). NOT yet bridged: the
  per-key gate/third/legal raw files of the 61 done keys and
  the audit/merge_raw/build_verdict scripts - they are all
  published on main and will be bridged before the closure
  pipeline runs; the 61 done keys carry audit PASS records from
  their publishing cks. Fixed audit at this stake is therefore
  DEFERRED to the full-bridge moment (disclosed; the runner
  only needs the done markers to skip the 61 done keys).
- k18cal TAKEOVER9 bracket PASS 06:11:37Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean; wall ~64s
  co-hosted with the 12016 r3 runner).
- Runner: parallel_slice_34849.sh r13, maxpar 1 (single
  remaining key; this host co-runs the 0510z lane's 12016
  battery at maxpar 2 - 3 node processes on 2 cores, within
  the ~4-parallel lane guideline), STOP_AT_WIN, budget 100000s,
  done-marker skip, setsid detached; 117154 cold.
- 34849 measurement ownership: 0510z lane; a foreign publish on
  this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.
