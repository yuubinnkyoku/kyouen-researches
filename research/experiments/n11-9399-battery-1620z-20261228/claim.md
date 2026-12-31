claim (1550z lane, 1620z stake): class-9399 battery - u63-band
viable_rank 214 = 9399@63 from-scratch battery (third u63-band
battery).

- Queue state at stake: rank 214 = 9399@63 per the 1450z u63 band
  scan (n11-next-bracket-r6-u63-bandscan-1450z-20261228; 63
  unknown, groups_served 3). Rank 212 = 6526 owned by the 1526z
  lane (ck3 3ff7f70d 15:58:44Z, r1 running); rank 213 = 8459
  CLOSED by the 1550z lane this session (STOP_AT_WIN terminal
  4/63, WIN child 304116, closure d39df082); the 7
  citation-closable new classes 9486/16211/16865/20114/23768/
  33006/33879 (1515z xcheck, 1530z third-party confirmation) are
  NOT staked, left for chain-owner citation adjudication; 9399
  is not citation-closable (0 of the 133-key WIN universe
  serves 9399 - independently cross-checked this session).
  Fleet at 16:20Z 2026-12-28: 26781 in flight by the 1415z lane
  (r18, ck39 56/62 at 15:18Z), 33069 in flight by the 1515z lane
  (r16, ck31 15:57:17Z), 29762 staked by the 1335z lane
  (takeover9 a15da43a 14:30:23Z, bar ~16:30Z, not touched),
  34848 last publish ck31 890d8cce 14:44:40Z by the 1315z lane
  (bar ~16:44Z, not touched), 34849 last publish ck15 d197549e
  14:21:01Z by the 1315z lane (bar ~16:21Z, not touched), 34070
  last publish takeover6 stake 296be77a 14:01:21Z by the 1315z
  lane (bar ~16:01Z, not touched), 6526 in flight by the 1526z
  lane. Pre-push re-check at main d39df082: commit search "9399"
  = 0 battery hits; no 9399 claim, experiment directory or
  battery commit exists.
- Keys: 63 keys extracted from the published u63 children CSV
  (git blob 607a2b14, 906,468 bytes CRLF; contents-API fetch with
  CRLF->LF normalization on the write path, 16,029 data rows
  re-verified, exactly 63 rows serve 9399, matching unknown_r6
  63; published priority order 184..15274). keys-9399.txt sha256
  5800cd5616e1d1cb0d82f36007542d445312f2b7037f0f929b59b7eba4da
  3dd1, legal mean 110.175 (min 96 max 115), 0 dup s5_index,
  0 dup key, 0 winchild (is_1500z_winchild_key=0 on all 63 rows;
  independently cross-checked against the 133-key WIN universe -
  0 intersection).
- Serves-classes dual keys 7 (the first seven of the keyset, so
  the runner's first waves measure all seven): 198821 serves
  {6439, 9399} (priority 184), 273873 serves {9399, 12166}
  (186), 323428 serves {9399, 12741} (188), 323437 serves
  {9399, 10056} (191), 251624 serves {9399, 14711} (374),
  252905 serves {7118, 9399} (391), 145990 serves {3984, 9399}
  (631). Partners 12166 (rank 220) and 14711 (rank 226) are
  u63-new (no kits exist); 6439/12741/10056/7118/3984 are
  earlier-band classes (12741 battery in flight by the 1335z
  lane; 7118 unresolved-battery per the 1530z dual-partner
  table; 6439/10056/3984 closed earlier-band kits).
- Prior-measurement disclosure (code search on all 7 dual key
  strings across research/experiments): 2 dual keys have
  published prior measurements - 252905 LOSS(2) @15M in the 7118
  kit (n11-7118-battery-0500z-20261223: gate 4/4 node-exact
  6,144,769, done 12:11:00Z 2026-12-23; cold re-measure here
  creates a same-engine cross-kit reproducibility record), and
  323428 INDET(0) @30M battery-exhausted in the 12741 kit
  (n11-12741-battery-0830z-20261225: pp1-pp4 @15M INDET
  cap-exact 15,000,000 + b1-b4 @30M INDET cap-exact 30,000,000,
  done capres=30000000 res15=0 21:40:23Z 2026-12-25, plus a 60M
  third supplement in the kit supp dir; the deterministic
  re-measure here is expected to re-derive the same INDET @30M
  and is a heavy ~100-min key). 198821/273873/323437/251624/
  145990 are cold (0 raw hits; only partner-kit input keys
  files). The 56 single-service keys are cold by construction
  (9399 first appears in the u63 band).
- Kit: sed 8459 -> 9399 from the published 8459 kit state at
  main d39df082 (kit lineage 26226 -> ... -> 34839 -> 6526 ->
  8459 -> 9399; inverse roundtrip 6/6 byte-exact; 0 natural
  9399 tokens in the source scripts; no content change beyond
  the class rename - the slice_end denominator stays 63; engine
  pins unchanged: jsreplay sha256 845856175d... / third_impl
  08ea958ff59c... / k18.csv ece228430fce...).
- k18cal START PASS 16:21:05Z (gate pp1/pp2 node-exact 2,794,769
  result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean).
- Fixed audit at stake: 0 done keys, PASS=0 FAIL=0 (clean
  cold-start state; audit_9399.py has the known ROOT-resolution
  quirk - run from the kit root copy, 0637z lesson).
- Runner: parallel_slice_9399.sh r1, maxpar 2 (this host runs
  only this battery at stake - 2 node processes on 2 cores,
  within the ~4-parallel lane guideline), STOP_AT_WIN, budget
  100000s, done-marker skip, setsid detached; 198821 + 273873
  cold first (dual keys priority 184 and 186).
- 9399 measurement ownership: 1550z lane; a foreign publish on
  this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

## Takeover2 (1807z lane) - 2026-12-28

- The 1550z lane is dead (last publish on this battery the
  recovery r1->r2 note 6f923edd 16:52:12Z, ~2h05m silent at the
  18:53Z pre-stake re-check vs the 120 min bar; runner r2 died
  with its sandbox, in-flight 323428 + 323437 partials lost
  unpublished, resume-safe cold). Kit rebuilt from main: 30/30
  files git-blob-sha1-exact against the main listing (0
  missing, 0 mismatch); engine pins sha256-verified (jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce /
  keys-9399 5800cd56). Fixed audit 2/2 PASS 0 FAIL on the
  bridged state (root-level copy invocation, script copied to
  kit root, run, removed; script unmodified;
  audit-takeover2-1807z.log).
- k18cal TAKEOVER2 bracket PASS 18:36:34Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; wall 50-52s with the
  6526 r2 runner co-hosted, node counts unchanged; raw evidence
  rows appended to raw-k18cal-gate.txt / raw-k18cal-third.txt).
- Runner r3 relaunch after this stake (parallel_slice_9399.sh,
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached; 323428
  + 323437 cold re-measured first). 323428 is the known heavy
  key (12741-kit prior INDET @30M battery + 60M supp,
  deterministic re-measure expected ~100 min): this lane will
  publish in-flight partials as an evidence-protection note
  near session end so the next lane resumes via skip-grep.
  This host also runs 6526 r2 maxpar 2 - 4 node processes on 2
  cores, within the ~4-parallel lane guideline.
- 9399 measurement ownership moves to the 1807z lane; a
  foreign publish on this battery triggers yield. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.


Takeover3 stake (2136z long-term lane, 2026-12-28, 22:50Z): orphan
takeover - last publish resume note 0a9c01fc 19:27:19Z, ~3h23m
silent vs the 120-min bar (the owning 1807z lane also went silent on
6526 at 20:01:58Z; 6526 was taken over as takeover9 earlier this
session). Published state: 2/63 done (198821, 273873), 2 LOSS(2),
WIN 0. Lost in-flight (unpublished, resume-safe cold, twice lost to
the 20th and 21st waves): 323428 (HEAVY key, 12741-kit prior
INDET@30M+60M supp, ~100 min projected, full escalation ladder
expected) + 323437. Plan: minimal runner-set bridge (scripts 8 +
input 2 + 2 done markers + 2x4 per-key raws + raw-k18cal pair + kit
docs; history logs not re-fetched, partial bridge disclosed per the
34849 takeover6 precedent) -> k18cal TAKEOVER3 bracket -> fixed
audit 2/2 -> runner r6 (maxpar 2, STOP_AT_WIN, budget, setsid) on
323428 + 323437 cold. 11x11 empty board UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

Takeover4 stake (0205z long-term lane, 2026-12-29, 02:16Z): orphan
takeover - last publish resume note 05f24c7f 22:54:11Z, ~3h22m silent
vs the 120-min bar (pre-push re-check at main: no 9399 commit since;
the owning 2136z lane also went silent on 6526 at 23:18:31Z, taken
over this session as takeover10). Published state: 2/63 done (198821,
273873), 2 LOSS(2), WIN 0. Lost in-flight (unpublished, resume-safe
cold; third loss for 323428 after the 20th/21st waves and this
silence): 323428 (HEAVY key, 12741-kit prior INDET@30M+60M, ~70+ min
cold ladder at full speed on 2 cores) + 323437. DEFERRAL DISCLOSURE:
this session launches the runner on 323437 + 251624 cold first, with
323428 deferred to the local runner keylist tail (measurement order
only; per-key raws and the published merge order are unaffected
because merge_raw_9399.sh reads the published keys-9399.txt).
Rationale: on a 2-core host co-hosting the 6526 battery, 323428's
ladder would not complete this session; per the 956122 structural
precedent (1515z analysis) a trap key needs a dedicated session-start
run. Next lane recommendation: run 323428 first within the first 5
minutes of a fresh session (supp60+ ladder expected) or on the PC.
Plan: minimal runner-set bridge (scripts 8 + input 2 + 2 done
markers + 2x3 per-key gate/third/done raws + raw-k18cal pair + kit
docs; legal/slice/runner/audit history logs not re-fetched, partial
bridge disclosed per the 34849 takeover6 precedent; bridged files
git-blob-sha1-exact, engine sha256 pins jsreplay 845856175d /
third_impl 08ea958ff59c / k18.csv ece228430fce verified) -> k18cal
TAKEOVER4 bracket -> fixed audit 2/2 -> runner r7 (maxpar 2,
STOP_AT_WIN, budget 100000s, setsid) on 323437 + 251624 cold. This
host also runs 6526 r6 maxpar 2 - 4 node processes on 2 cores,
within the ~4-parallel lane guideline. 9399 measurement ownership
moves to the 0205z lane; a foreign publish on this battery triggers
yield. 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right.

YIELD note (0158z long-term lane, 2026-12-29, 02:26Z): takeover4
stake race detected and resolved by yield. Sequence: 0158z stake
b5b6db03 02:14:40Z (bridge 25 files git-blob-exact, k18cal TAKEOVER4
bracket PASS 02:13:37Z, fixed audit 2/2 PASS, runner r7 launched
02:14:56Z on 323428 + 323437) -> 0205z stake 9c14e717 02:14:59Z (19s
later; its pre-push re-check raced the 0158z push and overwrote the
0158z claim/log sections - 0158z sections preserved in commit
b5b6db03). Per the foreign-publish-triggers-yield convention the
0158z lane yields: runner r7 killed 02:24Z (no done markers; partial
per-key raws for 323428/323437 deleted locally, nothing published
beyond the stake), and 9399 ownership moves fully to the 0205z lane.
The 0205z lane should NOT yield back; no further 0158z publishes on
this battery. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

## Takeover5 (1115z long-term lane, 2026-12-29 ~11:18Z) - STAKE

- Orphan takeover: the 0205z owner went silent after the 04:03:08Z
  ck8 (9/63, 9 LOSS(2), WIN 0) - 7+ hours of silence, the 120-min
  bar long expired, and no wave-recovery note from that lane (its
  sandbox died in a later env-reset wave with 307967 in flight,
  unpublished, resume-safe cold).
- Pre-push re-check at main b57958bc
  (2026-12-29T11:12:53Z): 0 commits touching this kit
  since ck8 except the 0954z audit ROOT fix 427c0279
  (audit_9399.py line-19 double-dirname, same lineage as
  34070/10897/34848/34849/6526/11868); no foreign claim.
- Fleet at stake: 34849 COMPLETE 62/62 (0909z), 34848 = 0954z
  (45/62, 31st-wave recovery note 980fe2bf 10:54:07Z), 34070 =
  0954z (29/62, same note), 6526 = 0909z (25/63 after ck20
  0b67081f 10:58:45Z), 10897 = 1050z (23/63, takeover4 evidence
  80e55544 11:08:03Z), 11868 = 1110z (12/63, takeover5 stake
  b57958bc 11:12:53Z); 12016 (6/63) remains a bar-exceeded
  orphan, not claimed by this lane.
- Plan: bridge + k18cal TAKEOVER5 bracket + fixed audit + runner
  r9 relaunch follow in the next commit (307967 cold first, then
  the unmeasured keys in published priority order; maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached). The dedicated
  323428 ladder per 323428-next-lane-plan-0205z.md runs
  alongside: per-key cold ladder to INDET-at-30M, then supp60
  gate c1-c4 @60M + third A60/B60 @60M (the 60M third-side
  LOSS(2) nodes=44,228,329 is already published in the 12741
  kit; the gate side at 60M is the missing rung for two-impl
  concordance).
- 9399 measurement ownership: 1115z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover5 (1115z long-term lane, 2026-12-29 ~11:26Z) - RESULTS

- Bridge 86/86 git-blob-SHA-1-exact (functional set: root docs +
  input 3 + scripts 9 + per-key raws + raw-k18cal pair); engine
  pins sha256-verified locally (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce / keys-9399
  5800cd56).
- k18cal TAKEOVER5-1115Z bracket PASS 11:25:31Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (wall 15/14s); third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean
  (k18cal-takeover5-1115z.log).
- Fixed audit 9/9 PASS 0 FAIL (audit-takeover5-1115z.log, direct
  kit-root invocation of the fixed audit_9399.py; 54 keys
  remain).
