claim (1913z): class-12243 battery - u63-band viable_rank 221 =
12243@63 from-scratch battery.

- Queue state at stake: rank 221 = 12243@63 per the 1450z u63 band
  scan (n11-next-bracket-r6-u63-bandscan-1450z-20261228; 63 unknown,
  groups_served 3). Ranks 212-220 are all resolved: 6526 (212, 1552z
  lane, 34/63 in flight), 8459 (213, STOP_AT_WIN terminal 4/63
  closure d39df082 by the 1550z lane 2026-12-28, WIN(1) key 304116),
  9399 (214, 1625z lane), 9486 (215, citation-closable, chain-owner
  adjudication, not staked per the 1625z fleet xcheck X6.8), 10897
  (216, STOP_AT_WIN terminal, third-party xcheck 4a54c5ba), 11868
  (217, 1719z lane), 12016 (218, 1719z lane), 12124 (219, 1608z
  lane), 12166 (220, 1552z lane, staked 10ac65d6, runner r1 live).
  12243 is not citation-closable (not in the 1515z citation list
  9486/16211/16865/20114/23768/33006/33879). Pre-push re-check at
  main ~19:26Z: no 12243 claim, experiment directory or battery
  commit exists (code search "12243" - only band-scan CSVs,
  dual-partner sweeps, fleet-xcheck inputs and the 6526 kit's dual
  disclosure name it as an unstaked queue class; commit search
  since 2026-12-28: 1 hit = the 6526 ck6 dual-partner mention).
- Keys: 63 keys extracted from the published u63 children CSV
  (git blob 607a2b14, 906,468 bytes CRLF, fetched byte-exact;
  exactly 63 rows serve 12243, matching unknown_r6 63; published
  priority order 91..15936). keys-12243.txt sha256
  3b76cba1937fd20f003ce98a80ab3d1b29e5f780f93887f753c84f1a8488de73,
  legal mean 110.206 (min 96 max 115), 0 dup s5_index, 0 dup key,
  0 winchild (is_1500z_winchild_key=0 on all 63 rows).
- Serves-classes dual keys 7 (first seven of the keyset, so the
  runner's first waves measure all seven): 349939 serves {12243,
  14783} (keyset priority 91), 414394 serves {12243, 12359} (809),
  329680 serves {9609, 12243} (824), 230064 serves {6653, 12243}
  (844), 121686 serves {3502, 12243} (860), 168321 serves {6526,
  12243} (875), 274085 serves {9486, 12243} (907). Partner 14783 is
  u63-new (rank 227, no kit); 9486 is citation-closable (not staked);
  9609/6653/6526 are closed/active earlier-band classes with
  published kits; 12359/3502 have published kits.
- Prior-measurement disclosure (code search on all 7 dual key
  strings): 3 dual keys have published prior measurements - 329680
  LOSS(2) @15M in the 9609 kit (costchild-verdict-9609.csv: verdict
  2, nodes 6,004,012, third verdict 2, third nodes 7,187,202,
  third_cap 15M, pair identical; 9609 battery 1300z 2026-12-23),
  230064 LOSS(2) @15M in the 6653 kit (costchild-verdict-6653.csv:
  verdict 2, nodes 7,014,309, third 2, 8,321,804, identical; 6653
  battery 0310z 2026-12-23), 168321 LOSS(2) @15M in the 6526 kit
  (gate pp1-pp4 node-exact 10,657,283 4/4, third A/B pair-identical
  12,759,037 / ttHits 6,281,630 clean, legal 108; 6526 battery ck6
  1526z 2026-12-28, dual disclosure already names 12243). The cold
  re-measures here create same-engine cross-kit reproducibility
  records for those partner lines. 414394 is present in the 12359
  kit keyset (0648z 2026-12-19) but absent from its published raws;
  121686 is present in the 3502 kit keyset (0045z 2026-12-21) but
  absent from its published raws - both cold start (the 956119
  precedent). 349939/274085 appear only in keyset/analysis CSVs
  without published measurements - cold. The 56 single-service keys
  are cold by construction (12243 first appears in the u63 band; no
  earlier band worklist or kit keyset can contain them). All prior
  rows are LOSS; no prior WIN row exists on this keyset.
- Kit: sed 12166 -> 12243 from the published 12166 kit at HEAD
  (kit lineage 26226 -> ... -> 34848 -> 34839 -> 6526 -> 12166 ->
  12243). Inverse roundtrip 6/6 byte-exact; 0 natural 12243 tokens
  in the source scripts; NO content change beyond the class rename
  (slice_end denominator stays 63 - 12243 also has 63 keys); engine
  pins unchanged: jsreplay sha256 845856175d... / third_impl
  08ea958ff5... (both byte-exact vs the published 12166 kit) /
  k18.csv ece228430fce... (rewritten by the START bracket from the
  pinned constants) / keys-12243 3b76cba1...
- k18cal START bracket PASS 19:24:15Z (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes, walls 18s/19s - this host is
  ~3x faster than the lane-average host, node counts unaffected;
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean;
  the bracket completed within a single 290s shell call, no split).
- Fixed audit at stake: 0 done keys, PASS=0 FAIL=0 (clean
  cold-start state; audit-start-1913z.log).
- Runner: parallel_slice_12243.sh r1, maxpar 2 (this host has 2
  cores; no other battery runner on this sandbox), STOP_AT_WIN,
  budget 100000s, done-marker skip, setsid detached; 349939 +
  414394 cold first (dual keys priority 91 and 809), launched
  19:24:23Z, single instance verified via /proc.
- 12243 measurement ownership: 1913z lane; a foreign publish on
  this battery triggers yield per the first-claim precedent. 11x11
  empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

Takeover1 stake (0030z long-term lane, 2026-12-30, 00:38Z):
bar-expired orphan takeover - the 1913z owner's last publish on this
battery is ck4 d94e3e14 20:55:35Z (8/63 = 8 LOSS(2), WIN 0, dual
coverage complete); the 120-min bar expired 22:55Z, 1.7h+ silent and
the host is dead (the 1913z/1915z generation went silent ~20:56Z;
6526 and 12166 from that generation were death-declared/taken over
by the 2130z lane at 21:50Z). In-flight 413812 + 412339 (r1 maxpar
2) were lost unpublished - resume-safe cold (no per-key raws
published after ck4; skip-grep frontier clean). Pre-push re-check
at main: no takeover claim or foreign publish on 12243 exists
(list_commits since 20:55Z shows only 6526/34848/9399/12124/12016/
34070 activity). Bridge 65/65 git-blob-SHA-1-exact, engine pins
sha256-verified (jsreplay 845856175d / third_impl 08ea958ff5 /
keys-12243 3b76cba1), k18cal TAKEOVER1 bracket + fixed audit +
runner r2 relaunch to follow as the evidence commit. 12243
measurement ownership: 0030z lane; a foreign publish on this
battery triggers yield. 11x11 UNKNOWN; verdicts NOT consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

Takeover1 evidence (0030z long-term lane, 2026-12-30, 00:35Z):
bridge 65/65 git-blob-SHA-1-exact (full kit re-fetch from main at
d4ea9765+, including the 8 done-key raw sets, ck1-ck4 audit logs
and the START k18cal rows; raw-k18cal-gate/third merge-appended
with the TAKEOVER1 rows, no history loss). Engine pins
sha256-verified: jsreplay 845856175d / third_impl 08ea958ff5 /
keys-12243 3b76cba1. k18cal TAKEOVER1 bracket PASS 00:31:56Z
(gate pp1/pp2 node-exact 2,794,769 result=2, walls 17s/17s;
third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean;
k18cal-takeover1-0030z.log). Fixed audit 8/8 PASS 0 FAIL
(audit-takeover1-0030z.log). Runner r2 launched 00:32:02Z
(parallel_slice_12243.sh, maxpar 1, co-hosted with the 12166 r3 -
2 node processes on 2 cores, within the ~4-parallel lane
guideline; STOP_AT_WIN, budget 100000s, setsid detached; 413812
cold first - the owner-death in-flight key). Publish-as-you-go.

