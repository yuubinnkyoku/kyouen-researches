# n11-14783 battery stake claim (0429z, 0420z long-term lane)

Claim-first ownership publish for the n11-14783 battery by the 0420z
long-term lane. Queue position: u63-band viable_rank 227 = 14783@63
(1450z band scan, per-class summary row
"227,14783,63,63,unknown,unknown,0,3"). Ranks 212-226 resolved at
stake time (closed or owned in flight): 6526 (212) closed 63/63 with
third-party xcheck, 9399 (214) in flight (0339z lane, takeover16,
runner r27), 9486 (215) citation-closable (adjudication route),
12166 (220) staked by the 1552z lane (checkpoints through ck14),
12243 (221) in flight (0105z lane, ck34 38/63), 14593 (224) staked
by the 1619z lane, 14672 (225) closed 63/63 with third-party xcheck
(e71278cd), 14711 (226) in flight (0226z lane, takeover3 recovery2,
runner r5, 5/63). 14783 is the lowest-rank unclaimed u63-band class.
The battery queue below 14783 (prep published by the 1750z session,
log 2026-12-30-1750z-n11-u63-queue-prep-227-230.md): 15540 (228),
16081 (229); 16211 (230) leaves the battery queue
(citation-closable, adjudication route); further prepped per the
1758z session: 17118, 20116, 23769, 28405, 29226, 29198.

Not-citation-closable verification (1750z prep note + this
session's independent re-verification, scripts/prep_14783.py,
working-copy identity by reproducing keys-14593.txt sha256 9808b511
byte-exact from the frozen u63 children CSV, 1619z xcheck lineage):
exactly 63 serving rows (matching unknown_r6 63), 0 dup s5_index,
0 dup key, 0 winchild, 0 overlap with the 1515z 132-key WIN sweep,
0 overlap with the post-1515z WIN keys
304116/496101/383911/885619/562662/292020. Keys file (s5_index key
legal, priority order) sha256
be215c32fa36947da16245315591e4b0c300172773ed674293abf15d44017d77
(2,704 bytes), accepted byte-exact from the 1750z staging; legal
92..115 mean 109.206, published priority range 91..15937. A battery
is the correct route.

In-flight overlap (this session, updated to the current fleet;
the 1750z prep checked the then-in-flight 12124/14593/14672):
0 overlap with the 12016, 9399 and 14711 keysets; exactly 1 overlap
with the 12243 keyset - 349939, the disclosed in-band dual
{12243, 14783} below. No in-flight battery can produce a WIN key
serving 14783 except via that shared dual, whose published
12243-kit measurement is already LOSS(2).

Serves-classes dual keys 7 (disclosure with prior-measurement
status, all verified against published main raws this session):

- 349939 {12243, 14783} p91 legal 108 - IN-BAND, partner in
  flight (0105z lane). PRIOR MEASUREMENT PUBLISHED (12243 kit,
  done-349939.txt): gate pp1-pp4 @15M node-exact 7,110,618
  result=2 legal=108, third A/B pair-identical 8,566,011 /
  ttHits 4,377,494 / ttOverwrites 4,371,751 clean. The 14783 kit
  measures this key fresh-cold in its first wave (p91): the rows
  must reproduce the 12243-kit rows byte-exact (cross-kit
  determinism witness, both directions; 251624 {9399,14711}
  precedent).
- 419341 {12359, 14783} p810 legal 92 - partner band closed
  pre-window; 419341 sits in the published 12359 keyset but has
  no gate/third/done raws on main (unmeasured there); no prior
  measurement, fresh-cold, no witness obligation.
- 329681 {9609, 14783} p825 legal 106 - PRIOR MEASUREMENT
  PUBLISHED (9609 kit): gate pp1-pp4 @15M node-exact 4,579,502
  result=2 legal=106, third A/B pair-identical 5,348,183 /
  2,894,496 / ttOverwrites 1,232,655 clean. Fresh-cold re-measure
  must reproduce byte-exact.
- 230029 {6653, 14783} p845 legal 106 - PRIOR MEASUREMENT
  PUBLISHED (6653 kit): 15M gate 4/4 INDET budget-exact
  (nodes 15,000,000) -> 30M battery b1-b4 node-exact 15,244,448
  result=2, third A/B @30M pair-identical 18,428,516 / 9,187,204 /
  ttOverwrites 14,234,212 clean. The 14783 measurement must
  reproduce this INDET->30M-battery pattern node-exact.