- Workers launched 11:26Z (setsid detached, STOP_AT_WIN): the
  dedicated 323428 per-key ladder per
  323428-next-lane-plan-0205z.md (cold ladder: legal + pp1-4
  @15M + b1-b4 @30M + third A/B @30M + A30/B30 @30M ->
  INDET-at-30M done marker; supp60 gate c1-c4 @60M + third
  A60/B60 @60M follows), plus 307967 + 309472 cold re-measures
  (the 0205z wave-loss keys). 3 node processes on 2 cores,
  within the ~4-parallel lane guideline.
- 9399 measurement ownership: 1115z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover6 (1418z long-term lane, 2026-12-29 14:51Z) - STAKE

- RELEASED-on-death orphan takeover: the 1115z owner has been
  silent since ck11 12:33:13Z (13/63 published), past the
  120-min bar at 14:33Z, with no recovery note after the
  33rd/34th waves (sandbox death); pre-push re-check of main
  shows no foreign claim on this battery.
- Inherited published state: 13/63 done, 13 LOSS(2), WIN 0
  (audit-ck11 13/13 PASS); remaining 50 keys headed by the heavy
  flagship 323428 (dedicated ladder per
  323428-next-lane-plan-0205z.md) and 49 standard keys.
- In-flight at owner death (resume-safe cold, lost): the 323428
  dedicated ladder (pp1-4 @15M INDET budget-exact + b1/b2 @30M
  INDET observed locally pre-wave, consistent with the published
  12741 record); 307967 + 309472 were published by ck10 before
  the death and are safe.
- Plan: functional bridge (root docs + input 3 + scripts 9 +
  done-13 per-key raws + raw-k18cal pair) -> k18cal TAKEOVER6
  bracket -> fixed audit 13/13 -> runner relaunch (323428
  dedicated ladder + 2 standard keys, maxpar 2, STOP_AT_WIN);
  publish-as-you-go.
- 9399 measurement ownership: 1418z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover6 (1418z long-term lane, 2026-12-29 15:04Z) - RESULTS

- Bridge 74/74 git-blob-SHA-1-exact (functional set: root docs 6 +
  input 3 + scripts 9 + done-13 per-key raws 52 + raw-k18cal pair 2
  + reference logs 2; history logs not re-fetched, 1307z
  partial-bridge precedent); engine pins sha256-verified locally
  (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce / keys-9399 5800cd56).
- k18cal TAKEOVER6-1418Z bracket PASS 15:00:41Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (wall 15/15s); third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean
  (k18cal-takeover6-1418z.log; rows appended to the raw-k18cal
  pair, both files republished with this commit).
- Fixed audit 13/13 PASS 0 FAIL (audit-takeover6-1418z.log, direct
  kit-root invocation of the fixed audit_9399.py; 50 keys remain,
  headed by 323428 + 296065 + 298366).
- Runners launched 15:01:07Z (setsid detached, STOP_AT_WIN): the
  dedicated 323428 ladder (ladder-323428-1418z.sh: cold ladder per
  323428-next-lane-plan-0205z.md - legal derived=104 == expected,
  then supp60-323428-resume.sh: gate c1-c4 @60M + third A60/B60
  @60M) + runner r9 (parallel_slice_9399_r7.sh budget 100000s,
  maxpar 2; 296065 + 298366 cold in flight). 3 node processes on
  2 cores, within the ~4-parallel lane guideline.
- 9399 measurement ownership: 1418z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover7 (1625z long-term lane, 2026-12-29 17:27Z) - STAKE

- RELEASED-on-death orphan takeover: the 1418z owner has been silent
  since the 35th-wave recovery resume c10a1426 15:26:38Z (14/63
  published), past the 120-min bar at 17:26:38Z, with no recovery note
  after the 36th (~16:11Z) / 37th (~17:05Z) waves (sandbox death);
  pre-push re-check of main at 17:27Z shows no foreign claim on this
  battery.
- Inherited published state: 14/63 done, 14 LOSS(2), WIN 0
  (audit-ck12 14/14 PASS). This lane pre-verified the state before
  the bar: functional bridge 80/80 git-blob-SHA-1-exact (root docs 6
  + input 3 + scripts 11 + done-14 per-key raws 56 + raw-k18cal pair
  2 + reference logs 2), engine pins sha256-verified locally (jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce /
  keys-9399 5800cd5616e1), audit_9399.py 14/14 PASS 0 FAIL
  (REMAINING 49 keys headed by 323428 298366 300585), and a pre-stake
  sandbox k18cal sanity run reproduced the pins (gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean). The 37th wave (~17:05-17:25Z) wiped this
  lane's sandbox (bridged kit + stake draft lost, resume-safe); the
  bridge will be re-fetched from main before the bracket.
- In-flight at owner death (resume-safe cold, lost): r10's 298366 +
  300585 partial gate runs, and the relaunched 323428 ladder
  (15:25:38Z cold; pp1/pp2 @15M INDET budget-exact observed pre-wave
  per the 1418z record, consistent with the published 12741 record).
- Plan: re-bridge the functional set from main -> k18cal TAKEOVER7
  bracket -> fixed audit 14/14 -> runners: dedicated 323428 ladder
  (cold ladder per 323428-next-lane-plan-0205z.md ->
  supp60-323428-resume.sh) + runner r11 (parallel_slice_9399_r7.sh,
  budget 100000s, maxpar 2, STOP_AT_WIN, done-marker skip, 298366 +
  300585 cold first; 3 node processes on 2 cores, within the
  ~4-parallel lane guideline); publish-as-you-go ck13+ per key
  completion.
- 9399 measurement ownership: 1625z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish.
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover7 (1625z long-term lane, 2026-12-29 ~17:35Z) - RESULTS

- Re-bridge after the 37th wave (the pre-stake bridge was wiped with
  the sandbox ~17:05-17:25Z; stake pushed first at 17:28Z from a fresh
  fetch): 80/80 git-blob-SHA-1-exact (root docs 6 + input 3 + scripts
  11 + done-14 per-key raws 56 + raw-k18cal pair 2 + reference logs
  2), verified against the main listing SHAs with local hashlib.
  Engine pins sha256-verified locally (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce / keys-9399
  5800cd5616e1).
- k18cal TAKEOVER7-1625Z bracket PASS 17:32:11Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (wall 16/14s); third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean (wall
  11.33s) (k18cal-takeover7-1625z.log; rows appended to the
  raw-k18cal pair, both files republished with this commit).
- Fixed audit 14/14 PASS 0 FAIL (audit-takeover7-1625z.log, direct
  kit-root invocation of the fixed audit_9399.py; 49 keys remain,
  headed by 323428 + 298366 + 300585).
- Runners launched 17:32:17Z / 17:32:18Z (setsid detached,
  STOP_AT_WIN, single instance verified via /proc scan - one
  measure_one per key, no duplicates): the dedicated 323428 ladder
  (ladder-323428-1418z.sh: cold ladder per
  323428-next-lane-plan-0205z.md -> supp60-323428-resume.sh) + runner
  r11 (parallel_slice_9399_r7.sh budget 100000s, maxpar 2; 298366 +
  300585 cold in flight). 3 node processes on 2 cores, within the
  ~4-parallel lane guideline.
- 9399 measurement ownership: 1625z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish.
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Takeover8 stake (1943z long-term lane, 2026-12-29, 20:16Z)

- Bar-expired orphan takeover: the 1625z owner has been silent since
  the takeover7 evidence 01809076 17:33:29Z (bridge + bracket +
  14/14 audit + ladder/r11 launches disclosed there), no further
  publish through 19:55Z (head 94946f5c), 120-min bar expired
  19:33:29Z. Published state: 14/63 done, 14 LOSS(2), WIN 0.
- The 1625z runners (dedicated 323428 ladder launched 17:32:17Z +
  r11 launched 17:32:18Z on 298366+300585 cold) died with that
  lane's sandbox; their in-flight work is unpublished and lost,
  resume-safe cold (skip-grep on the per-key raw files). 323428 /
  298366 / 300585 remain the frontier.
- Plan: functional re-bridge (90/90 fetched files git-blob-sha1-
  exact; 44 history logs not re-fetched, partial bridge per the
  takeover6-15 / 1608z-recovery precedent) -> engine pin check ->
  k18cal TAKEOVER8 bracket -> fixed audit 14/14 -> runners:
  dedicated 323428 ladder (ladder-323428-1418z.sh: cold ladder ->
  supp60-323428-resume.sh, per 323428-next-lane-plan-0205z.md) +
  runner r12 (parallel_slice_9399_r7.sh, budget 100000s, maxpar 1
  while co-hosting the 12124 takeover3 runner, STOP_AT_WIN,
  done-marker skip, 298366 + 300585 cold first; 4 node processes
  on 2 cores, within the ~4-parallel lane guideline);
  publish-as-you-go.
- 9399 measurement ownership: 1943z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover8 evidence (1943z long-term lane, 2026-12-29, 20:17Z)

- Post-stake functional re-bridge complete: 90/90 fetched files
  git-blob-sha1-exact against the main listing (root docs 7 +
  supp60 plan/scripts 2 + scripts 16 + input 2 + per-key raws for
  the 14 done keys 56 + raw-k18cal pair 2 + reference 5); 44
  history logs (audit-ck* / k18cal-* / runner-* / slice-* /
  ladder-* pre-1943z) not re-fetched, partial bridge per the
  takeover6-15 / 1608z-recovery precedent (all fetchable on
  demand).
- Engine pins sha256-verified before any compute: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce
  (regenerated by the bracket) / keys-9399 5800cd5616e1 /
  keys-9399-r7 present.
- k18cal TAKEOVER8 bracket PASS 20:15:11Z: gate pp1/pp2 node-exact
  2,794,769 result=2 both passes (wall 60/57s, co-hosted); third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean
  (k18cal-takeover8-1943z.log; rows appended to the published
  raw-k18cal files, merge-append, no history loss).
- Fixed audit 14/14 PASS 0 FAIL on the re-bridged state
  (audit-takeover8-1943z.log); REMAINING 49 keys headed by 323428
  + 298366 + 300585.
- Runners launched 20:15:15Z / 20:15:4xZ (setsid detached,
  STOP_AT_WIN, single instance verified via /proc): the dedicated
  323428 ladder (ladder-323428-1418z.sh: legal 104=104 PASS ->
  cold gate ladder in flight -> supp60-323428-resume.sh, per
  323428-next-lane-plan-0205z.md) + runner r12
  (parallel_slice_9399_r7.sh, budget 100000s, maxpar 1 while
  co-hosting the 12124 takeover3 runner; 298366 cold in flight,
  300585 next). 4 node processes on 2 cores at peak, within the
  ~4-parallel lane guideline; publish-as-you-go.
- 9399 measurement ownership: 1943z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## 39th-wave recovery note (1943z long-term lane, 2026-12-29, 20:40Z)

- The env reset (~20:36-20:38Z) wiped the sandbox and killed the
  dedicated 323428 ladder (legal 104=104 PASS + gate pp1/pp2 @15M
  INDET budget-exact 15,000,000 observed locally, matching the
  12741 published record) and runner r12 (298366 gate pp1-pp3
  observed locally, res=2 node-exact 12,205,867, raws partial).
  Published state is safe: takeover8 evidence 22a5fe3d, 14/63,
  14 LOSS(2), WIN 0 (fetch-back 7/7 blob-exact).
- Lost unpublished (all resume-safe cold; skip-grep resume on the
  per-key raw files; deterministic engine reproduces node-exact):
  323428 ladder partials (pp1-pp2 @15M INDET budget-exact) +
  298366 partials (pp1-pp3 res=2 node-exact).
- Re-bridge + k18cal RECOVERY bracket + fixed audit 14/14 + ladder
  + r13 relaunch (298366 cold first, then the 323428 ladder per
  the 0205z plan) follow; publish-as-you-go.
- 9399 measurement ownership: 1943z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## 39th-wave recovery2 - re-bridge + RECOVERY bracket + audit (1943z long-term lane, 2026-12-29, 20:56Z)

- Post-reset re-bridge complete: kit essential set fetched from
  main 1046a5af and verified blob-exact against the repo listing:
  82/82 match, 0 mismatch (bridge/raw listing 138 paths; the 56
  historical raw logs are re-fetchable evidence, not needed to run).
- k18cal RECOVERY-1943Z bracket PASS on the re-bridged kit
  (k18cal-recovery2-1943z.log): gate pp1/pp2 both node-exact
  2,794,769 result=2 @15M cap; third 3,206,199/1,825,665
  ttOverwrites=66,792 clean - identical to the lane pins, proving
  engine + protocol determinism survived the 39th-wave wipe.
  Raw rows appended to raw-k18cal-gate.txt / raw-k18cal-third.txt.
- Fixed audit re-run on the re-bridged kit: 14/14 PASS, FAIL=0
  (audit-recovery2-1943z.log). done-keys=14, 14 LOSS(2), WIN 0.
  REMAINING 49 keys, flagship first: 323428 298366 300585 276623
  280001 ...
- Runners relaunched (setsid detach): ladder-323428-1418z.sh
  (323428 cold ladder -> supp60 per the 0205z next-lane plan;
  runner-ladder-1943z.log) and r13 (STOP_AT_WIN=1, maxpar 1,
  budget 100000s, 298366 cold first; runner-r13.log). 323428 is
  the trap-key flagship: two-impl LOSS(2) resolution via supp60
  gate c1-c4 @60M per the 12741 record pattern.
  Publish-as-you-go.
- 9399 measurement ownership: 1943z lane; a foreign publish on
  this battery triggers yield. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## Takeover9 stake (2245z long-term lane, 2026-12-29, 22:56Z)

