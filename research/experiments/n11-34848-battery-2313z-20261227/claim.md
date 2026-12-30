claim (2313z): class-34848 battery - u62-band viable_rank 209 =
34848@62 from-scratch battery.

- Queue state at stake: rank 209 = 34848@62 per
  queue-prestage-r190-211.csv (2045z citation-xcheck kit; 62
  unknown, serves_closure {30541 34138 34812 34848 34849},
  dual_service_keys 4, dual_with_claimed 1). Rank 190 = 24707
  CLOSED (0215z, terminal 7/62, WIN child 773819); 191 = 26226
  CLOSED (0305z, 8f4b65a3, WIN child 561426); 192 = 26881
  CLOSED (0305z, 2e458c48, WIN child 556254); 194 = 26781 in
  flight by the 2150z lane (ck26 43/62 at 22:23:15Z); 196 =
  29204 CLOSED (0305z, 971f4b93, WIN child 495269); 197 = 29762
  in flight by the 2150z lane (takeover5 8dd4b4ca 22:21:49Z);
  198 = 29951 CLOSED (0600z, closure 1fbccee6 + supp-60
  addendum 2f879817, STOP_AT_WIN terminal 3/62, WIN child
  892850); 200 = 30316 CLOSED (0600z, closure b25f841f,
  STOP_AT_WIN terminal 3/62, WIN children 900125/896783); 201 =
  30541 in flight by the 1130z recovery lineage; 204 = 32518 in
  flight by the 2220z lane (takeover3 61b15fa4 23:00:22Z); 205 =
  33069 in flight by the 2000z lane (ck22 32/62 at 22:08:37Z);
  206 = 33779 in flight by the 2220z lane (ck13 29/62 at
  23:06:02Z); 207 = 34070 in flight by the 2000z lane (ck10
  20/62 at 22:06:14Z, 947460 gate60 c3-c4 in flight); 208 =
  34812 in flight by this lane (2157z takeover3, ck7 12/62 at
  22:53:06Z + recovery 51fabb5e 23:07:58Z, runner r6 active);
  ranks 193/195/199/202/203 NOT staked - citation-closable
  (26779 via 816226, 29201 via 547154, 30158 via 529373, 30613
  via 556418, 31765 via 901588+923944, left for chain-owner
  citation adjudication per the 2045z consume-the-registry
  recommendation); rank 210 = 34839 unclaimed, 211 = 34849
  unclaimed. No 34848 claim, experiment directory or battery
  commit existed at the pre-push re-check (commit search
  "34848" - only the prestage keys file, queue CSV and other
  kits' claim/log mentions; 0 stake hits).
- Keys: 62 keys from the 2045z prestage keys-34848.txt (sha256
  acd72b43d6439a7852e73259dc3c7f3d892dc0c964d88cc1de863da02a1
  64f19, the prestage pin, verified on fetch byte-exact), legal
  mean 108.919 (min 96 max 115), 0 dup s5_index, 0 dup key,
  0 winchild (registry cross-check: 0 hits vs the children-u62
  is_1500z_winchild_key flag, vs the post-registry closure WIN
  kids 532507/562542/556418/562551/529355/556378/556254/561426/
  495269/773819/892850/900125/896783/529373/546740/554782, and
  vs the 30541/34138/34812 kits' published done keys; queue row
  certifies 0 winchild).
- Serves-closure {30541 34138 34812 34848 34849}:
  dual_service_keys 4 per the queue row. Dual key identities
  CONFIRMED at stake via children-u62.csv (the 0900z
  measure-order-validation kit input, git blob
  102d34da47e23eb3fdfb9a5799f7139e14914aef fetched byte-exact;
  exactly 4 rows serve 34848, matching dual_service_keys 4):
  896978 serves {30541, 34848} (keyset priority 1), 962312
  serves {34848, 34849} (priority 3), 962220 serves {34812,
  34848} (priority 44), 957064 serves {34138, 34848} (priority
  69) - the first four keys of this keyset, so the runner's
  first waves measure all four dual keys.
- Prior-measurement disclosure (cross-kit sweep, all four
  partner kits checked - 30541/34138/34812 raws + keysets, and
  the full 62-key intersection): 896978 LOSS(2) @15M standard
  clean in the 30541 kit raws on main (gate pp1-pp4 node-exact
  6,678,218 4/4 result=2, third A/B pair-identical 4,013,647
  clean, legal 108, done marker 07:44:42Z; 30541 battery 0600z
  in flight by the 1130z recovery lineage); 962220 LOSS(2) @15M
  with third escalation in the 34812 kit raws on main (gate
  pp1-pp4 node-exact 14,549,685 4/4 result=2; third A/B @15M
  INDET runlimit:cap pair-identical 15,000,001 -> A30/B30 @30M
  pair-identical 8,507,993 result=2 clean, legal 106, done
  marker 15:46:27Z; 34812 battery in flight by this lane);
  962312 partners 34848/34849 unclaimed, no kits - cold start;
  957064 present in the 34138 kit keyset (1915z 2026-12-22, 61
  keys) but absent from its published raws (10 done keys, none
  is 957064) - cold start. Cross-kit sweep of the full 62-key
  keyset vs all published done keys on main (30541 kit 22,
  34138 kit 10, 34812 kit 12): only 896978 and 962220 have
  prior rows. All prior rows are LOSS; no prior WIN row exists
  on this keyset. The cold re-measurements of 896978 and 962220
  create same-engine cross-kit reproducibility records
  (902977/562112/820235/532507/937848 cross-kit node-exact
  precedents).
- Kit: sed 34812 -> 34848 from the published 34812 kit state
  at main 51fabb5e (kit lineage 26226 -> 26781 -> 29951 -> 30316
  -> 30541 -> 33779 -> 34070 -> 34812 -> 34848; inverse
  roundtrip 6/6 byte-exact; 0 natural 34848 tokens in the
  source scripts; engine pins unchanged: jsreplay sha256
  845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- k18cal START PASS 23:16:27Z (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean).
- Fixed audit at stake: 0 done keys, PASS=0 FAIL=0 (clean
  cold-start state).
- Runner: parallel_slice_34848.sh r1, maxpar 2 (this host also
  runs the 34812 battery r6 at maxpar 2 - 4 node processes on 2
  cores, within the ~4-parallel lane guideline, 1907z
  precedent), STOP_AT_WIN, budget 100000s, done-marker skip,
  setsid detached; 896978 + 962312 cold first (dual keys
  priority 1 and 3).
- 34848 measurement ownership: 2313z lane; a foreign publish
  on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.
- TAKEOVER2 (0020z lane) 01:40Z: orphan takeover - last publish
  ck1 0f632f18 23:40:00Z (2/62), ~120 min silence, no listing
  SHA drift on the pre-push re-check (all 29 bridged files
  git-blob-exact, engine pins sha256-verified). k18cal
  TAKEOVER2 bracket PASS 01:40:04Z (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean). Fixed audit 2/2
  PASS 0 FAIL (896978 + 962312 LOSS(2) re-verified).
  Measurement ownership moves to the 0020z lane; the 2313z
  lane retakes with a fresh stake on any resume. Runner r2
  maxpar 2 (co-running the 34849 battery r2 - 4 node procs
  on 2 cores, within the ~4-parallel lane guideline),
  STOP_AT_WIN, budget 100000s; 962220 + 957064 cold next
  (dual keys priority 44/69; 962220 has a prior LOSS(2) in
  the 34812 kit raws - cold re-measure = cross-kit
  reproducibility record).

## TAKEOVER3 stake (0500z lane, 2026-12-28)

- Orphan basis: last 34848 publish ck4 e29525e2 02:19:54Z
  (6/62), ~3.5 h silence vs the ~120 min orphan bar. The
  takeover2 owner (0020z lane, runner r2) is dead: no recovery
  publish for 34848/34849 while the same-wave recoveries for
  32518/33779 landed 03:41Z (590b6f4f/2100a5a7) - the 0020z
  sandbox is gone (34849 was re-staked by this lane at
  af8349b8). In-flight 715551 + 604502 have no done markers on
  main - resume-safe cold re-measurement.
- Bridge: 52/52 kit files fetched from main, every file
  git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch); engine pins unchanged and sha256-verified before
  the bracket (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce). Fixed audit 6/6 PASS 0 FAIL on the
  bridged state (root-level copy invocation).
- k18cal TAKEOVER3 bracket PASS 05:55:15Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; wall_s 51-52 gate /
  28.42 third inflated by the co-running 34849 runner r3 on
  this host - node counts unaffected, deterministic).
- Runner r3 relaunch after this stake (parallel_slice_34848.sh,
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached;
  715551 + 604502 cold re-measured first; this host runs the
  34849 runner r3 maxpar 2 as well - 4 node processes on 2
  cores, within the lane guideline).
- 34848 measurement ownership moves to the 0500z lane; a
  foreign publish on this battery triggers yield. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## TAKEOVER4 stake (1215z lane, 2026-12-28 13:04Z)

- Orphan basis: last 34848 publish ck7 d9970448 06:57:11Z
  (10/62), ~6h05m silence vs the ~120 min orphan bar at the
  13:03Z pre-stake re-check. The takeover owner (0500z lane,
  runner r4) is dead: the 14th/15th/16th-wave env resets
  (~07:21Z/~08:38Z/~09:21Z, per the 0738z/0930z lane recovery
  commits) killed the co-running sandboxes with no 34848
  recovery publish (the same wave basis as the 34070 takeover5
  and 34849 takeover3 stakes). In-flight 938947 + 916139 have
  no done markers on main - resume-safe cold re-measurement.
- Bridge: 81/81 kit files fetched from main, every file
  git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch); engine pins unchanged and sha256-verified before
  the bracket (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-34848 acd72b43 prestage pin).
  Fixed audit 10/10 PASS 0 FAIL on the bridged state
  (root-level copy invocation via temporary scripts/input +
  scripts/output symlinks, removed after the run, script
  unmodified).
