claim (1245z): class-33779 battery - u62-band viable_rank 206 =
33779@62 from-scratch battery.

- Queue state at stake: rank 206 = 33779@62 per
  queue-prestage-r190-211.csv (2045z citation-xcheck kit; 62
  unknown, serves_closure {15052 17103 29892 33301 33576
  33779}, dual_service_keys 5, dual_with_claimed 5). Rank 190 =
  24707 CLOSED (0215z, terminal 7/62, WIN child 773819); 191 =
  26226 CLOSED (0305z, 8f4b65a3, WIN child 561426); 192 = 26881
  CLOSED (0305z, 2e456c48, WIN child 556254); 194 = 26781 in
  flight by the 1130z lane (takeover stake dac4c8ec, 31/62
  published, runner r6); 196 = 29204 CLOSED (0305z, 971f4b93,
  WIN child 495269); 197 = 29762 in flight by the 1104z lane
  (re-stake d95194d2/4d8197fd, 16/62, runner r6); 198 = 29951
  CLOSED (0600z, closure 1fbccee6 + supp-60 addendum 2f879817,
  STOP_AT_WIN terminal 3/62, WIN child 892850 -> 30599 witness
  adoption-pending); 200 = 30316 CLOSED (0600z, closure
  b25f841f, STOP_AT_WIN terminal 3/62, WIN children 900125 ->
  34297 and 896783 -> 34545 witnesses adoption-pending); 201 =
  30541 in flight by the 1130z lane (recovery ea352e3e, 10/62,
  runner r3); 204 = 32518 in flight by the 0730z lane (stake
  9bd0224f, ck1 19269484, 2/62); 205 = 33069 in flight by the
  1104z lane (re-stake, 17/62, runner r3); ranks 193/195/199/
  202/203 NOT staked - citation-closable (26779 via 816226,
  29201 via 547154, 30158 via 529373, 30613 via 556418, 31765
  via 901588+923944, left for chain-owner citation adjudication
  per the 2045z consume-the-registry recommendation); ranks
  207-211 (34070/34812/34848/34839/34849) unclaimed. No 33779
  claim, experiment directory or battery commit existed at the
  pre-push re-check (commit search "33779 battery" / "n11-33779"
  0 stake hits; the only main mentions are the 15052 stake/ck2
  serves lists).
- Keys: 62 keys from the 2045z prestage keys-33779.txt (sha256
  f094695dd4fd21e39f2b953ea683c6ffb8ea69cd0dcfa8d0278c9c4ba4
  73d0f6, the prestage pin, verified on fetch byte-exact),
  legal mean 104.710 (min 86 max 113), 0 dup s5_index, 0 dup
  key, 0 winchild (registry cross-check: 0 hits vs the 0900z
  published-winchild-registry.csv 80 unique WIN kids, vs the
  post-registry closure WIN kids 532507/562542/556418/562551/
  529355/556378/556254/561426/495269/773819/892850/900125/
  896783, and vs the 15666/16562 closure verdict CSVs (WIN kids
  529355/529373/546740/554782): 0 hits; queue row certifies 0
  winchild).
- Serves-closure {15052 17103 29892 33301 33576 33779}:
  dual_service_keys 5 per the queue row. Dual key identities
  CONFIRMED at stake via children-u62.csv (the 0900z
  measure-order-validation kit input, git blob
  102d34da47e23eb3fdfb9a5799f7139e14914aef fetched byte-exact;
  exactly 5 rows serve 33779, matching dual_service_keys 5):
  947012 serves {33301, 33779} (keyset priority 1), 951661
  serves {33576, 33779} (priority 2), 891144 serves {29892,
  33779} (priority 3), 562655 serves {17103, 33779} (priority
  4), 505222 serves {15052, 33779} (priority 5) - the first
  five keys of this keyset, so the runner's first waves measure
  all five dual keys.
