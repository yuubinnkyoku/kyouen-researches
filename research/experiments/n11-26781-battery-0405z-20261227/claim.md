claim (0405z): class-26781 battery - u62-band viable_rank 194 =
26781@62 from-scratch battery.

- Queue state at stake: rank 194 = 26781@62 per
  queue-prestage-r190-211.csv (2045z citation-xcheck kit; 62
  unknown, serves_closure 10 classes, dual_service_keys 9,
  dual_with_claimed 7). Rank 190 = 24707 STOP_AT_WIN terminal 7/62
  (WIN child 773819, 0215z lane, ck4 at 04:1xZ); 191 = 26226
  CLOSED (0305z, closure 8f4b65a3); 192 = 26881 STOP_AT_WIN
  terminal 1/62 (WIN child 556254, 0305z lane, ck1 d3cf9b0a);
  193 = 26779 citation-closable (816226 WIN row, 0900z baseline
  registry, 26060 kit) and skipped here per the
  8816/26782/7486/9435 citation precedent (adjudication remains
  the chain owner's exclusive right). search_commits "26781" at
  the pre-stake re-check: 1 hit only (the 24707 stake's
  serves-closure mention); no 26781 claim, experiment directory
  or battery commit existed.
- Keys: 62 keys from the 2045z prestage keys-26781.txt (sha256
  62aad7b42144827449aef5fdd3f29a72e12f173c71bb0253a772dcaa61244fa1,
  verified on fetch), legal mean 108.419 (min 96 max 115), 0 dup
  s5_index, 0 dup key, 0 winchild. Extraction filter reproduction
  4/4 byte-exact this session (keys-26781 / keys-26226 /
  keys-24707 / keys-26881 all reproduced from the worklist
  next-bracket-children-r6-u62.csv; git blob sha1
  121584c039ce3b9c59ef7c7f2942ebcf45587347 verified after CRLF
  restore). Registry cross-check: 0 hits vs the 86-row
  published-winchild-registry.csv AND the 29-row addendum-9
  draft WIN kids AND the new WINs 556600/655219/561426/507434
  (20117/26226 closures, 16957 battery) AND 773819/556254
  (24707/26881 terminals this hour).
- Serves-closure {15831, 17044, 24707, 25487, 26060, 26516,
  26776, 26779, 26781, 26782}: 9 dual-service keys (831047/26782,
  528746/17044, 831028/26776, 831044/26779, 773825/24707,
  800302/25487, 816230/26060, 826475/26516, 535367/15831;
  identities confirmed by serves_classes lookup in the worklist
  and key-set intersection against the published partner kits).
  Exactly 1 prior measurement exists: 800302 = LOSS(2) @15M in
  the 25487-26776 battery (n11-25487-26776-battery-2010z-20261218,
  costchild-verdict row: gate 2,988,960 / third 3,402,219, legal
  96, pair identical); it is re-measured here cold as a cross-kit
  node-exact reproduction (820235-in-26881 / 532507-in-17093
  precedent). 61 cold-starts. 773825 sits at position 8 of the
  in-flight 24707 keyset; the 24707 battery went STOP_AT_WIN
  terminal 7/62 without measuring it (in-flight completions were
  562235 + 773822), so it is a cold-start here.
  Partner-class state: 26782 citation-closable (double WIN
  826480 + 831029, 0900z registry); 26779 citation-closable
  (816226 WIN, 26060 kit); 24707 STOP_AT_WIN terminal with WIN
  child 773819 (serves {24707, 26776}, not this class); the
  15831/17044/26060/26516/25487-26776 partner verdict CSVs were
  swept and contain none of this battery's dual keys except the
  disclosed 800302.
- Kit: sed 26226 -> 26781 from the 26226 kit closure state
  (8f4b65a3; 0 natural 26781 tokens in the 26226 originals,
  inverse roundtrip 6/6 byte-exact, engine pins unchanged:
  jsreplay 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- k18cal START PASS on this sandbox host (gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean); fixed audit 0/0 PASS
  0 FAIL; runner per parallel_slice_26781.sh (maxpar 2,
  done-marker skip, STOP_AT_WIN, budget 100000s, setsid
  detached).
- 26781 measurement owned by this sandbox lane (0405z lineage,
  long-term lane); parallel instances should not duplicate; a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

## Takeover (0805z long-term lane, 2026-12-27)

Orphan takeover of the stalled 0405z battery per the
12741/23766/20117 takeover precedents: last battery-path commit
ck10 9b58d095 05:57:28Z, 2h13m+ silence vs the ~120 min orphan bar
at the 08:10Z pre-takeover re-check (search_commits "26781" since
05:57Z: 0 battery commits; the 0405z session sandbox is gone and
runner r2 died with it; in-flight 793961 + 791709 partials lost
with no done markers -> resume-safe cold re-measurement, 474374
precedent). Published ground truth at takeover: 20/62 done, 20
LOSS(2), WIN 0. Bridge kit 127/127 git blob sha1-exact vs fresh
listings (engine pins unchanged: jsreplay 845856175d... /
third_impl 08ea958ff59c... / k18.csv ece228430fce...; MANIFEST
16/17 OK, expected drift only on battery-log.md and the two
raw-k18cal files that take new bracket rows). k18cal START
takeover bracket PASS 08:31:31Z (gate pp1/pp2 node-exact
2,794,769 result=2, third 3,206,199 / ttHits 1,825,665 / ttOv
66,792 clean - identical to both 0405z brackets). Fixed audit
20/20 PASS 0 FAIL on the re-bridged raws
(audit-takeover-0805z.log). Measurement ownership moves to the
0805z sandbox lineage; a foreign publish on this kit triggers
yield per the first-claim precedent. 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch.

Takeover addendum (1130z, 2026-12-27): orphan takeover of this
battery - the 0805z lane's runner r5 died with its session
sandbox after ck15 (09:53:24Z, 31/62); ~134 min publish silence
vs the ~120 min orphan bar (12741/23766/20117/29762/33069/30541
precedents). Kit re-bridged 171/171 blob-sha1-exact from main
(16 kit files + 31 published per-key raw sets x5 + battery-log +
raw-k18cal pair; 20 historical audit/k18cal/runner logs already
on main not re-bridged), engine pins unchanged, k18cal TAKEOVER
bracket PASS 12:06:03Z (gate 2,794,769 node-exact pp1/pp2,
third 3,206,199/ttHits 1,825,665/ttOv 66,792 clean), fixed
audit 31/31 PASS 0 FAIL. In-flight 810161 + 806746 resume-safe
cold. Runner r6 (maxpar 2, STOP_AT_WIN, budget 100000s, setsid
detached) continues from 31/62 (31 LOSS(2), WIN 0); this
sandbox lane also owns the 30541 r2 runner (4 node processes
on 2 cores total, within the 4-parallel guideline, wall-time
impact disclosed); measurement ownership moves to the 1130z
sandbox lineage, foreign publish triggers yield per the
first-claim precedent. 11x11 empty board UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch.

Recovery addendum 2 (1130z, 2026-12-27, ~12:18Z reset): the
same env reset that killed the 30541 r2 runner also killed
this battery's runner r6 (launched 12:06:40Z). In-flight
810161 + 806746 resume-safe cold; zero completed-but-
unpublished keys, measured-evidence loss zero. Kit re-bridged
171/171 blob-sha1-exact, engine pins unchanged, k18cal
RECOVERY bracket PASS 12:51:09Z, fixed audit 31/31 PASS
0 FAIL. Runner r7 relaunches on the same protocol (maxpar 2,
STOP_AT_WIN, budget 100000s, setsid detached). 11x11 empty
board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch.

Takeover addendum 2 (1730z, 2026-12-27): orphan takeover of
this battery - the 1130z lane's runner r7 died with its
session sandbox after ck16 (e041a1b2 13:17:04Z, 32/62);
~4h30m publish silence vs the ~120 min orphan bar
(12741/23766/20117/29762/33069/30541 takeover precedents).
Kit re-bridged 177/177 blob-sha1-exact from main (16 kit
files + 32 published per-key raw sets x5 + battery-log +
raw-k18cal pair + runner-r7.log; 20 historical
audit/k18cal/runner logs already on main not re-bridged per
the 1130z precedent), engine pins unchanged (jsreplay
845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce),
k18cal TAKEOVER bracket PASS 17:45:00Z (gate 2,794,769
node-exact pp1/pp2, third 3,206,199/ttHits 1,825,665/ttOv
66,792 clean), fixed audit 32/32 PASS 0 FAIL
(audit-takeover-1730z.log). In-flight 810161 + 805289
resume-safe cold. Runner incident (disclosed): the first two
relaunch attempts both backgrounded live runner trees
(17:45:32Z, ~3 min of concurrent measure_one on the same two
keys) because the launcher's log-file redirect is
asynchronously visible and masked the first start (same
class as the 04:11Z incident); both trees killed 17:47Z, all
partial gate/legal/third/slice files of 810161 + 805289
deleted, zero done markers touched, zero published files
affected. Lesson: count runner instances via /proc cmdline,
not the log file, before walking away. Clean runner r8
relaunched 17:48:08Z (single instance, maxpar 2, STOP_AT_WIN,
budget 100000s, setsid detached) on 810161 + 805289 cold.
Measurement ownership moves to the 1730z sandbox lineage; a
foreign publish on this kit triggers yield per the
first-claim precedent. 11x11 empty board UNKNOWN; verdicts
NOT consumed; all rows adoption-pending scratch.

Recovery addendum 3 (1730z, 2026-12-27, ~18:25Z reset): the
~18:25Z env-reset wave wiped this session's work tree with
runner r8 mid-flight (810161 + 822332 resume-safe cold, no done
markers, zero measured-evidence loss - ck17-ck20 were all
published pre-reset). Kit re-bridged 190/190 blob-sha1-exact
from main (essentials + 36 done markers first, runner relaunched
only after the done-marker count matched the published 36/36 -
the 0805z r4 incident protocol; then the 144 done-key raws;
the 2 raw-k18cal files carry the new RECOVERY bracket rows).
Engine pins unchanged. k18cal RECOVERY bracket PASS 18:30:53Z
(gate pp1/pp2 node-exact 2,794,769 result=2, third
3,206,199/ttHits 1,825,665/ttOv 66,792 clean). Runner r9
relaunched 18:31:18Z (single instance verified via /proc
cmdline, maxpar 2, STOP_AT_WIN, budget 100000s, setsid) on
810161 + 822332 cold. 11x11 empty board UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch.

Takeover2 addendum (2150z lane, 2026-12-27, 22:05Z): orphan
takeover2 - last battery publish ck25 65b861ff 19:22:13Z (~2h40m
silence vs the ~120 min orphan bar); runner r9 died with the
1730z session sandbox; in-flight 810161 (30M battery third A/B,
no done marker) resume-safe cold. Published ground truth 41/62
done, 41 LOSS(2), WIN 0. Kit re-bridged 231/231 git blob SHA-1
exact from main; engine pins unchanged (jsreplay 845856175d /
third_impl 08ea958ff59c / k18.csv ece228430fce / keys-26781
62aad7b4). k18cal TAKEOVER2 bracket PASS 22:03:36Z (gate pp1/pp2
node-exact 2,794,769 result=2, third 3,206,199/ttHits
1,825,665/ttOv 66,792 clean). Fixed audit 41/41 PASS 0 FAIL
(audit-takeover2-2150z.log). Runner r10 next (single instance
via /proc cmdline check, maxpar 2, STOP_AT_WIN, budget 100000s,
setsid detached) on 810161 + 50900 cold. Measurement ownership
moves to the 2150z sandbox lineage; a foreign publish on this
kit triggers yield per the first-claim precedent. 11x11 empty
board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch.

Recovery2 addendum (2150z lane, 2026-12-27, ~23:00Z): ~22:51Z
env reset (9th wave) killed the sandbox with runner r10
mid-flight; published evidence loss zero (publish-as-you-go).
Lost in-flight only, all resume-safe cold: 810161 (30M battery
b-phase, no done marker), 817387 (completed 22:47:48Z,
unpublished - re-measured), 829604+ (not started). Kit
re-bridged from main: KIT + 43 DONE markers + 129
GATE/LEGAL/THIRD per-key raws + raw-k18cal pair + k18cal
history logs, 194 files git blob SHA-1 exact, 0 mismatch;
engine pins unchanged (jsreplay 845856175d / third_impl
08ea958ff59c / k18.csv ece228430fce / keys-26781 62aad7b4).
k18cal RECOVERY2 bracket PASS 23:00:11Z (gate pp1/pp2
node-exact 2,794,769 result=2, third 3,206,199/ttHits
1,825,665/ttOv 66,792 clean). Fixed audit 44/44 PASS 0 FAIL
(audit-recovery2-r11-2300z.log). Runner r11 relaunched
23:00:23Z (single instance via /proc cmdline, maxpar 2,
STOP_AT_WIN, budget 100000s, setsid detached) on 810161 +
817387 cold; 817387 re-measured LOSS(2) @15M standard clean
23:21:12Z (gate 10,169,913 4/4 node-exact, third A/B
11,978,038 pair-identical clean, legal 109=109) -> 44/62
done, 44 LOSS(2), WIN 0. 11x11 empty board UNKNOWN; verdicts
NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

Takeover3 addendum (0345z lane, 2026-12-28, 03:57Z): orphan
takeover3 - last battery publish ck28 8a63bbac 23:46:13Z
(~4h10m silence vs the ~120 min orphan bar; 12741/23766/20117/
29762/33069/30541 takeover precedents); runner r11 died with
the 2150z session sandbox; in-flight 810161 (30M battery
b-phase, no done marker) + 828848 (not started) resume-safe
cold, zero measured-evidence loss. Published ground truth
45/62 done, 45 LOSS(2), WIN 0. Kit re-bridged 282/282 git
blob SHA-1 exact from main (kit scripts/input/claim + 45 done
markers + per-key gate/legal/third/slice raws + battery-log +
raw-k18cal pair + historical audit/k18cal/runner logs);
engine pins unchanged (jsreplay 845856175d / third_impl
08ea958ff59c / k18.csv ece228430fce / keys-26781 62aad7b4).
k18cal TAKEOVER3 bracket PASS 03:55:42Z (gate pp1/pp2
node-exact 2,794,769 result=2, third 3,206,199/ttHits
1,825,665/ttOv 66,792 clean). Fixed audit 45/45 PASS 0 FAIL
(audit-takeover3-0345z.log). Runner r12 next (single instance
via /proc cmdline check, maxpar 2, STOP_AT_WIN, budget
100000s, setsid detached) on 810161 + 828848 cold.
Measurement ownership moves to the 0345z sandbox lineage; a
foreign publish on this kit triggers yield per the
first-claim precedent. 11x11 empty board UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

Recovery3 addendum (0345z lane, 2026-12-28, ~04:45Z reset):
the 12th-wave env reset wiped this session's work tree with
runner r12 mid-flight. Lost in-flight only, all resume-safe
cold: 810161 (30M battery b-phase, no done marker) + 270488
(launched 04:34:23Z, no done marker); zero completed-but-
unpublished keys - ck29-ck32 were all published pre-reset
(publish-as-you-go). Kit re-bridged 309/309 git blob SHA-1
exact from main (kit scripts/input/claim + 49 done markers +
per-key gate/legal/third/slice raws + battery-log + raw-k18cal
pair + historical audit/k18cal/runner logs); engine pins
unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
k18.csv ece228430fce / keys-26781 62aad7b4). k18cal RECOVERY3
bracket PASS 05:03:08Z (gate pp1/pp2 node-exact 2,794,769
result=2, third 3,206,199/ttHits 1,825,665/ttOv 66,792
clean). Fixed audit 49/49 PASS 0 FAIL
(audit-recovery3-0345z.log). Runner r13 relaunches on the same
protocol (maxpar 2, STOP_AT_WIN, budget 100000s, setsid
detached) on 810161 + 270488 cold. 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

Takeover4 addendum (0738z long-term lane, 2026-12-28): orphan
takeover - last publish ck33 c184e7af 05:20:52Z (50/62), ~2h40m
silence vs the 120 min orphan bar (r13, launched 05:05:05Z,
killed by the 13th-wave env reset ~06:05Z; no recovery publish
from the 0345z lineage since). Bridge 318/318 git-blob-exact
from main (kit docs/scripts/input + 50 done markers + per-key
gate/legal/third/slice raws + battery-log + raw-k18cal pair +
historical audit/k18cal/runner logs); engine pins unchanged
(jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
ece228430fce / keys-26781 62aad7b4). k18cal TAKEOVER4 bracket
PASS 07:59:30Z (gate pp1/pp2 node-exact 2,794,769 result=2,
third 3,206,199/ttHits 1,825,665/ttOv 66,792 clean). Fixed
audit 50/50 PASS 0 FAIL (audit-takeover4-0738z.log). Lost
in-flight only, resume-safe cold: 810161 (30M battery b-phase,
no done marker) + 614211 (launched 05:16:47Z, no done marker);
zero completed-but-unpublished keys. Runner r14 next (maxpar 2,
STOP_AT_WIN, budget 100000s, setsid detached) on the 12
remaining keys (810161 614211 830970 810478 732075 625339
537830 164564 442920 357857 260415 153930). Measurement
ownership moves to the 0738z sandbox lineage; a foreign publish
on this kit triggers yield per the first-claim precedent. 11x11
empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

Recovery4 addendum (0738z long-term lane, 2026-12-28): 15th-wave
env reset (~08:38Z) wiped the work tree with runner r14
mid-flight; in-flight 810161 (30M battery b-phase, no done
marker) + 810478 (15M pp phase, no done marker) resume-safe
cold; zero completed-but-unpublished keys (ck34-ck35 published
pre-reset). Bridge 333/333 git-blob-exact from main; engine
pins unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
k18.csv ece228430fce / keys-26781 62aad7b4). k18cal RECOVERY4
bracket PASS 08:59:52Z, re-run captured 09:03:00Z
(k18cal-recovery4-0738z.log; gate pp1/pp2 node-exact 2,794,769
result=2, third 3,206,199/ttHits 1,825,665/ttOv 66,792 clean).
Fixed audit 52/52 PASS 0 FAIL (audit-recovery4-0738z.log).
Runner r15 next (maxpar 2, STOP_AT_WIN, budget 100000s, setsid
detached) on the 10 remaining keys (810161 810478 732075 625339
537830 164564 442920 357857 260415 153930). 11x11 empty board
UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

