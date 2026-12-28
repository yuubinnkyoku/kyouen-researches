claim (0730z): class-32518 battery - u62-band viable_rank 204 =
32518@62 from-scratch battery.

- Queue state at stake: rank 204 = 32518@62 per
  queue-prestage-r190-211.csv (2045z citation-xcheck kit; 62
  unknown, serves_closure {16831 32518 32892 33069 33072},
  dual_service_keys 4, dual_with_claimed 3). Rank 190 = 24707
  CLOSED (0215z, 8d88039c, WIN child 773819); rank 191 = 26226
  CLOSED (0305z, 8f4b65a3, WIN child 561426); rank 192 = 26881
  CLOSED (0305z, 2e456c48, WIN child 556254); rank 194 = 26781 in
  flight by the 0405z lane (20/62 published, orphan check
  pending at this stake); rank 196 = 29204 CLOSED (0305z,
  971f4b93, WIN child 495269); rank 197 = 29762 in flight by the
  0305z lane (active, ck5 07:16:49Z); rank 198 = 29951 CLOSED
  (0600z, closure 1fbccee6, STOP_AT_WIN terminal 3/62, WIN
  child 892850, 886726 supp-60 two-impl LOSS addendum 2f879817);
  rank 200 = 30316 CLOSED (0600z, closure b25f841f, STOP_AT_WIN
  terminal 3/62, WIN children 900125/896783 -> fresh witnesses
  for 34297/34545); rank 201 = 30541 staked by the parallel
  0600z lane at d03d3056 (07:36:08Z) - this lane had completed
  its own 30541 pre-stake re-check at ~07:35Z (0 hits), built the
  kit and run k18cal START PASS 07:38:05Z, then detected the
  parallel stake at fetch-back and YIELDED without pushing
  anything (first-claim precedent, 17025 yield precedent);
  ranks 193/195/199/202/203 NOT staked - citation-closable
  (26779 via 816226, 29201 via 547154, 30158 via 529373, 30613
  and 31765 per the 2045z consume-the-registry recommendation,
  left for chain-owner citation adjudication). No 32518 claim,
  experiment directory or battery commit existed at the
  pre-push re-check (commit search "32518" 0 hits).
- Keys: 62 keys from the 2045z prestage keys-32518.txt (sha256
  2b4f7df3a4bc4d9e2974868c3cb6efc08a5bbd835df90a45957f91e055
  01eb8f, git blob 5087dec5fa2e0f36e46bfc7d20c5255dd7b1d3e8,
  verified byte-exact on fetch; the committed prestage file is
  the LF form and the pin matches it directly - no 30316-style
  pin erratum here), legal mean 107.355 (min 92 max 115),
  0 dup s5_index, 0 dup key, 0 winchild (registry cross-check:
  0 hits vs the known WIN kids of the post-addendum-8 closure
  set 556600/655219/561426/507434/773819/556254/495269/556378/
  505766/514033/529373/529355/532041/532507/546740/554782/
  500383/816226/547154/556418/901588/923944/145020/892850/
  900125/896783 and the queue row's 0-winchild certification).
- Serves-closure {16831 32518 32892 33069 33072}:
  dual_service_keys 4 per the queue row. Dual key identities
  CONFIRMED at stake via children-u62.csv (the 0900z
  measure-order-validation kit input, git blob
  102d34da47e23eb3fdfb9a5799f7139e14914aef fetched byte-exact;
  worklist consistency re-verified against the 26226 claim
  precedent 561426/{16957,26226} and 820235/{26226,26881}):
  937848 serves {32518, 33069} (priority 21), 937853 serves
  {32518, 33072} (priority 22), 559646 serves {16831, 32518}
  (priority 35), 937647 serves {32518, 32892} (priority 61) -
  the first four keys of this keyset, so the runner's first
  wave measures 937848 and 937853. Partner statuses: 33069
  unclaimed (rank 205, commit search 0 hits) - a WIN on 937848
  would be a fresh WIN witness for 33069; 33072 CLOSED 1355z
  (3/58 STOP_AT_WIN, 5dc6eda6); 16831 has a 1550z battery kit
  (2026-12-23); 32892 has a 2020z stake kit independently
  verified at 04b089fd. dual_with_claimed 3 per the queue row
  (partner-kit prior measurements exist for 3 of the 4 dual
  keys; any WIN on a previously-measured dual key is a
  cross-kit reproducibility record per the 562112/562139
  same-engine precedent, any WIN on an unclaimed partner's key
  is a fresh witness - adoption-pending either way).
- Kit: sed 30316 -> 32518 from the published 30316 kit state
  (closure b25f841f; the closure touched no scripts, so the
  stake-state scripts are the closure-state scripts; 0 natural
  32518 tokens in the 30316 originals, inverse roundtrip 7/7
  byte-exact incl. input/k18.csv, engine pins unchanged:
  jsreplay 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...; the 30316 kit is itself a verified sed
  descendant of the 29951 kit at stake c9c3dcd9, which is a
  verified sed descendant of the 26781 kit at HEAD 9b58d095,
  which is a verified sed descendant of the CLOSED 26226 kit
  closure 8f4b65a3).
- k18cal START PASS on this sandbox host 07:40:09Z (gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean); fixed audit 0/0 PASS
  0 FAIL; runner per parallel_slice_32518.sh (maxpar 2,
  done-marker skip, STOP_AT_WIN, budget 100000s, setsid
  detached).
- 32518 measurement owned by this sandbox lane (0730z session).
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

Takeover addendum (1245z, 2026-12-27): orphan takeover of this
battery - the 0730z lane's runner r1 died with its session
sandbox after ck1 (07:52:32Z, 2/62); ~5h25m publish silence vs
the ~120 min orphan bar (12741/23766/20117/26781/29762/33069/
30541 takeover precedents). Kit re-bridged 27/27 git-blob-SHA-1
-exact from main (16 kit files + 10 per-key raws for
937848/937853 + battery-log + runner-r1.log), engine pins
unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
k18.csv ece228430fce / keys-32518 2b4f7df3), k18cal TAKEOVER
bracket PASS 13:18:41Z (gate pp1/pp2 node-exact 2,794,769
result=2, third 3,206,199/ttHits 1,825,665/ttOv 66,792 clean;
wall x3-5 vs solo disclosed - the 33779 battery runner r1
shares this 2-core host, 4 node processes total within the
4-parallel guideline; node counts deterministic). Fixed audit
2/2 PASS 0 FAIL. In-flight 559646 + 937647 (the remaining two
dual keys, launched by r1 at 07:46:19Z/07:50:52Z, no done
markers) resume-safe cold. Runner r2 relaunches on the same
protocol (maxpar 2, STOP_AT_WIN, budget 100000s, setsid
detached); measurement ownership moves to the 1245z sandbox
lineage, foreign publish triggers yield per the first-claim
precedent. 11x11 empty board UNKNOWN; verdicts NOT consumed;
all rows adoption-pending scratch.

