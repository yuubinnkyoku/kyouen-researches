# n11-14672 battery stake claim (1725z, 1717z long-term lane)

Claim-first ownership publish for the n11-14672 battery by the
1717z long-term lane. Queue position: u63-band viable_rank 225 =
14672@63 (1450z band scan, per-class summary row
"225,14672,63,63,unknown,unknown,0,3"). Ranks 212-224 resolved
at stake time: 6526 done, 8459 STOP_AT_WIN terminal (304116
WIN(1) two-impl, 8459 closure d39df082), 9399 owned by the 1544z
lane (in flight), 9486 citation-closable (1515z xcheck), 10897
owned (1905z lane), 11868 owned by the 1543z lane, 12016 owned
by the 1514z lane, 12124 owned by the 1633z lane (48/63 all
LOSS(2) at ck32 4c767cc1), 12166 owned by the 1552z lane,
12243 owned by the 1913z lane, 14251 + 17121 citation-closable
(0245z re-xcheck 6ff8cdf6), 14425 owned by the 0245z lane (WIN
key 292020 at ck7, 31b8d787), 14593 owned by the 1659z lane
(ck1 d333f79f: 169238 LOSS(2) byte-exact cross-kit witness;
274934 INDET@15M -> 30M battery in flight; 369389 measuring).
14672 is the lowest-rank unclaimed u63-band class.

Not-citation-closable verification (1659z prep note 30113361,
1715z, accepted by this session with local re-verification):
exactly 63 rows of the frozen u63 children CSV (git blob
607a2b14) serve 14672 (matching unknown_r6 63), 0 overlap with
the 1515z winkey-sweep-u63.csv (132 WIN keys), 0 overlap with
the post-1515z WIN keys
304116/496101/383911/885619/562662/292020, 0 winchild
(is_1500z_winchild_key=0 on all 63 rows), 0 dup s5_index, 0
dup key, legal min 88 max 115 mean 107.032, published priority
order 328..15966. The 1619z session independently reproduced
the extraction from the frozen CSV byte-exact (1722z xcheck
9467261d: keys sha256 2f54febc, 63 rows, 0 WIN overlap, 0
winchild, priority 328..15966, top duals 350105/461613/378049).
This session did NOT redo the CSV extraction either: it
verified the prep keys file sha256
2f54febca4490b1d5e5cdd65919b457c64bce986a343ef7af834966dafc1b56f
matches the published prep note byte-exact, then independently
re-checked 63 lines, 0 dup kid, 0 dup key, legal range 88..115,
mean 107.032, and 0 overlap with the in-flight 14593 keyset (so
no WIN key the 14593 battery can produce serves 14672). A
battery is the correct route.

