claim (0600z): class-30541 battery - u62-band viable_rank 201 =
30541@62 from-scratch battery.

- Queue state at stake: rank 201 = 30541@62 per
  queue-prestage-r190-211.csv (2045z citation-xcheck kit; 62
  unknown, serves_closure {30541 34138 34812 34848 34849},
  dual_service_keys 4, dual_with_claimed 1). Rank 190 = 24707
  CLOSED (0215z, 8d88039c, WIN child 773819); rank 191 = 26226
  CLOSED (0305z, 8f4b65a3, WIN child 561426); rank 192 = 26881
  CLOSED (0305z, 2e456c48, WIN child 556254); rank 194 = 26781 in
  flight by the 0405z lane (20/62 at 05:57Z, ck10 9b58d095);
  rank 196 = 29204 CLOSED (0305z, 971f4b93, WIN child 495269);
  rank 197 = 29762 in flight by the 0305z lane (9/62 at 07:16Z,
  ck5 b8330bc9); rank 198 = 29951 CLOSED this session (0600z,
  closure 1fbccee6 + supp-60 addendum 2f879817, STOP_AT_WIN
  terminal 3/62, WIN child 892850 - dual witness for 30599,
  adoption-pending); rank 200 = 30316 CLOSED this session
  (0600z, closure b25f841f, STOP_AT_WIN terminal 3/62, WIN
  children 900125 -> 34297 and 896783 -> 34545 dual witnesses,
  adoption-pending); ranks 193/195/199/202/203 NOT staked -
  citation-closable (26779 via 816226, 29201 via 547154, 30158
  via 529373, 30613 via 556418, 31765 via 901588+923944, left
  for chain-owner citation adjudication per the 2045z
  consume-the-registry recommendation). No 30541 claim,
  experiment directory or battery commit existed at the
  pre-push re-check (commit search "30541" 0 hits).
- Keys: 62 keys from the 2045z prestage keys-30541.txt (sha256
  83e1b2aa5734d41d021f128618c390f6198b79d6d59bedb06b2e4e50d72ad0c5,
  the prestage pin, verified on fetch; git blob
  f1160b3ae2bb04da3790e37cb8660d36e0f24a49 byte-exact), legal
  mean 107.419 (min 92 max 115), 0 dup s5_index, 0 dup key,
  0 winchild (registry cross-check: 0 hits vs the known WIN
  kids of the post-addendum-8 closure set incl. this session's
  892850/900125/896783 and the queue row's 0-winchild
  certification).
- Serves-closure {30541 34138 34812 34848 34849}:
  dual_service_keys 4 per the queue row. Dual key identities
  CONFIRMED at stake via children-u62.csv (the 0900z
  measure-order-validation kit input, git blob
  102d34da47e23eb3fdfb9a5799f7139e14914aef fetched byte-exact;
  worklist consistency re-verified against the 26226 claim
  precedent 561426/{16957,26226} and 820235/{26226,26881}, and
  against this queue row's dual_service_keys 4: exactly 4 rows
  serve 30541): 896978 serves {30541, 34848} (keyset priority
  1), 887174 serves {30541, 34849} (priority 2), 902977 serves
  {30541, 34812} (priority 3), 902997 serves {30541, 34138}
  (priority 4) - the first four keys of this keyset, so the
  runner's first two waves measure 896978 + 887174. 34138 has
  a published battery kit (1915z, 2026-12-22); 34812/34848/
  34849 are unclaimed remaining-queue classes (ranks 208/209/
  211, commit search 0 hits); a WIN on any dual key would be a
  fresh WIN witness for the partner class (adoption-pending).
- Kit: sed 30316 -> 30541 from the published 30316 kit state
  (closure b25f841f; 0 natural 30541 tokens in the 30316
  originals, inverse roundtrip 6/6 byte-exact, engine pins
  unchanged: jsreplay 845856175d... / third_impl 08ea958ff59c...
  / k18.csv ece228430fce...; the 30316 kit is itself a verified
  sed descendant of the 29951 kit, which descends from the
  26781 kit at HEAD 9b58d095, which descends from the CLOSED
  26226 kit closure 8f4b65a3).
- k18cal START PASS on this sandbox host (gate pp1/pp2
  node-exact 2,794,769 result=2, third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean); fixed audit 0/0 PASS
  0 FAIL; runner per parallel_slice_30541.sh (maxpar 2,
  done-marker skip, STOP_AT_WIN, budget 100000s, setsid
  detached).