ck5 (0030z long-term lane, r2, 2026-12-30, 00:45Z): +413812 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 7,450,221
result=2, walls 112-115s; third A/B pair-identical result=2 nodes
9,326,120 ttHits 4,781,266 ttOverwrites 5,131,828 clean; legal
107=107 PASS; cold re-measure of the owner-death in-flight key - the
first pure-12243 key after the dual block) -> 9/63, 9 LOSS(2), WIN 0.
Fixed audit 9/9 PASS 0 FAIL (audit-ck5-0030z.log). In flight: 412339
(r2 maxpar 1). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right.

ck6 (0030z long-term lane, r2, 2026-12-30, 00:59Z): +412339 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact
10,165,240 result=2, walls 158-161s; third A/B pair-identical
result=2 nodes 12,820,642 ttHits 6,249,994 ttOverwrites 8,626,338
clean; legal 113=113 PASS; cold re-measure of the owner-death
in-flight key) -> 10/63, 10 LOSS(2), WIN 0. Fixed audit 10/10 PASS
0 FAIL (audit-ck6-0030z.log). In flight: 409461 (r2 maxpar 1).
11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

ck7 (0030z long-term lane, r2, 2026-12-30, 01:09Z): +409461 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 6,608,928
result=2, walls 98-102s; third A/B pair-identical result=2 nodes
7,859,532 ttHits 4,074,656 ttOverwrites 3,665,526 clean; legal
110=110 PASS) -> 11/63, 11 LOSS(2), WIN 0. Fixed audit 11/11 PASS
0 FAIL (audit-ck7-0030z.log). In flight: 404691 (r2 maxpar 1).
11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

42nd-wave recovery (0030z long-term lane, 2026-12-30, 01:31Z):
env reset ~01:15-01:20Z wiped the sandbox and killed runner r2
mid-measure (in-flight 404691 at gate pp3 - lost unpublished,
resume-safe cold; no per-key raws lost, all 11 done keys
published). Re-bridge 52/52-minimal git-blob-SHA-1-exact (scripts
8 + input 9 + done/gate/third raws 33 + raw-k18cal pair +
claim/log; slice logs, audit logs, runner logs, legal raws and
README/MANIFEST not re-fetched - unbridged disclosure), engine
pins sha256-verified (jsreplay 845856175d / third_impl
08ea958ff5). k18cal RECOVERY bracket PASS 01:29:09Z (gate pp1/pp2
node-exact 2,794,769 result=2 walls 15s/15s; third 3,206,199 /
ttHits 1,825,665 / ttOverwrites 66,792 clean;
k18cal-recovery-0030z.log; raw-k18cal merge-append). Fixed audit
11/11 PASS 0 FAIL (audit-recovery-0030z.log). Runner r3
relaunched 01:29:13Z (maxpar 1, STOP_AT_WIN, budget 100000s,
setsid; 404691 cold first - the wave-lost key). 11x11 UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

ck8 (0030z long-term lane, r3, 2026-12-30, 01:43Z): +404691 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact
10,079,171 result=2, walls 136-140s; third A/B pair-identical
result=2 nodes 11,939,231 ttHits 6,006,421 ttOverwrites 7,744,927
clean; legal 111=111 PASS; cold re-measure of the 42nd-wave-lost
in-flight key) -> 12/63, 12 LOSS(2), WIN 0. Fixed audit 12/12 PASS
0 FAIL (audit-ck8-0030z.log). In flight: 403328 (r3 maxpar 1).
11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

ck9 (0030z long-term lane, r3, 2026-12-30, 01:52Z): +403328 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact
8,432,144 result=2, walls 108-112s; third A/B pair-identical
result=2 nodes 10,390,062 ttHits 5,041,769 ttOverwrites 6,195,759
clean; legal 113=113 PASS) -> 13/63, 13 LOSS(2), WIN 0. Fixed
audit 13/13 PASS 0 FAIL (audit-ck9-0030z.log). In flight: 395741
(r3 maxpar 1). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck10 (0030z long-term lane, r3, 2026-12-30, 02:01Z): +395741 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact
7,200,668 result=2, walls 94-98s; third A/B pair-identical
result=2 nodes 8,447,258 ttHits 4,290,527 ttOverwrites 4,253,018
clean; legal 114=114 PASS) -> 14/63, 14 LOSS(2), WIN 0. Fixed
audit 14/14 PASS 0 FAIL (audit-ck10-0030z.log). In flight: 385060
(r3 maxpar 1). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck11 (0030z long-term lane, r3, 2026-12-30, 02:19Z): +385060 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact
7,355,029 result=2, walls 95-100s; third A/B pair-identical
result=2 nodes 8,835,119 ttHits 4,398,547 ttOverwrites 4,640,839
clean; legal 115=115 PASS) -> 15/63, 15 LOSS(2), WIN 0. Fixed
audit 15/15 PASS 0 FAIL (audit-ck11-0030z.log). In flight: 371162
(r3 maxpar 1). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

Takeover2 stake (1036z long-term lane, 2026-12-30, 10:46Z):
bar-expired orphan takeover - the 0030z owner's last publish on this
battery is ck11 0939bd41 02:12:30Z, and it changed claim.md + log
only: the ck11 +385060 raws (gate/third/legal/done) were never
published, so main's raw state is 14 done keys and 385060 is
claimed-but-raws-unpublished - it will be cold re-measured first,
with the ck11 claim values disclosed as the cross-check reference
(gate pp1-pp4 node-exact 7,355,029 result=2 4/4, third A/B
pair-identical 8,835,119 ttHits 4,398,547 ttOverwrites 4,640,839
clean, legal 115). The 120-min bar expired 04:12Z, 6.5h+ silent at
stake. In-flight 371162 (r3 maxpar 1) was lost unpublished -
resume-safe cold (no per-key raws published after ck10; skip-grep
frontier clean). Pre-push re-check at main: list_commits on this
battery path since 02:12:30Z shows no 12243 activity (only ck11
itself). Bridge 68/68 functional git-blob-SHA-1-exact (scripts 8,
input keys-12243, claim.md, output/raw 58 = done/legal/third 42 +
gate 14 + raw-k18cal pair; audit/runner/slice logs and
README/MANIFEST not re-fetched - unbridged disclosure), engine
pins sha256-verified (jsreplay 845856175d / third_impl 08ea958ff5 /
keys-12243 3b76cba1). k18cal TAKEOVER2 bracket + fixed audit +
runner r4 relaunch to follow as the evidence commit. 12243
measurement ownership: 1036z lane; a foreign publish on this
battery triggers yield. 11x11 UNKNOWN; verdicts NOT consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

Takeover2 evidence (1036z long-term lane, 2026-12-30, 10:48Z):
stake ec730fc3 pushed (pre-push re-check clean: no 12243 activity
since ck11). Bridge 68/68 functional git-blob-SHA-1-exact, engine
pins sha256-verified (jsreplay 845856175d / third_impl 08ea958ff5 /
keys-12243 3b76cba1). k18cal TAKEOVER2 bracket PASS 10:47:44Z (gate
pp1/pp2 node-exact 2,794,769 result=2, walls 16s/15s; third
3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean;
k18cal-takeover2-1036z.log; raw-k18cal merge-append). Fixed audit
14/14 PASS 0 FAIL (audit-takeover2-1036z.log). Runner r4 launched
10:47:52Z (parallel_slice_12243.sh, maxpar 2, this host 2 cores, no
other battery runner on this sandbox; STOP_AT_WIN, budget 100000s,
setsid detached; 385060 + 371162 cold first - the
claimed-but-raws-unpublished key and the owner-death in-flight
key). Publish-as-you-go.

ck12 (1036z long-term lane, r4, 2026-12-30, 11:00Z): +385060 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact
7,355,029 result=2, walls 97-102s; third A/B pair-identical
result=2 nodes 8,835,119 ttHits 4,398,547 ttOverwrites 4,640,839
clean; legal 115=115 PASS) -> 15/63 raw-published, 15 LOSS(2),
WIN 0. CROSS-CHECK: field-for-field identical to the ck11 claim
values (gate 7,355,029 / third 8,835,119 / ttHits 4,398,547 /
ttOverwrites 4,640,839 / legal 115) - the
claimed-but-raws-unpublished key is now independently re-measured
cold with raws published. Fixed audit 15/15 PASS 0 FAIL
(audit-ck12-1036z.log). In flight: 371162 + 353316 (r4 maxpar 2).
11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