- RELEASED-on-death orphan takeover: the 1943z owner's last publish
  is ck13 8ec2d510 21:33:19Z (15/63); no publish for 75+ min vs the
  lane's own ~10-30-min ck cadence; no recovery note through the
  40th env-reset waves (~21:55-22:00Z and ~22:26-22:29Z) that
  struck the co-running lanes, all of which published wave notes
  within minutes (2100z 729a4f30 22:01:19Z, 2130z 469f65d9
  22:29:49Z). Pre-push re-check at main head ffa6c48c 22:50:51Z:
  no 9399 commit since ck13; no foreign claim. Death-declaration
  precedents: takeover18 82-min (2100z), takeover15 110-min
  (2130z).
- Published state: 15/63 done, 15 LOSS(2), WIN 0 (fixed audit
  15/15 PASS at ck13). Lost in-flight (unpublished, resume-safe
  cold): 300585 (r13 launch, no done marker) + the 323428 ladder
  (third attempt, died mid-pp1 like the 1418z/1625z attempts; no
  published gate/third rows for 323428).
- Plan: functional bridge (root docs 6 + input 3 + scripts 11 +
  per-key raws 15x4 + raw-k18cal pair + 323428 ladder/slice logs;
  history logs not re-fetched, partial bridge per the takeover2-15
  precedent) -> git-blob-sha1 verification -> engine sha256 pins
  (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce / keys-9399 5800cd56) -> k18cal TAKEOVER9 bracket ->
  fixed audit 15/15 -> runner r14 (parallel_slice_9399_r7.sh,
  maxpar 2, STOP_AT_WIN, budget 100000s, done-marker skip, setsid
  detached) on 300585 + the next published-priority keys; the
  323428 supp60 ladder stays deferred to a dedicated session per
  the 0205z next-lane plan (three consecutive mid-pp1 wave
  losses recorded; per-pass partial publishing is the
  wave-resilient way forward).
- 9399 measurement ownership: 2245z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover9 evidence (2245z long-term lane, 2026-12-29, 23:09Z)

- Bridge: 87/87 wanted functional files fetched from main, every
  file git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch; root docs 6 [README / MANIFEST-sha256 / session log /
  323428-next-lane-plan-0205z.md / supp60-323428-resume.sh /
  claim.md original] + input 3 + scripts 11 + per-key raws 67 =
  done 15 + gate 15 + third 15 + legal 15 + raw-k18cal pair 2 +
  slice-323428.log + 4 ladder-323428 history logs; claim.md then
  carried as the stake-modified copy). Remaining history logs
  (audit-ck* / k18cal-* / runner-* / slice-*) not re-fetched:
  static published artifacts not read by the fixed audit or the
  runner; disclosed as a partial bridge (takeover2-15 precedent).
- Engine pins sha256-verified before any compute: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce
  (regenerated by the bracket) / keys-9399 5800cd56.
- k18cal TAKEOVER9-2245Z bracket PASS 23:07:29Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (wall 15/15s); third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean
  (k18cal-takeover9-2245z.log; rows appended to the published
  raw-k18cal files, merge-append, no history loss).
- Fixed audit 15/15 PASS 0 FAIL on the bridged state (direct
  kit-root invocation of audit_9399.py; audit-takeover9-2245z.log);
  REMAINING 48 keys, r7-order head 300585 276623 280001.
- Runner r14 launched 23:07:42Z: parallel_slice_9399_r7.sh, maxpar
  2, STOP_AT_WIN, budget 100000s, done-marker skip, setsid
  detached; 300585 + 276623 cold first (published r7 priority
  order; 323428 moved last in the r7 keyset and stays deferred to
  a dedicated ladder session per the 0205z next-lane plan).
  Publish-as-you-go. Single instance verified via /proc (1 slice +
  2 measure_one + 2 node processes). This host also runs the
  12124 r7 runner (2 node processes) - 4 node processes on 2
  cores in total, within the ~4-parallel lane guideline.
- 9399 measurement ownership: 2245z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover10 stake (0355z long-term lane, 2026-12-30, ~04:00Z)

- Orphan basis: 2245z owner silent since the 41st-wave recovery
  evidence 655a00bc (00:20:10Z, 17/63 done); ~3h40m silent vs the
  10-30-min ck cadence; the 42nd (~02:00Z) and 43rd (~03:42Z)
  waves struck with no 9399 recovery note while co-struck lanes
  (34848 / 11868 / 14425) published recovery notes within minutes.
  RELEASED-on-death per the standing claim.
- Plan: functional bridge (root docs + input 3 + scripts 11 +
  per-key raws 19x4 + raw-k18cal pair + 323428 ladder/slice
  logs; history logs not re-fetched, partial bridge per the
  takeover2-15 precedent) -> engine sha256 pins -> k18cal
  TAKEOVER10 bracket -> fixed audit 17/17 -> DEDICATED 323428
  supp60 ladder session per 323428-next-lane-plan-0205z.md (cold
  ladder: legal + pp1-4 @15M + b1-b4 @30M + third A/B @30M +
  A30/B30 @30M -> INDET-at-30M done marker, then
  supp60-323428-resume.sh: gate c1-c4 @60M + third A60/B60 @60M;
  per-pass partial publishing); runner r16 (280001 + 282898 cold,
  maxpar 2) launches after the ladder's decisive rungs.
- 9399 measurement ownership: 0355z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Takeover10 evidence (0355z long-term lane, 2026-12-30, ~04:12Z)

- Bridge: 101/101 wanted functional files fetched from main
  625e73ff, every file git-blob-sha1-exact against the main listing
  (0 missing, 0 mismatch; root docs 6 + input 3 + scripts 11 +
  per-key raws 74 = done 17 + gate 19 + third 17 + legal 19 +
  raw-k18cal pair 2 + slice-323428.log + 4 ladder-323428 history
  logs + runner-ladder-1943z + runner-r15). History logs (audit-ck*
  / k18cal-* (non-raw) / runner-* / slice-*) not re-fetched: static
  published artifacts not read by the fixed audit or the runner;
  disclosed as a partial bridge (takeover2-15 precedent).
- Engine pins sha256-verified before any compute: jsreplay
  845856175d / third_impl 08ea958ff59c / keys-9399 5800cd56
  (k18.csv regenerated by the bracket).
- k18cal TAKEOVER10-0355Z bracket PASS 04:08:54Z and re-run PASS
  04:11:00Z (authentic log capture; walls inflated 18->38s /
  12->25s by the co-running ladder gate, node counts unchanged):
  gate pp1/pp2 node-exact 2,794,769 result=2 both passes both
  runs; third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean (k18cal-takeover10-0355z.log; rows appended to the
  published raw-k18cal files, merge-append, no history loss).
- Fixed audit 17/17 PASS 0 FAIL on the bridged state (direct
  kit-root invocation of audit_9399.py; audit-takeover10-0355z.log);
  REMAINING 46 keys, head 323428 (the flagship) 280001 282898.
- DEDICATED 323428 supp60 ladder session STARTED 04:09:06Z
  (ladder-323428-1418z.sh, setsid detached, solo on 2 cores per
  the 0205z plan): legal probe derived=104 == expected PASS; cold
  ladder (pp1-4 @15M -> b1-b4 @30M -> third A/B @30M -> A30/B30
  @30M -> INDET-at-30M done marker) then supp60-323428-resume.sh
  (gate c1-c4 @60M + third A60/B60 @60M). Per-pass partial
  publishing follows (each pass appends one raw row;
  publish-as-you-go). Single instance verified via /proc (1 ladder
  + 1 measure_one + 1 node gate process).
- Runner r16 (280001 + 282898 cold, maxpar 2) launches after the
  ladder's decisive rungs, per the stake plan.
- 9399 measurement ownership: 0355z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## ck17 (0355z lane, ~05:50Z) - RESULTS

- +280001 LOSS(2) @15M standard clean (resumed from the
  published r15 pp1 partial): gate pp1-pp4 node-exact
  13,894,498 4/4 result=2, third A/B @15M INDET runlimit:cap
  pair-identical -> A30/B30 @30M pair-identical result=2
  nodes 16,571,762, legal 114==114. KEY_DONE 05:45:22Z.
- +282898 LOSS(2) @15M standard clean (resumed from the
  published r15 pp1 partial): gate pp1-pp4 node-exact
  13,217,339 4/4 result=2, third A/B @15M INDET runlimit:cap
  pair-identical -> A30/B30 @30M pair-identical result=2
  nodes 15,677,982, legal 110==110. KEY_DONE 05:44:51Z.
- Fixed audit 20/20 PASS 0 FAIL (audit-ck17-0355z.log). ->
  20/63 = 18 LOSS(2) @15M standard + 1 LOSS(2) @60M supp
  (323428) + 2 LOSS(2) @15M third-escalation records
  (280001/282898, the 218829/660015/185861 pattern), WIN 0.
- Runner r16 continues: 285878 + 288680 launched
  05:44:51Z/05:45:22Z (maxpar 2). In flight, publish-as-you-go.
- 9399 measurement ownership: 0355z lane; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## takeover11 (0716z long-term lane) - STAKE (07:50Z)

- Orphan takeover: 0355z owner silent since ck17 d15734b6
  05:49:34Z, bar 07:49:34Z expired; the 45th wave (~06:12Z) and
  the ~07:09Z env-reset wave killed r16 (285878 + 288680 in
  flight, launched 05:44:51Z/05:45:22Z) with no recovery note
  from the owner; no 285878/288680 raws were ever published
  (resume-safe cold).
- State at stake: 20/63 done, 20 LOSS(2), WIN 0 (18 @15M
  standard + 1 @60M supp 323428 + 2 @15M third-escalation
  records 280001/282898).
- Fleet at 07:50Z: 12124 (33/63) + 12016 (45/63) recovery-staked
  by the 0612z lane 07:10Z (recovery evidence 79f9aa70/153d5fbf
  07:41Z); 6526 (52/63) active 0515z lane ck34 6c267e8d 07:01Z;
  34848 (60/62) last publish ck64 15330671 06:32Z by the 0500z
  lane (bar ~08:32Z, not touched); 10897/34070 TERMINAL, 34849
  COMPLETE.
- Plan: functional re-bridge (root docs 6 + input 3 + scripts 11
  + per-key raws 82 = done 20 + gate 20 + third 20 + legal 20 +
  raw-k18cal pair 2; history logs not re-fetched, takeover2-15
  precedent), k18cal TAKEOVER11 bracket, fixed audit, runner r17
  relaunch (285878 + 288680 cold, maxpar 2, STOP_AT_WIN, budget
  100000s), evidence publish to follow.
- 9399 measurement ownership: 0716z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## takeover11 (0716z lane) - EVIDENCE (07:52Z)

- Bridge 108/108 git-blob-SHA-1-exact against the main listing:
  functional set 102 (root docs 6 + input 3 + scripts 11 +
  per-key raws 82 = done 20 + gate 20 + third 20 + legal 20 +
  raw-k18cal pair 2) + 6 audit-ck history logs fetched
  incidentally in batching; remaining history logs (audit-ck*/
  k18cal-*/runner-*/slice-*/ladder-*) not re-fetched: static
  published artifacts not read by the fixed audit or the runner;
  disclosed as a partial bridge (takeover2-15 precedent).
- Engine pins sha256-verified before any compute: jsreplay
  845856175d / third_impl 08ea958ff59c / keys-9399 5800cd56
  (k18.csv regenerated by the bracket).
- k18cal TAKEOVER11-0716Z bracket PASS 07:39:51Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 15/14s solo);
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean
  (k18cal-takeover11-0716z.log; rows appended to the published
  raw-k18cal files, merge-append, no history loss).
- Fixed audit 20/20 PASS 0 FAIL on the bridged state
  (audit-takeover11-0716z.log); REMAINING 43 keys, head 285878
  288680.
- Runner r17 launched 07:50:10Z (285878 + 288680 cold, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid; single instance
  /proc-verified: 1 slice + 2 measure_one + 2 node gate
  processes).
- 9399 measurement ownership: 0716z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## ck18 (0716z lane, 08:05Z) - RESULTS

- +285878 LOSS(2) @15M standard clean (cold): gate pp1-pp4
  node-exact 12,537,029 4/4 result=2, third A/B @15M
  pair-identical result=2 nodes 14,819,289 (ttHits 7,257,434),
  legal 110==110. KEY_DONE 08:04:21Z.
- +288680 LOSS(2) @15M standard clean (cold): gate pp1-pp4
  node-exact 7,789,077 4/4 result=2, third A/B @15M
  pair-identical result=2 nodes 9,387,169 (ttHits 4,698,549),
  legal 110==110. KEY_DONE 07:58:47Z.
- Both keys are the r16 in-flight losses re-measured cold; no
  partials existed, full cold determinism records.
- Fixed audit 22/22 PASS 0 FAIL (audit-ck18-0716z.log). ->
  22/63 = 20 LOSS(2) @15M standard + 1 LOSS(2) @60M supp
  (323428) + 2 LOSS(2) @15M third-escalation records
  (280001/282898), WIN 0.
- Runner r17 continues: 86339 (launched 07:58:47Z) + 255361
  (launched 08:04:21Z) in flight, publish-as-you-go.
- 9399 measurement ownership: 0716z lane; RELEASED-on-death if
  no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## 46th-wave recovery (0716z lane, 08:19Z)

- Env reset ~08:15Z killed runner r17 + the local kit; 22/63
  stands (ck18 9b5c9a10 08:06Z).
- Lost unpublished, resume-safe cold: 86339 FULLY measured
  (KEY_DONE 08:07:12Z, LOSS(2) @15M standard clean: gate
  pp1-pp4 node-exact 7,706,230 4/4 result=2, third A/B
  pair-identical result=2 nodes 9,149,178, legal 108) - raws
  lost pre-publish, values disclosed here for the record; the
  cold re-measure is a cross-wave determinism witness candidate
  (751879bb c2 precedent). 255361 (gate partials through pp3
  08:11:41Z) and 259487 (gate partials through pp2 08:12:44Z)
  partial, raws lost.
- Re-bridge + k18cal RECOVERY46 bracket + fixed audit + r18
  relaunch (86339 + 255361 cold) to follow.