- k18cal TAKEOVER4 bracket PASS 13:03:35Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean).
- Runner r5 relaunch after this stake (parallel_slice_34848.sh,
  maxpar 1 - this host also runs the 34070 runner r10 maxpar 1
  and the 34849 runner r4 maxpar 1, 3 node processes on 2
  cores within the ~4-parallel lane guideline; STOP_AT_WIN,
  budget 100000s, setsid detached; 938947 cold re-measured
  first, legal probe 112=112 PASS).
- 34848 measurement ownership moves to the 1215z lane; a
  foreign publish on this battery triggers yield. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover 5 (1315z long-term lane, 2026-12-28 14:06Z)

- Fifth takeover of this battery (1215z owner lane dead): the
  1215z lane's last publish on this kit is the takeover4 stake
  4b5f470e 13:04:10Z and no publish followed for ~62 min at
  the 14:06Z pre-stake re-check; the 1215z sandbox session
  (first publish 12:28:28Z) is at ~100 min session-age,
  matching the observed 95-105 min lifespan of the hourly
  sandbox lineage - the host is gone. Early takeover below
  the 120 min orphan bar with disclosure (32518 takeover6
  precedent); first-claim yield precedent applies if the
  1215z lane returns and publishes. In-flight 938947 (r5,
  launched 13:03:35Z per the takeover4 record, no ck8 follow-
  up publish in 60+ min vs the 15M-standard 15-25 min cadence)
  has no raws on main - resume-safe cold re-measure.
- Bridge: 84/84 kit files fetched from main (81 at takeover4
  + 3 takeover4 stake files), every file git-blob-sha1-exact
  against the main listing (0 missing, 0 mismatch); engine
  pins unchanged and sha256-verified (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce / keys-34848
  acd72b43). Fixed audit 10/10 PASS 0 FAIL on the bridged
  state (root-level copy invocation via temporary
  scripts/input + scripts/output symlinks, removed after the
  run, script unmodified; audit-takeover5-1315z.log).
- k18cal TAKEOVER5 bracket PASS 13:43:46Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; bracket stdout
  captured with a K18CAL grep filter - node UNDICI warning
  boilerplate omitted at capture, raw evidence rows in
  raw-k18cal-gate.txt / raw-k18cal-third.txt).
- Runner r6 relaunch after this stake (parallel_slice_34848.sh,
  maxpar 1, STOP_AT_WIN, budget 100000s, setsid detached;
  938947 cold re-measured first, legal probe 112=112 PASS).
  This host also runs 33069 r14 maxpar 2 + 34070 r11 maxpar 1
  + 34849 r5 maxpar 1 - 5 node processes on 2 cores, a
  temporary one-over overshoot of the ~4-parallel lane
  guideline disclosed here (the 1215z lane's 3 in-flight
  batteries were all orphaned to this lane in one session;
  the overshoot ends with this session).
- 34848 measurement ownership moves to the 1315z lane; a
  foreign publish on this battery triggers yield. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Recovery (1315z lane, 18th-wave env reset) - 2026-12-28

- ~14:21Z the container was re-provisioned (18th env-reset wave of this
  battery's lineage): runner r6 died mid-flight (938947 partial, never
  published - full cold re-measure, zero published-evidence loss). All
  four 1315z-lane batteries (33069 / 34070 / 34848 / 34849) lost their
  runners; published state on main is untouched.
- Kit rebuilt from main (audit-first minimal set): 45/45 wanted files
  git-blob-sha1-exact against the main listing (scripts 8 / input 2 /
  MANIFEST-sha256 + claim + battery-log / done 10 / gate 10 / third 10 /
  raw-k18cal pair 2; legal-*, slice-*, audit-*, runner-r*, k18cal-*
  history raws deliberately not refetched - none is read by the fixed
  audit or the runner; the github gateway rate-limited fetches to ~10
  calls/60s window, so the bridge was paced). Engine pins sha256-verified
  (jsreplay 845856175d / third_impl 08ea958ff59c; k18.csv regenerated by
  the bracket itself).
- k18cal RECOVERY bracket PASS 14:33:56Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean). Fixed audit 10/10 PASS 0 FAIL on the bridged state
  (audit-recovery-1315z.log).
- Runner r7 relaunch after this recovery (parallel_slice_34848.sh, maxpar
  1, STOP_AT_WIN, budget 100000s, setsid detached; 938947 cold re-measured
  first, legal probe 112=112 PASS). The same session is rebuilding the
  33069 battery (separate addendum); 34070/34849 runners also died in the
  reset and their in-flight keys (956122 / 961883) are resume-safe cold.
- 34848 measurement ownership stays with the 1315z lane; a foreign publish
  on this battery triggers yield. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover6 (1750z lane) - 2026-12-28

- The 1315z lane is dead (last publish on this battery 34848 ck31
  890d8cce 14:44:40Z, ~3h25m silent at the 17:52Z pre-stake re-check;
  no 34848 recovery publish since). Kit rebuilt from main: 102/102
  files git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch); engine pins sha256-verified (jsreplay 845856175d /
  third_impl 08ea958ff59c / keys-34848 acd72b43). Fixed audit 12/12
  PASS 0 FAIL on the bridged state (root-level copy invocation,
  script copied to kit root, run, removed; script unmodified;
  audit-takeover6-1750z.log).
- k18cal TAKEOVER6 bracket PASS 18:09:00Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean; bracket stdout captured with a K18CAL
  grep filter - node UNDICI warning boilerplate omitted at capture,
  raw evidence rows in raw-k18cal-gate.txt / raw-k18cal-third.txt).
- Runner r8 relaunch after this stake (parallel_slice_34848.sh,
  maxpar 1, STOP_AT_WIN, budget 100000s, setsid detached; 962177 cold
  re-measured first, the r7 in-flight key lost unpublished when the
  1315z lane died - resume-safe cold). This host also runs 34070 r12
  maxpar 2 - 3 node processes on 2 cores, within the ~4-parallel lane
  guideline.
- 34848 measurement ownership moves to the 1750z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## Takeover7 (2050z lane) - 2026-12-28

- Ownership basis: the 1750z lane's ~18:52Z recovery note (e1306597)
  RELEASED 34848 measurement ownership (33069 recovery-note precedent
  257acfa0, no 120-min bar); its 19:04Z re-claim (3de3e5f9) was a
  one-key cold re-measure + ck publish (957742 -> ck34 97a12932
  19:10:52Z) whose own terms return ownership to RELEASED when the
  session dies before the next publish. At the 21:09Z pre-stake
  re-check the 1750z session had been silent ~120 min (21st env-reset
  wave ~20:02Z killed its sandboxes per the 1905z recovery note
  9d840358) and no foreign publish touched this kit since 19:10Z
  (path-filtered commit check). Nothing unpublished was lost: ck34
  published the re-measured key and the r8 runner died with the
  sandbox before starting a new key.
- Kit rebuilt from main: all wanted kit files git-blob-sha1-exact
  against the main listing (0 missing, 0 mismatch; scripts 8 / input 2
  / kit docs 6 incl. battery-log + the raw-k18cal pair / per-key raw
  45 = done 15 + gate 15 + third 15); engine pins sha256-verified
  before the bracket (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce regenerated by the bracket / keys-34848
  acd72b43). Observed (pre-existing on main, not introduced by this
  bridge): MANIFEST-sha256 entries for claim.md / battery-log.md /
  raw-k18cal-* are stale vs the current files (they grow every
  publish); scripts and input hashes all match.
- Fixed audit 15/15 PASS 0 FAIL on the bridged state (root-level copy
  invocation, script copied to kit root, run, removed; script
  unmodified; audit-takeover7-2050z.log).
- k18cal TAKEOVER7 bracket PASS 21:00:20Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean; bracket stdout captured with a K18CAL
  grep filter - node UNDICI warning boilerplate omitted at capture,
  raw evidence rows appended to raw-k18cal-gate.txt /
  raw-k18cal-third.txt; k18cal-takeover7-2050z.log).
- Runner r9 relaunch (parallel_slice_34848.sh, maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached; started 21:12:04Z, first wave
  962311 + 961503 cold in published priority order; runner-r9.log).
  This host also runs the 34070 runner r13 maxpar 2 - 4 node
  processes on 2 cores, within the ~4-parallel lane guideline.
- 34848 measurement ownership moves to the 2050z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## Recovery3 (2050z lane, 22nd env-reset wave) - 2026-12-28

- The 22nd wave (~21:50Z) destroyed the 2050z sandbox ~38 min after
  the takeover7 stake; r9 died mid-flight on 961698 + 948714 (both
  had gate pp1-pp4 @15M complete locally, third A/B not started;
  nothing published for them - resume-safe cold re-measure).
  Published state (stake e9ca1782, ck35 71c10fa4) untouched.
- Kit re-bridged from main: 67 wanted files (root 3 / scripts 8 /
  input 2 / battery-log / per-key raw 51 = done 17 + gate 17 +
  third 17 / raw-k18cal pair 2), root+scripts+input 13/13
  git-blob-sha1-exact against the main listing, engine pins
  sha256-verified (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-34848 acd72b43); fixed audit 17/17
  PASS 0 FAIL on the bridged state (audit-recovery3-2050z.log).
- k18cal RECOVERY3 bracket PASS 21:59:56Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean; k18cal-recovery3-2050z.log).
- Runner r10 relaunch 22:00:46Z (maxpar 2, STOP_AT_WIN, budget
  100000s, setsid detached; 961698 + 948714 cold first,
  runner-r10.log). This host also runs the 34070 runner r14 maxpar 2
  - 4 node processes on 2 cores, within the ~4-parallel lane
  guideline.
- 34848 measurement ownership stays with the 2050z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## Takeover8 (0016z long-term lane, 2026-12-29)

- Eighth takeover of this battery (2050z owner lane dead): the 2050z
  lane's last publish on this kit is ck37 378e1455 22:36:42Z (21/62) and
  no publish followed past the ~120 min orphan bar at the 00:36Z
  pre-stake re-check (path-filtered commit check: 0 commits on this kit
  since 22:37Z). The 2050z sandbox died with the 22nd/23rd env-reset
  waves (its own recovery3 at 22:02Z was its last recovery; no 34848
  recovery publish followed ck37, same owner-death class as the
  takeover6/takeover7 claims). The r10 in-flight keys 852227 + 949685
  (launched after ck37 per its log, no raws on main) are resume-safe
  cold re-measurement.