- 121650 {3502, 14783} p861 legal 102 - partner pre-window, no
  battery-kit raws for this key on main; fresh-cold, no witness
  obligation.
- 144904 {6526, 14783} p876 legal 108 - PRIOR MEASUREMENT
  PUBLISHED (6526 kit, closed 63/63 + xcheck): gate pp1-pp4 @15M
  node-exact 11,845,365 result=2 legal=108, third A/B
  pair-identical 14,615,643 / 7,282,772 / ttOverwrites 10,421,339
  clean. Fresh-cold re-measure must reproduce byte-exact.
- 251838 {9486, 14783} p908 legal 108 - partner citation-closable
  (no battery); fresh-cold, no witness obligation.

Kit lineage: sed 14672 -> 14783 from the published 14672 kit
(n11-14672-battery-1717z-20261230, MANIFEST-sha256-pinned); the 6
class scripts (audit / build_verdict / k18cal / measure_one /
merge_raw / parallel_slice) are inverse-roundtrip byte-exact against
the MANIFEST-pinned 14672 files (verified this session); engine pins
unchanged (jsreplay 845856175d / third_impl 08ea958ff5 / k18.csv
ece228430f), slice denominator stays 63.

k18cal START bracket PASS 04:28:11Z: gate pp1/pp2 node-exact
2,794,769 result=2 (walls 14/15s); third 3,206,199 / ttHits
1,825,665 / ttOverwrites 66,792 clean - identical to the fleet pins
and every prior bracket. Fixed audit at start: done-keys=0 PASS=0
FAIL=0, REMAINING 63 (audit-start-0420z.log).

Runner r1 launched 04:29:44Z (pid 1131, maxpar 2, budget 100000s,
done-marker skip, STOP_AT_WIN, setsid detached; /proc verified a
single runner family). First wave 349939 (dual p91, prior
measurement - cross-kit witness expected) + 419341 (p810).
Publish-as-you-go ck1+ on KEY_DONE; runner-log snapshot republished
with every ck.

14783 measurement ownership: 0420z lane; a foreign publish on this
battery triggers yield; RELEASED-on-death if no next publish.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain owner's
exclusive right.

## Checkpoint 1 (0420z long-term lane, 2026-12-31 04:41Z)

2/63 done, all LOSS(2), fixed audit 2/2 PASS 0 FAIL
(audit-ck1-0420z.log). New:

- 349939 {12243, 14783} p91 (in-band dual): gate pp1-pp4 @15M
  fresh-cold node-exact 7,110,618 result=2 legal=108; third A/B
  pair-identical result=2 nodes 8,566,011 ttHits 4,377,494
  ttOverwrites 4,371,751 clean; KEY_DONE 04:38:55Z. CROSS-KIT
  DETERMINISM WITNESS VERIFIED (both directions, from published
  raws only): the 12243-kit rows (0105z lane, done-349939.txt)
  are gate pp1-pp4 @15M node-exact 7,110,618 result=2 legal=108,
  third A/B pair-identical 8,566,011 / 4,377,494 / 4,371,751
  clean - identical on every node field (walls differ as
  expected: 95-112s here vs 111-120s there). First cross-kit
  witness of this battery, 251624 {9399,14711} precedent pattern.
- 419341 {12359, 14783} p810 (no prior measurement disclosed at
  stake): gate pp1-pp4 @15M fresh-cold node-exact 5,849,526
  result=2 legal=92; third A/B pair-identical result=2 nodes
  7,001,069 ttHits 3,658,222 ttOverwrites 2,808,859 clean;
  KEY_DONE 04:37:00Z.

0 WIN rows, STOP_AT_WIN not triggered. Runner r1 alive (pid
1131); second wave 329681 (dual, 9609-kit prior measurement) +
230029 (dual, 6653-kit prior measurement, 15M-INDET -> 30M
battery pattern expected) in flight; 61 keys remaining.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Checkpoint 2 (0420z long-term lane, 2026-12-31 05:25Z)

5/63 done, all LOSS(2), fixed audit 5/5 PASS 0 FAIL
(audit-ck2-0420z.log). New:

- 329681 {9609, 14783} p824 (in-band dual): gate pp1-pp4 @15M
  fresh-cold node-exact 4,579,502 result=2 legal=106; third A/B
  pair-identical result=2 nodes 5,348,183 ttHits 2,894,496
  ttOverwrites 1,232,655 clean; KEY_DONE 04:42:52Z. CROSS-KIT
  DETERMINISM WITNESS VERIFIED from published raws only: the
  9609-kit rows (n11-9609-battery-1300z-20261223) are gate
  pp1-pp4 node-exact 4,579,502 result=2 and third A/B
  pair-identical 5,348,183 / 2,894,496 / 1,232,655 clean -
  identical on every node field (walls differ: 42-48s here vs
  82-87s there). Witness #2 of this battery, gate+third level.