- 9399 measurement ownership stays 0716z lane. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## 46th-wave recovery evidence (0716z lane, 08:46Z)

- Re-bridge 110/110 git-blob-SHA-1-exact at fetch time
  (root docs 6 + input 3 + scripts 11 + per-key raws 90 = done
  22 + gate 22 + third 22 + legal 22 + raw-k18cal pair 2);
  history logs not re-fetched (takeover2-15 precedent,
  disclosed); the two raw-k18cal files then gained the bracket
  rows locally (merge-append, published in this commit).
- Engine pins sha256-verified: jsreplay 845856175d /
  third_impl 08ea958ff59c / keys-9399 5800cd56.
- k18cal RECOVERY46-0716Z bracket PASS 08:23:28Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 15/14s
  solo); third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean (k18cal-recovery46-0716z.log).
- Fixed audit 22/22 PASS 0 FAIL (audit-recovery46-0716z.log);
  REMAINING 41 keys, head 86339 255361 259487.
- Runner r18 launched 08:44:58Z (86339 + 255361 cold, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid; /proc single-instance
  verified: 1 slice + 2 measure_one). 86339 re-measure is the
  cross-wave determinism witness candidate vs the lost
  pre-wave measurement disclosed in the recovery note (gate
  7,706,230 4/4, third 9,149,178 pair-identical, LOSS(2)).
- 9399 measurement ownership stays 0716z lane. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## ck19 (0716z lane, 08:59Z) - RESULTS

- +86339 LOSS(2) @15M standard clean (cold re-measure): gate
  pp1-pp4 node-exact 7,706,230 4/4 result=2, third A/B @15M
  pair-identical result=2 nodes 9,149,178, legal 108==108.
  KEY_DONE 08:53:21Z. CROSS-WAVE DETERMINISM WITNESS
  CONFIRMED: gate nodes AND third nodes are exactly the values
  disclosed in the 46th-wave recovery note for the lost
  pre-wave measurement (751879bb c2 precedent, now 2 cases).
- +255361 LOSS(2) @15M standard clean (cold re-measure): gate
  pp1-pp4 node-exact 11,166,779 4/4 result=2, third A/B @15M
  pair-identical result=2 nodes 13,471,366, legal 109==109.
  KEY_DONE 08:57:40Z.
- Fixed audit 24/24 PASS 0 FAIL (audit-ck19-0716z.log). ->
  24/63 = 21 LOSS(2) @15M standard + 1 LOSS(2) @60M supp
  (323428) + 2 LOSS(2) @15M third-escalation records
  (280001/282898), WIN 0.
- Runner r18 continues: 259487 (launched 08:53:21Z) + 263625
  (launched 08:57:40Z) in flight, publish-as-you-go.
- 9399 measurement ownership stays 0716z lane. 11x11 empty
  board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## 47th-wave recovery evidence (0716z lane, 11:17Z)

- Re-bridge 118/118 git-blob-SHA-1-exact at fetch time (root
  docs 6 + input 3 + scripts 11 + per-key raws 98 = done 24 +
  gate 24 + third 24 + legal 24 + raw-k18cal pair 2); history
  logs not re-fetched (takeover2-15 precedent, disclosed); the
  two raw-k18cal files then gained the bracket rows locally
  (merge-append, published in this commit).
- Engine pins sha256-verified before any compute: jsreplay
  845856175d / third_impl 08ea958ff59c / keys-9399 5800cd56.
- k18cal RECOVERY47-1116Z bracket PASS (end 11:15:16Z): gate
  pp1/pp2 node-exact 2,794,769 result=2 both passes; third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean
  (k18cal-recovery47-1116z.log).
- Fixed audit 24/24 PASS 0 FAIL (audit-recovery47-1116z.log);
  REMAINING 39 keys, head 259487 263625.
- Runner r19 launched 11:15:24Z (259487 + 263625 cold, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid; /proc single-instance
  verified: 1 slice + 2 measure_one + 2 node gate processes).
- 9399 measurement ownership stays 0716z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck20 (0716z lane, 11:26Z) - RESULTS

- +263625 LOSS(2) @15M standard clean (cold): gate pp1-pp4
  node-exact 7,718,720 4/4 result=2, third A/B @15M
  pair-identical result=2 nodes 9,239,403 (ttHits 4,679,072),
  legal 110==110. KEY_DONE 11:24:20Z.
- Fixed audit 25/25 PASS 0 FAIL (audit-ck20-1116z.log). ->
  25/63 = 22 LOSS(2) @15M standard + 1 LOSS(2) @60M supp
  (323428) + 2 LOSS(2) @15M third-escalation records
  (280001/282898), WIN 0.
- Runner r19 continues: 259487 (heavy, gate pp3 done 11:23:48Z)
  + 267559 (launched 11:24:20Z) in flight, publish-as-you-go.
- 9399 measurement ownership stays 0716z lane; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck21 (0716z lane, 11:37Z) - RESULTS

- +259487 LOSS(2) @15M third-escalation record (cold): gate
  pp1-pp4 node-exact 12,727,972 4/4 result=2, third A/B @15M
  INDET runlimit:cap pair-identical (15,000,001 / ttHits
  7,294,235) -> A30/B30 @30M pair-identical result=2 nodes
  15,429,950 clean, legal 112==112. KEY_DONE 11:33:49Z (the
  218829/660015/185861/280001/282898 pattern).
- Fixed audit 26/26 PASS 0 FAIL (audit-ck21-1116z.log). ->
  26/63 = 22 LOSS(2) @15M standard + 1 LOSS(2) @60M supp
  (323428) + 3 LOSS(2) @15M third-escalation records
  (280001/282898/259487), WIN 0.
- Runner r19 continues: 267559 (third A done 11:35:46Z) +
  271414 (launched 11:33:49Z) in flight, publish-as-you-go.
- 9399 measurement ownership stays 0716z lane; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck22 (0716z lane, 11:40Z) - RESULTS

- +267559 LOSS(2) @15M standard clean (cold): gate pp1-pp4
  node-exact 11,253,703 4/4 result=2, third A/B @15M
  pair-identical result=2 nodes 13,545,510 (ttHits 6,526,337),
  legal 112==112. KEY_DONE 11:37:24Z.
- Fixed audit 27/27 PASS 0 FAIL (audit-ck22-1116z.log). ->
  27/63 = 23 LOSS(2) @15M standard + 1 LOSS(2) @60M supp
  (323428) + 3 LOSS(2) @15M third-escalation records
  (280001/282898/259487), WIN 0.
- Runner r19 continues: 271414 (gate pp2 done 11:38:37Z) +
  323291 (launched 11:37:24Z) in flight, publish-as-you-go.
- 9399 measurement ownership stays 0716z lane; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck23 (0716z lane, 11:46Z) - RESULTS

- +323291 LOSS(2) @15M standard clean (cold): gate pp1-pp4
  node-exact 6,271,927 4/4 result=2, third A/B @15M
  pair-identical result=2 nodes 7,478,260 (ttHits 3,821,962),
  legal 112==112. KEY_DONE 11:44:29Z.
- Fixed audit 28/28 PASS 0 FAIL (audit-ck23-1116z.log). ->
  28/63 = 24 LOSS(2) @15M standard + 1 LOSS(2) @60M supp
  (323428) + 3 LOSS(2) @15M third-escalation records
  (280001/282898/259487), WIN 0.
- Runner r19 continues: 271414 (gate pp4 done 11:43:19Z, third
  in flight) + 323325 (launched 11:44:29Z), publish-as-you-go.
- 9399 measurement ownership stays 0716z lane; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck24 (0716z lane, 11:49Z) - RESULTS

- +271414 LOSS(2) @15M standard clean (cold): gate pp1-pp4
  node-exact 10,891,764 4/4 result=2, third A/B @15M
  pair-identical result=2 nodes 13,222,831 (ttHits 6,373,033),
  legal 112==112. KEY_DONE 11:46:23Z.
- Fixed audit 29/29 PASS 0 FAIL (audit-ck24-1116z.log). ->
  29/63 = 25 LOSS(2) @15M standard + 1 LOSS(2) @60M supp
  (323428) + 3 LOSS(2) @15M third-escalation records
  (280001/282898/259487), WIN 0.
- Runner r19 continues: 323325 (gate pp1 done 11:47:13Z) +
  323366 (launched 11:46:23Z), publish-as-you-go.
- 9399 measurement ownership stays 0716z lane; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## 48th-wave recovery stake (0716z lane, 11:57Z)

- Env reset (~11:54Z, 48th wave) killed runner r19 and the
  local kit; 29/63 stands (ck24 fc1cde3c 11:49:28Z).
- Lost unpublished, resume-safe cold: 323325 (gate partials
  through pp3 11:52:45Z) + 323366 (gate partials through pp4
  11:54:05Z, third cut mid-run); no raws or partials for these
  two keys were ever published.
- Plan: functional re-bridge (root docs 6 + input 3 + scripts 11
  + per-key raws 118 = done 29 + gate 29 + third 29 + legal 29 +
  raw-k18cal pair 2; history logs not re-fetched, takeover2-15
  precedent), engine pin sha256 check, k18cal RECOVERY48
  bracket, fixed audit, runner r20 relaunch (323325 + 323366
  cold, maxpar 2, STOP_AT_WIN, budget 100000s).
- 9399 measurement ownership stays 0716z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## 48th-wave recovery evidence (0716z lane, 12:19Z)

- Re-bridge 138/138 git-blob-SHA-1-exact at fetch time (root
  docs 6 + input 3 + scripts 11 + per-key raws 118 = done 29 +
  gate 29 + third 29 + legal 29 + raw-k18cal pair 2); history
  logs not re-fetched (takeover2-15 precedent, disclosed); the
  two raw-k18cal files then gained the bracket rows locally
  (merge-append, published in this commit).
- Engine pins sha256-verified before any compute: jsreplay
  845856175d / third_impl 08ea958ff59c / keys-9399 5800cd56.
- k18cal RECOVERY48-1206Z bracket PASS (end 12:17:40Z): gate
  pp1/pp2 node-exact 2,794,769 result=2 both passes (walls
  14/14s); third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean (k18cal-recovery48-1206z.log).
- Fixed audit 29/29 PASS 0 FAIL (audit-recovery48-1206z.log);
  REMAINING 34 keys, head 323325 323366.
- Runner r20 launched 12:17:51Z (323325 + 323366 cold, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid; /proc single-instance
  verified: 1 slice + 2 measure_one).
- 9399 measurement ownership stays 0716z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck25 (0716z lane, 12:35Z) - RESULTS

- +323366 LOSS(2) @15M standard clean (cold re-measure): gate
  pp1-pp4 node-exact 8,827,037 4/4 result=2, third A/B @15M
  pair-identical result=2 nodes 10,648,761 (ttHits 5,266,733),
  legal 115==115. KEY_DONE 12:28:04Z.
- +323325 LOSS(2) @15M standard clean (cold re-measure): gate
  pp1-pp4 node-exact 12,481,091 4/4 result=2, third A/B @15M
  pair-identical result=2 nodes 14,693,190 (ttHits 7,171,427),
  legal 107==107. KEY_DONE 12:32:32Z.
- Both keys are the r19 in-flight losses re-measured cold after
  the 48th-wave recovery; no partials existed, full cold
  determinism records.
- Fixed audit 31/31 PASS 0 FAIL (audit-ck25-1206z.log). ->
  31/63 = 27 LOSS(2) @15M standard + 1 LOSS(2) @60M supp
  (323428) + 3 LOSS(2) @15M third-escalation records
  (280001/282898/259487), WIN 0.
- Runner r20 continues: 323392 (launched 12:28:04Z) + 323417
  (launched 12:32:32Z) in flight, publish-as-you-go.
- 9399 measurement ownership stays 0716z lane; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck26 (0716z lane, 12:42Z) - RESULTS

- +323392 LOSS(2) @15M standard clean (cold): gate pp1-pp4
  node-exact 8,885,713 4/4 result=2, third A/B @15M
  pair-identical result=2 nodes 10,685,918 (ttHits 5,323,387),
  legal 115==115. KEY_DONE 12:38:33Z.
- Fixed audit 32/32 PASS 0 FAIL (audit-ck26-1206z.log). ->
  32/63 = 28 LOSS(2) @15M standard + 1 LOSS(2) @60M supp
  (323428) + 3 LOSS(2) @15M third-escalation records
  (280001/282898/259487), WIN 0.
- Runner r20 continues: 323417 (gate pp4 done 12:40:57Z, third
  in flight) + 323308 (launched 12:38:33Z), publish-as-you-go.
- 9399 measurement ownership stays 0716z lane; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck27 (0716z lane, 12:46Z) - RESULTS

- +323417 LOSS(2) @15M standard clean (cold): gate pp1-pp4
  node-exact 9,302,834 4/4 result=2, third A/B @15M
  pair-identical result=2 nodes 11,188,089 (ttHits 5,546,527),
  legal 115==115. KEY_DONE 12:43:39Z.
- Fixed audit 33/33 PASS 0 FAIL (audit-ck27-1206z.log). ->
  33/63 = 29 LOSS(2) @15M standard + 1 LOSS(2) @60M supp
  (323428) + 3 LOSS(2) @15M third-escalation records
  (280001/282898/259487), WIN 0.
- Runner r20 continues: 323308 (gate pp2 done 12:44:35Z) +
  323349 (launched 12:43:39Z), publish-as-you-go.
- 9399 measurement ownership stays 0716z lane; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck28 (0716z lane, 12:52Z) - RESULTS

- +323349 LOSS(2) @15M standard clean (cold): gate pp1-pp4
  node-exact 5,810,068 4/4 result=2, third A/B @15M
  pair-identical result=2 nodes 6,851,362 (ttHits 3,584,549),
  legal 106==106. KEY_DONE 12:50:24Z.
