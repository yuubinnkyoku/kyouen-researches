claim (0926z): class-33069 battery - u62-band viable_rank 205 =
33069@62 from-scratch battery.

- Queue state at stake: rank 205 = 33069@62 per
  queue-prestage-r190-211.csv (2045z citation-xcheck kit; 62
  unknown, serves_closure {16831 32518 32892 33069 33072},
  dual_service_keys 4, dual_with_claimed 3). Rank 190 = 24707
  CLOSED (0215z, 8d88039c, WIN child 773819); rank 191 = 26226
  CLOSED (0305z, 8f4b65a3, WIN child 561426); rank 192 = 26881
  CLOSED (0305z, 2e456c48, WIN child 556254); rank 194 = 26781 in
  flight by the 0805z takeover lane (ck13 25/62 at 09:00:05Z);
  rank 196 = 29204 CLOSED (0305z, 971f4b93, WIN child 495269);
  rank 197 = 29762 in flight by the 0305z lane (ck7 12/62 at
  08:12:39Z); rank 198 = 29951 CLOSED (0600z, closure 1fbccee6,
  STOP_AT_WIN terminal 3/62, WIN child 892850); rank 200 = 30316
  CLOSED (0600z, closure b25f841f, STOP_AT_WIN terminal 3/62,
  WIN children 900125/896783 -> fresh witnesses for 34297/34545);
  rank 201 = 30541 in flight by the 0600z lane (ck2 4/62 at
  07:52:41Z); rank 204 = 32518 in flight by the 0730z lane (ck1
  2/62 at 07:52:32Z); ranks 193/195/199/202/203 NOT staked -
  citation-closable (26779 via 816226, 29201 via 547154, 30158
  via 529373, 30613 via 556418, 31765 per the 2045z
  consume-the-registry recommendation, left for chain-owner
  citation adjudication). No 33069 claim, experiment directory
  or battery commit existed at the pre-push re-check (commit
  search "33069" 0 stake hits; only the 32518 kit's
  partner-status mentions).
- Keys: 62 keys from the 2045z prestage keys-33069.txt (sha256
  0da05f665031e0ca78eb1bcb43db15ae2fb731ee4498b74db26b050e9eee
  0f08, git blob 69af6f874862a6f102c3e1eb4639141583fbf29b,
  verified byte-exact on fetch; the committed prestage file is
  the LF form and the pin matches it directly - no
  30316-style pin erratum here), legal mean 105.919 (min 86 max
  115), 0 dup s5_index, 0 dup key, 0 winchild (registry
  cross-check: 0 hits vs the known WIN kids of the
  post-addendum-8 closure set 556600/655219/561426/507434/
  773819/556254/495269/556378/505766/514033/529373/529355/
  532041/532507/546740/554782/500383/816226/547154/556418/
  901588/923944/145020/892850/900125/896783 and the queue row's
  0-winchild certification).
- Serves-closure {16831 32518 32892 33069 33072}:
  dual_service_keys 4 per the queue row. Dual key identities
  CONFIRMED at stake via children-u62.csv (the 0900z
  measure-order-validation kit input, git blob
  102d34da47e23eb3fdfb9a5799f7139e14914aef fetched byte-exact;
  worklist consistency re-verified against the 32518 claim
  precedent 937848/{32518,33069}):
  546969 serves {16831, 33069} (priority 20), 937848 serves
  {32518, 33069} (priority 21), 943586 serves {32892, 33069}
  (priority 73), 945226 serves {33069, 33072} (priority 176) -
  the first four keys of this keyset, so the runner's first
  wave measures 546969 and 937848. Partner statuses: 16831 has
  a 1550z battery kit (2026-12-23); 32518 in flight by the
  0730z lane (its ck1 already measured 937848 LOSS(2) @15M
  standard clean, gate node-exact 7,490,627 - this battery's
  from-scratch re-measurement of 937848 is a cross-kit
  node-exact reproducibility record per the 562112/562139
  same-engine precedent); 32892 has a 2020z stake kit
  independently verified at 04b089fd; 33072 CLOSED 1355z (3/58
  STOP_AT_WIN, 5dc6eda6). dual_with_claimed 3 per the queue
  row. Any WIN on a dual key is adoption-pending either way;
  WIN/LOSS adjudication is the chain owner's exclusive right.