- 121650 {3502, 14783} p860 (no prior measurement disclosed at
  stake): gate pp1-pp4 @15M fresh-cold node-exact 8,159,907
  result=2 legal=102; third A/B pair-identical result=2 nodes
  9,791,512 ttHits 4,983,129 ttOverwrites 5,597,213 clean;
  KEY_DONE 04:54:41Z.
- 144904 {6526, 14783} p875 (in-band dual): gate pp1-pp4 @15M
  fresh-cold node-exact 11,845,365 result=2 legal=108; third
  A/B pair-identical result=2 nodes 14,615,643 ttHits
  7,282,772 ttOverwrites 10,421,339 clean; KEY_DONE 05:16:38Z.
  CROSS-KIT DETERMINISM WITNESS VERIFIED from published raws
  only: the 6526-kit rows are gate node-exact 11,845,365
  result=2 and third 14,615,643 / 7,282,772 / 10,421,339 clean -
  identical on every node field. Witness #3, gate+third level.

ENV RESET NOTE (~05:24Z): the 0420z container reset between
05:23:27Z and 05:23:49Z; runner r1 (pid 1131) died. Survived
(synced before reset): all 5 done-key raw sets above, plus
gate-230029.txt complete (pp1-pp4 @15M 4/4 INDET budget-exact
15,000,000 + b1-b4 @30M 4/4 result=2 node-exact 15,244,448 -
the 6653-kit prior pattern reproduced at battery level, witness
#4 pending third). Lost: slice logs for the 3 keys above
(provenance note - raws carry wall_s and full field detail;
done markers carry KEY_DONE timestamps), slice-230029.log, and
the in-flight 230029 third phase (0 bytes, no rows lost).
Recovery runner r2 (pid 1032) launched 05:24:30Z; measure_one
pass-level resume skips existing rows, so 230029 re-runs third
A/B @30M only. 0 WIN rows, STOP_AT_WIN not triggered. 58 keys
remaining.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Checkpoint 3 (0420z long-term lane, 2026-12-31 05:39Z)

6/63 done, all LOSS(2), fixed audit 6/6 PASS 0 FAIL
(audit-ck3-0420z.log). New:

- 230029 {6653, 14783} p844 (in-band dual): 15M gate pp1-pp4
  4/4 INDET budget-exact nodes=15,000,000 -> 30M battery b1-b4
  4/4 result=2 node-exact 15,244,448; third A/B @30M
  pair-identical result=2 nodes 18,428,516 ttHits 9,187,204
  ttOverwrites 14,234,212 clean; KEY_DONE 05:34:09Z
  (capres=30000000). CROSS-KIT DETERMINISM WITNESS VERIFIED at
  every stage from published raws only: the 6653-kit prior
  measurement is the identical pattern - 15M gate INDET
  budget-exact, 30M battery node-exact 15,244,448 result=2,
  third 18,428,516 / 9,187,204 / 14,234,212 clean. Witness #4
  of this battery, complete (gate + battery + third), and the
  first cap-escalation (30M) witness.

ENV RESET NOTE: 230029's gate+battery rows are r1's (measured
04:38-05:16Z, survived the ~05:24Z reset); the third rows are
r2's (05:24:33Z ONE_START, pass-level resume skipped the
existing gate/battery rows). Cross-runner consistency within
this key: r1's 8 gate rows and r2's third agree with the 6653
kit on every node field.

0 WIN rows, STOP_AT_WIN not triggered. Runner r2 alive (pid
1032); next wave 251838 (dual {9486}, citation-closable
counterpart, no prior measurement) + fresh-cold keys. 57 keys
remaining.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Checkpoint 4 (0420z long-term lane, 2026-12-31 06:04Z)

7/63 done, all LOSS(2), fixed audit 7/7 PASS 0 FAIL
(audit-ck4-0420z.log). New:

- 493372 (fresh-cold, no prior measurement): gate pp1-pp4 @15M
  node-exact 3,617,835 result=2 legal=96; third A/B
  pair-identical result=2 nodes 4,187,450 ttHits 2,330,385
  ttOverwrites 373,569 clean; KEY_DONE 05:43:07Z.