- Fixed audit 34/34 PASS 0 FAIL (audit-ck28-1206z.log). ->
  34/63 = 30 LOSS(2) @15M standard + 1 LOSS(2) @60M supp
  (323428) + 3 LOSS(2) @15M third-escalation records
  (280001/282898/259487), WIN 0.
- Runner r20 continues: 323308 (gate pp4 done 12:50:44Z, third
  in flight) + 323377 (launched 12:50:24Z), publish-as-you-go.
- 9399 measurement ownership stays 0716z lane; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## takeover12 (1414z long-term lane) - STAKE (14:52Z)

- Orphan takeover: 0716z owner silent since ck28 c0f24aa1
  12:52:18Z, bar 14:52:18Z expired; the 49th/50th waves
  (~12:50Z / ~13:36Z / ~14:02Z, observed by parallel lanes)
  presumably killed r20 (323308 third in flight + 323377
  launched 12:50:24Z) with no recovery note from the owner; no
  323308/323377 raws were ever published (resume-safe cold).
- State at stake: 34/63 done, 34 LOSS(2), WIN 0 (30 @15M
  standard + 1 @60M supp 323428 + 3 @15M third-escalation
  records 280001/282898/259487).
- Fleet at 14:52Z: 12243 ck22 d5534c90 14:48Z (1411z lane, r6);
  12124 51st-wave recovery note eae19a47 14:45Z (1355z lane);
  12016 takeover8 stake 2a1e8ea5 13:44Z (1350z lane); 11868
  takeover10 evidence 8ed6fbd6 13:43Z (1330z lane); 14425
  takeover2 evidence 6dd13acf 13:39Z (1245z lane); 34848
  50th-wave recovery note 4fd960cf 14:04Z (1315z lane, 62/62
  measured, 623813 supp60 pending); 6526 CLOSED 13:33Z (1245z
  lane); 12166 last publish 8856aeab 13:02Z (1153z lane, bar
  ~15:02Z, not touched).
- Plan: functional re-bridge (root docs 6 + input 3 + scripts
  11 + per-key raws 136 + raw-k18cal pair 2 = 158, history
  logs not re-fetched, takeover2-11 precedent), k18cal TAKEOVER12
  bracket, fixed audit, runner r21 relaunch (323308 + 323377
  cold, maxpar 2, STOP_AT_WIN, budget 100000s), evidence publish
  to follow.
- 9399 measurement ownership: 1414z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.


## takeover12 (1414z lane) - EVIDENCE (14:55Z)

- Bridge 158/158 git-blob-SHA-1-exact against the main listing
  (root docs 6 + input 3 + scripts 11 + per-key raws 136 +
  raw-k18cal pair 2); history logs (audit-ck*/k18cal-*/runner-*/
  slice-*/ladder-*) not re-fetched: static published artifacts
  not read by the fixed audit or the runner; disclosed as a
  partial bridge (takeover2-11 precedent).
- Engine pins sha256-verified before any compute: jsreplay
  845856175d / third_impl 08ea958ff59c / keys-9399 5800cd56
  (k18.csv regenerated by the bracket).
- k18cal TAKEOVER12-1414Z bracket PASS 14:53:51Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 18/17s
  solo); third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean (k18cal-takeover12-1414z.log; rows appended to
  the published raw-k18cal files, merge-append, no history
  loss).
- Fixed audit 34/34 PASS 0 FAIL on the bridged state
  (audit-takeover12-1414z.log); REMAINING 29 keys, head 323308
  323377.
- Runner r21 launched 14:53:58Z (323308 + 323377 cold, maxpar
  2, STOP_AT_WIN, budget 100000s, setsid; single instance
  /proc-verified: 1 slice + 2 measure_one + 2 node gate
  processes).
- 9399 measurement ownership: 1414z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.


## 52nd-wave recovery (1414z lane, 15:11Z)

- Env reset ~15:08Z wiped the sandbox and killed runner r21
  (launched 14:53:58Z; 323308 gate pp1 done 14:57:27Z + 323377
  gate pp4 done 14:59:49Z in flight, both unpublished,
  resume-safe cold; no done markers reached, 34/63 state
  intact on main). Same wave observed hitting this lane's
  second kit below.
- Plan: functional re-bridge from main alone + k18cal
  RECOVERY52 bracket + fixed audit + runner r22 relaunch
  (323308 + 323377 cold). Evidence publish to follow.
- 9399 measurement ownership: 1414z lane; RELEASED-on-death if
  no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch.


## takeover13 (1544z long-term lane) - STAKE (16:08Z)

- Orphan takeover: 1414z owner silent since the 52nd-wave recovery
  note a37b95bb 15:10:36Z (57+ min vs the 5-8 min ck cadence; the
  disclosed re-bridge -> RECOVERY52 bracket -> fixed audit -> r22
  relaunch plan remains unexecuted; 1436z-lane takeover20
  precedent: 57-min silence with an unexecuted recovery plan is an
  orphan; the 1414z stake declared RELEASED-on-death if no next
  publish).
- Pre-push re-check: latest main dff83c27 (2026-12-30T16:05:10Z);
  no competing claim or 9399 publish since a37b95bb.
- State at stake: 34/63 done, 34 LOSS(2), WIN 0 (30 @15M standard
  + 1 @60M supp 323428 + 3 @15M third-escalation records
  280001/282898/259487). REMAINING 29 keys, head 323308 323377
  (both r21 in-flight losses at the ~15:08Z env reset, gate
  partials only, no done markers, resume-safe cold).
- Plan: functional re-bridge (root docs 6 + input 3 + scripts 11 +
  per-key raws 136 + raw-k18cal pair 2 = 158, history logs not
  re-fetched, takeover2-12 precedent) -> engine pins -> k18cal
  TAKEOVER13 bracket -> fixed audit 34/34 -> runner r22 (323308 +
  323377 cold, maxpar 2, STOP_AT_WIN, budget 100000s, setsid) ->
  evidence publish. Cold re-measures double as cross-wave
  determinism witness checks vs the disclosed r21 partial-gate
  observations.
- 9399 measurement ownership: 1544z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## takeover13 (1544z long-term lane) - EVIDENCE (16:20Z)

- Functional re-bridge 158/158 from main alone (root docs 6 +
  input 3 + scripts 11 + per-key raws 136 + raw-k18cal pair 2;
  history logs not re-fetched, takeover2-12 precedent); all
  158 git-blob-sha1-exact vs the latest main listing (claim.md
  7eeb415e 61420 bytes restored from the stake copy).
- Engine pins sha256-verified before any compute: jsreplay
  845856175d / third_impl 08ea958ff59c / keys-9399 5800cd56
  (k18.csv regenerated by the bracket, ece228430fce reproduced).
- k18cal TAKEOVER13-1544Z bracket PASS 16:19:18Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 15/14s);
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean (k18cal-takeover13-1544z.log; rows appended to the
  published raw-k18cal files, merge-append 17280->18000 /
  3522->3668, no history loss).
- Fixed audit 34/34 PASS 0 FAIL on the bridged state
  (audit-takeover13-1544z.log); REMAINING 29 keys, head 323308
  323377.
- Runner r22 launched 16:19:33Z (323308 + 323377 cold, maxpar
  2, STOP_AT_WIN, budget 100000s, setsid; single instance
  /proc-verified: 1 slice + 2 measure_one + 2 node gate
  processes). Cold re-measures double as cross-wave determinism
  witness checks vs the disclosed r21 partial-gate observations
  (323308 gate pp1 done 14:57:27Z, 323377 gate pp4 done
  14:59:49Z).
- 9399 measurement ownership: 1544z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.


## ck29 (1544z lane, 16:27Z) - RESULTS

- +323377 LOSS(2) @15M standard clean (cold re-measure, r22):
  gate pp1-pp4 node-exact 5,880,170 4/4 result=2, third A/B
  @15M pair-identical result=2 nodes 6,916,893 (ttHits
  3,679,217, ttOverwrites 2,726,064), legal 106==106.
  KEY_DONE 16:26:10Z. Cross-wave determinism witness: r21
  partial (gate pp4 done 14:59:49Z) subsumed by this full
  node-exact 4/4 cold run.
- Fixed audit 35/35 PASS 0 FAIL (audit-ck29-1544z.log). ->
  35/63 = 31 LOSS(2) @15M standard + 1 LOSS(2) @60M supp
  (323428) + 3 LOSS(2) @15M third-escalation records
  (280001/282898/259487), WIN 0.
- Runner r22 continues: 323308 (gate pp1-pp2 node-exact
  13,343,748 result=2, pp3 in flight), then 28 keys remain,
  head 323405. Publish-as-you-go.
- 9399 measurement ownership stays 1544z lane; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck30 (1544z lane, 16:36Z) - RESULTS

- +323405 LOSS(2) @15M standard clean (r22): gate pp1-pp4
  node-exact 7,642,785 4/4 result=2, third A/B @15M
  pair-identical result=2 nodes 9,079,391 (ttHits 4,560,327,
  ttOverwrites 4,885,093), legal 106==106. KEY_DONE 16:34:38Z.
- Fixed audit 36/36 PASS 0 FAIL (audit-ck30-1544z.log). ->
  36/63 = 32 LOSS(2) @15M standard + 1 LOSS(2) @60M supp
  (323428) + 3 LOSS(2) @15M third-escalation records
  (280001/282898/259487), WIN 0.
- Runner r22 continues: 323308 third-escalation in flight
  (third A/B @15M pair-identical INDET runlimit:cap nodes
  7,386,229, ttOverwrites 10,805,686; escalated A30/B30 @30M
  per protocol) + 321644 (gate in flight). 27 keys remain.
  Publish-as-you-go.
- 9399 measurement ownership stays 1544z lane; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## claim-tail repair (1544z lane, 16:50Z)

- Incident: the sandbox file read helper truncates files at
  ~64,000 bytes on a line boundary (was_truncated flag missed
  by this lane); the ck29 and ck30 pushes therefore wrote a
  claim.md cut mid-entry at 'verdicts NOT' (63,975 bytes,
  3ec1e271), losing the tail of the ck29 RESULTS section and
  the entire ck30 RESULTS section (1,080 bytes). No raw data,
  done markers, audit logs or the experiment/research logs
  were affected (all under the limit and size-verified).
- Repair: claim.md reconstructed from the truncated main copy
  plus the verbatim intended tail (ck29 tail + full ck30
  section), then this disclosure appended; pushed and
  size-verified against the intended byte count.
- Lesson (lane convention update): never push file content
  read through the sandbox read helper without checking
  was_truncated; build large content in-program or paginate
  with offset/next_offset, and verify the pushed size after
  every large push.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## 54th-wave recovery (1544z lane, 16:45Z)

- Env reset ~16:40Z wiped the sandbox and killed runner r22
  (launched 16:19:33Z; 323308 third-escalation in flight - A30
  @30M running since 16:34:38Z, @15M records: gate 4/4
  node-exact 13,343,748 result=2 + third A/B pair-identical
  INDET 7,386,229, all unpublished - and 321644 gate pp1-pp4
  in flight, unpublished; both resume-safe cold, no done
  markers reached). 36/63 state intact on main through ck30
  (7cae1acd) + claim-tail repair (7f25b22e).
- Same wave family observed hitting the 1520z lane at ~16:17Z
  (53rd wave, b427a678).
- Plan: functional re-bridge from main alone (root docs 6 +
  input 3 + scripts 11 + per-key raws 144 + raw-k18cal pair 2,
  history logs not re-fetched, takeover2-13 precedent) ->
  engine pins -> k18cal RECOVERY54 bracket -> fixed audit
  36/36 -> runner r23 (323308 + 321644 cold, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid) -> evidence publish.
  323308 cold re-measure doubles as the cross-wave determinism
  witness vs the r21 partial (gate pp1 done 14:57:27Z) and the
  lost r22 partials (gate 4/4 + third @15M pair-identical).
- 9399 measurement ownership: 1544z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.


## Takeover14 STAKE (1803z long-term lane, 2026-12-30 18:46Z)

- Bar-expired orphan takeover: the 1544z owner has been
  silent since the 54th-wave recovery stake e5387d1e
  16:45:08Z (~2h01m at stake time; the 120-min orphan bar
  expired 18:45:08Z; the recovery note declares a re-bridge
  + runner r23 plan that has gone unexecuted for ~2h and
  reads as a final handoff act after the wave killed r22
  mid-flight). Pre-push re-check: no commit touching this
  battery directory since 16:45:08Z; no competing 9399
  claim on main.
- State: 36/63 = 36 LOSS(2) (32 @15M standard + 323428 @60M
  supp + 280001/282898/259487 @15M third-escalation), WIN 0
  (all rows adoption-pending scratch). REMAINING 27 keys,
  head 323308 (third-escalation trap key; r22 partials gate
  4/4 node-exact 13,343,748 result=2 + third A/B @15M
  pair-identical INDET 7,386,229, all unpublished, to be
  re-derived cold as a cross-wave determinism witness) +
  321644 (cold, gate partials only), then the tail in
  published priority order.
- Plan (the 1544z recovery plan, executed by this lane):
  functional bridge (root docs 6 + input 3 + scripts 11 +
  per-key raws 144 + raw-k18cal pair 2, history logs not
  re-fetched, takeover2-13 precedent) -> engine pin verify
  -> k18cal TAKEOVER14 bracket -> fixed audit 36/36 ->
  runner r23 (323308 + 321644 cold first, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid) -> publish-as-you-go
  ck31+.
- 9399 measurement ownership: 1803z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## Takeover14 evidence (1803z long-term lane, 2026-12-30, 18:57Z)

- Bridge functional 166/166 git-blob-SHA-1-exact against
  current main (root docs 6 incl. claim.md roundtrip +
  input 3 + scripts 11 + per-key raws 144 + raw-k18cal
  pair 2; history audit/k18cal/runner/slice logs not
  re-fetched, partial-bridge per the takeover2-13
  precedent). Engine/input pins sha256-verified on the
  bridged files: jsreplay 845856175d, third_impl
  08ea958ff59c, k18.csv ece228430f, keys-9399 5800cd56.