Takeover5 addendum (1130z long-term lane, 2026-12-28): orphan
takeover5 - last publish ck36 e0308423 09:23:13Z (53/62), ~2h10m
silence vs the 120 min orphan bar (r15, launched 09:03:00Z per
recovery4, died with the 0738z session in the ~09:21Z 16th-wave
reset; ck36 09:23:13Z was the 0738z lineage's last act, no
recovery publish since; 32518/33069/29762 takeover precedents).
Bridge 342/342 git blob SHA-1 exact from main (kit docs/scripts/
input + 53 done markers + per-key gate/legal/third/slice raws +
battery-log + raw-k18cal pair + historical audit/k18cal/runner
logs); engine pins unchanged (jsreplay 845856175d / third_impl
08ea958ff59c / k18.csv ece228430fce / keys-26781 62aad7b4).
k18cal TAKEOVER5 bracket PASS 11:28:07Z (gate pp1/pp2
node-exact 2,794,769 result=2, third 3,206,199/ttHits
1,825,665/ttOv 66,792 clean). Fixed audit 53/53 PASS 0 FAIL
(audit-takeover5-1130z.log). Lost in-flight only, resume-safe
cold: 810161 (r15 cold restart, 15M pp phase, no done marker)
+ 732075 (launched 09:13:40Z, 15M pp phase, no done marker);
zero completed-but-unpublished keys (ck36 published all of
810478's raws). Runner r16 relaunched 11:28:36Z (single
instance via /proc cmdline check, maxpar 2, STOP_AT_WIN, budget
100000s, setsid detached) on the 9 remaining keys (810161 732075
625339 537830 164564 442920 357857 260415 153930), first two
(810161 + 732075) cold-started 11:28:36Z. Measurement ownership
moves to the 1130z sandbox lineage; a foreign publish on this
kit triggers yield per the first-claim precedent. 11x11 empty
board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