- Prior-measurement disclosure (cross-kit sweep, all five
  partner kits checked): 947012 was measured LOSS(2) two-impl
  @15M in the 33301 battery (1915z kit 2026-12-21, ck5
  bc71146d, 20/59); 951661 LOSS(2) @15M in
  costchild-verdict-33576.csv (gate 4,866,521 / third
  5,702,138; 33576 battery COMPLETE 57/57 all LOSS); 891144
  LOSS(2) @15M in costchild-verdict-29892.csv (gate 2,437,629 /
  third 2,797,416; 29892 battery COMPLETE 59/59 all LOSS);
  505222 LOSS(2) @15M in costchild-verdict-15052.csv (gate
  5,991,140 / third 7,057,338; 15052 battery STOP_AT_WIN
  terminal 7/62); 562655 NOT measured in the 17103 battery
  (terminal 5/58: WIN 507785 + 4 LOSS; 562655 absent from
  costchild-verdict-17103.csv) - cold start. All prior rows are
  LOSS; no prior WIN row exists on this keyset. The cold
  re-measurements of 947012/951661/891144/505222 create
  same-engine cross-kit reproducibility records (562112/562139
  same-engine precedent; 820235/532507 cross-kit node-exact
  precedent; 800302 verdict-row reproduction precedent).
- Kit: sed 30541 -> 33779 from the published 30541 kit state
  (0 natural 33779 tokens in the 30541 originals, inverse
  roundtrip 6/6 byte-exact, engine pins unchanged: jsreplay
  845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...; the 30541 kit is a verified sed descendant
  of the 30316 kit at closure b25f841f, which descends from
  the 29951 kit, which descends from the 26781 kit, which
  descends from the CLOSED 26226 kit closure 8f4b65a3).
- k18cal START PASS on this sandbox host (12:52:39Z gate
  pp1/pp2 node-exact 2,794,769 result=2, third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean); fixed audit
  0/0 PASS 0 FAIL; runner per parallel_slice_33779.sh (maxpar
  2, done-marker skip, STOP_AT_WIN, budget 100000s, setsid
  detached).
- 33779 measurement owned by this sandbox lane (1245z lineage,
  long-term lane); parallel instances should not duplicate; a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

Recovery addendum (1245z, 2026-12-27, ~13:45Z reset): env
reset killed runner r1 (launched 12:54:49Z with the stake) and
the 32518-takeover runner r2 sharing this host, with the
session sandbox (same failure class as the ~12:18Z reset on
the 1130z lane). In-flight 948996 + 949533 resume-safe cold
(no done markers); zero completed-but-unpublished keys - all
10 done keys were published as-you-go (ck1-ck4), measured-
evidence loss zero. Kit re-bridged 67/67 blob-sha1-exact from
main, engine pins unchanged (jsreplay 845856175d / third_impl
08ea958ff59c / k18.csv ece228430fce), k18cal RECOVERY bracket
PASS 13:54:39Z (gate pp1/pp2 node-exact 2,794,769 result=2,
third 3,206,199/ttHits 1,825,665/ttOv 66,792 clean), fixed
audit 10/10 PASS 0 FAIL. Runner r2 relaunches on the same
protocol (maxpar 2, STOP_AT_WIN, budget 100000s, setsid
detached) from 10/62 (10 LOSS(2), WIN 0) on 948996 + 949533
cold. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
rows adoption-pending scratch.

Takeover addendum (1800z, 2026-12-27): orphan takeover of this
battery - the 1245z lane's runner r2 died with its session sandbox
after ck6 (f8248614 14:31:01Z, 15/62); ~4h publish silence vs the
~120 min orphan bar (12741/23766/20117/26781/29762/33069/30541/
32518 takeover precedents). Kit re-bridged 93/93 git-blob-exact
from main (18 kit files incl. the 15 published per-key raw sets
x5 + battery-log + raw-k18cal pair + runner-r1/r2 logs), engine
pins unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
k18.csv ece228430fce), k18cal TAKEOVER bracket PASS 18:32:59Z
(gate pp1/pp2 node-exact 2,794,769 result=2 both passes; third
3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean; wall_s inflated
to 52/40s by the co-hosted 30541 maxpar-2 runners, node counts
unchanged), fixed audit 15/15 PASS 0 FAIL. In-flight 934096 +
781372 resume-safe cold (no done markers published). Runner r3
(maxpar 1 - this host also runs the 30541 battery at maxpar 2,
3 node procs total on 2 cores within the lane guideline,
STOP_AT_WIN, budget 100000s, setsid detached) continues from
15/62; measurement ownership moves to the 1800z sandbox lineage,
foreign publish triggers yield per the first-claim precedent.
11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch.