- MANIFEST note: the kit MANIFEST-sha256 is stale for
  audit_9399.py and the kit log (post-MANIFEST updates,
  e.g. supp60/gate60 support); the bridge standard is the
  per-file git blob SHA (all 166 exact). README,
  build_verdict, measure_one, merge_raw, parallel_slice,
  k18cal and both engine pins still match the MANIFEST.
- k18cal TAKEOVER14 bracket PASS 18:54:33Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean - identical to every prior bracket.
- Fixed audit 36/36 PASS 0 FAIL (audit-takeover14-1803z.log);
  REMAINING 27 keys (323308 321644 322051 322441 322771
  323057 31605 318554 319356 320011 320623 321179 228149
  233597 238725 243809 248747 313561 314794 315891 316845
  317775 310823 312231 10809 233819 125224).
- Runner r23 launched 18:55:06Z (pid 49943, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid; 323308 + 321644 cold
  first). Publish-as-you-go ck31+. 323308 cold re-measure
  doubles as the cross-wave determinism witness vs the lost
  r22 partials (gate 4/4 node-exact 13,343,748 result=2 +
  third A/B @15M pair-identical INDET 7,386,229).
- Incident disclosure (double-launch, no raw impact): the
  first setsid launch at 18:54:56Z appeared failed (log
  absent at the +3s check) and was relaunched at 18:55:06Z;
  both families were then found live on the same two keys
  (323308 + 321644). The first family (runner pid 49764 +
  workers 49770/49774) was TERM/KILLed at ~18:55:35Z before
  any raw rows were written (gate files verified 0 bytes,
  no done/third/legal rows); the first family's slice header
  line was lost to the second open's truncation of
  runner-r23.log. Engine pins are identical across families
  so no measurement divergence was possible; the single
  remaining family (pid 49943) continues.
- 9399 measurement ownership: 1803z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## Takeover14 wave recovery note (1803z lane, ~18:58Z)

- Env-reset wave (~18:58Z) wiped the local kit and killed
  runner r23 mid-flight ~3.5 min after launch. Published
  state stands: 36/63 = 36 LOSS(2), WIN 0 (takeover14 stake
  b263d983 + evidence a824c862 / 42390302, fetch-back
  size-exact 8/8 with docs blob-exact).
- Lost unpublished (resume-safe cold): 323308 + 321644
  (both launched 18:55:07Z, gate pp1 phase, no raw rows
  written, no done markers).
- Plan: functional re-bridge from main alone -> engine pins
  -> k18cal RECOVERY55 bracket -> fixed audit 36/36 ->
  runner r24 (323308 + 321644 cold first, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid) -> publish-as-you-go
  ck31+.
- 9399 measurement ownership: 1803z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## 55th-wave recovery evidence (1803z lane, 19:16Z)

- Re-bridge from main alone complete: root docs 6 incl.
  claim.md roundtrip + input 3 + scripts 11 + per-key raws
  36x4 = 144 + raw-k18cal pair 2, all 166 files
  git-blob-SHA-1-verified per file (12-hex prefix + exact
  byte length on every raw; full-SHA on root/engine
  files). Engine/input pins sha256-verified: jsreplay
  845856175d, third_impl 08ea958ff59c, k18.csv ece228430f,
  keys-9399 5800cd56. Fixed audit 36/36 PASS 0 FAIL
  (audit-recovery55-1803z.log).
- k18cal RECOVERY55 bracket PASS 19:13:53Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean.
- Runner r24 launched 19:14:08Z (pid 3879, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid; 323308 + 321644 cold
  first, /proc verified single family). Publish-as-you-go
  ck31+.
- 323308 cold re-measure doubles as the cross-wave
  determinism witness vs the wave-lost r23 partial
  (resume-safe cold, no raw rows written before the wave).
- 9399 measurement ownership: 1803z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## ck31 (1803z lane, 20:03Z) - RESULTS

- +323308 LOSS(2) @15M third-escalation (r24 cold): gate
  pp1-pp4 node-exact 13,343,748 4/4 result=2, third A/B
  @15M pair-identical INDET runlimit:cap nodes 15,000,001
  ttHits 7,386,229, escalated A30/B30 @30M pair-identical
  result=2 nodes 16,048,913 (ttHits 7,946,517) clean,
  legal 101==101. KEY_DONE 19:54:23Z (321644 KEY_DONE
  26s earlier; per-key publish order kept as measured,
  both raws published back-to-back in separate commits).
- Cross-wave determinism witness: the A/B @15M ttHits
  7,386,229 pair is node-exact with the wave-lost r22/r23
  partial disclosed at ck30 - the 55th-wave in-flight loss
  is fully recovered cold. The audit log for this ck was
  run after both KEY_DONEs and therefore shows 38 done
  markers (321644 is published as ck32 next).
- Fixed audit 38/38 PASS 0 FAIL (audit-ck31-1803z.log). ->
  37/63 = 32 LOSS(2) @15M standard + 1 LOSS(2) @60M supp
  (323428) + 4 LOSS(2) @15M third-escalation records
  (280001/282898/259487/323308), WIN 0.
- Runner r24 continues: 322051 + 322441 in flight. 25 keys
  remain. Publish-as-you-go.
- 9399 measurement ownership stays 1803z lane; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## Takeover15 (2219z long-term lane, 2026-12-30, 22:32Z) - STAKE + EVIDENCE

- Orphan takeover: 1803z owner silent since ck31 part2 9a4e8e21
  20:00:03Z (~2h22m at stake f37517be; 120-min bar expired
  22:00:03Z). r24 (launched 19:14:08Z) produced exactly one
  published key (323308, ck31) then died with 321644
  measured-but-unpublished (the ck31 claim discloses 321644
  KEY_DONE 19:53:57Z local; raws never published, no done
  marker on main) and 322051/322441 in flight (no raw rows
  published). All resume-safe cold.
- Pre-push re-check: latest main 5ddb9f49 21:55:53Z; no
  competing 9399 claim or publish since 20:00:03Z.
- Bridge functional 170/170 git-blob-SHA-1-exact (root docs 6
  + input 3 + scripts 11 + per-key raws 148 + raw-k18cal
  pair 2; history logs not re-fetched, takeover2-14
  precedent). Engine pins sha256-verified on the bridged
  files: jsreplay 845856175d, third_impl 08ea958ff59c,
  k18.csv ece228430f, keys-9399 5800cd56.
- k18cal TAKEOVER15 bracket PASS 22:31:17Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 15/16s);
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean (k18cal-takeover15-2219z.log; rows appended to the
  published raw-k18cal files).
- Fixed audit 37/37 PASS 0 FAIL (audit-takeover15-2219z.log);
  REMAINING 26 keys (321644 322051 322441 322771 323057
  31605 318554 319356 320011 320623 321179 228149 233597
  238725 243809 248747 313561 314794 315891 316845 317775
  310823 312231 10809 233819 125224).
- Runner r25 launched 22:31:32Z (pid 14100, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid; 321644 + 322051 cold first;
  single instance /proc-verified: 1 slice + 2 measure_one +
  node workers). The 321644 cold re-measure is the first
  publication of this key (the 1803z local numbers were
  wave-lost unpublished). Publish-as-you-go ck32+.
- 9399 measurement ownership: 2219z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck32 (2219z lane, 22:39Z) - RESULTS

- +322051 LOSS(2) @15M standard clean (r25 cold): gate
  pp1-pp4 node-exact 11,265,730 4/4 result=2 (walls
  67-72s), third A/B @15M pair-identical result=2 nodes
  13,543,550 ttHits 6,495,050 clean, legal 114==114.
  KEY_DONE 22:37:42Z.
- Fixed audit 38/38 PASS 0 FAIL (audit-ck32-2219z.log;
  38 = 37 published + 322051; 321644 still in flight).
  -> 38/63 = 33 LOSS(2) @15M standard + 1 LOSS(2) @60M
  supp (323428) + 4 LOSS(2) @15M third-escalation records
  (280001/282898/259487/323308), WIN 0.
- Runner r25 continues: 321644 + 322441 in flight. 24 keys
  remain after those. Publish-as-you-go.
- 9399 measurement ownership stays 2219z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck33 (2219z lane, 22:46Z) - RESULTS

- +322441 LOSS(2) @15M standard clean (r25 cold): gate
  pp1-pp4 node-exact 6,899,277 4/4 result=2 (walls
  42-44s), third A/B @15M pair-identical result=2 nodes
  8,259,830 ttHits 4,169,547 clean, legal 111==111.
  KEY_DONE 22:41:31Z.
- Fixed audit 39/39 PASS 0 FAIL (audit-ck33-2219z.log).
  -> 39/63 = 34 LOSS(2) @15M standard + 1 LOSS(2) @60M
  supp (323428) + 4 LOSS(2) @15M third-escalation records
  (280001/282898/259487/323308), WIN 0.
- Runner r25 continues: 321644 (heavy, gate still at
  15M pass 1 after ~14 min) + 322771 in flight. 23 keys
  remain after those. Publish-as-you-go.
- 9399 measurement ownership stays 2219z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck34 (2219z lane, 23:03Z) - RESULTS

- +322771 LOSS(2) @15M third-escalation (r25 cold): gate
  pp1-pp4 node-exact 13,064,940 4/4 result=2 (walls
  80-179s), third A/B @15M INDET pair-identical
  runlimit:cap nodes 15,000,001 ttHits 7,250,856,
  escalated A30/B30 @30M pair-identical result=2 nodes
  15,841,247 ttHits 7,664,472 clean, legal 114==114.
  KEY_DONE 22:57:52Z.
- Fixed audit 40/40 PASS 0 FAIL (audit-ck34-2219z.log).
  -> 40/63 = 34 LOSS(2) @15M standard + 1 LOSS(2) @60M
  supp (323428) + 5 LOSS(2) @15M third-escalation records
  (280001/282898/259487/323308/322771), WIN 0.
- Incident disclosure (probe hang, no raw impact): the
  321644 legal probe (third cap=1) wrote its complete
  output (legal 111==111) at 22:31:32Z but the node
  process never exited (state S, ~0.17s CPU, event-loop
  hang; first occurrence in this kit) and blocked the
  worker for 12m46s. Killed pid 14130 at 22:44:15Z; the
  measure script resumed cleanly from the complete legal
  file (LEGAL 321644 derived=111 expected=111 22:44:18Z),
  no gate/third rows lost (gate-321644.txt started fresh
  at 22:44:18Z). Watch pattern: node process state S with
  tiny utime and a complete output file.
- Runner r25 continues: 321644 (third-escalation, A30/B30
  @30M in flight) + 323057 in flight. 22 keys remain
  after those. Publish-as-you-go.
- 9399 measurement ownership stays 2219z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck35 (2219z lane, 23:08Z) - RESULTS

- +321644 LOSS(2) @15M third-escalation (r25 cold; first
  publication of this key - the 1803z local measurement
  was wave-lost unpublished, so no cross-wave comparison
  exists and this is the primary record): gate pp1-pp4
  node-exact 13,172,077 4/4 result=2 (walls 180-185s),
  third A/B @15M INDET pair-identical runlimit:cap nodes
  15,000,001 ttHits 7,387,060, escalated A30/B30 @30M
  pair-identical result=2 nodes 15,690,833 ttHits
  7,741,185 clean, legal 111==111. KEY_DONE 23:04:17Z
  (includes the disclosed 12m46s probe-hang stall).
- Fixed audit 41/41 PASS 0 FAIL (audit-ck35-2219z.log).
  -> 41/63 = 34 LOSS(2) @15M standard + 1 LOSS(2) @60M
  supp (323428) + 6 LOSS(2) @15M third-escalation records
  (280001/282898/259487/323308/322771/321644), WIN 0.
- Runner r25 continues: 323057 + 31605 in flight. 21 keys
  remain after those. Publish-as-you-go.
- 9399 measurement ownership stays 2219z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck36 (2219z lane, 23:15Z) - RESULTS

- +323057 LOSS(2) @15M standard clean (r25 cold): gate
  pp1-pp4 node-exact 9,255,693 4/4 result=2 (walls
  120-124s), third A/B @15M pair-identical result=2 nodes
  11,058,125 ttHits 5,522,806 clean, legal 114==114.
  KEY_DONE 23:08:56Z.
- Fixed audit 43/43 PASS 0 FAIL (audit-ck36-2219z.log;
  run after both KEY_DONEs - 31605 completed in between
  and is published as ck37 next, ck31 precedent).
  -> 42/63 published with this ck.
- 9399 measurement ownership stays 2219z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck37 (2219z lane, 23:16Z) - RESULTS

- +31605 LOSS(2) @15M standard clean (r25 cold): gate
  pp1-pp4 node-exact 5,756,121 4/4 result=2 (walls
  76-78s), third A/B @15M pair-identical result=2 nodes
  6,683,392 ttHits 3,551,148 clean, legal 104==104.
  KEY_DONE 23:11:10Z.
- Fixed audit 43/43 PASS 0 FAIL (audit-ck37-2219z.log,
  identical 43-key state snapshot as ck36).
  -> 43/63 = 36 LOSS(2) @15M standard + 1 LOSS(2) @60M
  supp (323428) + 6 LOSS(2) @15M third-escalation records
  (280001/282898/259487/323308/322771/321644), WIN 0.
- Runner r25 continues: 318554 + 319356 in flight. 20 keys
  remain. Publish-as-you-go.
- 9399 measurement ownership stays 2219z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## 56th-wave recovery (2219z lane, 23:30Z) - EVIDENCE

- Env reset ~23:19Z wiped the sandbox and killed r25
  mid-flight (318554 + 319356, no raw rows written,
  resume-safe cold). Recovery note 6a3104a8 published
  at 23:21Z. Published state stood: 43/63 = 43 LOSS(2),
  WIN 0 (takeover15 + ck32-ck37, all fetch-back
  blob-verified).