Recovery5 addendum (1130z long-term lane, 2026-12-28): 17th-wave
env reset (~12:09Z) wiped the work tree with runner r16
mid-flight. Lost in-flight only, resume-safe cold: 810161 (30M
battery b4 phase; b1-b3 measured all INDET @30M cap-exhaust
nodes=30,000,000, no done marker) + 732075 (third A phase after
b1-b4 measured all res=2 node-exact 24,059,759, no done marker);
zero completed-but-unpublished keys (takeover5 stake e277eb12
published pre-reset, no ck since; both keys re-measure cold per
protocol). Kit re-bridged 345/345 git blob SHA-1 exact from main
(342 pre-stake files + takeover5 stake set); engine pins
unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
k18.csv ece228430fce / keys-26781 62aad7b4). k18cal RECOVERY5
bracket PASS 12:23:45Z (gate pp1/pp2 node-exact 2,794,769
result=2, third 3,206,199/ttHits 1,825,665/ttOv 66,792 clean).
Fixed audit 53/53 PASS 0 FAIL (audit-recovery5-1130z.log).
Runner r17 relaunch 12:23:47Z (single instance via /proc
cmdline check, maxpar 2, STOP_AT_WIN, budget 100000s, setsid
detached) on 810161 + 732075 cold; 7 queue keys after them
(625339 537830 164564 442920 357857 260415 153930). 11x11 empty
board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