- 30541 measurement owned by this sandbox lane (0600z lineage,
  long-term lane); parallel instances should not duplicate; a
  foreign publish on this kit triggers yield per the
  first-claim precedent.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch.

Takeover addendum (1130z, 2026-12-27): orphan takeover of this
battery - the 0600z lane's runner r1 died with its session
sandbox after ck2 (07:52:41Z, 4/62); ~3h30m publish silence vs
the ~120 min orphan bar (12741/23766/20117/26781/29762/33069
precedents). Kit re-bridged 37/37 blob-sha1-exact from main
(16 kit files + the 4 published per-key raw sets + runner-r1
log + battery-log), engine pins unchanged, k18cal TAKEOVER
bracket PASS 11:24:01Z (gate 2,794,769 node-exact pp1/pp2,
third 3,206,199/ttHits 1,825,665/ttOv 66,792 clean), fixed
audit 4/4 PASS 0 FAIL. In-flight 890309 + 888708 resume-safe
cold. Runner r2 (maxpar 2, STOP_AT_WIN, budget 100000s,
setsid detached) continues from 4/62; measurement ownership
moves to the 1130z sandbox lineage, foreign publish triggers
yield per the first-claim precedent. 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch.

Recovery addendum (1130z, 2026-12-27, ~12:18Z reset): env
reset killed runner r2 with the session sandbox. One
completed key (747716, LOSS(2) @15M standard clean, KEY_DONE
12:16:44Z) was lost unpublished - cold re-measure is an exact
reproduction (deterministic engines, resume-safe). In-flight
822211 + 875564 resume-safe cold. Kit re-bridged 68/68
blob-sha1-exact, engine pins unchanged, k18cal RECOVERY
bracket PASS 12:25:50Z, fixed audit 10/10 PASS 0 FAIL. Runner
r3 relaunches on the same protocol (maxpar 2, STOP_AT_WIN,
budget 100000s, setsid detached). 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch.

Takeover addendum 2 (1800z, 2026-12-27): orphan takeover of this
battery - the 1130z recovery lane's runner r3 died with its session
sandbox after ck7 (7ab96284 13:12:01Z, 16/62); ~5h publish silence
vs the ~120 min orphan bar (12741/23766/20117/26781/29762/33069/
32518/33779 takeover precedents). Kit re-bridged 99/99
git-blob-exact from main (13 kit files + the 16 published per-key
raw sets x5 + battery-log + raw-k18cal pair + runner-r1/r2/r3
logs), engine pins unchanged (jsreplay 845856175d / third_impl
08ea958ff59c / k18.csv ece228430fce), k18cal TAKEOVER3 bracket
PASS 18:14:43Z (gate pp1/pp2 node-exact 2,794,769 result=2 both
passes; third 3,206,199 / ttHits 1,825,665 / ttOv 66,792 clean),
fixed audit 16/16 PASS 0 FAIL. In-flight 897764 + 901402
resume-safe cold (no done markers published). Runner r4 (maxpar
2, STOP_AT_WIN, budget 100000s, setsid detached) continues from
16/62; measurement ownership moves to the 1800z sandbox lineage,
foreign publish triggers yield per the first-claim precedent.
11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch.

Terminal addendum (1800z, 2026-12-27): STOP_AT_WIN terminal -
WIN child 902952 (non-dual, WIN(1) @15M two-impl: gate pp1-pp4
node-exact 12,304,583 4/4 result=1, third A/B pair-identical
14,604,344 result=1 clean, legal 92) at 19:31:41Z, the
battery's first WIN and a fresh WIN witness for class 30541
itself (adoption-pending; chain-owner adjudication). Terminal
partial sweep: 22/62 measured (1 WIN + 21 LOSS), 40 unmeasured;
in-flight completions 902923 + 902883 published per the
launch-race precedent. Closure pipeline: merge_raw 96 gate /
46 third rows; build_verdict 22 rows 0 flagged; fixed audit 21
PASS + 1 known-limit FAIL (the WIN row, manually verified
two-impl); k18cal END PASS 19:47:09Z (6 brackets);
costchild-verdict-30541.csv (CRLF) published. This session also
survived a ~19:02Z env reset (6th wave) mid-battery: recovery
bridge 110/110 git-blob-exact, k18cal RECOVERY2 PASS
19:38:16Z, runner r5 cold re-measures reproduced the
reset-lost in-flight keys deterministically. 11x11 empty
board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch.