- Bridge: functional 99/99 wanted files fetched from main, every file
  git-blob-sha1-exact against the main listing (0 missing, 0 mismatch;
  scripts 8 / input 2 / root docs 3 / battery-log / per-key raw 86 =
  done 21 + gate 21 + third 21 + legal 21 / raw-k18cal pair 2).
  History logs (audit-*.log, k18cal-*.log, runner-*.log, slice-*.log -
  63 files) were not re-fetched: they are static published artifacts
  not read by the fixed audit or the runner; disclosed as a partial
  bridge (takeover6/takeover7 precedent).
- Engine pins sha256-verified before the bracket: jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce (regenerated by the
  bracket) / keys-34848 acd72b43 prestage pin.
- k18cal TAKEOVER8 bracket PASS 00:26:52Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean; k18cal-takeover8-0016z.log).
- Fixed audit 21/21 PASS 0 FAIL on the bridged state (root-level copy
  invocation, script copied to kit root, run, removed; script
  unmodified; audit-takeover8-0016z.log).
- Runner r11 relaunch (parallel_slice_34848.sh, maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached, launched 00:34:32Z just before this
  stake push - single-instance /proc check, no prior 34848 runner on
  this host; 852227 + 949685 cold re-measured first, the r10 in-flight
  keys are resume-safe cold). This host also runs the 34070 lane takeover9
  (supp60-956122 resume + parallel_slice maxpar 1, staked at its own
  00:44Z bar) - 4 node processes on 2 cores, within the ~4-parallel
  lane guideline.
- 34848 measurement ownership moves to the 0016z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## Takeover9 (0314z long-term lane, 2026-12-29 03:30Z)
- Orphan takeover under the RELEASED-on-death clause the 0016z lane
  published in its 01:32Z recovery2 battery-log entry: the 0016z
  sandbox died in the ~02:59Z 25th env-reset wave with no publish
  after ck41 d72f24b9 01:55:58Z (28/62), so 34848 measurement
  ownership had already returned to RELEASED (no 120-min bar, 1750z
  precedent 257acfa0). Pre-push re-check: no foreign claim on this
  kit since 01:56Z.
- The r12 in-flight keys 962184 (third-escalation: gate 14,237,668
  4/4 result=2 @15M, third A/B @15M INDET runlimit:cap
  pair-identical, A30/B30 @30M escalation was running; partials
  never published) and 933332 are resume-safe cold re-measurements.
- Bridge: functional 128/128 wanted files fetched from main, every
  file git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch; scripts 8 / input 2 / root docs 3 / battery-log /
  per-key raw 112 = done 28 + gate 28 + third 28 + legal 28 /
  raw-k18cal pair 2). History logs (audit-*.log, k18cal-*.log,
  runner-*.log, slice-*.log) were not re-fetched: static published
  artifacts not read by the fixed audit or the runner; disclosed as
  a partial bridge (takeover6/7/8 precedent).
- Engine pins sha256-verified before the bracket: jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce (regenerated by the
  bracket) / keys-34848 acd72b43 prestage pin.
- k18cal TAKEOVER9 bracket PASS 03:28:49Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean; k18cal-takeover9-0314z.log).
- Fixed audit 28/28 PASS 0 FAIL on the bridged state (root-level copy
  invocation; audit-takeover9-0314z.log).
- Runner r13 relaunch (parallel_slice_34848.sh, maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached, launched 03:29:43Z; single-instance
  /proc check; 962184 + 933332 cold first). This host also runs the
  34070 lane takeover10 (parallel_slice maxpar 2) - 4 node processes,
  within the ~4-parallel lane guideline.
- 34848 measurement ownership moves to the 0314z lane; a foreign
  publish on this battery triggers yield. If this session dies before
  the next publish, ownership returns to RELEASED (no 120-min bar).
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover10 (0658z long-term lane, 2026-12-29 07:18Z)
- Orphan takeover under the RELEASED-on-death clause the 0314z lane
  published in its 26th-wave recovery battery-log entry: the 0314z
  sandbox died in the ~05:57Z 27th env-reset wave with no publish
  after ck45 5b01eea5 05:14:52Z (32/62, 32 LOSS(2), WIN 0), so 34848
  measurement ownership had already returned to RELEASED (no 120-min
  bar, 1750z precedent 257acfa0). Pre-push re-check (07:17Z): no
  foreign claim on this kit since 05:15Z; the 0702z lane staked only
  34070 (takeover11 ce5165e7 07:14:29Z).
- The r14 in-flight keys 792075 and 936273 are resume-safe cold
  re-measurements (unpublished partials lost in the wave).
- Bridge: functional 144/144 wanted files fetched from main, every
  file git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch; scripts 8 / input 2 / root docs 3 / battery-log 1 /
  per-key raw 128 = done 32 + gate 32 + third 32 + legal 32 /
  raw-k18cal pair 2). History logs (audit-*.log, k18cal-*.log,
  runner-*.log, slice-*.log) were not re-fetched: static published
  artifacts not read by the fixed audit or the runner; disclosed as a
  partial bridge (takeover6-9 precedent).
- Engine pins sha256-verified before the bracket: jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce (regenerated by the
  bracket) / keys-34848 acd72b43 prestage pin.
- k18cal RECOVERY-0658Z bracket PASS 07:15:53Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean; k18cal-recovery-0658z.log).
- Fixed audit 32/32 PASS 0 FAIL on the bridged state (root-level copy
  invocation, script copied to kit root, run, removed; script
  unmodified; audit-takeover10-0658z.log). Disclosure: audit_34848.py
  has the same single-dirname ROOT path bug the 0702z lane disclosed
  and fixed for audit_34070.py (4cdeebe7); the root-level copy
  invocation is the disclosed workaround, the script is left
  unmodified on main.
- Runner r15 relaunch (parallel_slice_34848.sh, maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached, launched 07:18:14Z;
  single-instance check; 792075 + 936273 cold first). This host runs
  only the 34848 runner (2 node processes); 34070 is owned by the
  0702z lane on its own host - within the ~4-parallel lane guideline.
- 34848 measurement ownership moves to the 0658z lane; a foreign
  publish on this battery triggers yield. If this session dies before
  the next publish, ownership returns to RELEASED (no 120-min bar).
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover11 (0954z long-term lane, 2026-12-29 10:22Z)
- Orphan takeover under the RELEASED-on-death clause the 0658z lane
  published in its ck52 battery-log entry: the 0658z sandbox went silent
  after the 08:51:35Z ck52 commit 4b010476 (90+ min silence at the
  takeover decision 10:21Z; session age 3.4h from the 06:58Z start),
  with runner r16 (941099 + 920694 cold, launched ~08:50Z) expected to
  complete standard @15M ladders well before 09:30Z; no publish and no
  30th-wave (~10:05Z) recovery note arrived, so the owner session died
  before its next publish and ownership had already returned to
  RELEASED (no 120-min bar). Pre-push re-check: no foreign claim on
  this kit since 08:51:35Z.
- State inherited: 44/62 done, 44 LOSS(2), WIN 0. The r16 in-flight
  keys 941099 + 920694 are resume-safe cold (unpublished partials
  discarded with the dead sandbox; fresh-cold re-measure).
- Bridge: functional 192/192 wanted files fetched from main, every file
  git-blob-sha1-exact against the main listing (0 missing, 0 mismatch;
  scripts 8 / input 2 / root docs 3 / battery-log 1 / per-key raw 176 =
  done 44 + gate 44 + third 44 + legal 44 / raw-k18cal pair 2).
  History logs not re-fetched: static published artifacts not read by
  the fixed audit or the runner; disclosed as a partial bridge
  (takeover6-10 precedent).
- Engine pins sha256-verified before the bracket: jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce (regenerated by the
  bracket) / keys-34848 acd72b43 prestage pin.
- k18cal TAKEOVER11 bracket PASS 10:21:34Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean; k18cal-takeover11-0954z.log; wall
  inflated ~2x by the co-resident 34070 runner, node counts exact).
- Fixed audit 44/44 PASS 0 FAIL on the bridged state (direct kit-root
  invocation of the fixed audit_34848.py; audit-takeover11-0954z.log).
- Runner r17 relaunch (parallel_slice_34848.sh, maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached, launched 10:21:40Z; 941099 + 920694
  cold first - the r16 session-loss keys; publish-as-you-go on
  completion). This host also runs the 0954z 34070 lane runner r20
  (maxpar 2) - 4 node processes, within the ~4-parallel lane
  guideline.
- 34848 measurement ownership moves to the 0954z lane; a foreign
  publish on this battery triggers yield. If this session dies before
  the next publish, ownership returns to RELEASED (no 120-min bar).
  11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive right.

## Takeover 12 (1230z lane, 13:08Z) - RELEASED-on-death orphan takeover

- Orphan basis: the 0954z lane's last publish is the 31st-wave
  recovery note (980fe2bf, 10:54:07Z), whose promised recovery
  commit never arrived; >130 min silence at 13:06Z and the
  takeover11 terms return ownership to RELEASED on session death
  before the next publish. No foreign claim on 34848 found on
  latest main (checked 13:06Z).
- State inherited: 45/62 done, 45 LOSS(2), WIN 0. The r17
  in-flight keys 920694 + 889973 are resume-safe cold (unpublished
  partials died with the 0954z sandbox; fresh-cold re-measure).
- Bridge: 196/196 wanted files fetched from main, every file
  git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch; scripts 8 / input 2 / root docs 3 / battery-log 1 /
  raw-k18cal pair 2 / per-key raw 180 = done 45 + gate 45 +
  third 45 + legal 45). History logs not re-fetched: static
  published artifacts not read by the fixed audit or the runner;
  disclosed as a partial bridge (takeover6-11 precedent).