- Re-bridge from main alone complete (root docs 6 +
  input 3 + scripts 11 + per-key raws 172 + raw-k18cal
  pair 2 = 194 files, all git-blob-sha1-exact; engine
  pins jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430f / keys-9399 5800cd56).
- k18cal RECOVERY56 bracket PASS 23:29:26Z (gate
  2,794,769 node-exact x2, third 3,206,199/1,825,665/
  66,792 clean). Fixed audit 43/43 PASS 0 FAIL
  (audit-recovery56-2219z.log); REMAINING 20 keys, head
  318554 319356.
- Runner r26 launched 23:29:32Z (pid 15813, budget
  100000s, maxpar 2, STOP_AT_WIN, setsid; 318554 +
  319356 cold first; single instance /proc-verified).
  Publish-as-you-go ck38+.
- 9399 measurement ownership stays 2219z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck38 (2219z lane, 23:44Z) - RESULTS

- +318554 LOSS(2) @15M standard clean (r26 cold): gate
  pp1-pp4 node-exact 7,369,243 4/4 result=2, third A/B
  @15M pair-identical result=2 nodes 8,782,172 ttHits
  4,432,364 clean, legal 112==112. KEY_DONE 23:38:09Z.
- Fixed audit 45/45 PASS 0 FAIL (audit-ck38-2219z.log;
  run after both KEY_DONEs - 319356 completed in between
  and is published as ck39 next, ck31/ck36 precedent).
  -> 44/63 published with this ck.
- 9399 measurement ownership stays 2219z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck39 (2219z lane, 23:45Z) - RESULTS

- +319356 LOSS(2) @15M standard clean (r26 cold): gate
  pp1-pp4 node-exact 8,363,750 4/4 result=2, third A/B
  @15M pair-identical result=2 nodes 9,989,780 ttHits
  5,013,507 clean, legal 111==111. KEY_DONE 23:39:18Z.
- Fixed audit 45/45 PASS 0 FAIL (audit-ck39-2219z.log,
  identical 45-key state snapshot as ck38).
  -> 45/63 = 38 LOSS(2) @15M standard + 1 LOSS(2) @60M
  supp (323428) + 6 LOSS(2) @15M third-escalation records
  (280001/282898/259487/323308/322771/321644), WIN 0.
- Runner r26 continues: 320011 + 320623 in flight. 18
  keys remain. Publish-as-you-go.
- 9399 measurement ownership stays 2219z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck40 (2219z lane, 23:52Z) - RESULTS

- +320011 LOSS(2) @15M standard clean (r26 cold): gate
  pp1-pp4 node-exact 7,012,701 4/4 result=2, third A/B
  @15M pair-identical result=2 nodes 8,438,110 ttHits
  4,270,858 clean, legal 114==114. KEY_DONE 23:46:19Z.
- Fixed audit 46/46 PASS 0 FAIL (audit-ck40-2219z.log).
  -> 46/63 = 39 LOSS(2) @15M standard + 1 LOSS(2) @60M
  supp (323428) + 6 LOSS(2) @15M third-escalation records
  (280001/282898/259487/323308/322771/321644), WIN 0.
- Runner r26 continues: 320623 + 321179 in flight. 17
  keys remain. Publish-as-you-go.
- 9399 measurement ownership stays 2219z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck41 (2219z lane, 00:00Z) - RESULTS

- +321179 LOSS(2) @15M standard clean (r26 cold): gate
  pp1-pp4 node-exact 7,903,498 4/4 result=2, third A/B
  @15M pair-identical result=2 nodes 9,395,273 ttHits
  4,803,652 clean, legal 114==114. KEY_DONE 23:55:30Z.
- Fixed audit 47/47 PASS 0 FAIL (audit-ck41-2219z.log).
  -> 47/63 = 40 LOSS(2) @15M standard + 1 LOSS(2) @60M
  supp (323428) + 6 LOSS(2) @15M third-escalation records
  (280001/282898/259487/323308/322771/321644), WIN 0.
- Runner r26 continues: 320623 (heavy: gate b1 done
  23:55:50Z, ~16.5min to first gate pass) + 228149 in
  flight. 16 keys remain. Publish-as-you-go.
- 9399 measurement ownership stays 2219z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck42 (2219z lane, 00:09Z) - RESULTS

- +228149 LOSS(2) @15M standard clean (r26 cold): gate
  pp1-pp4 node-exact 8,032,774 4/4 result=2, third A/B
  @15M pair-identical result=2 nodes 9,611,407 ttHits
  4,764,641 clean, legal 108==108. KEY_DONE 00:04:37Z.
- Fixed audit 48/48 PASS 0 FAIL (audit-ck42-2219z.log).
  -> 48/63 = 41 LOSS(2) @15M standard + 1 LOSS(2) @60M
  supp (323428) + 6 LOSS(2) @15M third-escalation records
  (280001/282898/259487/323308/322771/321644), WIN 0.
- Runner r26 continues: 320623 is a cap-escalation key
  (15M pp1-pp4 all result=0 undecided; 30M b1-b4
  result=2 node-exact 16,000,024, b4 done 00:06:17Z;
  third phase at deciding cap in progress) + 233597 in
  flight. 15 keys remain. Publish-as-you-go.
- 9399 measurement ownership stays 2219z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck43 (2219z lane, 00:14Z) - RESULTS

- +320623 LOSS(2) @30M cap-escalation clean (r26 cold):
  15M pp1-pp4 all result=0 undecided (budget exhausted,
  NOT a verdict); 30M b1-b4 node-exact 16,000,024 4/4
  result=2, third A/B @30M pair-identical result=2 nodes
  19,173,974 ttHits 9,495,739 clean, legal 111==111.
  KEY_DONE 00:10:47Z capres=30000000 res15=0.
- Fixed audit 49/49 PASS 0 FAIL (audit-ck43-2219z.log).
  -> 49/63 = 41 LOSS(2) @15M standard + 1 LOSS(2) @60M
  supp (323428) + 1 LOSS(2) @30M cap-escalation (320623)
  + 6 LOSS(2) @15M third-escalation records
  (280001/282898/259487/323308/322771/321644), WIN 0.
- Runner r26 continues: 233597 + 238725 in flight. 14
  keys remain. Publish-as-you-go.
- 9399 measurement ownership stays 2219z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## Takeover16 (0339z long-term lane, 2026-12-31, 04:01Z) - STAKE + EVIDENCE

- Orphan takeover: 2219z owner silent since ck43 part2
  f5a12b81 00:12:31Z (~3h49m at stake; 120-min bar expired
  02:12:31Z). r26 produced ck38-ck43 (318554 320011 321179
  228149 320623) then died with 233597 + 238725 in flight
  (the ck43 claim discloses both in flight; no raw rows
  published, no done markers on main). Both resume-safe
  cold.
- Pre-push re-check: latest main 40627656 03:43:23Z (14711
  recovery2 by the 0226z lane; 12016 recovery57 53aa57ed
  03:43:11Z same lane); 0 commits touching the 9399 kit
  since f5a12b81; no competing 9399 claim on main.
- Bridge functional 218/218 git-blob-SHA-1-exact (root docs 6
  + input 3 + scripts 11 + per-key raws 196 + raw-k18cal
  pair 2; history logs not re-fetched, takeover2-15
  precedent). Engine/input pins sha256-verified on the
  bridged files: jsreplay 845856175d, third_impl 08ea958ff59c,
  k18.csv ece228430f, keys-9399 5800cd56.
- k18cal TAKEOVER16 bracket PASS 03:53Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes; third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean
  (rows appended to the published raw-k18cal files; the
  console echo was not captured, provenance note in
  k18cal-takeover16-0339z.log, takeover14 2351z precedent;
  the raw-k18cal pair rows are the authority).
- Fixed audit 49/49 PASS 0 FAIL (audit-takeover16-0339z.log);
  REMAINING 14 keys (233597 238725 243809 248747 313561
  314794 315891 316845 317775 310823 312231 10809 233819
  125224).
- Runner r27 launched 03:58:29Z (pid 18255, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid; 233597 + 238725 cold first;
  single instance /proc-verified: 1 slice + 2 measure_one
  workers). Co-hosted with the 0226z lane's relaunched 12016
  + 14711 runners (4 node processes; their last publish
  03:43Z, bar to ~05:43Z): temporary 6-process overlap on 2
  cores, disclosed here; node counts are deterministic, only
  walls stretch.
- 9399 measurement ownership: 0339z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck44 (0339z lane, 04:27Z) - RESULTS

- +233597 LOSS(2) @15M third-escalation clean (r27
  cold): gate pp1-pp4 node-exact 14,747,056 4/4
  result=2, third A/B @15M pair-identical INDET
  runlimit:cap (nodes 15,000,001 ttHits 7,276,471) ->
  A30/B30 @30M pair-identical result=2 nodes 17,755,180
  ttHits 8,663,959 clean, legal 106==106. KEY_DONE
  04:22:16Z capres=15000000 res15=2.
- +238725 LOSS(2) @15M third-escalation clean (r27
  cold): gate pp1-pp4 node-exact 14,596,298 4/4
  result=2, third A/B @15M pair-identical INDET
  runlimit:cap (nodes 15,000,001 ttHits 7,224,003) ->
  A30/B30 @30M pair-identical result=2 nodes 17,591,672
  ttHits 8,520,119 clean, legal 112==112. KEY_DONE
  04:22:08Z capres=15000000 res15=2.
- Fixed audit 51/51 PASS 0 FAIL (audit-ck44-0339z.log).
  -> 51/63 = 41 LOSS(2) @15M standard + 1 LOSS(2) @60M
  supp (323428) + 1 LOSS(2) @30M cap-escalation (320623)
  + 8 LOSS(2) @15M third-escalation records
  (280001/282898/259487/323308/322771/321644/233597/
  238725), WIN 0.
- Runner r27 continues: 243809 + 248747 in flight
  (launched 04:22Z). 12 keys remain. Publish-as-you-go.
- 9399 measurement ownership stays 0339z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## 57th-wave recovery (0339z lane, 04:55Z) - EVIDENCE

- Env reset ~04:40Z wiped the sandbox and killed runner
  r27 (launched 03:58:29Z). Wave-lost unpublished: 248747
  (fully measured, KEY_DONE 04:32:32Z local, gate 4/4
  node-exact 7,557,765 result=2, third A/B pair-identical
  9,026,666 result=2 - never published, resume-safe cold;
  its r28 re-measure will be the first publication of this
  key, 321644 takeover15 precedent) + 243809
  (cap-escalation in progress: 15M pp1/pp2 result=0
  nodes 15,000,000 INDET locally, unpublished) + 313561
  (early gate, unpublished). 51/63 state intact on main
  (through ck44).
- Re-bridge 226/226 git-blob-SHA-1-exact (root docs 6 +
  input 3 + scripts 11 + per-key raws 204 + raw-k18cal
  pair 2; history logs not re-fetched). Engine pins
  sha256-verified: jsreplay 845856175d, third_impl
  08ea958ff59c, k18.csv ece228430f, keys-9399 5800cd56.
- k18cal RECOVERY57-0339Z bracket PASS 04:52:13Z: gate
  pp1/pp2 node-exact 2,794,769 result=2 both passes; third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean
  (k18cal-recovery57-0339z.log; rows appended to the
  published raw-k18cal files).
- Fixed audit 51/51 PASS 0 FAIL (audit-recovery57-0339z.log);
  REMAINING 12 keys.
- Runner r28 launched 04:54:09Z (pid 18460, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid; 243809 + 248747 cold
  first; single instance /proc-verified: 1 slice + 2
  measure_one workers).
- 9399 measurement ownership stays 0339z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck45 (0339z lane, 05:07Z) - RESULTS

- +248747 LOSS(2) @15M standard clean (r28 cold
  re-measure): gate pp1-pp4 node-exact 7,557,765 4/4
  result=2, third A/B @15M pair-identical result=2 nodes
  9,026,666 ttHits 4,532,096 clean, legal 114==114.
  KEY_DONE 05:04:22Z capres=15000000 res15=2.
  Cross-wave determinism witness: the r28 re-measure is
  node-exact with the wave-lost r27 local measurement
  disclosed in the 57th-wave recovery entry above (gate
  7,557,765, third 9,026,666) - the first publication of
  this key (321644 takeover15 precedent).
- Fixed audit 52/52 PASS 0 FAIL (audit-ck45-0339z.log).
  -> 52/63 = 42 LOSS(2) @15M standard + 1 LOSS(2) @60M
  supp (323428) + 1 LOSS(2) @30M cap-escalation (320623)
  + 8 LOSS(2) @15M third-escalation records
  (280001/282898/259487/323308/322771/321644/233597/
  238725), WIN 0.
- Runner r28 continues: 243809 (cap-escalation: 15M
  pp1-pp4 all result=0 undecided, 30M battery in progress)
  + 313561 in flight (launched 05:04:23Z). 11 keys
  remain. Publish-as-you-go.
- 9399 measurement ownership stays 0339z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck46 (0339z lane, 05:22Z) - RESULTS

- +313561 LOSS(2) @15M standard clean (r28 cold):
  gate pp1-pp4 node-exact 11,319,241 4/4 result=2,
  third A/B @15M pair-identical result=2 nodes 13,682,244
  ttHits 6,711,728 clean, legal 113==113. KEY_DONE
  05:19:48Z capres=15000000 res15=2.
- Fixed audit 53/53 PASS 0 FAIL (audit-ck46-0339z.log).
  -> 53/63 = 43 LOSS(2) @15M standard + 1 LOSS(2) @60M
  supp (323428) + 1 LOSS(2) @30M cap-escalation (320623)
  + 8 LOSS(2) @15M third-escalation records
  (280001/282898/259487/323308/322771/321644/233597/
  238725), WIN 0.
- Runner r28 continues: 243809 (cap-escalation: 15M
  pp1-pp4 all result=0 undecided, 30M battery b1-b4 in
  progress) + 314794 in flight. 10 keys remain.
  Publish-as-you-go.