- Kit: sed 32518 -> 33069 from the published 32518 kit stake
  state (stake 9bd0224f; 0 natural 33069 tokens in the 32518
  script/keys originals - the only natural 33069 mentions are
  in README/claim/battery-log which are rewritten fresh for
  this kit; inverse roundtrip 6/6 byte-exact, engine pins
  unchanged: jsreplay 845856175d... / third_impl 08ea958ff59c...
  / k18.csv ece228430fce...; the 32518 kit is itself a verified
  sed descendant of the 30316 kit at closure b25f841f, lineage
  26226 -> 26781 -> 29951 -> 30316 -> 32518 -> 33069).
- k18cal START PASS on this sandbox host 09:31:21Z (gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean); fixed audit 0/0 PASS
  0 FAIL; runner per parallel_slice_33069.sh (maxpar 2,
  done-marker skip, STOP_AT_WIN, budget 100000s, setsid
  detached).
- 33069 measurement owned by this sandbox lane (0926z session).
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover (1104z lane, 2026-12-27)

- Orphan basis: the 0926z session ended with runner r1 mid-flight
  (945215 launched 10:15:21Z, 945227 launched 10:26:39Z per the
  published runner-r1.log); last battery publish ck6 d2fd6d9f
  10:28:09Z, 36+ min silent at the 11:04Z pre-stake re-check with
  both in-flight keys well past the normal 5-20 min completion
  window and no further lane commits - the 0926z runner host
  (sandbox) is gone. In-flight 945215/945227 have no done markers
  on main (resume-safe cold re-measure, 474374 precedent).
- Bridge: 68 files (14 core + 54 raw incl. all 13 done-key raw
  sets) fetched from main and verified git blob SHA-1 exact;
  engine pins unchanged (jsreplay 845856175d / third_impl
  08ea958ff5 / k18.csv ece228430fce). Historical slice-*/runner-r1
  logs left unbridged (immutable on main, disclosed here).
- k18cal START takeover bracket PASS 11:12:26Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean). Fixed audit
  13/13 PASS 0 FAIL - matches the ck6 published state exactly.
- Runner r2 relaunch after this stake (parallel_slice_33069.sh,
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached);
  945215/945227 cold re-measured first.
- 33069 measurement ownership moves to the 1104z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## Re-stake after host death (1104z lane, host 3, 2026-12-27 12:15Z)

- Orphan basis: the 1104z session's sandbox host died ~12:06Z with
  runner r2 mid-flight (932277 launched 11:40:34Z, 933364 launched
  11:51:38Z per the published runner-r2.log); last battery publish
  ck10 be2e0cd9 11:56:07Z, ~40 min silent at the 12:35Z pre-stake
  re-check; the host reset wiped the entire local kit (third host
  death in the 0926z->1104z lineage). In-flight 932277/933364 have
  no done markers on main (resume-safe cold re-measure).
- Bridge: full kit rebuild from published main - 104 files (13 core
  + 91 raw incl. all 17 done-key raw sets + battery-log) fetched and
  verified git blob SHA-1 exact; name-set identical to main; engine
  pins unchanged (jsreplay 845856175d / third_impl 08ea958ff5 /
  k18.csv ece228430fce). Bridge method hardened: shas taken from the
  directory listing in-tool (no hand transcription).
- k18cal START takeover2 bracket PASS 12:28:44Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean). Fixed audit 17/17
  PASS 0 FAIL - matches the ck10 published state exactly.
- Runner r3 relaunch 12:34:01Z (parallel_slice_33069.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached); 932277/933364 cold
  re-measured first.
- 33069 measurement ownership stays with the 1104z lane lineage
  (host 3); a foreign publish on this battery triggers yield. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover (1345z lane, 2026-12-27)

- Orphan basis: the 1104z lane host 3 last published ck11
  8b856b0f 13:00:27Z (932277 KEY_DONE 12:59:17Z); 75+ min
  silent at the 14:15Z pre-stake re-check with runner-r3
  in-flight keys 933364 (launched 12:34:01Z, 100+ min vs the
  ~25 min loaded completion norm on that host) and 934423
  (launched 12:59:17Z, 75+ min) both far past the normal
  completion window and no further lane commits - the host-3
  sandbox is gone (the ~13:45Z env-reset wave that killed the
  1245z runners per 2010ba8e/9d1d5b06 is the likely cause;
  last host-3 activity 13:00:27Z). In-flight 933364/934423
  have no done markers on main (resume-safe cold re-measure,
  474374 precedent).