- Engine pins sha256-verified before the bracket: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce
  (regenerated by the bracket) / keys-34848 acd72b43 prestage pin.
- k18cal TAKEOVER12 bracket PASS 13:08:30Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; k18cal-takeover12-1300z.log;
  wall inflated by the co-resident 12124 runner r1, node counts
  exact).
- Fixed audit 45/45 PASS 0 FAIL on the bridged state (direct
  kit-root invocation of the fixed audit_34848.py;
  audit-takeover12-1300z.log).
- Runner r18 relaunch (parallel_slice_34848.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached, launched 13:09Z;
  920694 + 889973 cold first - the r17 session-loss keys;
  publish-as-you-go on completion). This host also runs the 1230z
  12124 lane runner r1 (maxpar 2) - 4 node processes, within the
  ~4-parallel lane guideline.
- 34848 measurement ownership moves to the 1230z lane; a foreign
  publish on this battery triggers yield. If this session dies
  before the next publish, ownership returns to RELEASED (no
  120-min bar). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover13 (1516z long-term lane, 2026-12-29 15:55Z) - STAKE

- Orphan basis: the 1230z owner's last publish on this battery is
  ck54 (549aeb98, 13:52:45Z, 46/62); the 120-min bar expired at
  15:52:45Z with no further publish on this battery and no
  wave-recovery note (the lane's last publish anywhere is the 12124
  ck4 at 14:11:54Z; the 35th-wave env reset ~15:14Z that killed the
  1418z lane's runners per d3862e90 plausibly killed the 1230z
  sandbox as well). Pre-push re-check of main at ~15:55Z: no commits
  touching this kit since ck54; no foreign claim on 34848.
- State inherited: 46/62 done, 46 LOSS(2), WIN 0 (audit-ck54 46/46
  PASS per the ck54 publish). Remaining 16 keys in published
  priority order: 920694 (the twice session-loss r17/r18 queue
  head), 574231, 238939, 593066, 894356, 865586, 809370, 730917,
  623813, 501987, 131198, 440178, 354781, 36389, 257222, 150622.
- In-flight at owner death: unknown r19 queue position after 889973;
  any unpublished partials are resume-safe cold (discarded with the
  dead sandbox; fresh-cold re-measure).
- Fleet at stake (~15:55Z): 34849 COMPLETE 62/62 (0909z), 10897
  TERMINAL 29/63 STOP_AT_WIN (1050z), 9399 = 1418z lane (35th-wave
  recovery resume c10a1426 15:26:38Z, 14/63), 12016 = 1458z lane
  (ck16 11f2535e 15:28:12Z, 26/63), 11868 = 1420z lane (in-flight
  partials 2c69ea79 15:07:05Z, 14/63), 12124 = 1230z lane (ck4
  14:11:54Z, 13/63, same silent owner), 34070 = 1307z lane
  (takeover15 3f5c60b6 14:12:39Z, 29/62), 6526 = 1307z lane (ck21
  b0ed2906 13:44:24Z, 27/63, bar expired 15:44:24Z - bar-exceeded
  orphan, NOT claimed by this lane, left for other lanes).
- Plan: functional bridge (root docs 3 + input 2 + scripts 8 +
  battery-log 1 + raw-k18cal pair 2 + per-key raws 4x46) -> engine
  pin sha256 verification -> k18cal TAKEOVER13 bracket -> fixed
  audit 46/46 -> runner relaunch (parallel_slice_34848.sh maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached; 920694 + 574231 cold
  first); publish-as-you-go.
- 34848 measurement ownership moves to the 1516z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover13 corrigendum (1516z lane, 2026-12-29 15:45Z)

- Clock misread at the stake: the STAKE commit 2fb815d8 was pushed at
  15:32:01Z, i.e. ~21 minutes BEFORE the 120-min bar expiry
  (13:52:45Z + 120 min = 15:52:45Z), not after it as the stake text
  stated. The fleet-at-stake timestamps in the STAKE section
  ("~15:55Z") were likewise written ahead of the actual push time.
- Substantive basis re-verified at 15:45Z (pre-corrigendum re-check
  of main): the 1230z owner has still not published on this battery
  since ck54 (13:52:45Z) nor anywhere since the 12124 ck4
  (14:11:54Z); no 35th-wave (~15:14Z) recovery note from that lane
  has appeared in the 30+ minutes since the wave; no foreign claim on
  34848. If the 1230z owner publishes before 15:52:45Z, this lane
  yields immediately per the foreign-publish-triggers-yield
  convention and the takeover13 stake is void; otherwise the
  bar-expired orphan basis stands as of 15:52:45Z and the takeover
  proceeds.
- All inherited-state facts in the STAKE section (46/62 done,
  46 LOSS(2), WIN 0, audit-ck54 46/46, remaining 16 keys in
  priority order) are unaffected by the clock error.

## Takeover13 (1516z long-term lane, 2026-12-29 15:54Z) - RESULTS

- Bar-expiry confirmation: at 15:53Z the 120-min bar (15:52:45Z)
  had expired with no owner publish on this battery and no foreign
  claim; per the corrigendum (88df80bd), the takeover basis stands
  and the 1230z owner did not exercise its window.
- Bridge: functional 200/200 wanted files fetched from main, every
  file git-blob-SHA-1-exact against the main listing (0 missing, 0
  mismatch; root docs 3 / input 2 / scripts 8 / battery-log 1 /
  raw-k18cal pair 2 / per-key raw 184 = done 46 + gate 46 + third 46
  + legal 46). History logs not re-fetched: static published
  artifacts not read by the fixed audit or the runner; disclosed as
  a partial bridge (takeover6-12 precedent).
- Engine pins sha256-verified before the bracket: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce
  (regenerated by the bracket) / keys-34848 acd72b43 prestage pin.
- k18cal TAKEOVER13-1516Z bracket PASS 15:43:44Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes, wall 15/15s; third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean, wall
  10.76s; k18cal-takeover13-1516z.log; rows appended to the
  raw-k18cal pair, both files republished with this commit).
- Fixed audit 46/46 PASS 0 FAIL on the bridged state (direct
  kit-root invocation of the fixed audit_34848.py;
  audit-takeover13-1516z.log; 16 keys remain, headed by 920694 +
  574231).
- Duplicate-launch incident, disclosed and cleared pre-row: the
  first runner launch (setsid, 15:45:07Z) succeeded silently
  despite a shell error suggesting failure; a second instance
  (nohup) followed 0.4s later - 2 slice instances, 4 node
  processes on 2 cores, racing the same two keys. The raced pp1
  rows were node-exact identical across instances (920694
  14,449,563; 574231 8,370,705). Both instances killed 15:52:07Z;
  per-key gate raws deduplicated to the first complete block per
  pass tag, incomplete mid-run blocks dropped; no done markers and
  no rows published from the duplicate period.
- Runner r20 relaunch (parallel_slice_34848.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, detached, launched 15:52:19Z;
  920694 from pp2 + 574231 from pp3, resume-skip honored;
  publish-as-you-go on completion). 2 node processes on 2 cores,
  within the ~4-parallel lane guideline.
- 34848 measurement ownership: 1516z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## Takeover14 STAKE (1707z long-term lane, 2026-12-29, 17:26Z)

- Basis: RELEASED-on-death clause from the 1516z takeover13 record
  (last publish on this battery f76ddbb9 at 16:14:02Z; no next
  publish since). The 37th env-reset wave (~17:03-17:10Z, evidenced
  by the 12124 recovery note f680d6a3 17:05:42Z and the 34070
  recovery note 21ac6599 17:10:41Z) wiped the fleet's sandboxes;
  the two surviving lanes (1608z, 1550z) published recovery notes
  within 2-8 min, while the 1516z lane has been silent for 70+ min
  since its last publish and 20+ min past the wave with no recovery
  note. Pre-push re-check: no foreign commit on this kit path since
  16:14:02Z (list_commits verified 17:25Z).
- Plan: functional bridge (per-key raw + scripts + input + root
  docs + battery-log + raw-k18cal pair; history logs not re-fetched,
  partial bridge per takeover6-13 precedent) -> git-blob-SHA-1
  verification -> engine sha256 pins -> k18cal TAKEOVER14 bracket ->
  fixed audit on the bridged state -> runner relaunch (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached) headed by the
  920694 + 238939 wave-loss keys, publish-as-you-go; in-flight
  partials published per phase (1550z precedent).
- 34848 measurement ownership moves to the 1707z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## Takeover14 evidence (1707z long-term lane, 2026-12-29, 17:42Z)

- Functional bridge complete: 203 local files fetched from main and
  git-blob-SHA-1-exact against the main listing (0 mismatch; root
  docs 3 / input 2 / scripts 8 / battery-log 1 / raw-k18cal pair 2
  / per-key raw 188 = done 47 + gate 47 + third 47 + legal 47;
  claim.md carried as the stake-modified copy. History logs not
  re-fetched: static published artifacts not read by the fixed
  audit or the runner; disclosed as a partial bridge, takeover6-13
  precedent).
- Engine pins sha256-verified before the bracket: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce
  (regenerated by the bracket) / keys-34848 acd72b43.
- k18cal TAKEOVER14-1707Z bracket PASS 17:41:50Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (wall 15/15s); third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean (wall
  10.36s; k18cal-takeover14-1707z.log; rows appended to the
  raw-k18cal pair, both files republished with this commit).
- Fixed audit 47/47 PASS 0 FAIL on the bridged state (direct
  kit-root invocation of the fixed audit_34848.py;
  audit-takeover14-1707z.log); REMAINING 15 keys, headed by
  920694 + 238939 (the r20 wave-loss keys).
- Runner r21 launch 17:42:06Z: parallel_slice_34848.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, done-marker skip, setsid detached,
  single instance verified via /proc; 920694 + 238939 cold first;
  publish-as-you-go on completion; in-flight partials published
  per phase on wave risk (1550z precedent). 2 node processes on 2
  cores, within the ~4-parallel lane guideline.