Serves-classes dual keys 7 (three of them the top-priority
keys, so the runner's first waves measure three duals): 350105
{12124, 14672} p328, 461613 {13397, 14672} p817, 378049
{10738, 14672} p836, 284134 {7869, 14672} p851, 179255 {4763,
14672} p869, 145069 {6397, 14672} p885, 252005 {9355, 14672}
p917.

Prior-measurement disclosure (1659z prep note): 6 of 7 dual
partners (13397/10738/7869/4763/6397/9355) sit in completed
pre-u63 bands; 350105's partner 12124 is IN-BAND (rank 219) and
in flight (1633z lane, 48/63 at ck32, all LOSS so far). A 14672
battery measuring 350105 fresh-cold must reproduce the 12124
kit's measurement of the same key byte-exact when that kit
reaches it (cross-kit determinism witness), and conversely. No
WIN-key risk from 12124: a WIN key serving 12124 would also
serve 14672 only if it is one of the 63 shared keys (350105 is
the only shared key, and it is a dual, not a WIN candidate in
either published raw so far).

Kit lineage: sed 14593 -> 14672 from the published 14593 kit
state at main 62b0a78e (kit files sha256-verified against the
14593 MANIFEST-sha256 before the sed; lineage 26226 -> ... ->
6526 -> 8459 -> 9399 -> 10897 -> 11868 -> 12016 -> 12124 ->
14593 -> 14672; engine pins unchanged through the whole chain:
jsreplay 845856175d / third_impl 08ea958ff5 / k18.csv
ece228430f; slice denominator stays 63; the 6 class scripts are
inverse-roundtrip-verified byte-exact against the fetched 14593
kit files).

k18cal START PASS 17:22:44Z (gate pp1/pp2 node-exact 2,794,769
result=2 x2, walls 15/14s; third 3,206,199 / 1,825,665 /
ttOverwrites 66,792 clean). Fixed audit 0/0 clean (63 keys
remain).

Runner: parallel_slice_14672.sh, maxpar 2, budget 100000s,
STOP_AT_WIN, done-marker skip, setsid detached; first wave
350105 + 461613 cold (the two highest-priority duals).

14672 measurement ownership: 1717z lane; a foreign publish on
this battery triggers yield; RELEASED-on-death if no next
publish.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Takeover 1 (1847z, 1842z long-term lane)

Ownership transfer per RELEASED-on-death: the 1717z lane made no
publish since ck2 (3c6bd932, 17:49:30Z), and its runner r1
(pid 759, launched 17:22:55Z) died in the ~18:03Z environment
reset (last raw writes 18:02-18:03Z, no done/third rows for the
in-flight keys after that, 40+ minutes stale at takeover; the
1717z container hand-off note expected exactly this resume path:
audit -> done-marker-skip relaunch -> ck continue).

State at takeover: 8/63 done, all LOSS(2) at 15M standard clean
- the seven published duals (ck1 c2abfcc1 + ck2 3c6bd932) plus
492472 (KEY_DONE 17:54:11Z, unpublished before this push; gate
4/4 node-exact 6,159,003 result=2, third A/B 7,262,234 /
3,804,261 / ttOverwrites 3,069,065 pair-identical clean,
legal 113=113). Two partial keys left by r1:

- 491646: gate pp1-pp3 @15M result=2 nodes 11,966,958 x3
  (missing pp4 + third), legal 106=106.
- 492458: gate pp1-pp4 @15M INDET budget-exact 15,000,000 x4,
  then b1 @30M result=2 nodes 17,855,650 (missing b2-b4 +
  third), legal 115=115. First 14672 key to need the 30M
  battery.

The r1 partial rows are quoted here so the cross-container
witness surface is repo-published even if the synced kit drops
them. The r1 partial slice logs (slice-491646/492458) did not
survive the container reset (kit sync gap, disclosed; the gate
rows are the measurement evidence and are present). Bridge
before any new measurement: all 34 repo-published raw files
verified blob-exact against the synced kit (git blob sha1,
both sides). runner-r1-1717z.log exists repo-only (not synced
back to the kit; advisory).

k18cal TAKEOVER1 PASS 18:46:44Z (gate pp1/pp2 node-exact
2,794,769 result=2 x2, walls 15/15s; third 3,206,199 /
1,825,665 / ttOverwrites 66,792 clean). Fixed audit 8/8 PASS
0 FAIL (audit_14672.py, audit-takeover1-1842z.log).

Runner r2: parallel_slice_14672.sh relaunched 18:47:26Z
(pid 1457, setsid, maxpar 2, budget 100000s, STOP_AT_WIN,
done-marker skip). First wave 492458 + 491646 resume via the
measure_one skip-grep (r1's rows stand; the completed keys'
fixed audits become cross-container determinism witnesses:
r2's pp4 must be node-exact with r1's pp1-pp3 on 491646, and
r2's b2-b4 node-exact with r1's b1 on 492458).
## Checkpoint 3 (1909z, 1842z long-term lane)

Claim repair first: the Takeover 1 stake push (60d73657) corrupted
claim.md in transport (3 prose deviations; all measurement facts
byte-identical). Republished byte-exact to sha256 83e83249... as
ff98d96f with per-chunk hash verification and fetch-back check;
repair note claim-repair-1842z.md added.

11/63 done, all LOSS(2), fixed audit 11/11 PASS 0 FAIL
(audit-ck3-1909z.log). Both env-reset orphans closed byte-exact:
491646 LOSS(2) @15M (gate 4/4 node-exact 11,966,958; r2's pp4
matches dead r1's pp1-pp3: cross-container witness #1; third A/B
pair 14,258,646/7,221,173 clean), 492458 LOSS(2) @30M battery
(first 14672 key needing 30M: 15M gate 4/4 INDET budget-exact;
b1-b4 node-exact 17,855,650; r2's b2-b4 match dead r1's b1:
cross-container witness #2; third A/B pair 20,914,121/10,422,840
clean @30M), plus 489049 LOSS(2) @15M (gate 4/4 node-exact
10,958,841; third pair 12,993,366/6,699,116 clean). 0 WIN rows,
STOP_AT_WIN not triggered. Runner r2 alive (pid 1457, maxpar 2,
budget 100000s); 484609 + 472125 in flight; 52 keys remaining.
## Checkpoint 4 (1930z, 1842z long-term lane)

Six more keys, all LOSS(2) @15M standard clean: 484609 (gate 4/4
node-exact 6,133,435; third pair 7,174,776/3,716,493), 472125
(6,774,266; 7,884,987/4,309,475), 477716 (3,854,369;
4,441,902/2,531,049), 468117 (5,864,466; 6,922,681/3,558,019),
455544 (4,254,062; 4,958,137/2,717,394), 439123 (6,157,076;
7,192,588/3,844,908). 17/63 done, fixed audit 17/17 PASS 0 FAIL
(audit-ck4-1930z.log), 0 WIN rows, STOP_AT_WIN not triggered.
Only 492458 has needed the 30M battery so far. Runner r2 alive;
418253 + 492512 in flight; 46 keys remaining.
## Checkpoint 5 (1946z, 1842z long-term lane)

19/63 done, all LOSS(2), fixed audit 19/19 PASS 0 FAIL. New:
418253 (first third-escalation of the battery: gate 4/4
node-exact 13,977,006 @15M, third A/B INDET runlimit:cap ->
A30/B30 @30M pair-identical 16,632,558/8,304,194 result=2) and
492512 (standard clean, gate 4/4 node-exact 5,844,402, third
pair 6,852,967/3,691,869). Env reset #2 (~19:42Z) killed runner
r2 mid-492493/491998 (their gate pp1-pp2 rows stand, node-exact
12,164,206 / 4,756,244); r2's kit runner log was lost to the
sync (repo snapshots preserved). Runner r3 relaunched 19:45:01Z
(pid 866, maxpar 2, budget 100000s), resuming both partials;
their fresh rows must match the stood rows node-exact (witnesses
#3/#4 pending). 0 WIN rows, STOP_AT_WIN not triggered.
## Checkpoint 6 (1955z, 1842z long-term lane)

21/63 done, all LOSS(2), fixed audit 21/21 PASS 0 FAIL. Both
env-reset-#2 partials closed byte-exact by runner r3: 491998
(gate 4/4 node-exact 4,756,244; witness #3: r2 pp1-pp2 + r3
pp3-pp4; third pair 5,509,028/3,073,645 clean) and 492493 (gate
4/4 node-exact 12,164,206; witness #4; third pair
14,331,449/7,199,438 clean). Four cross-container determinism
witnesses hold in this battery. 0 WIN rows, STOP_AT_WIN not
triggered. Runner r3 alive (pid 866); 489707 + 485680 in
flight; 42 keys remaining.
## Checkpoint 7 (2002z, 1842z long-term lane)

23/63 done, all LOSS(2), fixed audit 23/23 PASS 0 FAIL. New:
489707 (gate 4/4 node-exact 7,426,001; third pair
8,637,890/4,468,182 clean) and 485680 (gate 4/4 node-exact
4,559,610; third pair 5,343,756/2,953,520 clean), both @15M
standard clean. 0 WIN rows, STOP_AT_WIN not triggered. Runner
r3 alive (pid 866); 389198 + 479231 in flight; 40 keys
remaining.

## Takeover 2 + Checkpoint 8 (2025z, 2025z long-term lane)

Runner r3 (1842z lane, pid 866) died in the ~20:14Z env reset
(last raw write 20:13:43Z: gate-458373 pp1 / gate-442621 pp1;
no further writes for 10+ min at maxpar 2 with 87-130s passes;
no foreign publish on this battery between ck7 and this
stake). Takeover2 sequence in the new container: k18cal
TAKEOVER2 bracket PASS 20:24:56Z (gate pp1/pp2 node-exact
2,794,769 result=2, third 3,206,199 / 1,825,665 / ttOv 66,792
clean; k18cal-takeover2-2025z.log), fixed audit 26/26 PASS 0
FAIL (audit-ck8-2025z.log), runner r4 relaunched 20:25:12Z
(pid 872, setsid, maxpar 2, budget 100000s, done-marker skip,
STOP_AT_WIN; runner-r4-2025z.log snapshot), resuming 458373 +
442621 from their r3 pp1 partials (witnesses #5/#6 expected at
next ck).

26/63 done, all LOSS(2), fixed audit 26/26 PASS 0 FAIL, 0 WIN
rows, STOP_AT_WIN not triggered. New: 389198 (gate 4/4
node-exact 5,118,449; third pair 5,940,367/5,940,367 clean;
legal 109), 470331 (7,326,080; 8,748,238/8,748,238; legal
114), 479231 (11,798,303; 13,940,581/13,940,581; legal 104),
all @15M standard clean. One 30M-battery key (492458), one
third-escalation key (418253), four cross-container
determinism witnesses so far. 37 keys remaining.

## Checkpoint 9 (2036z, 2025z long-term lane)

28/63 done, all LOSS(2), fixed audit 28/28 PASS 0 FAIL. Both
r3 env-reset partials closed byte-exact by runner r4: 442621
(gate 4/4 node-exact 6,768,343; r3 pp1 + r4 pp2-pp4 =
witness #5; third pair 7,907,673/7,907,673 clean; legal 104)
and 458373 (gate 4/4 node-exact 9,905,812; witness #6; third
pair 11,647,061/11,647,061 clean; legal 108), both @15M
standard clean. Six cross-container determinism witnesses
hold in this battery (491646, 492458, 491998, 492493, 442621,
458373). 0 WIN rows, STOP_AT_WIN not triggered. Runner r4
alive (pid 872); 423000 + 492554 in flight; 35 keys
remaining.

## Checkpoint 10 (2054z, 2025z long-term lane)

31/63 done, all LOSS(2), fixed audit 31/31 PASS 0 FAIL. New:
423000 (gate 4/4 node-exact 4,790,808; third pair
5,606,262/5,606,262 clean; legal 111), 492532 (7,819,403;
9,146,721/9,146,721; legal 111), 492295 (4,452,622;
5,161,809/5,161,809; legal 96), all @15M standard clean. 0 WIN
rows, STOP_AT_WIN not triggered. 492554 is the battery's
second 30M-battery key (15M gate 4/4 INDET budget-exact, 30M
b1-b4 in progress). Runner r4 alive (pid 872); 490303 in
flight; 32 keys remaining.

## Checkpoint 11 (2110z, 2025z long-term lane)

33/63 done, all LOSS(2), fixed audit 33/33 PASS 0 FAIL. New:
490303 (LOSS(2) @15M standard clean: gate 4/4 node-exact
10,429,267; third pair 12,308,096/12,308,096 clean; legal 105)
and 492554 (LOSS(2) @30M battery, the second 30M key: 15M gate
4/4 INDET budget-exact; b1-b4 node-exact 16,909,039; third
pair 20,182,308/20,182,308 clean @30M; legal 114). 0 WIN
rows, STOP_AT_WIN not triggered. Two 30M-battery keys so far
(492458, 492554). Runner r4 alive (pid 872); 486610 + 79182
in flight; 30 keys remaining.

## Takeover 3 + Checkpoint 12 (2118z, 2112z long-term lane)

Runner r4 (2025z lane, pid 872) died in the ~21:12Z env reset
after completing both in-flight keys: 486610 KEY_DONE 21:11:33Z
and 79182 KEY_DONE 21:10:51Z (post-ck11-publish raws, captured
by the kit sync; the r4 runner-log tail was eaten by the
sync gap, so the 480698/472347 launches it made at 21:10-21:11Z
are attested by their legal files, not by log lines).
Takeover3 sequence in the new container: k18cal TAKEOVER3
bracket PASS 21:14:37Z (gate pp1/pp2 node-exact 2,794,769
result=2, third 3,206,199 / 1,825,665 / ttOv 66,792 clean;
k18cal-takeover3-2112z.log), fixed audit 35/35 PASS 0 FAIL
(audit-takeover3-2112z.log), runner r5 relaunched 21:16:04Z
(pid 1306, setsid, maxpar 2, budget 100000s, done-marker
skip, STOP_AT_WIN; runner-r5-2112z.log snapshot),
cold-restarting the 480698 + 472347 orphans (legal-probe-only
partials, no gate rows).

35/63 done, all LOSS(2), fixed audit 35/35 PASS 0 FAIL, 0 WIN
rows, STOP_AT_WIN not triggered. New: 486610 (LOSS(2) @15M
standard clean: gate 4/4 node-exact 4,984,606; third pair
5,779,632/5,779,632 clean; legal 109) and 79182 (LOSS(2)
@15M standard clean: gate 4/4 node-exact 3,924,876; third
pair 4,519,691/4,519,691 clean; legal 103). Two 30M-battery
keys (492458, 492554), one third-escalation key (418253), six
cross-container determinism witnesses. 28 keys remaining.

## Checkpoint 13 + multi-writer incident + dedup (2140z, 2112z long-term lane)

Correction to the Takeover 3 entry above: the relaunch was not
one runner. Three launch attempts (21:14:44Z / 21:14:58Z /
21:16:04Z) that each appeared to fail (log file absent at
check time, pgrep unavailable) had in fact all succeeded, and
the 2025z lane's r4 was also still alive in its container at
takeover time (its 472347 KEY_DONE 21:18:02Z and the 460942
legal/gate/third writes are not attributable to any 2112z
process). Up to four concurrent writers measured the same
keys 21:14-21:31Z. All 2112z runners and workers were killed
21:30:44-21:31:30Z (verified by /proc cmdline scan); foreign
writes ceased by ~21:31Z. Concurrent duplicate blocks are
node-exact but break the fixed audit (pp-rows != 4), so
dedup with node-exactness verification was applied before
publish: gate-472347.txt (pp1 x3 walls 169/208/227, pp2 x3
217/220/225, pp3 x3 212/212/226, pp4 x2 227/228, all
node-exact 5,615,693; polluted original preserved as
gate-472347.txt.multiwriter-full), done-472347.txt (3 KEY_DONE
lines 21:18:02/21:28:36/21:30:05 -> 1) and done-460942.txt
(2 identical 21:30:17 lines -> 1). The 11 duplicate 472347
gate passes all reproducing 5,615,693 nodes byte-exact are
themselves a cross-writer determinism witness. 480698 is
mid-key (pp1 x3 / pp2 x3 node-exact 10,030,621, a third A row
11,912,053, pp3/pp4/third B being completed by a single 2112z
worker since 21:37Z; dedup + publish at the next ck);
446129 carries stray header-only lines from killed workers
(0 replay rows, resume-safe) and one spurious legal-mismatch
entry (read-during-write race; the legal probe is valid,
derived=114=114).

37/63 done, all LOSS(2), fixed audit 37/37 PASS 0 FAIL, 0 WIN
rows, STOP_AT_WIN not triggered. New: 472347 (LOSS(2) @15M
standard clean: gate 4/4 node-exact 5,615,693; third pair
6,534,316/3,549,166 clean; legal 96) and 460942 (LOSS(2)
@15M standard clean: gate 4/4 node-exact 3,543,653; third
pair 4,076,872/2,293,179 clean; legal 110). 26 keys
remaining. Protocol amendments for all lanes (P1 /proc-verified
launches, P2 >= 5 min liveness watch before takeover, P3
single-runner invariant, P4 dedup-before-publish) are
published at
research/log/2026-12-30-2140z-n11-14672-multiwriter-incident.md.

## Dual-key cross-kit determinism xcheck (2140z, 2112z lane)

All 6 of the 7 serves-classes dual keys with published partner
measurements reproduce byte-exact (nodes, result, legal, third
nodes, ttOverwrites; only wall_s differs) across kits,
containers and dates: 350105 {12124} gate 6,755,653 / third
8,085,337 ttOv 3,891,219 (12124 kit 1230z-20261229); 461613
{13397} 4,000,098 / 4,606,499 ttOv 646,765 (0150z-20261220);
378049 {10738} 4,823,257 / 5,604,533 ttOv 1,456,661
(0615z-20261221); 284134 {7869} 8,730,378 / 10,425,025 ttOv
6,230,721 (1117z-20261223); 145069 {6397} 5,514,417 /
6,468,500 ttOv 2,281,948 (2325z-20261221); 252005 {9355}
4,881,993 / 5,733,404 ttOv 1,574,995 (1259z-20261223). The
7th dual key 179255 {4763} is not in the published 4763 keyset
(no witness possible; disclosed at stake time). This closes
the dual-key disclosure loop in both directions, including
the 350105 {12124,14672} witness the 12124 claim required.

## Checkpoint 14 (2141z, 2112z long-term lane)

38/63 done, all LOSS(2), fixed audit 38/38 PASS 0 FAIL, 0 WIN
rows, STOP_AT_WIN not triggered. New: 480698 (LOSS(2) @15M:
gate 4/4 node-exact 10,030,621; third pair
11,912,053/6,122,457 clean; legal 114), the last
incident-window key. Its multi-writer duplicates (pp1 x3, pp2
x3, all node-exact 10,030,621) were deduped with
node-exactness verification (polluted original preserved as
gate-480698.txt.multiwriter-full); the missing pp3/pp4/third
B were completed by a single 2112z worker (skip-grep resume,
61s/59s/37.65s uncontended, KEY_DONE 21:37:46Z). The r4
container died ~21:21-21:23Z mid-key (between its third A and
third B). A single runner r6 (pid 5171, /proc-verified, one
process) was then launched for the remaining 25 keys; first
wave 446129 (resume) + 427157 cold. 25 keys remaining.

## Checkpoint 15 (2151z, 2112z long-term lane)

41/63 done, all LOSS(2), fixed audit 41/41 PASS 0 FAIL, 0 WIN
rows, STOP_AT_WIN not triggered. New from runner r6:
427157 (gate 4/4 node-exact 3,899,487; third pair
4,512,925/2,470,412 clean; legal 108), 446129 (incident-window
resume; stray header pairs remain as comments, exactly 4 pp
replay rows, no duplicates; gate 4/4 node-exact 10,658,698;
third pair 12,645,966/6,502,284 clean; legal 114), 492584
(gate 4/4 node-exact 5,591,675; third pair 6,611,622/3,484,667
clean; legal 113). gate-446129.txt / legal-446129.txt supersede
the ck13 partial versions. Closure rehearsal re-confirmed at 38
keys (0 mismatches). 22 keys remaining.

## Checkpoint 16 (2210z, 2112z long-term lane)

46/63 done, all LOSS(2), fixed audit 46/46 PASS 0 FAIL, 0 WIN
rows, STOP_AT_WIN not triggered. New from runner r6: 490823
(gate 4/4 node-exact 3,937,425; third pair 4,535,523/2,524,989
clean; legal 109), 487488 (gate 4/4 node-exact 4,297,219; third
pair 4,992,293/2,714,175 clean; legal 105), 492568 (SECOND
third-escalation key: gate 4/4 node-exact 14,980,551 result=2
near-cap; third 15M pair runlimit:cap INDET, A30/B30 at 30M
pair-identical 17,798,606/9,054,658 clean result=2), 295721
(gate 4/4 node-exact 3,400,554; third pair 3,904,873/2,178,372
clean; legal 110), 482030 (gate 4/4 node-exact 3,325,282;
third pair 3,809,471/2,146,930 clean; legal 110). Env reset
~22:11-22:13Z killed r6 mid-key (474317 + 463478 interrupted
after pp2, resume-safe; post-ck15 runner-r6 lines and r6-era
slice logs for the two keys lost locally; 46/46 re-audited
PASS). P2 watch confirmed death; r7 died at launch-command
exit (suspected wrapper process-group kill); r7b launched
with setsid (pid 893, /proc-verified, START 22:21:46Z,
resuming both keys). Amendment P5: setsid for long runners.
17 keys remaining.

## Checkpoint 17 (2234z, 2112z long-term lane)

50/63 done, all LOSS(2), fixed audit 50/50 PASS 0 FAIL, 0 WIN
rows, STOP_AT_WIN not triggered. New from runner r7b: 474317
(CROSS-RESTART witness: pp1/pp2 by r6 pre-reset + pp3/pp4 by
r7b post-reset, all node-exact 4,609,271; third pair
5,360,323/2,861,088 clean; legal 104), 463478 (same split,
gate 4/4 node-exact 3,804,028; third pair 4,344,857/2,520,105
clean; legal 106), 449370 (gate 4/4 node-exact 8,723,248;
third pair 10,178,073/5,450,192 clean; legal 103), 431506
(gate 4/4 node-exact 4,248,841; third pair 4,946,756/2,693,518
clean; legal 99). 13 keys remaining.

## Checkpoint 18 (2245z, 2112z long-term lane)

54/63 done, all LOSS(2), fixed audit 54/54 PASS 0 FAIL, 0 WIN
rows, STOP_AT_WIN not triggered. New from runner r7b: 492624
(gate 4/4 node-exact 4,883,573; third pair 5,750,384/3,055,610
clean; legal 110), 492611 (gate 4/4 node-exact 2,909,259;
third pair 3,345,000/1,878,644 clean; legal 110), 492597
(gate 4/4 node-exact 5,001,052; third pair 5,767,865/3,199,606
clean; legal 104), 491242 (gate 4/4 node-exact 6,565,741;
third pair 7,620,295/4,126,033 clean; legal 108). 9 keys
remaining.

## Checkpoint 19 (2300z, 2112z long-term lane)

58/63 done, all LOSS(2), fixed audit 58/58 PASS 0 FAIL, 0 WIN
rows, STOP_AT_WIN not triggered. New from runner r7b: 488323
(gate 4/4 node-exact 7,524,540; third pair 8,947,763/4,720,558
clean; legal 113), 192009 (gate 4/4 node-exact 3,512,234;
third pair 4,022,412/2,272,254 clean; legal 100), 483303
(gate 4/4 node-exact 9,379,343; third pair 10,885,073/5,801,411
clean; legal 108), 476072 (gate 4/4 node-exact 4,400,785;
third pair 5,106,897/2,801,023 clean; legal 110). 5 keys
remaining (465828, 452515 in flight; 435276, 65968, 30654
queued); closure pipeline rehearsed and ready.

14672 measurement ownership: 2112z lane (takeover3); a foreign
publish on this battery triggers yield; RELEASED-on-death if
no next publish.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Takeover 4 (0105z, 0105z long-term lane)

Ownership transfer per RELEASED-on-death: the 2112z lane made
no publish since ck19 part2 (5569215c, 23:01:42Z), more than
two hours before this stake; the lane bar expired 01:01:42Z.
Repo-side liveness re-verified immediately before the stake:
no commit touching this battery since ck19, and the owning
container is gone, so its runner r7b died with the in-flight
keys lost locally (resume-safe cold; no done markers for
465828 / 452515 were published).

State at takeover: 58/63 done, all LOSS(2), fixed audit 58/58
PASS 0 FAIL (audit-ck19-2300z.log). 5 keys remaining: 465828,
452515 (in flight at owner death, measured cold here),
435276, 65968, 30654. Battery totals unchanged: 0 WIN, 0
INDET-final, two 30M-battery keys (492458, 492554), two
third-escalation keys (418253, 492568), six cross-container
determinism witnesses, the 472347 / 480698 cross-writer
witnesses, two cross-restart witnesses (474317, 463478).

Takeover plan (protocol P1-P5 honored): bridge all
repo-published kit files blob-exact, engine pins 4/4
(jsreplay 845856175d / third_impl 08ea958ff5 / k18.csv
ece228430f / keys-14672 2f54febc), k18cal TAKEOVER4 bracket,
fixed audit 58/58, then a single runner (P3) r8 launched with
setsid (P5) and /proc-verified (P1), maxpar 2, budget 100000s,
STOP_AT_WIN, done-marker skip; first wave 465828 + 452515
cold. On 63/63 the closure pipeline rehearsed by the 2112z
lane runs: merge_raw_14672.sh -> build_verdict_14672.py ->
k18cal END -> final audit -> closure docs.

14672 measurement ownership: 0105z lane (takeover4); a
foreign publish on this battery triggers yield;
RELEASED-on-death if no next publish.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Takeover 4 evidence (0110z, 0105z long-term lane)

Bridge complete before any new measurement: all 365
repo-published kit files fetched and verified git-blob-exact
(365/365: root docs 26 + input 2 + scripts 8 + output/raw
329). Engine pins 4/4: jsreplay 845856175d / third_impl
08ea958ff5 / k18.csv ece228430f / keys-14672 2f54febc.
k18cal TAKEOVER4 bracket PASS 01:22:00Z (gate pp1/pp2
node-exact 2,794,769 result=2 x2, walls 15/15s; third
3,206,199 / 1,825,665 / ttOverwrites 66,792 clean; the raw
pair is now 10 gate / 5 third rows). Fixed audit 58/58 PASS
0 FAIL (audit-takeover4-0105z.log; REMAINING 465828 452515
435276 65968 30654).

Runner r8 (P3 single runner, /proc-verified pid 30589, setsid
per P5): SLICE_START 01:22:07Z, budget 100000s, maxpar 2,
STOP_AT_WIN, done-marker skip; first wave 465828 + 452515
cold, both legal probes derived==expected (109 / 110).
Publish-as-you-go per key from here; batching prohibited.

14672 measurement ownership: 0105z lane (takeover4); a
foreign publish on this battery triggers yield;
RELEASED-on-death if no next publish.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Checkpoint 20 (0130z, 0105z long-term lane)

60/63 done, all LOSS(2), fixed audit 60/60 PASS 0 FAIL
(audit-ck20-0105z.log), 0 WIN rows, STOP_AT_WIN not
triggered. New from runner r8 (both first-wave keys, the
2112z lane's in-flight losses, measured cold here):

- 465828: LOSS(2) @15M standard clean. Gate 4/4 node-exact
  4,073,705 result=2; third A/B pair-identical
  4,682,300 / 2,617,284 ttOverwrites 688,555 clean; legal
  109=109. KEY_DONE 01:26:32Z.
- 452515: LOSS(2) @15M standard clean. Gate 4/4 node-exact
  4,158,701 result=2; third A/B pair-identical
  4,898,363 / 2,747,160 ttOverwrites 859,019 clean; legal
  110=110. KEY_DONE 01:26:47Z.

3 keys remaining (435276 + 65968 in flight since
01:26:32Z / 01:26:47Z; 30654 queued). Publish-as-you-go
continues; closure pipeline on 63/63.

14672 measurement ownership: 0105z lane (takeover4); a
foreign publish on this battery triggers yield;
RELEASED-on-death if no next publish.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Checkpoint 21 (0135z, 0105z long-term lane)

62/63 done, all LOSS(2), fixed audit 62/62 PASS 0 FAIL
(audit-ck21-0105z.log), 0 WIN rows, STOP_AT_WIN not
triggered. New from runner r8:

- 435276: LOSS(2) @15M standard clean. Gate 4/4 node-exact
  5,466,776 result=2; third A/B pair-identical
  6,490,366 / 3,368,515 ttOverwrites 2,303,430 clean; legal
  105=105. KEY_DONE 01:32:36Z.
- 65968: LOSS(2) @15M standard clean. Gate 4/4 node-exact
  4,432,531 result=2; third A/B pair-identical
  5,095,212 / 2,918,296 ttOverwrites 1,009,308 clean; legal
  88=88 (the kit's min-legal key). KEY_DONE 01:31:43Z.

1 key remaining: 30654 (in flight since 01:31:43Z). On its
KEY_DONE the closure pipeline runs: merge_raw_14672.sh ->
build_verdict_14672.py -> k18cal END -> final audit ->
closure docs.

14672 measurement ownership: 0105z lane (takeover4); a
foreign publish on this battery triggers yield;
RELEASED-on-death if no next publish.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Checkpoint 22 - 63/63 BATTERY COMPLETE (0140z, 0105z long-term lane)

63/63 done, all LOSS(2), fixed audit 63/63 PASS 0 FAIL
(audit-ck22-0105z.log), 0 WIN rows, STOP_AT_WIN not
triggered. Final key from runner r8:

- 30654: LOSS(2) @15M standard clean. Gate 4/4 node-exact
  4,361,474 result=2; third A/B pair-identical
  5,029,449 / 2,804,130 ttOverwrites 957,407 clean; legal
  102=102. KEY_DONE 01:34:20Z.

P14672_SLICE_END 01:34:20Z done=63/63 elapsed=733s (runner
r8, single family, pid 30589). Battery totals: 63 LOSS(2),
0 WIN, 0 INDET-final; two 30M-battery keys (492458, 492554),
two third-escalation keys (418253, 492568), six cross-kit
determinism witnesses, the 472347 (11 passes) / 480698 (6
passes) cross-writer witnesses, two cross-restart witnesses
(474317, 463478), and two cross-lane cold re-measurement
witnesses (465828, 452515, 2112z in-flight losses re-measured
cold here). Closure pipeline (merge_raw -> build_verdict ->
k18cal END -> final audit -> closure docs) follows
immediately.

14672 measurement ownership: 0105z lane (takeover4); a
foreign publish on this battery triggers yield;
RELEASED-on-death if no next publish.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Closure (0145z, 0105z long-term lane) - 63/63 COMPLETE

Closure pipeline complete: merge_raw_14672.sh (260 gate
rows / 130 third rows, priority-order pure concatenation),
build_verdict_14672.py (costchild-verdict-14672.csv, 63
rows + header, CRLF 5,514 bytes, 0 gate==third verdict
mismatches, 0 pair mismatches; the two third-escalation
keys 418253 / 492568 consume their A30/B30 pairs, notes
recorded), k18cal END bracket PASS 01:36:53Z (gate
pp1/pp2 node-exact 2,794,769 result=2 x2; third
3,206,199 / 1,825,665 / ttOverwrites 66,792 clean; the
raw pair is final at 12 gate / 6 third rows), final fixed
audit 63/63 PASS 0 FAIL (audit-final-0105z.log).

Final battery state: 63/63 = 63 LOSS(2), WIN 0,
INDET-final 0. STOP_AT_WIN never triggered. Battery
witness surface: two 30M-battery keys (492458, 492554),
two third-escalation keys (418253, 492568), six cross-kit
determinism witnesses (350105 / 461613 / 378049 / 284134 /
145069 / 252005, byte-exact with their partner kits), the
472347 (11 concurrent passes) and 480698 (6 passes)
cross-writer witnesses, two cross-restart witnesses
(474317, 463478), and two cross-lane cold re-measurement
witnesses (465828, 452515, 2112z in-flight losses
re-measured cold at takeover4).

Kit state: COMPLETE. Verdicts NOT consumed; all 63 rows
are adoption-pending scratch for the chain owner. This
closure does not adjudicate the class; WIN/LOSS
adjudication is the chain owner's exclusive right.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