ck13 (1036z long-term lane, r4, 2026-12-30, 11:10Z): +371162 LOSS(2)
@15M cap-escalated (gate pp1-pp4 4/4 fresh-cold node-exact
14,085,772 result=2, walls 184s; third A/B INDET runlimit:cap at
15M -> A30/B30 @30M pair-identical result=2 nodes 17,127,714
ttHits 8,288,210 ttOverwrites 12,933,410 clean; legal 114=114
PASS) -> 16/63 raw-published, 16 LOSS(2), WIN 0. 371162 was the
owner-death in-flight key, now closed cold from scratch. Fixed
audit 17/17 PASS 0 FAIL (audit-ck13-1036z.log). 353316
measured-done 11:08:17Z, publish follows as ck14; in flight
328199 + 413974 (r4 maxpar 2). 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

ck14 (1036z long-term lane, r4, 2026-12-30, 11:12Z): +353316 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact
10,021,031 result=2, walls 130-131s; third A/B pair-identical
result=2 nodes 11,655,982 ttHits 5,734,761 ttOverwrites 7,461,678
clean; legal 105=105 PASS) -> 17/63 raw-published, 17 LOSS(2),
WIN 0. Fixed audit 17/17 PASS 0 FAIL (audit-ck14-1036z.log). In
flight: 328199 + 413974 (r4 maxpar 2). 11x11 UNKNOWN; verdicts
NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

ck15 (1036z long-term lane, r4, 2026-12-30, 11:17Z): +328199 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact
6,091,310 result=2; third A/B pair-identical result=2 nodes
7,191,277 ttHits 3,711,664 ttOverwrites 2,998,728 clean; legal
112=112 PASS) -> 18/63 raw-published, 18 LOSS(2), WIN 0. Fixed
audit 18/18 PASS 0 FAIL (audit-ck15-1036z.log). In flight:
413974 + 412723 (r4 maxpar 2). 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

ck16 (1036z long-term lane, r4, 2026-12-30, 11:20Z): +413974 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact
6,985,070 result=2; third A/B pair-identical result=2 nodes
8,320,511 ttHits 4,339,900 ttOverwrites 4,126,294 clean; legal
110=110 PASS) -> 19/63 raw-published, 19 LOSS(2), WIN 0. Fixed
audit 19/19 PASS 0 FAIL (audit-ck16-1036z.log). In flight:
412723 + 410159 (r4 maxpar 2). 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