- Bridge: 113 files fetched from main and verified git blob
  SHA-1 exact (111/113 unchanged; the 2 k18cal raw files carry
  the appended TAKEOVER3 bracket pushed with this stake);
  core pins blob-exact (jsreplay 12eac695 / third_impl
  75fe206a / k18.csv 4be52271 / keys-33069 69af6f87), engine
  sha256 pins unchanged (845856175d / 08ea958ff59c /
  ece228430fce).
- k18cal TAKEOVER3 bracket PASS 14:12:49Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; wall_s inflated by
  the co-running 34070 battery on this host - node counts
  unaffected). Fixed audit 18/18 PASS 0 FAIL - matches the
  ck11 published state exactly.
- Runner r4 relaunch after this stake (parallel_slice_33069.sh,
  maxpar 1, STOP_AT_WIN, budget 100000s, setsid detached;
  maxpar 1 because this host also runs the 1345z 34070
  battery at maxpar 2 and the 29762 takeover runner at maxpar
  1 - 4 node processes on 2 cores, within the lane
  4-parallel guideline); 933364 + 934423 cold re-measured
  first.
- 33069 measurement ownership moves to the 1345z lane; a
  foreign publish on this battery triggers yield. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Takeover 4 (1630z lane, 2026-12-27 17:00Z)

- Second orphan takeover of this battery (1345z lane dead): the
  1345z lane's last publish on this kit is the 14:14:02Z takeover
  stake (8e701f4a; runner r5 933364 in flight at the 15:41:43Z
  snapshot 3d8029e2); the ~15:57Z env-reset wave (4th documented
  wave, per the 1455z 34812 recovery e067acfb) killed its sandbox
  with runners r2/r5/r8; no recovery publish followed for 60+
  min (the same lane recovered from the 14:45Z wave in 17 min).
- Bridge: 117/117 kit files re-fetched from main, every file
  git-blob-sha1-exact against the main listing; engine pins
  unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-33069 0da05f66). Fixed audit 18/18
  PASS 0 FAIL on the bridged state (root-level copy invocation).
- k18cal TAKEOVER4 bracket PASS 17:00:25Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; wall_s 77/53 inflated
  by the co-running 34070 + 29762 runners - node counts
  unaffected).
- Runner r6 relaunched 17:00:37Z (maxpar 1, STOP_AT_WIN, budget
  100000s, setsid detached; this host also runs the 34070 runner
  r3 at maxpar 2 and the 29762 runner r9 at maxpar 1 - 4 node
  processes on 2 cores, within the lane guideline). 933364
  resumed via the snapshot partials: the published gate file
  carried pp1-pp4 INDET 0 @15M budget-exact x4 AND b1/b2
  result=2 node-exact 16,228,238 @30M (the 3d8029e2 message text
  "b1 INDET, b2 running" was stale relative to the published
  blob - the blob is authoritative and the bridge is
  blob-exact), so the runner resumed at b3; b3/b4 reproduced
  16,228,238 result=2 4/4-consistent and third A completed
  result=2 clean 18,994,006 / ttHits 9,614,217 (concordant with
  the gate; B in flight at stake time - partial raws pushed
  with this stake, no done marker, NOT a verdict).
- 33069 measurement ownership moves to the 1630z lane; a
  foreign publish on this battery triggers yield. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Takeover 5 (2000z lane, 2026-12-27 20:2xZ)

- Third orphan takeover of this battery (1630z lane dead): the
  1630z lane's last publish on this kit is the 17:23:34Z
  takeover4 stake (a7035504); its runner r6 was mid-933364
  (third B in flight per the battery log) and no publish
  followed for ~165 min vs its own ck-cadence precedent of
  minutes - the same hourly env-reset wave pattern that killed
  the 1345z lane. The 1907z lane census already flagged the
  1630z lane's three batteries (33069/29762/34070) as orphan
  candidates at 19:50Z.
- Bridge: 119/119 kit files re-fetched from main, every file
  git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch); engine pins unchanged (jsreplay 845856175d /
  third_impl 08ea958ff59c sha256-verified before the bracket).
  Fixed audit 18/18 PASS 0 FAIL on the bridged state.
- k18cal TAKEOVER5 bracket PASS 20:19:05Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; solo host, wall_s
  15/14 gate, 10.28 third).