Recovery addendum (1800z, 2026-12-27, ~19:02Z reset): env reset
(6th documented wave, same class as the ~18:25Z wave that killed
the 1730z lane's 26781 runner r8) wiped this sandbox's work tree
and killed runner r3 mid-flight (788893-era in-flight 340493 was
reset-lost mid-measurement, resume-safe cold - re-measured from
scratch by r4). Zero published-evidence loss (ck8 7732cadf,
17/62). Kit re-bridged 104/104 git-blob-exact from main, engine
pins unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
k18.csv ece228430fce), k18cal RECOVERY2 bracket PASS 19:41:11Z
(gate pp1/pp2 node-exact 2,794,769 result=2; third 3,206,199 /
ttHits 1,825,665 / ttOv 66,792 clean), fixed audit 17/17 PASS 0
FAIL. Runner r4 (maxpar 1, STOP_AT_WIN, budget 100000s, setsid
detached) relaunched 19:11:24Z on 340493 cold. 11x11 empty board
UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch.

Takeover addendum 3 (2220z, 2026-12-27): orphan takeover of this
battery - the 1800z lane's runner r5 (relaunched 19:54:12Z on
952958 + 953295) died with its session sandbox after ck11
(73f42ec8 19:54:52Z, 21/62); ~156 min publish silence at the
2220z pre-stake re-check vs the ~120 min orphan bar
(12741/23766/20117/26781/29762/33069/30541/32518/33779
takeover precedents). Pre-stake re-check clean: no commit
mentioning 33779 between 19:55Z and the stake push. Kit
re-bridged 125/125 git-blob-exact from main (18 kit files incl.
the 21 published per-key raw sets x5 + battery-log + raw-k18cal
pair + runner-r1..r4 logs), engine pins unchanged (jsreplay
845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce),
k18cal TAKEOVER3 bracket PASS 22:31:26Z (gate pp1/pp2
node-exact 2,794,769 result=2 both passes; third 3,206,199 /
ttHits 1,825,665 / ttOv 66,792 clean), fixed audit 21/21 PASS 0
FAIL. In-flight 952958 + 953295 resume-safe cold (no done
markers published). Runner r6 (maxpar 2, STOP_AT_WIN, budget
100000s, setsid detached) continues from 21/62 on 952958 +
953295 cold; measurement ownership moves to the 2220z sandbox
lineage, foreign publish triggers yield per the first-claim
precedent. 11x11 empty board UNKNOWN; verdicts NOT consumed;
all rows adoption-pending scratch.

Recovery addendum 4 (2220z, 2026-12-27, ~23:25Z reset): env reset
(9th documented wave) wiped this sandbox's work tree and killed
runner r6 mid-flight (in-flight 954068 + 576537, resume-safe
cold - no done markers published; any key completed after ck14
23:21Z was reset-lost mid-measurement, re-measured from scratch
by r7). Zero published-evidence loss (ck14 ecfb517f, 30/62).
Kit re-bridged 171/171 git-blob-exact from main, engine pins
unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
k18.csv ece228430fce), k18cal RECOVERY4 bracket PASS 23:39:50Z
(gate pp1/pp2 node-exact 2,794,769 result=2; third 3,206,199 /
ttHits 1,825,665 / ttOv 66,792 clean), fixed audit 30/30 PASS 0
FAIL. Runner r7 (maxpar 2, STOP_AT_WIN, budget 100000s, setsid
detached) relaunched on 954068 + 576537 cold. 11x11 empty board
UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch.