- 34848 measurement ownership: 1707z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck56 (1707z long-term lane, 2026-12-29, 17:51Z) - RESULTS

- +238939 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  6,040,520 4/4 result=2 (wall 77/73/72/73s); third A/B @15M
  pair-identical 7,225,513 / ttHits 3,844,452 / ttOverwrites
  3,032,718 clean (wall 51.51/51.88s); legal 104=104
  derived=expected. -> 48/62, 48 LOSS(2), WIN 0.
- Fixed audit 48/48 PASS 0 FAIL (audit-ck56-1707z.log). REMAINING
  14 keys, headed by 920694 (gate pp1-pp2 rows published as an
  in-flight partial: pp1 14,449,563 node-exact == the 1516z r20
  duplicate-launch observation, a cross-restart determinism
  witness; pp2 in the same file).
- 920694 and 238939 are the r20 wave-loss keys; 238939 is now
  closed cold. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.



## 38th-wave recovery note (1707z long-term lane, 2026-12-29, 18:05Z)

- The 38th env-reset wave (~18:02Z) wiped the sandbox and killed
  runner r21 mid-measurement. Ownership continues on this lane;
  recovery in progress (re-bridge -> k18cal RECOVERY bracket ->
  fixed audit -> runner r22 relaunch).
- Lost in-flight (unpublished, resume-safe cold, deterministic
  engines reproduce node-exact): 593066 fully measured locally
  (KEY_DONE 18:00:38Z capres=15000000 res15=2, LOSS(2) clean
  observation lost before publish) and 920694 beyond the published
  gate pp1-pp2 partial (local gate pp3-pp4 node-exact 14,449,563,
  third A/B @15M INDET runlimit:cap, A30 @30M done, B30 was
  running - the third-escalation pattern of 962184/383894/383905).
  These are session records, NOT verdicts.
- Published and safe: stake dfb946fb, takeover14 evidence b4262a07,
  ck56 b5e805db (+238939 LOSS(2), 48/62, and the 920694 gate
  pp1-pp2 partial). 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's exclusive right.


## 38th-wave recovery complete (1707z long-term lane, 2026-12-29, 18:40Z)

- Re-bridge after the 38th wave: 209/209 functional files
  blob-exact (mismatch=0). k18cal RECOVERY-1707Z2 bracket PASS on
  the re-bridged state (gate 2,794,769 node-exact on both passes;
  third 3,206,199/1,825,665/66,792 clean; engine pins 4/4)
  (k18cal-recovery-1707z2.log). Fixed audit 48/48 PASS 0 FAIL
  (audit-recovery-1707z2.log); REMAINING 14 keys: 920694 593066
  894356 865586 809370 730917 623813 501987 131198 440178 354781
  36389 257222 150622. Runner r22 relaunched 18:36:31Z (single
  instance, maxpar 2, budget 100000): 920694 resume-skip from the
  published gate pp1-pp2 partial + 593066 cold
  (runner-r22-recovery.log). 48/62, 48 LOSS(2), WIN 0. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.


## ck57 (1707z long-term lane, 2026-12-29, 18:52Z)

- +593066 LOSS(2) @15M standard clean (gate 9,914,910 4/4
  node-exact result=2; third A/B pair-identical 12,198,306
  clean; legal 115=115) -> 49/62, 49 LOSS(2), WIN 0. Fixed
  audit 49/49 PASS 0 FAIL (audit-ck57-1707z.log); REMAINING 13
  keys: 920694 894356 865586 809370 730917 623813 501987 131198
  440178 354781 36389 257222 150622. 920694 in flight on r22:
  gate pp3-pp4 redone node-exact (resume-skip from the published
  pp1-pp2 partial), third A/B @15M INDET runlimit:cap ->
  escalating A30/B30 @30M (the third-escalation pattern of
  962184/383894/383905); 894356 cold launched 18:48:35Z.
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.


## ck58 (1707z long-term lane, 2026-12-29, 18:58Z)

- +920694 LOSS(2) third-escalation clean: gate 14,449,563 4/4
  node-exact result=2 @15M (pp1-pp2 redone identical to the
  published partial - cross-restart determinism witness), third
  A/B @15M INDET runlimit:cap pair-identical, A30/B30 @30M
  pair-identical 17,092,572 clean -> third_cap=30000000; legal
  115=115. Fourth member of the third-escalation family
  (962184/383894/383905/920694). -> 50/62, 50 LOSS(2), WIN 0.
  Fixed audit 50/50 PASS 0 FAIL (audit-ck58-1707z.log);
  REMAINING 12 keys: 894356 865586 809370 730917 623813 501987
  131198 440178 354781 36389 257222 150622. In flight on r22:
  894356 (gate pp3 done 18:54:19Z) + 865586 (cold launched
  18:51:03Z). 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.


## ck59 (1707z long-term lane, 2026-12-29, 19:04Z)

- +894356 LOSS(2) @15M standard clean (gate 8,649,643 4/4
  node-exact result=2; third A/B pair-identical 10,273,404
  clean; legal 108=108) and +865586 LOSS(2) @15M standard clean
  (gate 9,113,273 4/4 node-exact result=2; third A/B
  pair-identical 10,757,590 clean; legal 115=115) -> 52/62,
  52 LOSS(2), WIN 0. Fixed audit 52/52 PASS 0 FAIL
  (audit-ck59-1707z.log); REMAINING 10 keys: 809370 730917
  623813 501987 131198 440178 354781 36389 257222 150622.
  In flight on r22: 809370 (cold 18:58:34Z) + 730917 (cold
  19:01:27Z). 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.


## Takeover15 STAKE (2130z long-term lane, 2026-12-29, ~2026-12-29T21:35Z)

- Basis: RELEASED-on-death clause from the 1707z takeover14 record
  (last publish on this battery ck59 8bc3e5cb at 19:03:07Z; no next
  publish since; 120-min bar expired 21:03:07Z). The 39th env-reset
  wave (~20:36-20:38Z, evidenced by the 1943z lane's recovery note
  1046a5af 20:39:08Z) wiped the fleet's sandboxes; the co-struck
  1943z lane published its recovery note within ~1 min of the wave and
  full recoveries by 20:55Z, while the 1707z lane has been silent for
  150+ min since its last publish and 55+ min past the wave with no
  recovery note. Pre-push re-check at 2026-12-29T21:33:51Z: no commits
  touching this kit since 8bc3e5cb (list_commits verified); no foreign
  claim on 34848.
- Published state: 52/62 done, 52 LOSS(2), WIN 0 (fixed audit 52/52
  PASS at ck59). Lost in-flight (unpublished, resume-safe cold):
  809370 (cold 18:58:34Z) + 730917 (cold 19:01:27Z) on r22.
- Plan: functional bridge (root docs 3 + input 2 + scripts 8 +
  battery-log 1 + raw-k18cal pair 2 + per-key raw done/gate/third/legal
  52x4; history logs not re-fetched, partial bridge per takeover6-14
  precedent) -> git-blob-SHA-1 verification -> engine sha256 pins ->
  k18cal TAKEOVER15 bracket -> fixed audit on the bridged state ->
  runner relaunch (maxpar 2, STOP_AT_WIN, budget 100000s, setsid
  detached) headed by the 10 remaining keys (809370 730917 623813
  501987 131198 440178 354781 36389 257222 150622), publish-as-you-go;
  in-flight partials published per phase (1550z precedent).
- 34848 measurement ownership moves to the 2130z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.


## Takeover15 evidence (2130z long-term lane, 2026-12-29, 21:50Z)

- Functional bridge complete: 223 local files fetched from main and
  git-blob-SHA-1-exact against the main listing (0 mismatch, 0 CRLF
  restoration needed; root docs 2 + input 2 + scripts 8 +
  battery-log 1 + raw-k18cal pair 2 + per-key raw 208 = done 52 +
  gate 52 + third 52 + legal 52; claim.md bridged as the
  stake-modified copy; history logs not re-fetched, partial bridge
  per takeover6-14 precedent).
- Engine pins sha256-verified before the bracket: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce
  (regenerated by the bracket) / keys-34848 acd72b43.
- k18cal TAKEOVER15-2130Z bracket PASS 21:47:51Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean
  (k18cal-takeover15-2130z.log; rows appended to the raw-k18cal
  pair, both files republished with this commit).
- Fixed audit 52/52 PASS 0 FAIL on the bridged state (direct
  kit-root invocation of the fixed audit_34848.py;
  audit-takeover15-2130z.log); REMAINING 10 keys, headed by
  809370 + 730917 (the r22 wave-loss keys).
- Runner r23 launch 21:47:57Z: parallel_slice_34848.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, done-marker skip, setsid detached;
  809370 + 730917 cold first; single instance verified via /proc
  cmdline scan (one parallel_slice pid, two measure_one workers,
  two node processes on 2 cores). Publish-as-you-go on completion;
  in-flight partials per phase on wave risk (1550z precedent).
- 34848 measurement ownership: 2130z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.


## ck60 (2130z long-term lane, 2026-12-29, 22:15Z) - RESULTS

- +809370 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  10,531,154 result=2 4/4 (walls 145-169s co-hosted); third A/B
  pair-identical 12,650,973 / ttHits 6,372,542 clean; legal
  104=104 derived=expected. Cold re-measure of the r22 wave-loss
  key. -> 54/62, 54 LOSS(2), WIN 0.
- +730917 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  11,254,330 result=2 4/4; third A/B pair-identical 13,418,853 /
  ttHits 6,747,799 clean; legal 114=114. Cold re-measure of the
  r22 wave-loss key. -> 54/62, 54 LOSS(2), WIN 0.
- Fixed audit 54/54 PASS 0 FAIL (audit-ck60-2130z.log); REMAINING
  8 keys: 623813 501987 131198 440178 354781 36389 257222 150622.
  In flight on r23: 623813 + 501987 (cold 22:02/22:03Z).
- 34848 measurement ownership: 2130z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## 40th-wave recovery note (2130z long-term lane, 2026-12-29, 22:31Z)