- In-flight state at takeover: 933364 has gate pp1-pp4 INDET 0
  @15M budget-exact + b1-b4 result=2 node-exact 16,228,238 @30M
  (published by the 1630z stake) + third A result=2 clean
  18,994,006 / ttHits 9,614,217 published; only third B and the
  done marker remain - the runner resumes there (skip-grep).
  934423 has no raws (cold). 18/62 done, 18 LOSS(2), WIN 0.
- Runner r7 relaunched (maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid detached; this host is otherwise idle - 2 node
  processes on 2 cores, within the lane guideline).
- 33069 measurement ownership moves to the 2000z lane; a
  foreign publish on this battery triggers yield. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Takeover 6 (0000z lane, 2026-12-28 00:35Z)

- Fourth orphan takeover of this battery (2000z lane dead): the
  2000z lane's last publish on this kit is ck22 976f21b0
  22:08:37Z (32/62, +940304); its runner r8 was mid 940025 (30M
  battery, launched 21:27:39Z) and 940793 (launched 22:08:14Z
  per the published runner-r8.log) and no publish followed for
  ~110 min vs its own 4-8 min ck cadence; the 9th-wave env
  resets (~22:51Z/~23:25Z, per the 2150z/2220z lane recovery
  commits cc37a23f/a0c44974/18e4aec2/5b0dc704) killed the
  2000z sandbox with no recovery publish for 33069/34070 while
  the same-wave recoveries for 26781/29762/32518/33779 landed
  23:35-23:40Z - the host is gone. In-flight 940025/940793
  have no done markers on main (resume-safe cold re-measure,
  474374 precedent).
- Bridge: 189/189 kit files fetched from main, every file
  git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch); engine pins unchanged and sha256-verified before
  the bracket (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce). Fixed audit 32/32 PASS 0 FAIL on the
  bridged state (root-level copy invocation).
- k18cal TAKEOVER6 bracket PASS 00:32:22Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; solo host wall_s 15/14
  gate, 10.28 third).
- Runner r9 relaunch after this stake (parallel_slice_33069.sh,
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached; this
  host also runs the 34070 takeover3 runner at maxpar 1 plus
  the 947460 gate60 c3/c4 battery - 4 node processes on 2
  cores, within the lane guideline); 940025 + 940793 cold
  re-measured first.
- 33069 measurement ownership moves to the 0000z lane; a
  foreign publish on this battery triggers yield. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover 7 (0505z lane, 2026-12-28 05:20Z)

- Fifth orphan takeover of this battery (0000z lane dead): the
  0000z lane's last publish on this kit is ck25 cad9f781
  01:56:00Z (36/62, +942818); its runner r10 was mid 940025
  (30M battery, b1 LOSS(2) node-exact 19,773,366 @30M kit-local
  only) and 943258 (launched 01:54:14Z per the published
  runner-r10.log) and no publish followed for 3h20m+ at the
  05:18Z pre-stake re-check vs its own 4-20 min ck cadence;
  the 11th/12th-wave env resets (~03:24Z/~04:5xZ, per the 0220z
  and 0345z lane recovery commits) killed the co-running
  sandboxes with no 33069 recovery publish - the host is gone.
  In-flight 940025/943258 have no raws on main (resume-safe
  cold re-measure, 474374 precedent).
- Bridge: 211/211 kit files fetched from main, every file
  git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch); engine pins unchanged and sha256-verified before
  the bracket (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430fce / keys-33069 0da05f66). Fixed audit
  36/36 PASS 0 FAIL on the bridged state (root-level copy
  invocation).
- k18cal TAKEOVER7 bracket PASS 05:18:50Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; solo host wall_s 14/14
  gate, 10.87/10.05 third).
- Runner r11 relaunch after this stake (parallel_slice_33069.sh,
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached; solo
  host - 2 node processes on 2 cores, within the lane
  guideline); 940025 + 943258 cold re-measured first (legal
  probes 99=99 / 97=97 PASS at launch).
- 33069 measurement ownership moves to the 0505z lane; a
  foreign publish on this battery triggers yield. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Recovery 2 (0505z lane, 2026-12-28 06:20Z)