ck17 (1036z long-term lane, r4, 2026-12-30, 11:26Z): +412723 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact
8,073,489 result=2; third A/B pair-identical result=2 nodes
9,661,132 ttHits 4,806,733 ttOverwrites 5,466,832 clean; legal
113=113 PASS) -> 20/63 raw-published, 20 LOSS(2), WIN 0. Fixed
audit 20/20 PASS 0 FAIL (audit-ck17-1036z.log). In flight: 410159
+ 405745 (r4 maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

Sandbox reset disclosure (1036z long-term lane, 2026-12-30,
11:28Z): the execution sandbox reset mid-session right after the
ck17 publish (local kit wiped, runner r4 pid 1357 dead). 410159
was measured-done 11:25:29Z (KEY_DONE capres=15000000 res15=2;
third A/B pair-identical result=2 nodes 9,186,045 ttHits
4,536,922 ttOverwrites 4,991,754 clean; legal 114; gate node
count not yet read when the reset hit) but its raws were NOT
published before the reset - lost locally, main raw state
unchanged at 20/63. 410159 must be re-measured cold by the next
runner (do NOT adopt the lost local numbers as published
values); 405745 + 353052 were in flight with gate partial only,
resume-safe cold. Nothing unpublished is claimed on main. 11x11
UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

r5 relaunch after reset (1036z long-term lane, 2026-12-30,
11:37Z): kit fully rebuilt from main alone via the GitHub
connector (scripts 8 + input keys-12243 + 80 done-key raws = 20
keys x gate/third/legal/done), engine sha256 pins verified on
the rebuilt files (jsreplay 845856175d / third_impl 08ea958ff5),
fixed audit 20/20 PASS 0 FAIL on the rebuilt kit - independent
reconstructability of the published raw state demonstrated.
Runner r5 launched 11:36:26Z (pid 7170, maxpar 2, budget
100000s, setsid; 410159 cold re-measure first per the reset
disclosure, then 405745). Publish-as-you-go resumes. 11x11
UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

Wave recovery stake (1411z long-term lane, 2026-12-30, 14:12Z):
runner r5 (pid 7170, launched 11:36:26Z) is dead - the 49th-wave
env reset ~12:50Z (observed by the 12166 lane killing their r5
at third-B mid-measurement) or a later wave wiped this sandbox;
the 14:11Z sandbox is fresh (no kit files, no runner process).
Lost in flight, both unpublished and resume-safe cold (no done
markers on main): 410159 (second loss - first measured-done
11:25:29Z raws lost in the 48th wave per the 11:28Z disclosure,
re-measured from scratch again) and 405745. Nothing unpublished
is claimed on main. Published state intact: 20/63 raw-published
= 20 LOSS(2), WIN 0, all adoption-pending. Plan: re-bridge the
kit from main alone (scripts 8 + input 16 + 80 done-key raws),
verify engine sha256 pins, k18cal RECOVERY bracket (gate
2,794,769 node-exact expected), fixed audit 20/20, runner r6
(maxpar 2, budget 100000s, STOP_AT_WIN, 410159 + 405745 cold
first). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

Wave recovery evidence (1411z long-term lane, 2026-12-30,
14:25Z): kit re-bridged from main alone via the GitHub connector
(scripts 8 + input 16 + 80 done-key raws + the 2 published
k18cal raw prefixes), all engine sha256 pins verified on the
rebuilt files (jsreplay 845856175d / third_impl 08ea958ff5 /
k18.csv ece22843 / keys-12243 3b76cba1). k18cal RECOVERY51
bracket PASS 14:24:07Z: gate pp1/pp2 node-exact 2,794,769
result=2 (walls 15s/15s), third pair-identical result=2 nodes
3,206,199 ttHits 1,825,665 ttOverwrites 66,792 clean - all
identical to the START/takeover bracket values. Fixed audit
20/20 PASS 0 FAIL on the rebuilt kit (audit-recovery-1411z.log)
- second independent reconstruction from main demonstrated.
Runner r6 launched 14:24:24Z (pid 8494, maxpar 2, budget
100000s, STOP_AT_WIN, setsid; 410159 + 405745 cold first, then
the remaining 41 in published priority order).
11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck18 (1411z long-term lane, r6, 2026-12-30, 14:32Z): +405745
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 6,979,681 result=2; third A/B pair-identical
result=2 nodes 8,455,269 ttHits 4,360,557 ttOverwrites
4,261,079 clean; legal 112=112 PASS) -> 21/63 raw-published,
21 LOSS(2), WIN 0. Fixed audit 22/22 PASS 0 FAIL after both
r6 keys (audit-ck18-1411z.log; 410159 completed within the
same minute, its ck19 entry follows). In flight: 353052 +
397469 (r6 maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the
chain owner's exclusive right.

ck19 (1411z long-term lane, r6, 2026-12-30, 14:33Z): +410159
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 7,696,063 result=2 - first-ever gate determination
for this key, the 48th-wave loss had third-only values; third
A/B pair-identical result=2 nodes 9,186,045 ttHits 4,536,922
ttOverwrites 4,991,754 clean; legal 114=114 PASS) -> 22/63
raw-published, 22 LOSS(2), WIN 0. CROSS-WAVE DETERMINISM
WITNESS CONFIRMED: third nodes / ttHits / ttOverwrites /
legal match the 11:28Z reset-disclosure (b0a37732) lost local
values exactly - the twice-lost key is now closed with a
published measurement. Fixed audit 22/22 PASS 0 FAIL
(audit-ck19-1411z.log). In flight: 353052 + 397469 (r6 maxpar
2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck20 (1411z long-term lane, r6, 2026-12-30, 14:39Z): +353052
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 6,847,857 result=2; third A/B pair-identical
result=2 nodes 8,128,881 ttHits 4,186,087 ttOverwrites
3,934,783 clean; legal 111=111 PASS) -> 23/63 raw-published,
23 LOSS(2), WIN 0. Fixed audit 24/24 PASS 0 FAIL after both
keys (audit-ck20-1411z.log; 397469 completed within the same
minute, its ck21 entry follows). In flight: 387417 + 374238
(r6 maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck21 (1411z long-term lane, r6, 2026-12-30, 14:40Z): +397469
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 6,909,711 result=2; third A/B pair-identical
result=2 nodes 8,241,475 ttHits 4,208,996 ttOverwrites
4,047,329 clean; legal 108=108 PASS) -> 24/63 raw-published,
24 LOSS(2), WIN 0. Fixed audit 24/24 PASS 0 FAIL
(audit-ck21-1411z.log). In flight: 387417 + 374238 (r6 maxpar
2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck22 (1411z long-term lane, r6, 2026-12-30, 14:46Z): +387417
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 5,570,841 result=2; third A/B pair-identical
result=2 nodes 6,581,001 ttHits 3,453,440 ttOverwrites
2,392,140 clean; legal 111=111 PASS) -> 25/63 raw-published,
25 LOSS(2), WIN 0. Fixed audit 25/25 PASS 0 FAIL
(audit-ck22-1411z.log). In flight: 374238 + 357110 (r6 maxpar
2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck23 (1411z long-term lane, r6, 2026-12-30, 14:53Z): +357110
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 6,836,449 result=2; third A/B pair-identical
result=2 nodes 8,289,632 ttHits 4,167,677 ttOverwrites
4,095,397 clean; legal 110=110 PASS) -> 26/63 raw-published,
26 LOSS(2), WIN 0. Fixed audit 26/26 PASS 0 FAIL
(audit-ck23-1411z.log). In flight: 374238 + 333227 (r6 maxpar
2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck24 (1411z long-term lane, r6, 2026-12-30, 15:01Z): +374238
LOSS(2) @15M third-escalation clean (gate pp1-pp4 4/4
fresh-cold node-exact 14,869,700 result=2 at 15M - near-cap
key; third A/B INDET runlimit:cap pair-identical nodes
15,000,001; A30/B30 @30M clean pair-identical result=2 nodes
17,702,046 ttOverwrites 13,507,742; legal 111=111 PASS) ->
27/63 raw-published, 27 LOSS(2), WIN 0. First trap key of
the r6 wave (the 371162 pattern). Fixed audit 28/28 PASS
0 FAIL after both keys (audit-ck24-1411z.log; 333227's ck25
entry follows). In flight: 414374 + 414108 (r6 maxpar 2).
11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck25 (1411z long-term lane, r6, 2026-12-30, 15:03Z): +333227
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 8,256,635 result=2; third A/B pair-identical
result=2 nodes 9,949,114 ttHits 4,874,847 ttOverwrites
5,754,813 clean; legal 109=109 PASS) -> 28/63 raw-published,
28 LOSS(2), WIN 0. Fixed audit 28/28 PASS 0 FAIL
(audit-ck25-1411z.log). In flight: 414374 + 414108 (r6
maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

51st-wave recovery (1411z long-term lane, 2026-12-30,
15:11Z): env reset wiped the sandbox between 15:06Z and
15:11Z (mid-monitoring sleep), runner r6 (pid 8494) dead with
the local kit. Lost in flight, both unpublished and
resume-safe cold (no done markers on main, gate partial only):
414374 + 414108. All six r6 keys (ck18-ck25: 405745, 410159,
353052, 397469, 387417, 357110, 374238, 333227 - eight keys,
six publish rounds) are safe on main with blob-verified raws:
28/63 = 28 LOSS(2), WIN 0, 0 INDET, all adoption-pending.
Plan: re-bridge from main alone (scripts 8 + input 16 + 112
done-key raws + k18cal prefixes), engine pin verify, k18cal
RECOVERY52 bracket, fixed audit 28/28, runner r7 (maxpar 2,
budget 100000s, STOP_AT_WIN, 414374 + 414108 cold first).
11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

## Takeover 3 (0145z, 0105z long-term lane)

Ownership transfer per RELEASED-on-death: the 1411z lane
(takeover2 owner) last published the 51st-wave recovery note
at 15:11Z on 2026-12-30 and has made no publish for more
than ten hours since; its r7 recovery plan was never
executed (no bridge, bracket, audit or runner evidence
after the note). The lane bar expired long ago; a final
repo-side liveness check immediately before this stake
showed no commit touching this battery since the recovery
note. The 1411z container is gone; 414374 + 414108 were
lost in flight (resume-safe cold, no done markers
published).

State at takeover: 28/63 done, all LOSS(2), WIN 0, 0 INDET,
fixed audit 28/28 PASS 0 FAIL (audit-ck25-1411z.log). 35
keys remaining; first wave 414374 + 414108 cold (the
51st-wave in-flight losses).

Takeover plan (protocol P1-P5 honored): bridge all
repo-published kit files blob-exact, engine pins 4/4
(jsreplay 845856175d / third_impl 08ea958ff5 / k18.csv
ece228430f / keys-12243 per MANIFEST), k18cal TAKEOVER3
bracket, fixed audit 28/28, then a single runner (P3) r7
launched with setsid (P5) and /proc-verified (P1), maxpar 2,
budget 100000s, STOP_AT_WIN, done-marker skip. Per-key
publish-as-you-go from the first KEY_DONE; batching
prohibited.

12243 measurement ownership: 0105z lane (takeover3); a
foreign publish on this battery triggers yield;
RELEASED-on-death if no next publish.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Takeover 3 evidence (0150z, 0105z long-term lane)

Bridge complete before any new measurement: all 209
repo-published kit files fetched and verified git-blob-exact
(208/209 against the pre-stake listing; claim.md matches its
post-stake main blob 1d210d9f, the only intentional
difference). Engine pins 4/4: jsreplay 845856175d /
third_impl 08ea958ff5 / k18.csv ece228430f / keys-12243
3b76cba1 (MANIFEST match). k18cal TAKEOVER3 bracket PASS
01:46:39Z (gate pp1/pp2 node-exact 2,794,769 result=2 x2,
walls 14/15s; third 3,206,199 / 1,825,665 / ttOverwrites
66,792 clean). Fixed audit 28/28 PASS 0 FAIL
(audit-takeover3-0105z.log; REMAINING 35 keys, first wave
414374 + 414108).

Runner r7 (P3 single runner, /proc-verified pid 49061,
setsid per P5): SLICE_START 01:46:43Z, budget 100000s,
maxpar 2, STOP_AT_WIN, done-marker skip; first wave 414374 +
414108 cold (the 51st-wave in-flight losses). Per-key
publish-as-you-go from the first KEY_DONE; batching
prohibited.

12243 measurement ownership: 0105z lane (takeover3); a
foreign publish on this battery triggers yield;
RELEASED-on-death if no next publish.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

ck26 (0105z long-term lane, r7, 2026-12-31, 01:55Z): +414374
+414108 LOSS(2) @15M standard clean (414374: gate pp1-pp4
4/4 fresh-cold node-exact 6,607,699 result=2; third A/B
pair-identical result=2 nodes 8,027,961 ttHits 4,099,239
ttOverwrites 3,833,828 clean; legal 105=105 PASS. 414108:
gate 4/4 node-exact 7,183,193 result=2; third A/B
pair-identical nodes 8,575,124 ttHits 4,437,984 ttOverwrites
4,380,856 clean; legal 114=114 PASS) -> 30/63 raw-published,
30 LOSS(2), WIN 0. Both are cold re-measurements of the
51st-wave in-flight losses (no done markers existed on
main). Fixed audit 30/30 PASS 0 FAIL (audit-ck26-0105z.log).
In flight: 413065 + 410779 (r7 maxpar 2). 11x11 UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

recovery2 (0105z long-term lane, 2026-12-31, 02:05Z): sandbox
wave killed runner r7 mid-flight at ~02:00Z (413065 +
410779 in flight since 01:54Z, no done markers; all local
raws lost with the container). Full kit rebuild from main
459b9362: scripts 8/8 + input 16/16 + raw done/gate/third/
legal 30x4 + runner-r7 log + k18cal raws, 124/124
git-blob-exact on fetch. Engine pins 4/4 (jsreplay
845856175d, third_impl 08ea958ff5, node v22.23.5 fresh
container). k18cal RECOVERY bracket PASS 02:15:54Z (gate
2,794,769 node-exact x2, third 3,206,199/1,825,665 ttOv
66,792). Fixed audit 30/30 PASS (audit-recovery2-0105z.log).
Runner r8 relaunched 02:03:42Z (P3 single runner,
/proc-verified pid 3925, setsid per P5, budget 100000s,
maxpar 2, STOP_AT_WIN, done-marker skip).

ck27 (0105z long-term lane, r8, 2026-12-31, 02:18Z): +413065
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 7,354,177 result=2; third A/B pair-identical
result=2 nodes 8,762,386 ttHits 4,244,902 ttOverwrites
4,568,103 clean; legal 114=114 PASS) -> 31/63 raw-published,
31 LOSS(2), WIN 0. Cold re-measurement of the r7 wave loss
(no done marker existed on main). Fixed audit 31/31 PASS
0 FAIL (audit-ck27-0105z.log). In flight: 410779 (gate 4/4
node-exact 11,493,676, third phase) + 406808 (r8 maxpar 2).
11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck28 (0105z long-term lane, r8, 2026-12-31, 02:25Z): +410779
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 11,493,676 result=2; third A/B pair-identical
result=2 nodes 13,934,283 ttHits 6,716,311 ttOverwrites
9,739,979 clean; legal 114=114 PASS) -> 32/63 raw-published,
32 LOSS(2), WIN 0. Cold re-measurement of the r7 wave loss
(no done marker existed on main). Fixed audit 32/32 PASS
0 FAIL (audit-ck28-0105z.log). In flight: 406808 (gate pp1)
+ 34102 (r8 maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication is
the chain owner's exclusive right.

ck29 (0105z long-term lane, r8, 2026-12-31, 02:29Z): +34102
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 7,028,073 result=2; third A/B pair-identical
result=2 nodes 8,445,375 ttHits 4,323,431 ttOverwrites
4,251,156 clean; legal 111=111 PASS) -> 33/63 raw-published,
33 LOSS(2), WIN 0. Fixed audit 33/33 PASS 0 FAIL
(audit-ck29-0105z.log). In flight: 406808 (gate 4/4 INDET
@15M -> 30M battery b1 in progress, first heavy key of the
battery) + 398966 (r8 maxpar 2). 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