Takeover addendum 4 (0220z, 2026-12-28): orphan takeover of this
battery - last publish ck19 6df3c390 00:22:37Z (35/62), ~120 min
silence vs the ~120 min orphan bar; the 2220z sandbox lineage
(runner r7 on 927764 + 945108, last KEY_DONE 892569 00:20:29Z)
is silent since the ~00:57Z 10th-wave env reset window and no
recovery publish appeared. Bridge 196/196 git-blob-exact from
main (14 kit/doc files + 182 raw files incl. the 35 published
per-key raw sets x5 + battery-log + raw-k18cal pair + runner
logs), engine pins unchanged (jsreplay 845856175d /
third_impl 08ea958ff59c / k18.csv ece228430fce), k18cal
TAKEOVER4 bracket PASS 02:39:56Z (gate pp1/pp2 node-exact
2,794,769 result=2 both passes; third 3,206,199 / ttHits
1,825,665 / ttOv 66,792 clean), fixed audit 35/35 PASS 0 FAIL.
In-flight 927764 + 945108 resume-safe cold (no done markers
published). Runner r8 (maxpar 2, STOP_AT_WIN, budget 100000s,
setsid detached) continues from 35/62 on 927764 + 945108 cold;
measurement ownership moves to the 0220z sandbox lineage,
foreign publish triggers yield per the first-claim precedent.
11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch.

Takeover addendum 5 (0637z, 2026-12-28): orphan takeover of this
battery - last publish ck25 17befd7e 04:24:01Z (42/62), ~2h15m
publish silence vs the ~120 min orphan bar (12741/23766/20117/26781/
29762/33069/30541/32518/33779/34848/34849 takeover precedents); the
0220z lineage (runner r9 after the RECOVERY5 relaunch 03:41:04Z,
last launches 954146 04:00:32Z + 928586 04:19:22Z) is silent since
the 12th-wave env reset window that killed the 0345z lane's runners
at ~04:3xZ and no recovery publish appeared. Pre-push re-check
clean: no commit mentioning 33779 between 04:25Z and the stake
push; raw/claim/battery-log listing SHAs drift-free vs the bridge.
Kit re-bridged 233/233 git-blob-exact from main (19 kit/doc files
incl. runner-r1..r9 logs + 214 raw files incl. the 42 published
per-key raw sets x5 + battery-log + raw-k18cal pair), engine pins
unchanged (jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
ece228430fce / keys-33779 f094695d), k18cal TAKEOVER5 bracket PASS
07:02:25Z (gate pp1/pp2 node-exact 2,794,769 result=2 both passes;
third 3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean; wall_s 44
co-hosted with the 32518 r10 runner, node counts deterministic),
fixed audit 42/42 PASS 0 FAIL. Invocation note (erratum-grade,
kit-local): the committed scripts/audit_33779.py resolves ROOT one
level too deep (ROOT=dirname(__file__) inside scripts/), so the
audit was run from a byte-identical kit-root copy
(audit_root_33779.py, deleted after the run; logic unchanged,
output audit-takeover5-0637z.log kept lane-local per kit
convention). In-flight 954146 + 928586 resume-safe cold (no done
markers published). Runner r10 (maxpar 2, STOP_AT_WIN, budget
100000s, setsid detached) continues from 42/62 (42 LOSS(2), WIN 0)
on 954146 + 928586 cold; measurement ownership moves to the 0637z
sandbox lineage, foreign publish triggers yield per the
first-claim precedent. 11x11 empty board UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

Recovery addendum (1245z claim, 0637z lane, r10 -> r11): the
14th-wave sandbox env reset ~07:37Z killed runner r10
mid-flight; in-flight 903630 (gate pp4 partial) + 954143 (gate
pp1 partial) resume-safe cold, no done markers published,
published evidence intact (44/62 done, 44 LOSS(2), WIN 0). Kit
re-bridged 244/244 git-blob-exact; engine pins unchanged
(jsreplay 845856175d / third_impl 08ea958ff59c / keys-33779
f094695d); k18cal RECOVERY6 bracket PASS 08:16:12Z (gate
pp1/pp2 node-exact 2,794,769 result=2 both passes; third
3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean); fixed audit
44/44 PASS 0 FAIL (kit-root copy invocation as disclosed in the
takeover5 addendum). Runner r11 (maxpar 2, STOP_AT_WIN, budget
100000s, setsid detached) relaunched on 903630 + 954143 cold.
11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