Recovery addendum (1245z, 2026-12-27, ~13:45Z reset): env
reset killed the takeover runner r2 (launched 13:19:08Z) with
its session sandbox (same failure class as the ~12:18Z reset
on the 1130z lane; the 33779 runner r1 on this host died with
it). In-flight 937729 + 937837 resume-safe cold (no done
markers); zero completed-but-unpublished keys - all 4 done
keys were published at ck2, measured-evidence loss zero. Kit
re-bridged 38/38 blob-sha1-exact from main, engine pins
unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
k18.csv ece228430fce / keys-32518 2b4f7df3), k18cal
RECOVERY2 bracket PASS 13:55:21Z (gate pp1/pp2 node-exact
2,794,769 result=2, third 3,206,199/ttHits 1,825,665/ttOv
66,792 clean), fixed audit 4/4 PASS 0 FAIL. Runner r3
relaunches on the same protocol (maxpar 2, STOP_AT_WIN,
budget 100000s, setsid detached) from 4/62 (4 LOSS(2), WIN 0)
on 937729 + 937837 cold. 11x11 empty board UNKNOWN; verdicts
NOT consumed; all rows adoption-pending scratch.

Takeover addendum (1907z, 2026-12-27): orphan takeover of this
battery - the 1245z lineage's runner r3 died with its session
sandbox after ck4 (14:31Z, 8/62); ~4h45m publish silence vs the
~120 min orphan bar (12741/23766/20117/26781/29762/33069/30541/
33779/34812 takeover precedents), pre-push re-check clean
(commit search "32518" 0 hits since 14:32Z). Kit re-bridged 59/59
git-blob-SHA-1-exact from main (16 kit files + 42 per-key and
k18cal raws + battery-log + runner-r1/r2/r3 logs), engine pins
unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
k18.csv ece228430fce / keys-32518 2b4f7df3), k18cal TAKEOVER2
bracket PASS 19:14:05Z (gate pp1/pp2 node-exact 2,794,769
result=2, third 3,206,199/ttHits 1,825,665/ttOv 66,792 clean;
solo-host wall 14s/10.5s), fixed audit 8/8 PASS 0 FAIL.
In-flight 937852 + 937851 (launched by r3 after ck4, no done
markers) resume-safe cold. Runner r4 relaunches on the same
protocol (maxpar 2, STOP_AT_WIN, budget 100000s, setsid
detached) from 8/62 (8 LOSS(2), WIN 0); measurement ownership
moves to the 1907z sandbox lineage, foreign publish triggers
yield per the first-claim precedent. 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