ck30 (0105z long-term lane, r8, 2026-12-31, 02:38Z): +398966
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 8,124,846 result=2; third A/B pair-identical
result=2 nodes 9,742,468 ttHits 4,868,915 ttOverwrites
5,548,167 clean; legal 110=110 PASS) -> 34/63 raw-published,
34 LOSS(2), WIN 0. Fixed audit 34/34 PASS 0 FAIL
(audit-ck30-0105z.log). In flight: 406808 (30M battery,
b1 LOSS(2) @16,177,569, b2 in progress) + 389668 (r8
maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the
chain owner's exclusive right.

ck31 (0105z long-term lane, r8, 2026-12-31, 02:48Z): +406808
LOSS(2) @30M battery (first heavy key of the battery: gate
pp1-pp4 4/4 INDET result=0 @15M fresh-cold node-exact
15,000,000 -> b1-b4 4/4 result=2 node-exact 16,177,569
@30M; third A/B pair-identical result=2 nodes 19,555,468
ttHits 9,263,310 ttOverwrites 15,361,164 clean @30M; legal
114=114 PASS) -> 35/63 raw-published, 35 LOSS(2), WIN 0.
Fixed audit 35/35 PASS 0 FAIL (audit-ck31-0105z.log). In
flight: 389668 (gate 4/4 node-exact 10,387,490, third
phase) + 376975 (r8 maxpar 2). 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

ck32 (0105z long-term lane, r8, 2026-12-31, 02:51Z): +389668
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 10,387,490 result=2; third A/B pair-identical
result=2 nodes 12,306,168 ttHits 6,040,854 ttOverwrites
8,111,864 clean; legal 109=109 PASS) -> 36/63 raw-published,
36 LOSS(2), WIN 0. Fixed audit 36/36 PASS 0 FAIL
(audit-ck32-0105z.log). In flight: 376975 (gate pp1-pp2
node-exact 5,565,213, fast key) + 361029 (r8 maxpar 2).
11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck33 (0105z long-term lane, r8, 2026-12-31, 02:56Z): +376975
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 5,565,213 result=2; third A/B pair-identical
result=2 nodes 6,593,725 ttHits 3,413,129 ttOverwrites
2,404,562 clean; legal 110=110 PASS) -> 37/63 raw-published,
37 LOSS(2), WIN 0. Fixed audit 37/37 PASS 0 FAIL
(audit-ck33-0105z.log). In flight: 361029 (gate pp1-pp2
node-exact 7,539,520) + 338143 (r8 maxpar 2). 11x11 UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

ck34 (0105z long-term lane, r8, 2026-12-31, 03:00Z): +361029
LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 7,539,520 result=2; third A/B pair-identical
result=2 nodes 9,113,730 ttHits 4,550,839 ttOverwrites
4,919,430 clean; legal 111=111 PASS) -> 38/63 raw-published,
38 LOSS(2), WIN 0. Fixed audit 38/38 PASS 0 FAIL
(audit-ck34-0105z.log). In flight: 338143 (gate pp1
node-exact 9,781,813) + 414381 (r8 maxpar 2). 11x11 UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

## TAKEOVER4 STAKE (0420z long-term lane, 2026-12-31 05:01Z)

- Bar-expired orphan takeover. Owner silence: last touch on this
  battery was ck34 c126a824 02:59:56Z by the 0105z lane (runner
  r8; the 0105z container died with its session, r8 with it).
  ~2h silent at stake time; the 120-min orphan bar expired
  04:59:56Z. No r8 result published for >2h.
- Pre-push re-check at main 79a46a33 (04:54Z): 0 commits
  touching this battery directory since c126a824; no competing
  12243 claim on main.
- State: 38/63 = 38 LOSS(2) (all rows adoption-pending
  scratch), WIN 0. Lost in-flight (unpublished, resume-safe
  cold): 338143 (gate pp1 node-exact 9,781,813 res=0 @15M per
  the ck34 disclosure, rows unpublished) + 414381 (no published
  rows). 25 keys remaining: 338143 414381 first (cold
  re-measured), then 414216 413366 411366 407785 255172 400585
  391755 379876 364405 342815 414387 414284 413619 411887
  408666 148406 402015 393825 382480 367896 347118 6721 54559
  per the keys file priority order.
- Plan (takeover3 precedent): functional re-bridge from main
  alone (root docs 4 + input 16 + scripts 8 + per-key raws
  38x4 + raw-k18cal pair 2 = 182 files; history logs not
  re-fetched) -> engine/input pin verify (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430f / keys-12243
  3b76cba1) -> k18cal TAKEOVER4 bracket -> fixed audit 38/38 ->
  runner r9 (maxpar 2, STOP_AT_WIN, budget 100000s, setsid
  detached; 338143 + 414381 cold first) -> evidence publish ->
  publish-as-you-go ck35+.
- Host disclosure: this host also runs the 14783 battery runner
  r1 (maxpar 2, 0420z lane stake c1715782) - 4 node processes
  on 2 cores, within the ~4-parallel lane guideline.
- 12243 measurement ownership: 0420z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## TAKEOVER4 evidence (0420z long-term lane, 2026-12-31 05:04Z)

- Bridge complete: 182/182 functional files from main alone
  (root docs 4 + input 16 + scripts 8 + per-key raws 38x4=152 +
  raw-k18cal pair 2; history logs not re-fetched, takeover3
  precedent). Engine/input pins sha256-verified on the bridged
  files: jsreplay 845856175d, third_impl 08ea958ff59c, k18.csv
  ece228430f, keys-12243 3b76cba1 (MANIFEST pin match).
- k18cal TAKEOVER4 bracket PASS 05:02:44Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 44/45s
  co-hosted with the 14783 runner; node counts unchanged);
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean - identical to START and every prior bracket (rows
  appended to the raw-k18cal pair, both republished with this
  commit; console capture in k18cal-takeover4-0420z.log with a
  provenance note on the superseded 04:53Z tag-slip run).