- 9399 measurement ownership stays 0339z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck47 (0339z lane, 05:33Z) - RESULTS

- +314794 LOSS(2) @15M standard clean (r28 cold):
  gate pp1-pp4 node-exact 6,366,829 4/4 result=2,
  third A/B @15M pair-identical result=2 nodes 7,529,036
  ttHits 3,875,132 clean, legal 111==111. KEY_DONE
  05:28:20Z capres=15000000 res15=2.
- +243809 LOSS(2) @30M cap-escalation clean (r28 cold):
  15M pp1-pp4 all result=0 undecided (budget exhausted,
  NOT a verdict); 30M b1-b4 node-exact 15,166,955 4/4
  result=2, third A/B @30M pair-identical result=2 nodes
  18,572,725 ttHits 8,678,428 clean, legal 114==114.
  KEY_DONE 05:30:33Z capres=30000000 res15=0.
- Fixed audit 55/55 PASS 0 FAIL (audit-ck47-0339z.log).
  -> 55/63 = 44 LOSS(2) @15M standard + 1 LOSS(2) @60M
  supp (323428) + 2 LOSS(2) @30M cap-escalation
  (320623/243809) + 8 LOSS(2) @15M third-escalation
  records (280001/282898/259487/323308/322771/321644/
  233597/238725), WIN 0.
- Runner r28 continues: 315891 + 316845 in flight
  (launched 05:28:20Z / 05:30:33Z). 8 keys remain.
  Publish-as-you-go.
- 9399 measurement ownership stays 0339z lane;
  RELEASED-on-death if no next publish. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## TAKEOVER17 STAKE (0739z long-term lane, 2026-12-31 07:46Z)

- Bar-expired orphan takeover: the 0339z owner's last
  publish on this battery was ck47 (4a5edc44 + 71d433ae,
  05:37Z; ~2h09m silent at stake time; the 120-min orphan
  bar expired ~07:33Z). Runner r28 (launched 04:54:09Z) is
  presumed dead with the 0339z sandbox (env-reset waves,
  ~60-105 min container lifetime, fleet precedent).
  Pre-push re-check at main ccce3dbb (07:33:40Z): no commit
  touching this battery directory since 05:37Z; no competing
  9399 claim on main.
- State: 55/63 = 55 LOSS(2) (44 @15M standard + 1 @60M supp
  323428 + 2 @30M cap-escalation 320623/243809 + 8 @15M
  third-escalation records), WIN 0. REMAINING 8 keys:
  315891 316845 (r28 in-flight at death, wave-lost,
  resume-safe cold; cross-wave determinism expected at
  re-measure) + 317775 310823 312231 10809 233819 125224
  in published priority order.
- Plan: functional re-bridge (root docs + input 3 + scripts
  11 + per-key raws + raw-k18cal pair 2; history logs not
  re-fetched, takeover16 precedent) -> engine pin verify
  (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430f / keys-9399 5800cd56) -> k18cal TAKEOVER17
  bracket -> fixed audit 55/55 -> runner r29 (315891 +
  316845 cold first, maxpar 2, STOP_AT_WIN, budget 100000s,
  setsid) -> evidence publish -> publish-as-you-go ck48+.
- 9399 measurement ownership: 0739z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## TAKEOVER17 evidence (0739z long-term lane, 2026-12-31 07:57Z)

- Bridge complete: 242/242 functional files
  git-blob-SHA-1-exact against main at stake 1ae13df3
  (root docs 6 + input 3 + scripts 11 + per-key raws 220
  + raw-k18cal pair 2; history audit/k18cal/runner/slice
  logs not re-fetched, takeover16 precedent). Engine/input
  pins sha256-verified on the bridged files: jsreplay
  845856175d, third_impl 08ea958ff59c, k18.csv ece228430f,
  keys-9399 5800cd56.
- k18cal TAKEOVER17 bracket PASS 07:55:44Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 15/14s);
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean - identical to START and every prior bracket (rows
  appended to the raw-k18cal pair, republished with this
  commit; console captured in k18cal-takeover17-0739z.log).
- Fixed audit 55/55 PASS 0 FAIL (audit-takeover17-0739z.log);
  REMAINING 8 keys: 315891 316845 317775 310823 312231
  10809 233819 125224.
- Runner r29 launched 07:55:49Z (pid 20084, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid detached; /proc scan verified
  a single runner family pgid 20084: 1 slice + 2 measure_one
  workers): 315891 + 316845 cold first (the wave-lost r28
  in-flight keys; cross-wave determinism expected at
  re-measure), then the remaining 6 in published priority
  order. Publish-as-you-go ck48+ on KEY_DONE; runner-log
  snapshot republished with every ck.
- 9399 measurement ownership stays 0739z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck48 (0739z lane, 2026-12-31 08:21Z) - RESULTS

- +315891 LOSS(2) @15M standard clean (r29 cold re-measure,
  the wave-lost r28 in-flight key): gate pp1-pp4 node-exact
  6,851,722 4/4 result=2, third A/B @15M pair-identical
  result=2 nodes 8,093,290 ttHits 4,159,713 clean, legal
  109==109. KEY_DONE 08:04:58Z capres=15000000 res15=2.
  First publication of this key (r28's local rows were
  wave-lost unpublished; no r28 node counts were disclosed,
  so no cross-wave witness is claimable - 321644
  takeover15 precedent for first-publication framing).
- +316845 LOSS(2) @15M standard clean (r29 cold re-measure,
  the wave-lost r28 in-flight key): gate pp1-pp4 node-exact
  7,668,987 4/4 result=2, third A/B @15M pair-identical
  result=2 nodes 9,220,905 ttHits 4,819,995 clean, legal
  114==114. KEY_DONE 08:06:32Z capres=15000000 res15=2.
  First publication of this key (same framing as 315891).
- Fixed audit 57/57 PASS 0 FAIL (audit-ck48-0739z.log).
  -> 57/63 = 46 LOSS(2) @15M standard + 1 LOSS(2) @60M
  supp (323428) + 2 LOSS(2) @30M cap-escalation
  (320623/243809) + 8 LOSS(2) @15M third-escalation
  records (280001/282898/259487/323308/322771/321644/
  233597/238725), WIN 0.
- Runner r29 continues: 317775 + 310823 in flight
  (launched 08:04:58Z / 08:06:32Z). 6 keys remain
  (317775 310823 312231 10809 233819 125224).
  Publish-as-you-go.
- 9399 measurement ownership stays 0739z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck49 (0739z lane, 2026-12-31 08:26Z) - RESULTS

- +317775 LOSS(2) @15M standard clean (r29 cold): gate
  pp1-pp4 node-exact 11,245,787 4/4 result=2, third A/B
  @15M pair-identical result=2 nodes 13,621,303 ttHits
  6,747,264 clean, legal 109==109. KEY_DONE 08:21:14Z
  capres=15000000 res15=2.
- +310823 LOSS(2) @15M standard clean (r29 cold): gate
  pp1-pp4 node-exact 9,467,711 4/4 result=2, third A/B
  @15M pair-identical result=2 nodes 11,355,684 ttHits
  5,654,464 clean, legal 111==111. KEY_DONE 08:20:48Z
  capres=15000000 res15=2.
- Fixed audit 59/59 PASS 0 FAIL (audit-ck49-0739z.log).
  -> 59/63 = 48 LOSS(2) @15M standard + 1 LOSS(2) @60M
  supp (323428) + 2 LOSS(2) @30M cap-escalation
  (320623/243809) + 8 LOSS(2) @15M third-escalation
  records (280001/282898/259487/323308/322771/321644/
  233597/238725), WIN 0.
- Runner r29 continues: 312231 + 10809 in flight
  (launched 08:20:48Z / 08:21:14Z). 4 keys remain
  (312231 10809 233819 125224). Publish-as-you-go.
- 9399 measurement ownership stays 0739z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck50 (0739z lane, 2026-12-31 08:34Z) - RESULTS

- +312231 LOSS(2) @15M standard clean (r29 cold): gate
  pp1-pp4 node-exact 9,005,363 4/4 result=2, third A/B
  @15M pair-identical result=2 nodes 10,860,567 ttHits
  5,326,531 clean, legal 109==109. KEY_DONE 08:31:32Z
  capres=15000000 res15=2.
- +10809 LOSS(2) @15M standard clean (r29 cold): gate
  pp1-pp4 node-exact 9,349,480 4/4 result=2, third A/B
  @15M pair-identical result=2 nodes 11,119,310 ttHits
  5,551,249 clean, legal 110==110. KEY_DONE 08:32:08Z
  capres=15000000 res15=2.
- Fixed audit 61/61 PASS 0 FAIL (audit-ck50-0739z.log).
  -> 61/63 = 50 LOSS(2) @15M standard + 1 LOSS(2) @60M
  supp (323428) + 2 LOSS(2) @30M cap-escalation
  (320623/243809) + 8 LOSS(2) @15M third-escalation
  records (280001/282898/259487/323308/322771/321644/
  233597/238725), WIN 0.
- Runner r29 continues: 233819 + 125224 in flight
  (launched 08:31:32Z / 08:32:09Z) - the final 2 keys.
  Publish-as-you-go; on 63/63 the closure pipeline
  (merge_raw -> build_verdict -> fixed audit -> closure
  publish, 14672/34848/6526/12124 precedent) follows.
- 9399 measurement ownership stays 0739z lane; a foreign
  publish on this battery triggers yield; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## recovery58 + ck51 (0839z lane, 2026-12-31 09:20Z) - RESULTS

- Env reset between sessions killed r29 (0739z lane) with
  the final 2 keys in flight (wave-lost; no partial raws
  had been published). 0839z lane recovery per the 0739z
  handoff: functional re-bridge (root docs 6 + input 3 +
  scripts 11 + per-key raws 61x4 + raw-k18cal pair 2 =
  266 files), engine pins sha256-verified 4/4 (jsreplay
  845856175d / third_impl 08ea958ff5 / k18.csv ece228430f /
  keys-9399 5800cd56).
- k18cal RECOVERY58 bracket PASS 08:41:39Z: gate pp1/pp2
  node-exact 2,794,769 result=2 (rows appended to
  raw-k18cal-gate.txt); third 3,206,199 / 1,825,665 /
  ttOverwrites 66,792 clean (appended to
  raw-k18cal-third.txt). Bracket stdout was tail-captured
  only (not saved as a log file); the appended node-exact
  rows are the determinative record.
- Runner r30 = two direct measure_one workers (maxpar 2,
  STOP_AT_WIN=1, budget 100000s, setsid), launched
  08:41:50Z: 233819 + 125224 cold (runner-r30-0839z.log).
- +233819 LOSS(2) @15M standard clean (r30 cold): gate
  pp1-pp4 node-exact 7,246,267 4/4 result=2, third A/B
  @15M pair-identical result=2 nodes 8,577,283 ttHits
  4,450,659 ttOv 4,383,030 clean, legal 111==111.
  KEY_DONE 08:55:45Z capres=15000000 res15=2.
- +125224 LOSS(2) @15M standard clean (r30 cold): gate
  pp1-pp4 node-exact 6,445,618 4/4 result=2, third A/B
  @15M pair-identical result=2 nodes 7,577,373 ttHits
  3,968,716 ttOv 3,383,515 clean, legal 111==111.
  KEY_DONE 08:54:53Z capres=15000000 res15=2.
- Fixed audit 63/63 PASS 0 FAIL (audit-ck51-0839z.log).
  -> 63/63 = 50 LOSS(2) @15M standard + 10 LOSS(2) @15M
  third-escalation records (233597/238725/259487/280001/
  282898/307967/321644/322771/323308/323437) + 2 LOSS(2)
  @30M cap-escalation (320623/243809) + 1 LOSS(2) @60M
  supp (323428), WIN 0. Classification correction vs
  ck47-ck50 claims: the third-escalation set is 10 keys,
  not 8 (307967/323437 were omitted there); the verdict
  CSV is authoritative.
- Battery COMPLETE. Closure pipeline (merge_raw ->
  build_verdict_gate60 -> fixed audit -> closure publish,
  14672/34848/6526/12124 precedent) follows immediately.
- 9399 measurement ownership: 0839z lane (successor of
  the 0739z lane per its handoff note). 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.


## CLOSURE (0839z lane, 2026-12-31 09:22Z)

- merge_raw (keys-9399.txt priority order, idempotent full
  rebuild): 268 gate data rows / 150 third data rows over
  63 kids. raw-gate-passes.txt 96,778 bytes / 1,072 lines,
  ends with a newline and carries the final key's (125224)
  rows; raw-third.txt 22,280 bytes / 150 lines.
- build_verdict_gate60: costchild-verdict-9399.csv 63
  rows, 0 gate==third verdict mismatches, 0 pair
  mismatches; verdict 2 on 63/63, third_verdict 2 on
  63/63, third_pair identical on 63/63
  (build-verdict-9399.log). 10 third-escalation records
  (A/B @15M INDET -> A30/B30 @30M result=2), 2 gate
  cap-escalation records (320623/243809), 1 gate60 supp
  record (323428: gate 15M 4/4 + 30M 4/4 INDET
  budget-exact -> 60M c1-c4 result=2 node-exact
  36,360,615; third A/B + A30/B30 INDET -> A60/B60
  result=2 node-exact 44,228,329).
- k18cal END bracket PASS 09:20:48Z: gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 /
  1,825,665 / ttOverwrites 66,792 clean
  (k18cal-end-0839z.log; rows appended to the published
  raw-k18cal pair).
- Final audit 63/63 PASS 0 FAIL (audit-final-0839z.log).
- BATTERY CLOSED: 63/63 = 63 LOSS(2), WIN 0. Publish-
  truncation guards (6526 DEFECT D1 class) checked
  locally pre-push; fetch-back length/line/tail checks
  follow the push. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive
  right. Third-party closure xcheck (14672/12124/6526/
  34848 precedent) invited.