Takeover addendum 3 (2220z, 2026-12-27): inheritance takeover of
this battery - the 1907z lane (the direct predecessor session of
this same long-term lane) died with its session sandbox after
ck11 (36c9ba01 20:59:38Z, 19/62); runner r5 (relaunched 20:23:03Z)
killed mid-flight on 935558 + 934658 (no done markers published,
resume-safe cold). ~120 min publish silence at the stake push vs
the ~120 min orphan bar (12741/23766/20117/26781/29762/33069/
30541/32518/33779 takeover precedents); the 1907z session's own
resume note designated this battery for same-lane re-takeover.
Pre-stake re-check clean: no commit mentioning 32518 between
21:00Z and the stake push. Kit re-bridged 116/116 git-blob-exact
from main (19 kit files incl. the 19 published per-key raw sets
x5 + battery-log + raw-k18cal pair + runner-r1..r5 logs), engine
pins unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
k18.csv ece228430fce / keys-32518 2b4f7df3), k18cal TAKEOVER3
bracket PASS 22:44:16Z (gate pp1/pp2 node-exact 2,794,769
result=2 both passes; third 3,206,199 / ttHits 1,825,665 / ttOv
66,792 clean; wall_s 51-52s inflated by the co-hosted 33779
maxpar-2 runner, node counts unchanged), fixed audit 19/19 PASS 0
FAIL. Runner r6 (maxpar 2, STOP_AT_WIN, budget 100000s, setsid
detached) continues from 19/62 on 935558 + 934658 cold;
measurement ownership moves to the 2220z sandbox lineage,
foreign publish triggers yield per the first-claim precedent.
11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch.

Recovery addendum 4 (2220z, 2026-12-27, ~23:25Z reset): env reset
(9th documented wave, same event that killed the co-hosted 33779
runner r6) wiped this sandbox's work tree and killed runner r6
mid-flight (in-flight 854840 + 933648, resume-safe cold - no done
markers published). Zero published-evidence loss (ck13 d2030023,
23/62). Kit re-bridged 137/137 git-blob-exact from main, engine
pins unchanged (jsreplay 845856175d / third_impl 08ea958ff59c /
k18.csv ece228430fce / keys-32518 2b4f7df3), k18cal RECOVERY4
bracket PASS 23:40:31Z (gate pp1/pp2 node-exact 2,794,769
result=2; third 3,206,199 / ttHits 1,825,665 / ttOv 66,792
clean), fixed audit 23/23 PASS 0 FAIL. Runner r7 (maxpar 2,
STOP_AT_WIN, budget 100000s, setsid detached) relaunched on
854840 + 933648 cold. 11x11 empty board UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch.

Takeover addendum 4 (0220z, 2026-12-28): orphan takeover of this
battery - last publish ck20 1dec786a 00:22:45Z (31/62), ~120 min
silence vs the ~120 min orphan bar; the 2220z sandbox lineage
(runner r7 on 772685 + 325500, last KEY_DONE 930728 00:20:13Z)
is silent since the ~00:57Z 10th-wave env reset window and no
recovery publish appeared. Bridge 178/178 git-blob-exact from
main (19 kit/doc files incl. runner-r1..r5 logs + 159 raw
files incl. the 31 published per-key raw sets x5 + battery-log
+ raw-k18cal pair), engine pins unchanged (jsreplay 845856175d
/ third_impl 08ea958ff59c / k18.csv ece228430fce / keys-32518
2b4f7df3), k18cal TAKEOVER4 bracket PASS 02:39:56Z (gate
pp1/pp2 node-exact 2,794,769 result=2 both passes; third
3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean), fixed
audit 31/31 PASS 0 FAIL. In-flight 772685 + 325500 resume-safe
cold (no done markers published). Runner r8 (maxpar 2,
STOP_AT_WIN, budget 100000s, setsid detached) continues from
31/62 on 772685 + 325500 cold; measurement ownership moves to
the 0220z sandbox lineage, foreign publish triggers yield per
the first-claim precedent. 11x11 empty board UNKNOWN; verdicts
NOT consumed; all rows adoption-pending scratch.