Recovery addendum (1245z claim, 0820z lane, r11 -> r12): the
~08:19Z sandbox env reset (15th wave, the reset window that
opened the 0820z session) killed runner r11 mid-flight ~3 min
after its 08:16:27Z relaunch; in-flight 903630 + 954143
resume-safe cold, no done markers published, published evidence
intact (44/62 done, 44 LOSS(2), WIN 0). Kit re-bridged 244/244
git-blob-exact; engine pins unchanged (jsreplay 845856175d /
third_impl 08ea958ff59c / k18.csv ece228430fce / keys-33779
f094695d); k18cal RECOVERY7 bracket PASS 08:51:33Z (gate
pp1/pp2 node-exact 2,794,769 result=2 both passes; third
3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean; wall_s 14-15
solo-host); fixed audit 44/44 PASS 0 FAIL (kit-root copy
invocation as disclosed in the takeover5 addendum). Runner r12
(maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached)
relaunched on 903630 + 954143 cold. 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

Recovery addendum (1245z claim, 0820z lane, r12 -> r13): the
~09:21Z sandbox env reset (16th wave) killed runner r12
mid-flight. In-flight 954139 + 954144 resume-safe cold.
Critical disclosure: 954144 completed as WIN(1) @15M standard
clean at 09:20:10Z in the dead sandbox (gate pp1-pp4
result=1, STOP_FIRST_WIN marker fired, launch loop stopped;
same-second pre-marker launch 954140 was mid-flight at the
reset), but the raw evidence files were lost UNPUBLISHED with
the sandbox - no published evidence of that WIN exists, the
observation is lane-local and non-evidentiary, and 954144 is
re-measured cold by runner r13 to re-establish the result
with published raw files. Kit re-bridged 265/265
git-blob-exact; engine pins unchanged (jsreplay 845856175d /
third_impl 08ea958ff59c / k18.csv ece228430fce / keys-33779
f094695d); k18cal RECOVERY8 bracket PASS 09:35:10Z (gate
pp1/pp2 node-exact 2,794,769 result=2 both passes; third
3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean); fixed
audit 48/48 PASS 0 FAIL (kit-root copy invocation as
disclosed in the takeover5 addendum). Runner r13 (maxpar 2,
STOP_AT_WIN, budget 100000s, setsid detached) relaunched on
954139 + 954144 cold. 11x11 empty board UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

Closure addendum (1245z claim, 0820z lane, STOP_AT_WIN
terminal): runner r13 re-measured the r12-death keys cold and
re-established the lost WIN with published evidence -
954144 WIN(1) @15M two-impl (gate pp1-pp4 node-exact
6,326,681 4/4 result=1, third A/B pair-identical 7,493,352
clean result=1, legal 98; non-dual key), STOP_AT_WIN terminal
at 09:42:19Z; same-second pre-marker launch 954140 completed
in-flight (566234/536522 precedent, disclosed) LOSS(2) (gate
12,116,962, third 14,783,436 pair-identical clean); 954139
LOSS(2) (gate 12,787,239, third INDET runlimit:cap at 15M
escalated to A30/B30 @30M pair-identical 15,338,467
result=2, the 218829/660015/185861 pattern). Terminal
partial sweep 51/62 = 50 LOSS(2) + 1 WIN(1), 11 unmeasured,
NOT full-LOSS. Closure pipeline: merge 204 gate / 104 third
rows; build_verdict 51 rows 0 mismatches (CSV CRLF 4,341B);
fixed audit 50 PASS + 1 known-limit FAIL (954144 WIN row,
manually verified two-impl concordant, 34839 98b887a2
precedent); k18cal END PASS 09:59:04Z (gate 2,794,769
node-exact x2, third 3,206,199 / ttHits 1,825,665 / ttOv
66,792). The 954144 WIN child is a class-33779 WIN witness,
adoption-pending; class verdict adjudication remains the
chain owner's exclusive right. 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.