In flight: 251838 {9486, 14783} p908 (in-band dual, no prior
measurement - 9486 is citation-closable, not staked): 15M gate
pp1-pp4 4/4 INDET budget-exact 15,000,000 -> 30M battery in
progress (b1 result=2 node-exact 15,426,774); third A/B @30M
expected. Runner r2 alive (pid 1032). 0 WIN rows, STOP_AT_WIN
not triggered. 56 keys remaining.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## TAKEOVER stake (0915z long-term lane, 2026-12-31 09:58Z)

- Bar-expired orphan takeover. Owner silence: last touch on this
  battery was ck4 e72053f2 06:03:54Z by the 0420z lane (runner
  r2, launched 05:24:30Z, died with the 0420z container; its
  in-flight key 251838 was never published). ~3h55m silent at
  stake time; the 120-min orphan bar expired 08:03:54Z. No
  competing 14783 claim on main (claim.md ends at ck4; 0
  commits touching this battery directory since e72053f2,
  re-checked at main 876fc0ea 09:49Z).
- State: 7/63 = 7 LOSS(2) (all rows adoption-pending scratch),
  WIN 0. Lost in-flight (unpublished, resume-safe cold):
  251838 {9486, 14783} p908 in-band dual - the ck4 disclosure
  recorded 15M gate pp1-pp4 4/4 INDET budget-exact 15,000,000
  -> 30M battery b1 result=2 node-exact 15,426,774 in progress;
  cold re-measure must reproduce the INDET -> 30M-battery
  pattern node-exact (cross-wave determinism witness, 230029
  precedent).
- 56 keys remaining: 251838 first (cold re-measured), then
  492927 491573 488892 484340 438537 477427 467839 455238
  438816 418065 493067 491934 489557 485431 352903 478962
  470060 458075 442355 422726 493406 493173 492251 490183
  486433 34081 480430 472062 460651 445860 426884 493411
  493268 492524 490739 487321 255103 481759 474022 463211
  449101 431241 493415 493335 492755 491188 488161 148330
  483031 475816 465570 452242 435005 6682 30436 per the keys
  file priority order.
- Plan (12243 takeover5 precedent, same session): functional
  re-bridge from main alone (root docs + input + scripts +
  per-key raws 7x4 + raw-k18cal pair; history logs not
  re-fetched) -> engine/input pin verify -> k18cal TAKEOVER
  bracket -> fixed audit 7/7 -> runner r3 (maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached; 251838 cold first) ->
  evidence publish -> publish-as-you-go ck5+.
- Host disclosure: this host also runs the 12243 battery runner
  r11 (0915z lane, maxpar 2) - 4 node processes on 2 cores,
  within the ~4-parallel lane guideline (0420z co-host
  precedent).
- 14783 measurement ownership: 0915z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## TAKEOVER evidence (0915z long-term lane, 2026-12-31 10:12Z)

- Bridge complete: 43/43 functional files from main alone,
  blob-exact against the ebd751a0-era listing (root docs 2 +
  input 2 + scripts 9 + per-key raws 7x4=28 + raw-k18cal pair
  2; history/audit/runner/slice logs not re-fetched, 12243
  takeover5 precedent). MANIFEST-sha256 verified 41/41 on the
  bridged files; engine/input pins: jsreplay 845856175d,
  third_impl 08ea958ff59c, keys-14783 be215c32, k18.csv
  ece228430f (MANIFEST pin match).
- k18cal TAKEOVER bracket PASS 09:57:59Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 51/57s
  co-hosted with the 12243 runner r11 and this kit's runner r3
  launch; node counts unchanged vs the 0420z START walls
  15-16s); third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean - identical to START and the lane pins (rows
  appended to the raw-k18cal pair, both republished with this
  commit; capture in k18cal-takeover-0915z.log).
- Fixed audit 7/7 PASS 0 FAIL (audit-takeover-0915z.log);
  REMAINING 56 keys, head 251838 (the r2 wave-lost in-flight
  dual, resume-safe cold re-measured; must reproduce the ck4
  disclosure: 15M gate 4/4 INDET budget-exact -> 30M battery
  result=2, b1 node-exact 15,426,774) + 492927 fresh-cold.
- Runner r3 launched 09:58:08Z (pgid 46570, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid detached; /proc scan verified a
  single runner family: 251838 + 492927 first, then the
  remaining 54 in published priority order). Publish-as-you-go
  ck5+ on KEY_DONE; runner-log snapshot republished with every
  ck (runner-r3-0915z.log).