Takeover6 addendum (1415z long-term lane, 2026-12-28): early
orphan takeover with disclosure - last publish ck37 43e682d5
13:05:22Z (54/62), ~105 min silence at the 14:52Z pre-push
re-check vs the ~120 min orphan bar; lane-death evidence: the
1130z owner session's last commit anywhere is ck37 13:05:22Z
(its knowledge entry is complete; runner r17 died with its
session sandbox; the lane's per-key publish cadence is 5-10 min
and no recovery publish followed the session end, while the
18th-wave env reset hit the 1315z lane ~14:33Z), same
early-takeover basis as the 0930z lane's 32518 takeover6 (57
min) and the 1315z lane's 34070/34849/34848 early takeovers
with disclosure. Bridge: 232/232 minimal-set files (kit core +
54 done-key raw sets + raw-k18cal pair + battery-log)
git-blob-sha1-exact against the main listing (the 122
historical audit/k18cal/runner/slice logs left unbridged per
the 0926z/1104z takeover precedent - immutable on main, not
needed for audit/merge/runner); engine pins unchanged (jsreplay
845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce /
keys-26781 62aad7b4). k18cal TAKEOVER6 bracket PASS 14:48:49Z
(gate pp1/pp2 node-exact 2,794,769 result=2, third
3,206,199/ttHits 1,825,665/ttOverwrites 66,792 clean). Fixed
audit 54/54 PASS 0 FAIL (audit-takeover6-1415z.log). Lost
in-flight only, resume-safe cold: 810161 (30M battery b1-b4
all INDET @30M cap-exhaust per the r17-lost kit-local rows,
unpublished, NOT a verdict; cold re-measure required; escalation
note inherited: third INDET at 30M -> A30/B30, further INDET ->
supp60 candidate manual addendum per the 947460 precedent) +
625339 (launched 13:03:18Z, no done marker); zero
completed-but-unpublished keys. Runner r18 launched 14:48:58Z
(single instance via /proc cmdline check, maxpar 2, STOP_AT_WIN,
budget 100000s, setsid detached) on 810161 + 625339 cold; 6
queue keys after them (537830 164564 442920 357857 260415
153930). Measurement ownership moves to the 1415z sandbox
lineage; a foreign publish on this kit triggers yield per the
first-claim precedent. 11x11 empty board UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