- ~06:05Z ENV RESET (13th wave) recovery: container re-provisioning
  killed runner r11 mid-flight (940025 30M battery: pp1-pp4 INDET
  + b1 LOSS(2) node-exact 19,773,366 + b2 LOSS(2) all kit-local
  unpublished; 943258 30M battery: pp1-pp4 INDET + b1-b3 LOSS(2)
  kit-local unpublished - both full cold, zero evidence loss,
  cross-reset same-engine determinism per the r8/r10 940025
  budget-exact precedent). Kit rebuilt from main: 214/214 files
  git-blob-sha1-exact (engine pins sha256-verified), fixed audit
  36/36 PASS 0 FAIL. k18cal RECOVERY2 bracket PASS 06:18:22Z
  (gate 2,794,769 node-exact, third 3,206,199/1,825,665/66,792
  clean). Runner r12 maxpar 2 relaunched 06:18:26Z (940025 +
  943258 cold). Published tally stays 36/62, 36 LOSS(2), WIN 0.
- 33069 measurement ownership stays with the 0505z lane; a
  foreign publish on this battery triggers yield. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

Takeover8 addendum (0930z long-term lane, r12 -> r13): the
0505z lane session died in the 13th-wave reset (~06:05Z) after
publishing the r12 recovery at 06:19:04Z and never returned
(4h36m publish silence to 10:55Z, far beyond the 120 min
orphan bar; no other lane staked 33069 in the window). Kit
re-bridged 217/217 git-blob-exact; engine pins unchanged
(jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
ece228430fce); k18cal TAKEOVER8 bracket PASS 10:55:09Z (gate
pp1/pp2 node-exact 2,794,769 result=2 both passes; third
3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean); fixed audit
36/36 PASS 0 FAIL (kit-root copy invocation, ROOT one-level-deep
erratum as in prior addenda; audit-takeover8-1055z.log). The
r12-death in-flight keys 940025 (30M battery, partial lost) +
943258 are resume-safe cold. Runner r13 (maxpar 2, STOP_AT_WIN,
budget 100000s, setsid detached) relaunches on 940025 + 943258
cold. 33069 measurement ownership moves to the 0930z sandbox
lineage; a foreign publish on this battery triggers yield per
the first-claim precedent. 11x11 empty board UNKNOWN; verdicts
NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

Takeover9 addendum (1315z long-term lane, r13 -> r14): the
0930z lane session died ~11:35Z after publishing ck27
e3638362 11:31:57Z and never returned (2h27m publish silence
to the 13:58Z pre-stake re-check, beyond the 120 min orphan
bar; no other lane staked 33069 in the window). Kit
re-bridged 232/232 git-blob-exact; engine pins unchanged and
sha256-verified (jsreplay 845856175d / third_impl 08ea958ff59c
/ k18.csv ece228430fce); k18cal TAKEOVER9 bracket PASS
13:58:25Z (gate pp1/pp2 node-exact 2,794,769 result=2 both
passes; third 3,206,199 / ttHits 1,825,665 / ttOv 66,792
clean; bracket stdout captured with a K18CAL grep filter -
node UNDICI warning boilerplate omitted at capture, raw
evidence rows in raw-k18cal-gate.txt / raw-k18cal-third.txt).
Fixed audit 38/38 PASS 0 FAIL (kit-root copy invocation via
temporary scripts/input + scripts/output symlinks, removed
after the run, script unmodified; audit-takeover9-1315z.log).
The r13-death in-flight keys 918700 + 721592 are resume-safe
cold. Runner r14 (maxpar 2, STOP_AT_WIN, budget 100000s,
setsid detached) relaunched 13:58:56Z on 918700 + 721592 cold
(legal probes 114=114 and 100=100 PASS). 33069 measurement
ownership moves to the 1315z sandbox lineage; a foreign
publish on this battery triggers yield per the first-claim
precedent. 11x11 empty board UNKNOWN; verdicts NOT consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication is
the chain owner's exclusive right.

## Takeover 10 (1515z long-term lane, 2026-12-28 15:14Z)

- Tenth takeover of this battery (1315z owner lane dead): the 1315z
  lane's last publish on this kit is ck29 bd2e3154 14:20:52Z and its
  last publish of any kind is 34848 ck31 890d8cce 14:44:40Z - no
  publish followed for ~28 min at the 15:12Z pre-stake re-check vs
  its own 4-20 min ck cadence; the 1315z sandbox session (label
  start ~13:15Z, first publish 14:00:07Z) is at ~117 min
  session-age, beyond the observed 95-105 min lifespan of the hourly
  sandbox lineage, while the 1415z lane is alive and publishing
  (26781 ck38 407df49b 14:59:10Z) - the 1315z host is gone. Early
  takeover below the 120 min orphan bar with disclosure (32518
  takeover6 / 26781 takeover6 precedent); first-claim yield
  precedent applies if the 1315z lane returns and publishes.
  In-flight 728309 (r14, launched 14:11:52Z) has no raws on main -
  resume-safe cold re-measure.