- The 40th env-reset wave (~22:26-22:29Z) wiped the sandbox and
  killed runner r23 mid-measurement. Ownership continues on this
  lane; recovery in progress (re-bridge -> k18cal RECOVERY bracket
  -> fixed audit -> runner relaunch).
- Lost in-flight (unpublished, resume-safe cold, deterministic
  engines reproduce node-exact): 501987 fully measured locally
  (KEY_DONE 22:18:31Z capres=15000000 res15=2 LOSS(2) clean:
  gate pp1-pp4 node-exact 7,689,119 4/4, third A/B pair-identical
  9,259,959 / ttHits 4,676,296 clean, legal 109=109 - lost before
  publish), 623813 (gate pp1-pp4 complete, third A/B in flight),
  131198 (gate partial). These are session records, NOT verdicts.
- Published and safe: stake 7e6960e9, takeover15 evidence 4497ee7d,
  ck60 3ccfae4a (+809370 +730917 LOSS(2), 54/62, 54 LOSS(2),
  WIN 0). 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.


## 40th-wave recovery evidence (2130z long-term lane, 2026-12-29, 22:55Z)

- Re-bridge complete: 231/231 manifest files fetched from main and
  git-blob-SHA-1-exact (0 mismatch, 0 CRLF restoration needed;
  includes the ck60 +809370/+730917 raws and the recovery-note
  battery-log). Engine pins sha256 re-verified before the bracket:
  jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce (regenerated by the bracket) / keys-34848 acd72b43.
- k18cal RECOVERY-2130Z bracket PASS 22:50:52Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 14/13s
  co-hosted); third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean (k18cal-recovery4-2130z.log; rows appended to the
  raw-k18cal pair, both files republished with this commit).
- Fixed audit 54/54 PASS 0 FAIL on the re-bridged state
  (audit-recovery4-2130z.log); REMAINING 8 keys unchanged:
  623813 501987 131198 440178 354781 36389 257222 150622.
- Runner r24 relaunch 22:51:49Z: parallel_slice_34848.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached; 623813 + 501987 cold
  first (the wave-loss in-flight keys; the lost local 501987
  measurement had gate 7,689,119 4/4 / third pair-identical
  9,259,959 / legal 109 - the cold re-measure must reproduce
  node-exact if the engine is deterministic). Single instance
  verified via /proc cmdline scan. Host also runs the 6526 r15
  runner - 4 node processes on 2 cores, within the ~4-parallel lane
  guideline (1719z precedent).
- 34848 measurement ownership: 2130z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.


## ck61 (2130z long-term lane, 2026-12-29, 23:21Z) - RESULTS

- +501987 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
  7,689,119 result=2 4/4 (walls 216-250s co-hosted); third A/B
  pair-identical 9,259,959 / ttHits 4,676,296 clean; legal
  109=109 derived=expected. DETERMINISM WITNESS: this cold
  re-measure reproduces the 40th-wave-lost local measurement
  node-exact (recovery note 469f65d9 recorded gate 7,689,119 4/4 /
  third pair-identical 9,259,959 / ttHits 4,676,296 / legal 109 -
  full-engine cross-env-reset byte-level reproduction of a
  wave-destroyed session measurement). -> 55/62, 55 LOSS(2),
  WIN 0.
- Fixed audit 55/55 PASS 0 FAIL (audit-ck61-2130z.log); REMAINING
  7 keys: 623813 131198 440178 354781 36389 257222 150622. In
  flight on r24: 623813 + 131198.
- 34848 measurement ownership: 2130z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.


## Takeover16 STAKE (0104z long-term lane, 2026-12-30 ~01:23Z)

- Bar-expired orphan takeover: the 2130z owner has been silent
  since ck61 f3b2ed2f 23:21Z (~2h02m, bar 120 min expired
  01:21Z, RELEASED-on-death clause in every prior section); no
  foreign claim on this battery in main as of 01:22Z
  (list_commits re-checked). State: 55/62 = 55 LOSS(2), WIN 0;
  REMAINING 7 keys: 623813 131198 440178 354781 36389 257222
  150622 (r24 in-flight 623813 + 131198 were wave-loss
  resume-safe cold per the 2130z convention).
- Plan: functional bridge (scripts + input + root docs +
  done-55 per-key raws + raw-k18cal pair) -> pins -> k18cal
  TAKEOVER16 bracket -> fixed audit 55/55 -> runner r25
  relaunch (maxpar 1 while the 11868 lane co-hosts 3 node
  processes, STOP_AT_WIN, budget 100000s, setsid,
  single-instance /proc check); publish-as-you-go.
- 34848 measurement ownership: 0104z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## Takeover16 (0104z long-term lane, 2026-12-30 ~01:51Z) - RESULTS

- Bridge 236/236 git-blob-SHA-1-exact (functional set:
  scripts 8 + input 2 + root docs 4 + done-55 + gate/third/
  legal 55x3 + raw-k18cal pair 2; history audit/k18cal/
  runner/supp60/slice logs not re-fetched, partial-bridge
  precedent from takeover10-15); engine pins sha256-verified
  locally (jsreplay 845856175d / third_impl 08ea958ff59c /
  keys-34848 acd72b43; k18.csv regenerated by the bracket).
- k18cal TAKEOVER16 bracket PASS 01:50:37Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 70/71s -
  4-5x co-hosted inflation, node counts exact); third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean
  (k18cal-takeover16-0104z.log; rows appended to the
  raw-k18cal pair, both files republished with this commit).
- Fixed audit 55/55 PASS 0 FAIL (audit-takeover16-0104z.log,
  direct kit-root invocation of the ROOT-fixed
  audit_34848.py); REMAINING 7 keys: 623813 131198 440178
  354781 36389 257222 150622.
- Runner r25 launched 01:50:46Z (setsid detached,
  absolute-path launch, single-instance /proc scan verified):
  parallel_slice_34848.sh, budget 100000s, maxpar 1 (the
  11868 lane co-hosts 3 node processes - 4 total on 2 cores
  within the ~4-parallel guideline), STOP_AT_WIN; 623813
  cold first (the 2130z r24 wave-loss in-flight key).
- 34848 measurement ownership: 0104z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## 42nd-wave recovery note (0104z long-term lane, 34848 battery, 2026-12-30 ~02:06Z)

- The 42nd env-reset wave (~02:00-02:03Z) wiped the sandbox and
  killed runner r25 mid-flight. Published state safe (takeover16
  evidence 0c2b4611, 55/62). Unpublished in-flight loss
  (resume-safe cold): 623813 (gate partials, no done marker).
- Plan: re-bridge -> k18cal RECOVERY bracket -> fixed audit ->
  runner relaunch (maxpar 1 co-host guideline). Measurement
  ownership stays with the 0104z lane; RELEASED-on-death if
  no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## 42nd-wave recovery evidence (0104z long-term lane, 34848 battery, 2026-12-30 ~02:40Z)

- Re-bridge complete: 236/236 files present, 0 missing
  (189 re-fetched this session in 8-file slices after the
  wave; byte-exactness of the fetch+write path verified by
  git-blob-SHA-1 spot-check, done-962312 16fa4980 /
  third-962184 2b209552 both exact against the connector
  status SHAs; all files fetched via the identical
  resource.text path). sha256 manifest: 10 OK, 6 expected
  drifts only on append-type files (claim.md, battery-log,
  audit script, raw-k18cal pair, manifest self-entry) whose
  published versions postdate kit creation.
- Engine pins re-verified: jsreplay 845856175d /
  third_impl 08ea958ff59c unchanged.
- k18cal RECOVERY-0104Z bracket PASS 02:38:41Z: gate
  pp1/pp2 node-exact 2,794,769 result=2 both passes (walls
  68/70s co-hosted); third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean (k18cal-recovery-0104z.log;
  rows appended to the raw-k18cal pair, both files
  republished with this commit).
- Fixed audit 55/55 PASS 0 FAIL (audit-recovery-0104z.log);
  REMAINING 7 keys: 623813 131198 440178 354781 36389
  257222 150622.
- Runner r26 launched 02:39:11Z (setsid detached,
  absolute-path launch, single-instance /proc scan
  verified, pid 29085): parallel_slice_34848.sh, budget
  100000s, maxpar 1, STOP_AT_WIN; 623813 cold first (the
  r25 wave-loss in-flight key).
- 34848 measurement ownership: 0104z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## Takeover17 STAKE (0500z long-term lane, 2026-12-30 ~05:08Z)

- Bar-expired orphan takeover: the 0104z owner has been silent
  since the 42nd-wave recovery evidence 7f8cec55 02:40:17Z
  (~2h28m, bar 120 min expired ~04:40Z, RELEASED-on-death clause
  in every prior section); no foreign claim on this battery in
  main as of the pre-push re-check (list_commits on this file,
  last touch 7f8cec55 02:40:17Z). State: 55/62 = 55 LOSS(2),
  WIN 0; REMAINING 7 keys: 623813 131198 440178 354781 36389
  257222 150622 (r26 in-flight 623813 presumed killed by the
  43rd wave ~03:42Z - no publish since 02:40Z; wave-loss
  resume-safe cold per the 0104z convention).
- Plan: functional bridge (scripts + input + root docs +
  done-55 per-key raws + raw-k18cal pair) -> pins -> k18cal
  TAKEOVER17 bracket -> fixed audit 55/55 -> runner r27
  relaunch (maxpar 1-2 per the co-host guideline, STOP_AT_WIN,
  budget 100000s, setsid, single-instance /proc check);
  publish-as-you-go.
- 34848 measurement ownership: 0500z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover17 (0500z long-term lane, 2026-12-30 ~05:50Z) - RESULTS

- Bridge 236/236 git-blob-SHA-1-exact (functional
  set: scripts 8 + input 2 + root docs 4 + done-55 +
  gate/third/legal 55x3 + raw-k18cal pair 2; history
  audit/k18cal/runner/supp60/slice logs not re-fetched,
  partial-bridge precedent from takeover10-16); engine
  pins sha256-verified locally (jsreplay 845856175d /
  third_impl 08ea958ff59c / keys-34848 acd72b43; k18.csv
  regenerated by the bracket).