- Host disclosure: this host also runs the 12243 battery runner
  r11 (0915z lane, maxpar 2) - 4 node processes on 2 cores,
  within the ~4-parallel lane guideline (0420z co-host
  precedent).
- 14783 measurement ownership: 0915z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## RECOVERY (0915z long-term lane, 2026-12-31 10:35Z)

ENV RESET NOTE (~10:10-10:15Z): the 0915z container reset;
runner r3 (pgid 46570) died with it. Lost: the r3 slice logs
and the in-flight partial gate pp1 rows for 251838 + 492927
(both INDET budget-exact 15,000,000 as measured before the
reset, unpublished; both resume-safe cold). No done-key raws
were lost (7/7 published raw sets intact on main).

Recovery complete: functional re-bridge 43/43 blob-exact from
main alone. Pins re-verified: jsreplay 845856175d /
third_impl 08ea958ff59c / keys-14783 be215c32 / k18.csv
ece228430f (MANIFEST 41/41). k18cal RECOVERY bracket PASS
10:30:50Z (gate pp1/pp2 node-exact 2,794,769 result=2, walls
39/55s co-hosted; third 3,206,199 / 1,825,665 / 66,792 clean,
identical to TAKEOVER and START; rows appended to the
raw-k18cal pair, republished with this commit). Fixed audit
7/7 PASS 0 FAIL (audit-recovery-0915z.log). Recovery runner r4
launched 10:30:55Z (pgid 19792, maxpar 2, budget 100000s,
STOP_AT_WIN, setsid detached; 251838 + 492927 cold first
/proc single-family verified). 251838 remains the cross-wave
determinism witness obligation: cold re-measure must reproduce
the ck4 disclosure (15M gate 4/4 INDET budget-exact -> 30M
battery result=2, b1 node-exact 15,426,774). 56 keys
remaining. 0 WIN rows, STOP_AT_WIN not triggered.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.


## TAKEOVER2 stake (1110z long-term lane, 2026-12-31 12:3xZ)

- Bar-expired orphan takeover: 0915z owner silent since the 10:31:46Z
  recovery publish / r4 launch (bar 12:31:46Z); r4 died with the owner
  sandbox (in-flight 251838 + 492927 partial rows lost again,
  resume-safe cold). State at stake: 7/63 = 7 LOSS(2), WIN 0 done
  keys published; REMAINING 56 keys, 251838 cold first (cross-wave
  witness obligation: 15M gate 4/4 INDET budget-exact -> 30M battery
  b1 result=2 node-exact 15,426,774 reproduction, per the ck4
  disclosure).
- This lane (1110z) already owns n11-12016 (TAKEOVER18 stake 8db604bd
  12:23:05Z); co-hosting both batteries per the 0420z/0915z precedent.
  Host load: 2 runners x maxpar 2 = 4 node processes, within the
  4-parallel guideline.
- Next: functional re-bridge (45 files), k18cal RECOVERY3 bracket,
  fixed audit 7/7, runner r5 relaunch (251838 + 492927 cold first),
  publish-as-you-go ck5+.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## TAKEOVER2 evidence (1110z long-term lane, 2026-12-31 12:45Z)

- Functional re-bridge from main alone complete: 45/45 files
  blob-exact (30 raws + 15 root/scripts/input; per-file
  name+blob SHA verified). Pins re-verified: jsreplay
  845856175d / third_impl 08ea958ff59c / keys-14783 be215c32 /
  k18.csv ece228430f.
- k18cal RECOVERY3 bracket PASS 12:39:28Z: gate pp1/pp2
  node-exact 2,794,769 result=2 (walls 62/43s co-hosted);
  third node-exact 3,206,199 ttOv=66,792 clean, identical to
  TAKEOVER / START / RECOVERY (4th reproduction). Rows appended
  to the raw-k18cal pair, republished with this commit
  (k18cal-recovery3-1110z.log).
- Fixed audit 7/7 PASS 0 FAIL (audit-takeover2-1110z.log);
  REMAINING 56 keys unchanged, 251838 + 492927 first.
- Runner r5 launched 12:39:39Z (maxpar 2, budget 100000s,
  STOP_AT_WIN, setsid detached; 251838 legal 108 + 492927
  legal 107 cold first, then the remaining 54 in published
  priority order; /proc single-family verified).
  Publish-as-you-go ck5+ on KEY_DONE; runner-log snapshot
  republished with every ck (runner-r5-1110z.log).