- Bridge: 252/252 kit files fetched from main (237 raw + 15 core),
  every file git-blob-sha1-exact against the main listing (0
  missing, 0 mismatch; the 237 raw SHAs re-verified with local
  sha1 over the fetched bytes); engine pins unchanged and
  sha256-verified before the bracket (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430f).
- k18cal TAKEOVER10 bracket PASS 15:12:28Z (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; bracket stdout captured
  with a filter, raw evidence rows in raw-k18cal-gate.txt /
  raw-k18cal-third.txt).
- Fixed audit 41/41 PASS 0 FAIL on the bridged state (kit-root copy
  invocation via a temporary audit_33069.py copy at kit root,
  removed after the run, script unmodified;
  audit-takeover10-1515z.log).
- Runner r15 relaunch after this stake (parallel_slice_33069.sh,
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached; 728309 +
  919450 cold first). 21 keys remain (41/62 done, 41 LOSS(2),
  WIN 0).
- 33069 measurement ownership moves to the 1515z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.
## Takeover (1700z lane, 2026-12-28)

- Orphan basis: the 1515z session ended with runner r16 dead mid-flight
  on 533073+161852 (per the published ck35 message - resume-safe cold,
  no done markers on main); last battery publish ck35 ac829789 16:20:27Z
  (55/62), no 33069 publish for ~45 min at the 17:05Z pre-stake
  re-check. Takeover without the 120-min bar per the battery's own
  recovery note 257acfa0 (the 1515z lane's disclosed takeover rule).
- Bridge: 183 files (18 core + 55 done-key raw sets {done,gate,third} +
  k18cal raws + runner-r16.log) fetched from main and verified git blob
  SHA-1 exact (183/183, full re-verify pass); legal-*/slice-* files and
  historical audit/runner/k18cal logs of dead runners left unbridged
  (immutable on main, disclosed here). Engine pins unchanged (jsreplay
  845856175d / third_impl 08ea958ff5 / k18.csv ece228430fce).
- k18cal TAKEOVER11 bracket PASS 17:06:00Z (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean). Fixed audit 55/55 PASS 0 FAIL - matches
  the ck35 published state exactly.
- Runner r17 relaunch after this stake (parallel_slice_33069.sh, maxpar
  2, STOP_AT_WIN, budget 100000s, setsid detached); 533073/161852 cold
  re-measured first; remaining 7 keys: 533073 161852 459354 375597
  62735 281525 176457.
- 33069 measurement ownership moves to the 1700z lane; a foreign publish
  on this battery triggers yield. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.
## Closure (1700z lane, 2026-12-28)

- TERMINAL CLOSURE: full-LOSS 62/62 - all 62 keys measured LOSS(2)
  with no WIN row anywhere in the battery (STOP_AT_WIN never
  triggered; no stop-first-win marker). Final key 176457 KEY_DONE
  17:37:39Z LOSS(2) @15M standard clean (gate pp1-pp4 node-exact
  2,122,024 4/4 result=2, third A/B pair-identical 2,411,274 clean
  result=2; legal 108=108 PASS). Runner r17 SLICE_END 17:37:39Z
  done=62/62 elapsed=1852s.
- Closure pipeline on this host: merge_raw full rebuild (260 gate
  rows, 124 third rows in published priority order);
  build_verdict costchild-verdict-33069.csv 62 rows, 0 gate==third
  verdict mismatches, 0 pair mismatches; fixed audit 62/62 PASS 0
  FAIL (audit-closure-1700z.log); k18cal END bracket PASS 17:41:28Z
  (gate pp1/pp2 node-exact 2,794,769 result=2, third
  3,206,199/ttHits 1,825,665/ttOv 66,792 clean).
- 33069 is a candidate full-LOSS class closure (adoption-pending;
  WIN/LOSS adjudication and class-closure adoption are the chain
  owner's exclusive right). Serves-closure {16831 32518 32892 33069
  33072}: the 4 dual keys (546969/937848/943586/945226) all measured
  LOSS(2) - no witness change for 16831/32518/32892/33072.
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.