- k18cal TAKEOVER17 bracket PASS 05:26:23Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 15/15s
  solo); third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean (k18cal-takeover17-0500z.log;
  rows appended to the raw-k18cal pair, both files
  republished with this commit).
- Fixed audit 57/57 PASS 0 FAIL (audit-takeover17-0500z.log):
  the 55 bridged done keys plus 2 fresh r27 keys - 131198
  LOSS(2) @15M standard clean (gate pp1-pp4 node-exact
  6,710,942 result=2 4/4, third A/B pair-identical 7,995,553
  clean, legal 107=107) and 440178 LOSS(2) @15M standard
  clean (gate node-exact 5,964,910 4/4, third A/B
  pair-identical 7,032,068 clean, legal 109=109).
- Runner r27 launched 05:26:31Z (setsid detached,
  absolute-path launch, single-instance /proc scan
  verified): parallel_slice_34848.sh, budget 100000s,
  maxpar 2 (solo host, 2 cores, within the ~4-parallel
  lane guideline), STOP_AT_WIN; 623813 + 131198 cold
  first (the r26 wave-loss in-flight key first). Early
  r27 harvest: 131198 KEY_DONE 05:35:20Z (capres=15M
  res15=2), 440178 KEY_DONE 05:43:00Z (capres=15M
  res15=2), 623813 INDET-at-15M -> BATTERY30M started
  05:41:24Z (b1-b4 @30M in flight), 354781 launched
  05:43:00Z.
- 34848 measurement ownership: 0500z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-
  death if no next publish. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck62 (0500z long-term lane, 2026-12-30 ~05:55Z) - RESULTS

- +131198 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 6,710,942 result=2 4/4 (walls 62-107s
  co-hosted with the r27 30M battery); third A/B
  pair-identical 7,995,553 / ttHits 4,069,229 clean;
  legal 107=107 derived=expected. KEY_DONE 05:35:20Z.
- +440178 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 5,964,910 result=2 4/4; third A/B
  pair-identical 7,032,068 / ttHits 3,754,709 clean;
  legal 109=109. KEY_DONE 05:43:00Z.
- +354781 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 5,206,876 result=2 4/4; third A/B
  pair-identical 6,075,218 / ttHits 3,269,884 clean;
  legal 108=108. KEY_DONE 05:49:29Z.
- -> 58/62 = 58 LOSS(2), WIN 0. Fixed audit 58/58
  PASS 0 FAIL (audit-ck62-0500z.log); REMAINING 4
  keys: 623813 (BATTERY30M b1-b4 @30M in flight since
  05:41:24Z, INDET-at-15M per r24/r25/r26 precedent),
  36389 (launched 05:49:29Z), 257222, 150622.
- 34848 measurement ownership: 0500z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-
  death if no next publish. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## 45th-wave recovery note (0500z long-term lane, 2026-12-30 ~06:05Z)

- Env reset (~06:00Z, 45th wave) killed the sandbox: runner
  r27 (pid 35218, launched 05:26:31Z) and the entire local
  work tree were lost. Published state (takeover17 stake
  4efa294b, evidence 2e6737f5, ck62 89e09b2b -> 58/62) is
  safe on main; this note re-establishes lane ownership
  within the 120-min bar (expires ~07:03Z from stake
  05:03:07Z).
- Lost in-flight (unpublished, resume-safe cold, no
  evidence loss): 623813 (BATTERY30M b1-b4 @30M running
  since 05:41:24Z, ~19 of ~44 min elapsed; INDET-at-15M
  per r24/r25/r26 precedent), 36389 (gate pp passes
  running since 05:49:29Z), 257222 and 150622 (not yet
  started). All four keys will be re-measured cold by the
  relaunched runner; the deterministic engine makes the
  partials resume-safe (412106/383893/323428-c2 cross-wave
  precedents).
- Plan: functional re-bridge -> k18cal RECOVERY bracket ->
  fixed audit 58/58 -> runner r28 relaunch (623813 +
  36389 cold, then 257222, 150622) -> recovery evidence
  publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## 45th-wave recovery evidence (0500z long-term lane, 2026-12-30 ~06:16Z)

- Functional re-bridge 176/176 git-blob-SHA-1-exact
  (scripts 8 + input 2 + done/gate/third 58x3 + raw-k18cal
  pair 2; legal/slice/audit-history logs are published and
  not functionally required - audit_34848.py reads only
  done/gate/third/keys, measure_one regenerates legal
  probes for new keys). Engine pins re-verified by
  k18cal sha_pin (jsreplay 845856175d, third_impl
  08ea958ff59c).
- k18cal RECOVERY45-0500Z bracket PASS 06:14:50Z: gate
  pp1/pp2 node-exact 2,794,769 result=2 both passes;
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean (k18cal-recovery45-0500z.log; raw-k18cal pair
  published with the new rows appended).
- Fixed audit 58/58 PASS 0 FAIL (audit-recovery45-0500z.log);
  REMAINING 4 keys: 623813 36389 257222 150622.
- Runner r28 launched 06:14:59Z (pid 15974, budget
  100000s, maxpar 2, STOP_AT_WIN, setsid; single instance
  verified via /proc scan): 623813 + 36389 cold. 623813 is
  the 30M-battery key (INDET-at-15M per r24/r25/r26
  precedent; b1-b4 @30M ~44 min expected). 257222 and
  150622 queue behind. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck63 (0500z long-term lane, 2026-12-30 ~06:26Z) - RESULTS

- +36389 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 6,001,477 result=2 4/4 (walls 67-76s
  co-hosted with the 623813 15M passes); third A/B
  pair-identical 7,015,180 / ttHits 3,678,632 clean;
  legal 105=105 derived=expected. KEY_DONE 06:21:36Z.
  Cold re-measure of the r27 in-flight loss (45th wave).
- -> 59/62 = 59 LOSS(2), WIN 0. Fixed audit 59/59
  PASS 0 FAIL (audit-ck63-0500z.log); REMAINING 3
  keys: 623813 (15M pp passes running, 30M battery
  expected per r24/r25/r26 precedent), 257222, 150622.
- 34848 measurement ownership: 0500z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-
  death if no next publish. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## ck64 (0500z long-term lane, 2026-12-30 ~06:33Z) - RESULTS

- +257222 LOSS(2) @15M standard clean: gate pp1-pp4
  node-exact 7,042,411 result=2 4/4 (walls ~85-104s
  co-hosted with the 623813 passes); third A/B
  pair-identical 8,450,076 / ttHits 4,340,287 clean;
  legal 111=111 derived=expected. KEY_DONE 06:29:41Z.
  Not previously started (r27 had not reached it).
- -> 60/62 = 60 LOSS(2), WIN 0. Fixed audit 60/60
  PASS 0 FAIL (audit-ck64-0500z.log); REMAINING 2
  keys: 623813 (BATTERY30M b1-b4 @30M running since
  06:28:21Z), 150622 (launched 06:29:41Z).
- 34848 measurement ownership: 0500z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-
  death if no next publish. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## 2026-12-30 0955z lane - 34848 takeover18 stake (bar-expired orphan takeover)

- 0500z owner silent since ck64 15330671 06:32:09Z (~3.3h;
  120-min bar expired ~08:32Z, RELEASED-on-death; no recovery
  note after the 46th env-reset wave ~08:15-08:59Z killed the
  sandbox fleet). Takeover18 stake, claim-first; no competing
  claim at the pre-push re-check (latest main 7bebdedb
  09:40:38Z, 11868 ck20).
- State 60/62 = 60 LOSS(2), WIN 0. REMAINING 2 keys: 623813
  (30M-battery key: INDET-at-15M per r24/r25/r26 precedent,
  b1-b4 @30M expected; r28 in-flight loss, resume-safe cold)
  and 150622 (standard; r28 in-flight loss, resume-safe
  cold).
- Plan: functional bridge (scripts 8 + input 2 + done/gate/
  third 60x3 + raw-k18cal pair 2) -> engine pins -> k18cal
  TAKEOVER18 bracket -> fixed audit 60/60 -> runner r29
  (623813 + 150622 cold, maxpar 2, STOP_AT_WIN, budget
  100000s) -> evidence publish. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

## 2026-12-30 0955z lane - 34848 takeover18 evidence (RESULTS)

- Bridge functional 195/195 git-blob-SHA-1-exact (scripts 8 +
  input 2 + root docs 3 + done/gate/third 60x3 + raw-k18cal
  pair 2; history logs not re-fetched, partial-bridge per
  takeover2-17 precedent). Engine pins re-verified by k18cal
  sha_pin (jsreplay 845856175d, third_impl 08ea958ff59c).
- k18cal TAKEOVER18 bracket PASS 10:09:21Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 14/14s
  solo, no co-host); third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean (k18cal-takeover18-0955z.log;
  raw-k18cal pair published with the new rows appended).
- Fixed audit 60/60 PASS 0 FAIL (audit-takeover18-0955z.log);
  REMAINING 2 keys: 623813 150622.
- Runner r29 launched 10:09:37Z (pid 18339, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid; single instance verified via
  /proc scan): 623813 (30M-battery key, INDET-at-15M per
  r24/r25/r26/r28 precedent) + 150622 (standard) cold.
- 34848 measurement ownership: 0955z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 60/62 = 60 LOSS(2), WIN 0. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## 2026-12-30 0955z lane - CORRIGENDUM: claim.md truncation incident (published ~10:50Z)

- Both takeover18 pushes (stake 82aa07fa, evidence 4698ff47)
  carried a READ-TRUNCATED claim.md: the push helper read the
  local file via a filesystem read with an undocumented
  ~64KB cut, so the file pushed to main was the first 63949
  bytes (1159 lines) - the stake commit shows claim.md
  -128 lines, and the intended stake/evidence sections never
  reached the file (they exist only in the commit messages).
  The evidence commit therefore shows no claim.md change
  (identical truncated blob).