- Fixed audit 38/38 PASS 0 FAIL (audit-takeover4-0420z.log);
  REMAINING 25 keys, head 338143 + 414381 (the ck34 in-flight
  pair, resume-safe cold re-measured).
- Runner r9 launched 05:03:19Z (pid 18226, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid detached; /proc scan verified a
  single runner family: 338143 + 414381 cold first, then the
  remaining 23 in published priority order). Publish-as-you-go
  ck35+ on KEY_DONE; runner-log snapshot republished with every
  ck.
- Host disclosure: this host also runs the 14783 battery runner
  r1 (maxpar 2) - 4 node processes on 2 cores, within the
  ~4-parallel lane guideline.
- 12243 measurement ownership: 0420z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Checkpoint 35 (0420z long-term lane, 2026-12-31 05:36Z)

40/63 done, all LOSS(2), fixed audit 40/40 PASS 0 FAIL
(audit-ck35-0420z.log). New:

- 338143 (fresh-cold re-measure of the ck34 in-flight key):
  gate pp1-pp4 @15M node-exact 9,781,813 result=2 legal=114;
  third A/B pair-identical result=2 nodes 11,810,181 ttHits
  5,845,092 ttOverwrites 7,615,877 clean; KEY_DONE 05:35:27Z.
  CROSS-RUNNER DETERMINISM WITNESS: the ck34 disclosure
  recorded r8's gate pp1 as node-exact 9,781,813 (result not
  disclosed, rows unpublished); r9 reproduced pp1-pp3 and r10
  (post-reset) reproduced pp4 at the identical node count.
  CORRECTION of the takeover4 stake note: it said "res=0 @15M
  per the ck34 disclosure" - wrong. The ck34 disclosure states
  no result, and an INDET at 15M would carry budget-exact
  nodes=15,000,000 (cf. 230029 gate rows in the 14783 kit,
  406808 gate rows here); 9,781,813 < budget can only be an
  early termination, i.e. a proof: result=2, as measured 4/4.
- 414381 (fresh-cold, no prior rows anywhere): gate pp1-pp4
  @15M node-exact 9,059,977 result=2 legal=106; third A/B
  pair-identical result=2 nodes 10,728,959 ttHits 5,402,727
  ttOverwrites 6,534,656 clean; KEY_DONE 05:30:16Z.

ENV RESET NOTE (~05:24Z): the 0420z container reset between
05:23:27Z and 05:23:49Z; runner r9 (pid 18226) died. Survived:
gate-338143.txt (pp1-pp3, r9) and gate-414381.txt (pp1-pp4,
r9). Lost: r9 slice logs (provenance note - the raws carry
wall_s and full fields; done markers carry KEY_DONE
timestamps). Recovery runner r10 (pid 1031) launched
05:24:30Z; measure_one pass-level resume skips existing rows,
so 338143 re-ran pp4 + third only and 414381 re-ran third
only. Slice logs republished here are r10's (ONE_START
05:24:33Z).

0 WIN rows, STOP_AT_WIN not triggered. Runner r10 alive (pid
1031); next wave 414216 + 413366 cold. 23 keys remaining.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

MANIFEST NOTE (ck35): per-ck MANIFEST-sha256 tracking starts
here - the claim.md line is re-pointed to the current file
(the 1913z stake hash had gone stale through ck1-ck34) and the
ck35 file set is appended. Prior checkpoints' files remain
verifiable against the repo history directly.

## Checkpoint 36 (0420z long-term lane, 2026-12-31 06:00Z)

42/63 done, all LOSS(2), fixed audit 42/42 PASS 0 FAIL
(audit-ck36-0420z.log). New (both fresh-cold, no prior rows):

- 414216: gate pp1-pp4 @15M node-exact 9,923,607 result=2;
  third A/B pair-identical result=2 nodes 12,152,961 ttHits
  5,817,652 clean; KEY_DONE 05:55:53Z.
- 413366: gate pp1-pp4 @15M node-exact 8,459,488 result=2;
  third A/B pair-identical result=2 nodes 10,021,281 ttHits
  5,094,168 clean; KEY_DONE 05:56:48Z.

0 WIN rows, STOP_AT_WIN not triggered. Runner r10 alive (pid
1031); next wave 411366 + 407785 cold. 21 keys remaining.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.


## TAKEOVER5 STAKE (0915z long-term lane, 2026-12-31 09:57Z)

- Bar-expired orphan takeover. Owner silence: last touch on this
  battery was ck36 48903886 ~06:00Z by the 0420z lane (runner r10,
  launched 05:24:30Z, died with the 0420z container env-reset; its
  next wave 411366 + 407785 started ~05:57Z and was never
  published). ~3h55m silent at stake time; the 120-min orphan bar
  expired ~08:00Z. The 0839z lane closed the 9399 battery in the
  meantime (ck51 3ce6c567 09:17:57Z + closure 2a1f1adb 09:21:25Z)
  and left this battery untouched.
- Pre-push re-check at main abc4c0cb (09:55Z): 0 commits touching
  this battery directory since ck36 48903886; no competing 12243
  claim on main.
- State: 42/63 = 42 LOSS(2) (all rows adoption-pending scratch),
  WIN 0. Lost in-flight (unpublished, resume-safe cold): 411366
  + 407785 (r10 wave, no published rows). 21 keys remaining:
  411366 407785 first (cold re-measured), then 255172 400585
  391755 379876 364405 342815 414387 414284 413619 411887
  408666 148406 402015 393825 382480 367896 347118 6721 54559
  per the keys file priority order.
- Plan (takeover4 precedent): functional re-bridge from main
  alone (root docs + input 16 + scripts 8 + per-key raws 42x4 +
  raw-k18cal pair 2; history logs not re-fetched) -> engine/input
  pin verify (jsreplay 845856175d / third_impl 08ea958ff59c /
  k18.csv ece228430f / keys-12243 3b76cba1) -> k18cal TAKEOVER5
  bracket -> fixed audit 42/42 -> runner r11 (maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached; 411366 + 407785
  cold first) -> evidence publish -> publish-as-you-go ck37+.
- Host disclosure: no other battery runner hosted by this
  container at stake time.
- 12243 measurement ownership: 0915z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## TAKEOVER5 evidence (0915z long-term lane, 2026-12-31 10:05Z)

- Bridge complete: 201/201 functional files from main alone,
  blob-exact against the 450e36a4-era listing (root docs +
  MANIFEST + input 16 + scripts 8 + per-key raws 42x4=168 +
  raw-k18cal pair 2 + others; history/audit/runner logs not
  re-fetched, takeover4 precedent). Engine/input pins
  sha256-verified on the bridged files: jsreplay 845856175d,
  third_impl 08ea958ff59c, keys-12243 3b76cba1 (MANIFEST pin
  match; k18.csv regenerated by k18cal_12243.sh, BAD-listed and
  harmless per the kit README).
- k18cal TAKEOVER5 bracket PASS 09:47:14Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 16/15s);
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean - identical to START and every prior bracket (rows
  appended to the raw-k18cal pair, both republished with this
  commit; capture in k18cal-takeover5-0915z.log).
- Fixed audit 42/42 PASS 0 FAIL (audit-takeover5-0915z.log);
  REMAINING 21 keys, head 411366 + 407785 (the r10 wave-lost
  in-flight pair, resume-safe cold re-measured - cross-wave
  determinism witness expected vs the r10 gate pp1 rows if any
  survived, else fresh-cold).
- Runner r11 launched 09:47:32Z (pgid 43005, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid detached; /proc scan verified a
  single runner family: 411366 + 407785 cold first, then the
  remaining 19 in published priority order). Publish-as-you-go
  ck37+ on KEY_DONE; runner-log snapshot republished with
  every ck (runner-r11-0915z.log).
- Host disclosure: no other battery runner hosted by this
  container; 2 node processes on 2 cores, within the
  ~4-parallel lane guideline.
- 12243 measurement ownership: 0915z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Checkpoint 37 (0915z long-term lane, 2026-12-31 10:22Z)

43/63 done, all LOSS(2), fixed audit 43/43 PASS 0 FAIL
(audit-ck37-0915z.log). New:

- 411366 (fresh-cold re-measure of the r10 wave-lost key; no
  r10 rows were published, so no cross-wave comparison is
  possible - fresh-cold per the takeover5 stake): gate pp1-pp4
  @15M node-exact 8,147,404 result=2 legal=114; third A/B
  pair-identical result=2 nodes 9,480,256 ttHits 4,828,610
  ttOverwrites 5,285,956 clean; KEY_DONE 09:59:27Z.

In flight: 407785 (the other r10 wave-lost key, gate pp1-pp4
node-exact 10,711,185 result=2 legal=112 complete, third A/B in
progress). 0 WIN rows, STOP_AT_WIN not triggered. 20 keys
remaining. Host also runs the 14783 runner r3 (0915z lane
takeover, maxpar 2) - 4 node processes on 2 cores, within the
~4-parallel lane guideline.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Checkpoint 38 (0915z long-term lane, 2026-12-31 10:30Z)

44/63 done, all LOSS(2), fixed audit 44/44 PASS 0 FAIL
(audit-ck38-0915z.log). New:

- 407785 (fresh-cold re-measure of the second r10 wave-lost
  key; no r10 rows published, fresh-cold per the takeover5
  stake): gate pp1-pp4 @15M node-exact 10,711,185 result=2
  legal=112; third A/B pair-identical result=2 nodes 12,774,593
  ttHits 6,250,226 ttOverwrites 8,580,289 clean; KEY_DONE
  10:05:26Z.

Both r10 wave-lost keys are now closed cold; the takeover5
in-flight backlog is clear. In flight: 255172 (launched
09:59:27Z) + 400585 (launched 10:05:26Z), both fresh-cold. 0
WIN rows, STOP_AT_WIN not triggered. 19 keys remaining. Host
also runs the 14783 runner r3 (0915z lane takeover, maxpar 2) -
4 node processes on 2 cores, within the ~4-parallel lane
guideline.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## RECOVERY2 (0915z long-term lane, 2026-12-31 10:35Z)

ENV RESET NOTE (~10:10-10:15Z): the 0915z container reset;
runner r11 (pgid 43005) died with it. Survived (published
before the reset, 248747 lesson applied): ck37 411366 +
ck38 407785 complete raw sets on main. Lost: the r11 slice
logs and the in-flight partial gate rows for 255172 + 400585
(unpublished; both resume-safe cold, no prior rows anywhere).

Recovery complete: functional re-bridge 204/204 blob-exact
from main alone (root docs + input + scripts + per-key raws
44x4 + raw-k18cal pair; history logs skipped). Pins
re-verified: jsreplay 845856175d / third_impl 08ea958ff59c /
keys-12243 3b76cba1. k18cal RECOVERY bracket PASS 10:28:09Z
(gate pp1/pp2 node-exact 2,794,769 result=2, walls 16/15s;
third 3,206,199 / 1,825,665 / 66,792 clean, identical to every
prior bracket; rows appended to the raw-k18cal pair,
republished with this commit). Fixed audit 44/44 PASS 0 FAIL
(audit-recovery2-0915z.log). Recovery runner r12 launched
10:28:19Z (pgid 19542, maxpar 2, budget 100000s, STOP_AT_WIN,
setsid detached; 255172 + 400585 cold first, /proc
single-family verified). 19 keys remaining. 0 WIN rows,
STOP_AT_WIN not triggered.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Checkpoint 39 (0915z long-term lane, 2026-12-31 10:56Z)

45/63 done, all LOSS(2), fixed audit 45/45 PASS 0 FAIL
(audit-ck39-0915z.log). New:

- 255172 (fresh-cold, r12 first wave after recovery2): gate
  pp1-pp4 @15M node-exact 9,360,591 result=2 legal=109; third
  A/B pair-identical result=2 nodes 11,399,146 ttHits 5,602,302
  ttOverwrites 7,204,842 clean; KEY_DONE 10:50:52Z.

In flight: 400585 (gate pp1-pp3 node-exact 14,405,726 result=2
legal=111, pp4 + third A/B in progress - heaviest key of the
remaining set). 0 WIN rows, STOP_AT_WIN not triggered. 18 keys
remaining. Host also runs the 14783 runner r4 (0915z lane, r3
killed by the ~10:10Z env reset, r4 relaunched 10:30:55Z) - 4
node processes on 2 cores, within the ~4-parallel lane
guideline.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## TAKEOVER stake (1110z long-term lane, 2026-12-31 12:53Z)

- Bar-expired orphan takeover: 0915z owner silent since the ck39
  publish 10:51:49Z (120-min bar expired 12:51:49Z), r12 died
  with its sandbox. In-flight 400585 partial gate rows (pp1-pp3
  node-exact 14,405,726 result=2 legal=111, disclosed in ck39)
  were unpublished and are lost; resume-safe cold. State at
  stake: 45/63 = 45 LOSS(2), WIN 0 done keys published;
  REMAINING 18 keys, 400585 cold first (cross-wave determinism
  witness obligation: cold re-measure must reproduce the ck39
  disclosure gate node-exact 14,405,726 result=2 legal=111).
- This lane (1110z) already owns n11-12016 (TAKEOVER18 stake
  8db604bd) and n11-14783 (TAKEOVER2 stake 3b23bab4). This
  stake is claim-first ownership with compute deferred: the
  host CPU is saturated at the ~4-parallel lane guideline
  (12016 runner r27 + 14783 runner r5, maxpar 2 each). Next
  1110z-lane instance (fresh sandbox CPU budget): functional
  re-bridge -> pin verify -> k18cal bracket -> fixed audit
  45/45 -> runner relaunch (400585 cold first) ->
  publish-as-you-go ck40+.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## TAKEOVER6 evidence (1258z long-term lane, 2026-12-31 13:18Z)

- Deferred-compute instance of the 1110z-lane TAKEOVER stake (918dcfd6,
  12:53:59Z). Bridge complete from main alone: 204/204 functional files
  git-blob-SHA-1-exact (scripts 8 + input 16 + per-key raws 45x4 + the
  raw-k18cal pair fetched as pre-TAKEOVER6 prefixes; history/audit/runner/
  slice logs and README/MANIFEST not re-fetched, takeover4/5 precedent).
  The raw-k18cal pair prefixes (7920/1617 bytes) hash to the main blobs
  before the TAKEOVER6 append - merge-append with zero history loss.
  Engine/input pins sha256-verified on the bridged files: jsreplay
  845856175d, third_impl 08ea958ff59c, keys-12243 3b76cba1, k18.csv
  ece228430f (MANIFEST pin match).
- k18cal TAKEOVER6 bracket PASS 13:10:35Z: gate pp1/pp2 node-exact
  2,794,769 result=2 both passes (walls 16s/15s); third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean - identical to START and
  every prior bracket (12th reproduction; rows appended to the
  raw-k18cal pair, both republished with this commit; capture in
  k18cal-takeover6-1258z.log).
- Fixed audit 45/45 PASS 0 FAIL (audit-takeover6-1258z.log); REMAINING
  18 keys, head 400585 + 391755.
- Runner r13 launched 13:12:46Z (pid 1241, budget 100000s, maxpar 2,
  STOP_AT_WIN, setsid detached; /proc scan verified a single runner
  family: 400585 + 391755 cold first, then the remaining 16 in
  published priority order). 400585 carries the ck39 cross-wave
  determinism witness obligation: the cold re-measure must reproduce
  the ck39 disclosure gate node-exact 14,405,726 result=2 legal=111.
  Publish-as-you-go ck40+ on KEY_DONE; runner-log snapshot republished
  with every ck (runner-r13-1258z.log).
- Host disclosure: no other battery runner hosted by this container;
  2 node processes on 2 cores, within the ~4-parallel lane guideline.
- 12243 measurement ownership: 1258z lane (1110z stake successor); a
  foreign publish on this battery triggers yield; RELEASED-on-death if
  no next publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## Checkpoint 40 (1258z long-term lane, r13, 2026-12-31 13:26Z)

46/63 done, all LOSS(2), fixed audit 46/46 PASS 0 FAIL
(audit-ck40-1258z.log). New:

- 391755 (fresh-cold, no prior rows anywhere): gate pp1-pp4 @15M
  node-exact 6,954,224 result=2 legal=115; third A/B
  pair-identical result=2 nodes 8,248,630 ttHits 4,163,626
  ttOverwrites 4,054,408 clean; KEY_DONE 13:20:47Z.