Takeover7 addendum (1700z long-term lane, parallel execution B,
2026-12-28): orphan takeover - last publish ck39 504aa414
15:18:06Z (56/62 done, 56 LOSS(2), WIN 0), ~2h07m silence at
the 17:25Z pre-push re-check vs the 120 min orphan bar; owner
1415z lane dead (its last commit anywhere is ck39 15:18:06Z;
session age >130 min vs the ~100-120 min host session lifespan;
no recovery publish followed the session end). Claim-first stake
per the 8459 453b1988 claim/payload precedent: kit re-bridge +
engine pins + k18cal TAKEOVER7 bracket + fixed audit + runner
relaunch follow in the payload commit. Lost in-flight only,
resume-safe cold: 810161 (r18 was in the 30M battery at b3;
escalation note inherited from takeover6: third INDET @30M ->
A30/B30, further INDET -> supp60 candidate manual addendum per
the 947460 precedent) + 164564 (launched 15:16:10Z, no done
marker); zero completed-but-unpublished keys. Queue after them:
442920 357857 260415 153930. Disclosure: a parallel 1700z
execution of the same hourly task holds 29762 takeover10
(1859c5b8) and 33069 takeover11 (f54918dc); no overlap with
this claim, and this execution yields 29762 to it. Measurement
ownership moves to this sandbox lineage; a foreign publish on
this kit triggers yield per the first-claim precedent. 11x11
empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