- Host disclosure: this host also runs the 12016 runner r27
  (1110z lane, maxpar 2) - 4 node processes on 2 cores, within
  the ~4-parallel lane guideline (0420z/0915z co-host
  precedent).
- 251838 cross-wave determinism witness obligation unchanged:
  cold re-measure must reproduce the ck4 disclosure (15M gate
  4/4 INDET budget-exact -> 30M battery result=2, b1
  node-exact 15,426,774).
- 11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
  adoption-pending scratch. WIN/LOSS adjudication is the chain
  owner's exclusive right.

## TAKEOVER3 stake (1455z long-term lane, 2026-12-31 14:58Z)

- Bar-expired orphan takeover. Owner silence: last touch on this
  battery was the TAKEOVER2 evidence publish 5ec36444 12:42:41Z by
  the 1110z lane (runner r5, launched 12:39:39Z, died with the owner
  sandbox; its in-flight 251838 + 492927 partial 15M gate rows were
  never published - resume-safe cold, the published runner-r5 log
  ends at the legal/quadruple phase with no KEY_DONE). ~2h15m silent
  at stake time; the 120-min orphan bar expired 14:42:41Z. No
  competing 14783 claim on main (claim.md ends at TAKEOVER2
  evidence; 0 commits touching this battery directory since
  5ec36444, re-checked at main 2aa042a4 14:57Z).
- State: 7/63 = 7 LOSS(2) (all rows adoption-pending scratch), WIN 0
  done keys published; REMAINING 56 keys, 251838 {9486, 14783} p908
  cold first (cross-wave determinism witness obligation: 15M gate
  4/4 INDET budget-exact 15,000,000 -> 30M battery result=2, b1
  node-exact 15,426,774 reproduction, per the ck4 disclosure) +
  492927 fresh-cold second, then the remaining 54 in published
  priority order.
- Plan (TAKEOVER2 precedent, same session pattern): functional
  re-bridge from main alone (root docs + input + scripts + per-key
  raws 7x4 + raw-k18cal pair) -> engine/input pin verify -> k18cal
  RECOVERY4 bracket -> fixed audit 7/7 -> runner r6 (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached; 251838 + 492927
  cold first) -> evidence publish -> publish-as-you-go ck5+.
- Host disclosure: this host runs only this battery's runner r6
  (maxpar 2) - 2 node processes on 2 cores, within the ~4-parallel
  lane guideline.
- 14783 measurement ownership: 1455z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## TAKEOVER3 evidence (1455z long-term lane, 2026-12-31 15:06Z)

- Functional re-bridge from main alone complete: 44/44 bridged
  files blob-exact (root docs 3 + input 2 + scripts 9 + per-key
  raws 7x4=28 + raw-k18cal pair 2). Pins re-verified: jsreplay
  845856175d / third_impl 08ea958ff59c / keys-14783 be215c32 /
  k18.csv ece228430f (MANIFEST ok on every bridged functional
  file; claim.md and the raw-k18cal pair differ from the stale
  START-era MANIFEST pins only by the published stake/bracket
  appends, both verified against current main blobs).
- k18cal RECOVERY4 bracket PASS 15:03:10Z: gate pp1/pp2
  node-exact 2,794,769 result=2 (walls 16/15s exclusive host);
  third node-exact 3,206,199 ttHits 1,825,665 ttOverwrites=66,792
  clean, identical to START / TAKEOVER / RECOVERY / RECOVERY3
  (5th reproduction). Rows appended to the raw-k18cal pair,
  republished with this commit (k18cal-recovery4-1455z.log).
- Fixed audit 7/7 PASS 0 FAIL (audit-takeover3-1455z.log);
  REMAINING 56 keys unchanged, 251838 + 492927 first.
- Runner r6 launched 15:04:06Z (pid 3845, maxpar 2, budget
  100000s, STOP_AT_WIN, setsid detached; 251838 legal 108 +
  492927 legal 107 cold first, then the remaining 54 in
  published priority order; /proc single-family verified).
  Publish-as-you-go ck5+ on KEY_DONE; runner-log snapshot
  republished with every ck (runner-r6-1455z.log).
- Host disclosure: this host runs only this battery's runner r6
  (maxpar 2) - 2 node processes on 2 cores, within the
  ~4-parallel lane guideline.
- 251838 cross-wave determinism witness obligation unchanged:
  cold re-measure must reproduce the ck4 disclosure (15M gate
  4/4 INDET budget-exact 15,000,000 -> 30M battery result=2, b1
  node-exact 15,426,774).
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.