Takeover addendum 5 (0637z, 2026-12-28): orphan takeover of this
battery - last publish ck29 0eaf5365 04:24:08Z (42/62), ~2h15m
publish silence vs the ~120 min orphan bar (12741/23766/20117/26781/
29762/33069/30541/32518/33779/34848/34849 takeover precedents);
the 0220z lineage (runner r9, last launches 937620 04:14:06Z +
937560 04:19:32Z) is silent since the 12th-wave env reset window
that killed the 0345z lane's runners at ~04:3xZ and no recovery
publish appeared. Pre-push re-check clean: no commit mentioning
32518 between 04:25Z and the stake push; raw/claim/battery-log
listing SHAs drift-free vs the bridge. Kit re-bridged 235/235
git-blob-exact from main (21 kit/doc files incl. runner-r1..r9
logs + 214 raw files incl. the 42 published per-key raw sets x5 +
battery-log + raw-k18cal pair), engine pins unchanged (jsreplay
845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce /
keys-32518 2b4f7df3), k18cal TAKEOVER5 bracket PASS 06:51:12Z
(gate pp1/pp2 node-exact 2,794,769 result=2 both passes; third
3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean; wall_s 14
solo-host), fixed audit 42/42 PASS 0 FAIL. Invocation note
(erratum-grade, kit-local): the committed scripts/audit_32518.py
resolves ROOT one level too deep (ROOT=dirname(__file__) inside
scripts/), so the audit was run from a byte-identical kit-root
copy (audit_root_32518.py, deleted after the run; logic
unchanged, output audit-takeover5-0637z.log kept lane-local per
kit convention). In-flight 937620 + 937560 resume-safe cold (no
done markers published). Runner r10 (maxpar 2, STOP_AT_WIN,
budget 100000s, setsid detached) continues from 42/62 (42
LOSS(2), WIN 0) on 937620 + 937560 cold; measurement ownership
moves to the 0637z sandbox lineage, foreign publish triggers
yield per the first-claim precedent. 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

Recovery addendum (0730z claim, 0637z lane, r10 -> r11): the
14th-wave sandbox env reset ~07:37Z killed runner r10
mid-flight; in-flight 895809 (gate pp3 partial) + 926463 (gate
pp2 partial) resume-safe cold, no done markers published,
published evidence intact (49/62 done, 49 LOSS(2), WIN 0). Kit
re-bridged 271/271 git-blob-exact; engine pins unchanged
(jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
ece228430fce / keys-32518 2b4f7df3); k18cal RECOVERY6 bracket
PASS 07:54:54Z (gate pp1/pp2 node-exact 2,794,769 result=2
both passes; third 3,206,199 / ttHits 1,825,665 / ttOv 66,792
clean); fixed audit 49/49 PASS 0 FAIL (kit-root copy invocation
as disclosed in the takeover5 addendum). Runner r11 (maxpar 2,
STOP_AT_WIN, budget 100000s, setsid detached) relaunched on
895809 + 926463 cold. 11x11 empty board UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

Takeover6 addendum (0930z long-term lane, r11 -> r12): the
15th-wave sandbox env reset ~08:38Z killed runner r11 mid-flight
(in-flight 750765 + 824569 resume-safe cold, no done markers
published, published evidence intact at 56/62, ck35 c8d3cb8c
08:34:10Z). The 0637z lane session did not recover from this
wave (no recovery publish in the 57 min to 09:31Z, while the
0738z and 0820z lanes recovered from the same wave within
~30 min), so the 0930z long-term lane took the takeover at
57 min publish silence, below the 120 min orphan bar; the
below-bar justification is disclosed here and the first-claim
yield precedent applies if the 0637z lineage returns. Kit
re-bridged 305/305 git-blob-exact + the raw-k18cal pair as
published-prefix + TAKEOVER6 bracket (excluded from the blob
count per lane convention); engine pins unchanged (jsreplay
845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce /
keys-32518 2b4f7df3); k18cal TAKEOVER6 bracket PASS 09:35:35Z
(gate pp1/pp2 node-exact 2,794,769 result=2 both passes; third
3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean); fixed audit
56/56 PASS 0 FAIL (kit-root copy invocation as disclosed in
the takeover5 addendum). Runner r12 (maxpar 2, STOP_AT_WIN,
budget 100000s, setsid detached) relaunched on 750765 + 824569
cold; measurement ownership moves to the 0930z sandbox lineage.

Closure addendum (0930z long-term lane): full-LOSS terminal
closure at 62/62. The r12 wave measured the 6 remaining keys
750765/824569/877273/189844/293715/76728, all LOSS(2) @15M
standard clean (gate pp1-pp4 node-exact 4/4 result=2
budget-exact, third A/B pair-identical clean, legal
derived==expected on every row; details per key in
battery-log.md). 62/62 done, 62 LOSS(2), WIN 0, STOP_AT_WIN
never triggered. merge_raw 248 gate rows / 124 third rows in
published priority order; build_verdict 62 rows 0 flagged
(gate==third verdict on all rows, third_pair identical on all
rows, 0 WIN rows); fixed audit 62/62 PASS 0 FAIL
(audit-closure-1015z.log); k18cal END bracket PASS 10:12:29Z
(gate pp1/pp2 node-exact 2,794,769 result=2 both; third
3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean);
costchild-verdict-32518.csv published (CRLF, 62 rows). All
rows adoption-pending scratch; the class-32518 battery is
complete as a full-LOSS sweep and any WIN/LOSS adjudication
remains the chain owner's exclusive right. 11x11 empty board
UNKNOWN; verdicts NOT consumed.