Recovery note (1700z long-term lane, parallel execution B,
2026-12-28, ~18:12Z): the ~18:10-18:15Z env reset (19th-wave
pattern) wiped the sandbox work tree with runner r19 mid-flight.
Published state is unaffected: 60/62 done, 60 LOSS(2), WIN 0
(ck40-ck43, commits 04e10c4e/7a2cf18d/d33221b5/3c61b63f, all
fetch-back byte-exact). Lost in-flight only, resume-safe cold:
810161 (30M battery b3 in flight, b1-b2 done kit-local
unpublished; escalation note inherited: third INDET @30M ->
A30/B30, further INDET -> supp60 candidate manual addendum per
the 947460 precedent) + 153930 (launched 17:59:00Z, no done
marker). Zero completed-but-unpublished keys. This lane
re-bridges and relaunches (runner r20) if the session survives;
otherwise the next lane resumes per this note: re-bridge
minimal set (kit core + 60 done-key gate/third/done sets +
raw-k18cal pair), k18cal RECOVERY bracket, fixed audit 60/60
expected, runner maxpar 2 STOP_AT_WIN on 810161 + 153930 cold.
11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.


Takeover8 stake (2136z long-term lane, 2026-12-28, 21:50Z): orphan
takeover - last publish 810161 supp60 addendum 78ac7679 18:52:48Z,
~2h55m silent vs the 120-min bar (34849 takeover6 a1d7b8e8
precedent; pre-push re-check: no 26781 commit since). Published
state at takeover: 62/62 done, 61 LOSS(2), WIN 0, 1 INDET-at-30M
(810161: gate INDET @15M+30M budget-exact, third INDET @30M+60M
runlimit:cap). Plan per the inherited supp60 addendum escalation
note: (1) full kit bridge (per-key raws + done markers + scripts
+ input; history audit/k18cal/runner logs not re-fetched,
partial-bridge disclosure per the 34849 takeover6 precedent),
(2) k18cal TAKEOVER8 bracket (engine pins verified this session:
jsreplay 845856175d..., third_impl 08ea958ff59c..., k18.csv
ece228430fce..., keys-26781 62aad7b4...), (3) fixed audit 62/62
expected, (4) gate c1-c4 @60M battery on 810161
(supp60-956122-resume.sh precedent, gate side only - third
A60/B60 @60M already published 78ac7679), (5) closure pipeline
(merge_raw -> build_verdict -> verdict CSV -> k18cal END ->
closure publish), with the build_verdict gate60-escalation fix
(674e94be, 34070 kit) ported if the 26781 builder predates it.
11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

Closure (2136z long-term lane, 2026-12-28, 22:19Z): TERMINAL full-LOSS
62/62, all 62 keys LOSS(2), WIN 0, two-impl concordant on all 62 rows.
810161 resolved via gate c1-c4 @60M LOSS(2) node-exact 53,357,376 4/4
(947460 gate60 precedent) + third A100/B100 @100M LOSS(2)
pair-identical 65,071,618 clean (supp100 manual addendum). Closure
artifacts: costchild-verdict-26781.csv, merged raw-gate-passes.txt (264
rows) / raw-third.txt (134 rows), fixed audit 62/62 PASS, k18cal END
PASS 22:19:20Z (commit 2a7e4dee). Verdicts NOT consumed; all rows
adoption-pending scratch; class-26781 / serves-closure adjudication is
the chain owner's exclusive right. 11x11 empty board UNKNOWN.