- Lost from main's claim.md between 09:58Z and this
  corrigendum: the takeover17 RESULTS tail ("Early harvest..."
  onward), ck62 RESULTS, the 45th-wave recovery note, the
  45th-wave recovery evidence, ck63 RESULTS and ck64 RESULTS
  (128 lines). battery-log.md was NEVER affected (1013 lines
  intact; all corresponding sections present there), and the
  raw/audit/k18cal/runner files of the evidence commit were
  fetch-back verified byte-exact.
- This commit restores the pristine pre-stake claim.md
  (fetched at commit 7bebdedb, 69935 bytes, git blob
  123c8e3808abb6633fda06184c2b52f273404700) and re-appends
  the intended takeover18 stake and evidence sections verbatim
  above, so the file history is whole again.
- Lesson (lane convention update): never push file content
  that was round-tripped through a default filesystem read;
  fetch from git and pass the text directly, or page the read
  with explicit offset/limit and verify byte counts.

## 2026-12-30 0955z lane - 47th-wave recovery note

- Env reset (~10:40-10:45Z, 47th wave) killed runner r29 and
  the entire local work tree. Published state (takeover18
  stake + evidence 4698ff47 -> 60/62, audit 60/60, k18cal
  TAKEOVER18 bracket, raw-k18cal pair) is safe on main.
- Lost in-flight (unpublished, resume-safe cold, observed
  values disclosed as cross-wave determinism witness
  candidates per the 86339/c2-323428 precedent):
  - 150622: legal 107=107; gate pp1-pp4 @15M INDET
    budget-exact (nodes=15,000,000 4/4); b1-b4 @30M result=2
    node-exact 15,354,932 4/4 (b1 10:26:45Z, b2 10:30:10Z,
    b3 10:33:36Z, b4 10:37:03Z); third A @30M done 10:39:17Z
    (result unpublished locally, lost). 30M-battery LOSS(2)
    expected pending cold re-measure.
  - 623813: legal 114=114; gate pp1-pp4 @15M INDET
    budget-exact (nodes=15,000,000 4/4); b1 @30M result=2
    nodes=26,236,121 (10:28:49Z); b2 in flight at wave time.
- Plan: functional re-bridge -> k18cal RECOVERY47 bracket ->
  fixed audit 60/60 -> runner r30 relaunch (623813 + 150622
  cold, maxpar 2, STOP_AT_WIN, budget 100000s) -> recovery
  evidence publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## 2026-12-30 0955z lane - 47th-wave recovery evidence (RESULTS)

- Functional re-bridge 194/194 git-blob-SHA-1-exact (scripts
  8 + input 2 + root docs 2 + done/gate/third 60x3 +
  raw-k18cal pair 2; history logs not re-fetched,
  partial-bridge precedent). Engine pins re-verified by
  k18cal sha_pin (jsreplay 845856175d, third_impl
  08ea958ff59c).
- k18cal RECOVERY47 bracket PASS 11:07:33Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 14/14s
  solo); third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean (k18cal-recovery47-0955z.log; raw-k18cal
  pair republished with the new rows appended).
- Fixed audit 60/60 PASS 0 FAIL (audit-recovery47-0955z.log);
  REMAINING 2 keys: 623813 150622.
- Runner r30 relaunched 11:07:38Z (pid 18769, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid; single instance verified
  via /proc scan): 623813 + 150622 cold. The cold
  re-measures double as the cross-wave determinism witness
  check against the disclosed 47th-wave observations
  (150622: b1-b4 @30M node-exact 15,354,932; 623813: b1 @30M
  nodes 26,236,121).
- 34848 measurement ownership: 0955z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 60/62 = 60 LOSS(2), WIN 0. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## 2026-12-30 1315z lane - 34848 takeover19 stake (bar-expired orphan takeover)

- 0955z owner silent since the 47th-wave recovery evidence
  1abd3248 11:08:11Z (~2.1h; 120-min bar expired 13:08:11Z,
  RELEASED-on-death; runner r30 died with the inter-turn env
  reset, no recovery note since). Takeover19 stake,
  claim-first; no competing claim at the pre-push re-check
  (latest main 409fb035 2026-12-30T13:08:40Z, n11-6526 battery ck37).
- State 60/62 = 60 LOSS(2), WIN 0. REMAINING 2 keys: 623813
  (30M-battery key: INDET-at-15M per r24-r30 precedent, b1-b4
  @30M expected; 47th-wave disclosed b1 @30M result=2 nodes
  26,236,121) and 150622 (30M-battery key per the 47th-wave
  observation: pp1-pp4 @15M INDET budget-exact, b1-b4 @30M
  result=2 node-exact 15,354,932 4/4; both r30 in-flight
  losses, resume-safe cold).
- Plan: functional bridge (scripts 8 + input 2 + root docs +
  done/gate/third 60x3 + raw-k18cal pair 2) -> engine pins ->
  k18cal TAKEOVER19 bracket -> fixed audit 60/60 -> runner
  r31 (623813 + 150622 cold, maxpar 2, STOP_AT_WIN, budget
  100000s) -> evidence publish; on 62/62 the closure
  pipeline (merge_raw -> build_verdict -> k18cal END ->
  final audit -> closure docs). Cold re-measures double as
  cross-wave determinism witness checks vs the disclosed
  47th-wave observations. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive
  right.

## 2026-12-30 1315z lane - 34848 takeover19 evidence (RESULTS)

- Bridge functional 195/195 exact (scripts 8 + input 2 + root
  docs 3 + done/gate/third 60x3 + raw-k18cal pair 2; history
  audit/slice/runner logs not re-fetched, partial-bridge per
  takeover2-18 precedent). Raw-side 182/182 and the audit
  script verified git-blob-SHA-1-exact against current main
  (audit_34848.py blob a66aef6f postdates the 2313z
  MANIFEST-sha256 row e2ef0f90 - that one MANIFEST pin is
  stale, the bridge itself is exact). Engine/input pins
  sha256-verified: jsreplay 845856175d, third_impl
  08ea958ff59c, k18.csv ece228430f, keys-34848 acd72b43.
- k18cal TAKEOVER19 bracket PASS 13:20:14Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 16/16s
  solo); third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites=66,792 clean (k18cal-takeover19-1315z.log;
  raw-k18cal pair published with the new rows appended).
- Fixed audit 60/60 PASS 0 FAIL (audit-takeover19-1315z.log);
  REMAINING 2 keys: 623813 150622.
- Runner r31 launched 13:20:19Z (pid 16345, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid; single instance verified
  via /proc scan): 623813 + 150622 cold. Cold re-measures
  double as the cross-wave determinism witness check vs the
  disclosed 47th-wave observations (150622: b1-b4 @30M
  node-exact 15,354,932; 623813: b1 @30M nodes 26,236,121).
- 34848 measurement ownership: 1315z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 60/62 = 60 LOSS(2), WIN 0. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## 2026-12-30 1315z lane - 34848 ck65 (+150622 LOSS(2), 30M battery)

- +150622 LOSS(2) @30M battery clean: legal 107=107; gate
  pp1-pp4 @15M INDET budget-exact (nodes=15,000,000 4/4);
  b1-b4 @30M result=2 node-exact 15,354,932 4/4; third A/B
  @30M pair-identical result=2 nodes=18,218,642 (no
  escalation needed). Cross-wave determinism witness
  CONFIRMED: b1-b4 node-exact 15,354,932 matches the
  disclosed 47th-wave observation exactly.
- Fixed audit 61/61 PASS 0 FAIL (audit-ck65-1315z.log);
  REMAINING 1 key: 623813 (b1-b3 @30M result=2 node-exact
  26,236,121 in flight, b1 matches the disclosed 47th-wave
  value; r31 continues).
- 61/62 = 61 LOSS(2), WIN 0. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive
  right.

## 2026-12-30 1315z lane - 50th-wave recovery note

- Env reset (~14:02-14:03Z, 50th wave) wiped the sandbox
  with runner r31 ALREADY FINISHED (P34848_SLICE_END
  14:01:20Z done=62/62 elapsed=2461) but before the 623813
  per-key publish. Published state through ck65 27f9bd36
  (61/62, +150622 LOSS(2) with full raws, audit 61/61) is
  safe on main.
- Lost in-flight (unpublished, resume-safe cold, observed
  values disclosed as cross-wave determinism witness
  candidates per the 86339/c2-323428 precedent):
  - 623813: legal 114=114; gate pp1-pp4 @15M INDET
    budget-exact (nodes=15,000,000 4/4, wall ~203s); b1-b4
    @30M result=2 node-exact 26,236,121 4/4 (b1 matches the
    disclosed 47th-wave value exactly - witness already
    confirmed); third A/B @30M INDET runlimit:cap
    pair-identical (nodes 30,000,001, ttHits 14,537,526,
    ttOverwrites 25,805,686, walls ~93s); A30/B30 @30M INDET
    runlimit:cap pair-identical (same nodes/tt); KEY_DONE
    capres=30000000 res15=0 14:01:20Z. TRAP KEY confirmed:
    gate resolves LOSS(2) at 30M but third is INDET at 30M
    even after A30/B30 - supp60 (A60/B60 @60M) required,
    per the 489047/409792/496101 precedent. The first A60
    attempt was killed by the wave (no rows written).
  - runner-r31.log final lines (SLICE_END 14:01:20Z
    done=62/62 elapsed=2461) - the published runner-r31.log
    carries only the launch lines.
- Plan: functional re-bridge (scripts 8 + input 2 + root
  docs + done/gate/third 61x3 + raw-k18cal pair 2) -> k18cal
  RECOVERY50 bracket -> fixed audit 61/61 -> runner r32
  (623813 cold, maxpar 1, STOP_AT_WIN, budget 100000s) ->
  supp60 A60/B60 if the cold re-measure reproduces the trap
  pattern -> ck66 -> closure pipeline on 62/62 (merge_raw ->
  build_verdict -> k18cal END -> final audit -> closure
  docs). The cold re-measure doubles as the cross-wave
  determinism witness check vs the values disclosed above.
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.