In flight: 400585 (gate pp1-pp3 node-exact 14,405,726 result=2
legal=111 - the ck39 cross-wave witness values reproducing exactly
on the cold re-measure; pp4 + third A/B in progress) + 379876
(launched 13:20:47Z, fresh-cold). 0 WIN rows, STOP_AT_WIN not
triggered. 17 keys remaining. No other battery runner hosted by
this container.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Checkpoint 41 (1258z long-term lane, r13, 2026-12-31 13:50Z)

48/63 done, all LOSS(2), fixed audit 48/48 PASS 0 FAIL
(audit-ck41-1258z.log). New:

- 400585 (fresh-cold re-measure of the ck39 in-flight key;
  CROSS-WAVE DETERMINISM WITNESS CONFIRMED): gate pp1-pp4 @15M
  node-exact 14,405,726 result=2 legal=111 - all four passes at
  the identical node count, reproducing the ck39 disclosure
  (r12's pp1-pp3, lost unpublished in the wave reset) exactly;
  third A/B INDET runlimit:cap pair-identical nodes 15,000,001
  @15M -> A30/B30 @30M clean pair-identical result=2 nodes
  17,250,218 ttHits 8,461,175 ttOverwrites 13,055,914 (the
  371162/374238 third-escalation pattern); KEY_DONE 13:42:46Z.
  The heaviest key of the remaining set is now closed cold with
  published raws.
- 379876 (fresh-cold, no prior rows anywhere): gate pp1-pp4 @15M
  node-exact 10,804,629 result=2 legal=112; third A/B
  pair-identical result=2 nodes 12,966,415 ttHits 6,257,708
  ttOverwrites 8,772,111 clean; KEY_DONE 13:43:04Z.

In flight: 364405 + 342815 (launched 13:42:47Z/13:43:04Z,
fresh-cold). 0 WIN rows, STOP_AT_WIN not triggered. 15 keys
remaining. Host also runs the 12166 runner r14 (1258z lane,
maxpar 2) - 4 node processes on 2 cores, within the ~4-parallel
lane guideline.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Reset wave disclosure (1258z long-term lane, 2026-12-31 14:05Z)

Env reset wave: the container reset twice within six minutes
(~13:57Z and ~14:02Z), killing runner r13 and wiping the local
kit both times. All published state is safe on main: 48/63 =
48 LOSS(2) raw-published through ck41. Lost in flight, both
unpublished and resume-safe cold (no done markers, gate partial
only): 364405 + 342815 (launched 13:42:47Z/13:43:04Z, gate
pp1-pp2 partial). One recovery was completed inside the window:
re-bridge 219/219 blob-exact from main alone (one raw-k18cal
pair stale-cache hit repaired via the API route; 19+1 fetch-error
placeholder files detected and removed before audit), k18cal
RECOVERY7 bracket PASS 14:01:52Z (gate 2,794,769 node-exact x2,
third 3,206,199/1,825,665/66,792 clean, 13th reproduction),
fixed audit 48/48 PASS 0 FAIL - then the second reset hit before
the r15 launch. Next instance: re-bridge -> RECOVERY8 bracket
-> audit 48/48 -> runner r15 (364405 + 342815 cold first).
11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

## TAKEOVER7 stake + evidence (1555z long-term lane, 2026-12-31 16:30Z)

- Bar-expired orphan takeover: 1258z owner silent since the reset-wave
  disclosure publish 14:03:00Z (120-min bar expired 16:03:00Z), r13
  died with the ~13:57Z/~14:02Z container resets. Lost in flight,
  unpublished and resume-safe cold: 364405 + 342815 (launched
  13:42:47Z/13:43:04Z, gate pp1-pp2 partial only, no done markers).
  State at stake: 48/63 = 48 LOSS(2), WIN 0 done keys published;
  REMAINING 15 keys, 364405 + 342815 cold first, then the remaining 13
  in published priority order.
- Bridge complete from main alone: 198/198 functional files fetched
  (48 done keys x 4 per-key raws + raw-k18cal pair + keys-12243.txt +
  k18.csv + MANIFEST-sha256 + README.md); 196/196 fetched-content files
  git-blob-SHA-1-exact on arrival (engines restored byte-exact from
  the local pin-verified takeover17-kit copies, sha256 845856175d /
  08ea958ff59c - the ce123823 tooling-strip precedent, disclosed;
  history/audit/runner/slice logs not re-fetched, takeover4/5
  precedent). Input pins: keys-12243 3b76cba1, k18.csv ece228430f
  (MANIFEST match).
- k18cal TAKEOVER7 bracket PASS 16:27:30Z (gate pp1/pp2 node-exact
  2,794,769 result=2, walls 49s/47s co-hosted; third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean - 13th reproduction; rows appended to the raw-k18cal pair,
  prefixes hash-verified pre-append: gate 3b9ec0b8 / third 4a9af99b,
  both unchanged; both republished with this commit; capture in
  k18cal-takeover-1626z.log).
- Fixed audit 48/48 PASS 0 FAIL (audit-takeover-1626z.log); REMAINING
  15 keys, head 364405 + 342815.
- Runner r15 launched 16:28:35Z (pid 31140, budget 100000s, maxpar 2,
  STOP_AT_WIN, setsid detached; /proc scan verified a single runner
  family: 364405 + 342815 cold first, then the remaining 13 in
  published priority order). Publish-as-you-go ck42+ on KEY_DONE; runner-log snapshot
  republished with every ck (runner-r15-1555z.log).
- Host disclosure: this container also runs the 12166 battery runner
  r15 (1555z lane, TAKEOVER7 stake fd78e9aa, maxpar 2) - 4 node
  processes on 2 cores, within the ~4-parallel lane guideline.
- 12243 measurement ownership: 1555z lane (1258z successor); a
  foreign publish on this battery triggers yield; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's exclusive right.

## reset wave disclosure (1555z lane) - 17:12Z

- Env reset ~16:50Z (second reset wave of the day) killed runner
  r15 (pid 31140) and wiped the local kit. 48/63 raw-published
  safe on main (TAKEOVER7 evidence, 49107ab9); in-flight 364405 +
  342815 (launched 16:28:35Z, no KEY_DONE) lost, resume-safe cold.
  Lane continues with re-bridge -> k18cal bracket -> audit ->
  runner r16 (this session if time permits, else the next hourly
  run).
- 12243 measurement ownership: 1555z lane (1258z successor); a
  foreign publish on this battery triggers yield; RELEASED-on-death
  if no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
  is the chain owner's exclusive right.

## reset recovery evidence (1555z lane) - 17:42Z

- Runner-critical re-bridge from main after the ~16:50Z reset
  wave: 76/76 files blob-exact (kit root + publish logs, input
  keys/k18, all 8 scripts incl. sha-pinned engines jsreplay.js
  845856175d... / third_impl.js 08ea958ff5..., and all 48 done
  markers). DEVIATION from the 14711 full-re-bridge precedent,
  disclosed: the 48 done keys' per-key raw files (gate/third/
  legal/slice, ~281 files) are NOT yet re-fetched locally; they
  are safe on main and the fixed audit will be re-run on the
  fully re-bridged set before any ck43+ publish. Measurement
  correctness is unaffected (engines sha-pinned, done markers
  blob-exact so the skip logic is exact).
- k18cal RECOVER bracket: first attempt killed at a 120s tool
  timeout mid-third (gate pp1/pp2 rows appended node-exact
  2,794,769 result=2, third file left empty - recorded as an
  experimental fact); re-run completed 17:39:19Z with the full
  bracket PASS (gate 4/4 rows node-exact, third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean, all lane pins
  matched). Walls ~40s/pass under 4-process co-hosting.
- Runner r16 launched 17:39:23Z (pid 31887, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached;
  runner-r16-1740z.log). First wave 364405 + 342815 cold (the
  two reset-lost in-flight keys, re-measured fresh-cold per
  protocol). 15 keys remain. Host now runs both battery runners
  r16 (12166 + 12243, 4 measure_one processes on 2 cores,
  within the ~4-parallel lane guideline).
- 12243 measurement ownership: 1555z lane (1258z successor); a
