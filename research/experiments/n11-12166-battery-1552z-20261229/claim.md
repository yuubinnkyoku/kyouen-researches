claim (1552z): class-12166 battery - u63-band viable_rank 220 =
12166@63 from-scratch battery.

- Queue state at stake: rank 220 = 12166@63 per the 1450z u63 band
  scan (n11-next-bracket-r6-u63-bandscan-1450z-20261228; 63 unknown,
  groups_served 3). Ranks 212-219 are all resolved: 6526 (212, this
  lane, 31/63 in flight), 8459 (213, STOP_AT_WIN terminal 4/63
  closure d39df082 by the 1550z lane 2026-12-28, WIN(1) key 304116),
  9399 (214, 1418z lane), 9486 (215, citation-closable, chain-owner
  adjudication, not staked per the 1625z fleet xcheck X6.8), 10897
  (216), 11868 (217), 12016 (218), 12124 (219, 1608z lane). 12166
  is not citation-closable (not in the 1515z citation list
  9486/16211/16865/20114/23768/33006/33879). Pre-push re-check at
  main ~16:52Z: no 12166 claim, experiment directory or battery
  commit exists (code search "12166" - only band-scan CSVs,
  dual-partner sweeps and fleet-xcheck inputs name it as an
  unstaked queue class).
- Keys: 63 keys extracted from the published u63 children CSV
  (git blob 607a2b14, 906,468 bytes CRLF, fetched byte-exact - the
  sandbox write normalized CRLF to LF, restored by deterministic
  LF->CRLF, git blob SHA re-verified 607a2b14 after restoration;
  exactly 63 rows serve 12166, matching unknown_r6 63; published
  priority order 122..14715). keys-12166.txt sha256
  b10d177c1d2d5b32501ad9dc7cb09358589282614fc997a83664d8fc843eb9ba,
  legal mean 110.397 (min 96 max 115), 0 dup s5_index, 0 dup key,
  0 winchild (is_1500z_winchild_key=0 on all 63 rows).
- Serves-classes dual keys 7 (first seven of the keyset, so the
  runner's first waves measure all seven): 349728 serves {12166,
  14711} (keyset priority 122), 168121 serves {6439, 12166} (185),
  273873 serves {9399, 12166} (186), 413907 serves {12166, 12741}
  (189), 350838 serves {10056, 12166} (192), 252869 serves {7118,
  12166} (392), 145950 serves {3984, 12166} (632). Partner 14711 is
  u63-new (rank 226, no kit); 9399 is an active u63 battery (1418z
  lane); 6439/12741/10056/7118/3984 are closed earlier-band classes
  with published kits.
- Prior-measurement disclosure (code search on all 7 dual key
  strings): 2 dual keys have published prior measurements - 273873
  LOSS(2) @15M in the 9399 kit (gate 10,153,079 / third 12,267,593,
  legal 108, measured 16:34:20Z 2026-12-29 by the 9399 runner) and
  413907 LOSS(2) @15M in the 12741 kit (gate 8,618,186 / third
  10,485,780, legal 104, 2026-12-25). The cold re-measures here
  create same-engine cross-kit reproducibility records for those
  partner lines. 349728/168121/350838/252869/145950 appear only in
  partner keysets without published measurements (code search:
  keys-*.txt hits only) - cold. The 56 single-service keys are cold
  by construction (12166 first appears in the u63 band; no earlier
  band worklist or kit keyset can contain them).
- Kit: sed 6526 -> 12166 from the 1552z-lane bridged 6526 kit state
  (kit lineage 26226 -> ... -> 34848 -> 34839 -> 6526 -> 12166;
  bridge provenance: the 6526 kit was re-bridged from main this
  session, 122/122 fetched files git-blob-SHA-1-exact). Inverse
  roundtrip 8/8 byte-exact; 0 natural 12166 tokens in the source
  scripts; NO content change beyond the class rename (slice_end
  denominator stays 63 - 12166 also has 63 keys); engine pins
  unchanged: jsreplay sha256 845856175d... / third_impl
  08ea958ff5... / k18.csv ece228430fce... (rewritten by the START
  bracket from the pinned constants) / keys-12166 b10d177c...
- k18cal START bracket PASS 16:50:25Z (gate pp1/pp2 node-exact
  2,794,769 result=2 both passes, walls 51s/59s co-hosted with the
  6526 runner r12 - walls inflated, node counts unaffected; third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean; the
  120s shell timeout split the bracket between the gate passes and
  the third run - the third is the script's own command line
  appended to the same raw file, disclosed in
  k18cal-start-1552z.log).
- Fixed audit at stake: 0 done keys, PASS=0 FAIL=0 (clean
  cold-start state; audit-start-1552z.log).
- Runner: parallel_slice_12166.sh r1, maxpar 2 (this host also
  runs the 6526 runner r12 maxpar 2 - 4 node processes on 2 cores,
  within the ~4-parallel lane guideline, 2136z/0205z co-host
  precedent), STOP_AT_WIN, budget 100000s, done-marker skip, setsid
  detached; 349728 + 168121 cold first (dual keys priority 122 and
  185).
- 12166 measurement ownership: 1552z lane; a foreign publish on
  this battery triggers yield. 11x11 empty board UNKNOWN; verdicts
  NOT consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

Takeover1 stake (1915z long-term lane, 2026-12-29, 19:23Z):
bar-expired orphan takeover - the 1552z owner's last publish on this
battery is the stake evidence 17541869 16:52:42Z (runner r1 live since
16:51:56Z on 349728 + 168121 cold; 0/63 done, 0 per-key raws
published); no publish or recovery note followed through the 36th
(~16:17Z), 37th (~17:03Z) and 38th (~18:05Z) env-reset waves, and the
120-min bar expired at 18:52:42Z. Pre-push re-check at 19:22Z: latest
main e15b36c5 (the 6526 takeover14 stake) has no 12166 publish and no
foreign claim. Inherited state: 0/63 done (clean cold-start;
audit-start 0/0 at the original stake). In-flight at owner death,
resume-safe cold: 349728 + 168121 (no raws on main). Plan: functional
bridge (scripts 8 + input 2 + root docs 4 incl. the battery log +
raw-k18cal pair 2 + output/raw history 3; 0 per-key raws exist) ->
git-blob-sha1 verification -> engine sha256 pins -> k18cal TAKEOVER1
bracket -> fixed audit 0/0 -> runner r2 relaunch (349728 + 168121
cold, maxpar 2, STOP_AT_WIN, budget 100000s, setsid);
publish-as-you-go. 12166 measurement ownership moves to the 1915z
lane; a foreign publish on this battery triggers yield. 11x11
UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

Takeover1 evidence (1915z long-term lane, 2026-12-29, 19:42Z):
stake aa8fab5e (fetch-back verified). Bridge 19/19 functional files
git-blob-SHA-1-exact (root docs 4 incl. claim.md and the battery
log + input 2 + scripts 8 + output/raw 5 [audit-start /
k18cal-start history + raw-k18cal pair + runner-r1 history]; 0
per-key raws exist; the local raw-k18cal pair = published rows + the
new TAKEOVER1 rows, merge-append, no history loss). Engine pins
sha256-verified before the bracket: jsreplay 845856175d /
third_impl 08ea958ff59c / k18.csv ece228430fce (rewritten by the
bracket). k18cal TAKEOVER1 bracket PASS 19:39:41Z (gate pp1/pp2
node-exact 2,794,769 result=2 both passes, walls 42s/52s co-hosted
with the 6526 runner r13 - walls inflated, node counts unaffected;
third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean;
k18cal-takeover1-1915z.log). Fixed audit 0/0 PASS 0 FAIL on the
bridged state (audit-takeover1-1915z.log; clean cold-start). Runner
r2 launched 19:40:12Z (parallel_slice_12166.sh, maxpar 2,
STOP_AT_WIN, budget 100000s, setsid detached; 349728 + 168121 cold
first - the dual keys priority 122/185, the owner-death in-flight
keys; single runner instance verified via /proc pid 13417; this
host also runs the 6526 runner r13 maxpar 2 - 4 node processes on
2 cores, within the ~4-parallel lane guideline). Publish-as-you-go.
12166 measurement ownership: 1915z lane; a foreign publish on this
battery triggers yield. 11x11 UNKNOWN; verdicts NOT consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck1 (1915z long-term lane, r2, 2026-12-29, 20:08Z): +349728 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 9,715,371
result=2, walls ~110-130s co-hosted; third A/B pair-identical
result=2 nodes 11,899,231 ttHits 5,764,550 ttOverwrites 7,704,927
clean; legal 108=108 PASS; cold re-measure of the owner-death
in-flight dual key serving {12166, 14711}) and +168121 LOSS(2) @15M
standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 8,490,706
result=2; third A/B pair-identical result=2 nodes 10,120,332 ttHits
5,210,672 ttOverwrites 5,926,028 clean; legal 98=98 PASS; cold
re-measure of the owner-death in-flight dual key serving {6439,
12166}) -> 2/63, 2 LOSS(2), WIN 0. Closure: merge_raw 9g/4t;
build_verdict 2 rows 0 mismatch; fixed audit 2/2 PASS 0 FAIL
(audit-ck1-1915z.log); remaining 61 keys. Runner r2 continues
(273873 + 413907 in flight - both dual keys with published prior
measurements: 273873 LOSS(2) @15M gate 10,153,079 / third 12,267,593
in the active 9399 kit; 413907 LOSS(2) @15M gate 8,618,186 / third
10,485,780 in the closed 12741 kit - same-engine cross-kit
reproducibility records expected). 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

Takeover2 stake (0030z long-term lane, 2026-12-30, 00:38Z):
bar-expired orphan takeover - the 1915z owner's last publish on this
battery is ck1 9ca8c052 20:06:45Z (2/63 = 2 LOSS(2), WIN 0); the
120-min bar expired 22:06Z, 2.5h+ silent, and the same owner's 6526
battery was death-declared and taken over by the 2130z lane at
21:50:12Z (901d9798), so the host is dead, not pausing. In-flight
273873 + 413907 (r2 maxpar 2) were lost unpublished - resume-safe
cold (no per-key raws published after ck1; skip-grep frontier
clean). Pre-push re-check at main: no takeover2 claim or foreign
publish on 12166 exists (list_commits since 20:06Z shows only
6526/34848/9399/12124/12016/34070 activity). Bridge 33/33
git-blob-SHA-1-exact, engine pins sha256-verified (jsreplay
845856175d / third_impl 08ea958ff5 / keys-12166 b10d177c), k18cal
TAKEOVER2 bracket + fixed audit + runner r3 relaunch to follow as
the evidence commit. 12166 measurement ownership: 0030z lane; a
foreign publish on this battery triggers yield. 11x11 UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

Takeover2 evidence (0030z long-term lane, 2026-12-30, 00:34Z):
bridge 33/33 git-blob-SHA-1-exact (full kit re-fetch from main at
d4ea9765+, including the ck1 done-key raws). Engine pins
sha256-verified before the bracket: jsreplay 845856175d /
third_impl 08ea958ff5 / keys-12166 b10d177c / k18.csv rewritten by
the bracket from the pinned constants. k18cal TAKEOVER2 bracket
PASS 00:31:05Z (gate pp1/pp2 node-exact 2,794,769 result=2 both
passes, walls 18s/18s; third 3,206,199 / ttHits 1,825,665 /
ttOverwrites 66,792 clean; k18cal-takeover2-0030z.log;
raw-k18cal-gate/third merge-appended, no history loss). Fixed
audit 2/2 PASS 0 FAIL on the bridged done keys 349728 + 168121
(audit-takeover2-0030z.log). Runner r3 launched 00:32:01Z
(parallel_slice_12166.sh, maxpar 1 - this host also runs the
12243 runner r2 maxpar 1, 2 node processes on 2 cores, within
the ~4-parallel lane guideline; STOP_AT_WIN, budget 100000s,
setsid detached; 273873 cold first - the dual key with a
published prior in the active 9399 kit, cross-kit reproducibility
record expected). Publish-as-you-go.

ck2 (0030z long-term lane, r3, 2026-12-30, 00:47Z): +273873 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact
10,153,079 result=2, walls 157-160s; third A/B pair-identical
result=2 nodes 12,267,593 ttHits 5,920,208 ttOverwrites 8,073,289
clean; legal 108=108 PASS; cold re-measure of the owner-death
in-flight dual key serving {9399, 12166}) -> 3/63, 3 LOSS(2), WIN 0.
Fixed audit 3/3 PASS 0 FAIL (audit-ck2-0030z.log). CROSS-KIT
DETERMINISM WITNESS: gate 10,153,079 and third 12,267,593 match the
active 9399 kit's published prior (measured 16:34:20Z 2026-12-29 by
the 9399 runner, per this kit's stake disclosure) node-for-node -
same-engine cross-kit reproduction against an ACTIVE battery,
different hosts, 8h apart. In flight: 413907 (r3 maxpar 1; the
other prior-measured dual - 12741 kit prior gate 8,618,186 / third
10,485,780, comparison at ck3). 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

ck3 (0030z long-term lane, r3, 2026-12-30, 00:59Z): +413907 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 8,618,186
result=2, walls 136-139s; third A/B pair-identical result=2 nodes
10,485,780 ttHits 5,374,828 ttOverwrites 6,291,476 clean; legal
104=104 PASS; cold re-measure of the owner-death in-flight dual key
serving {12166, 12741}) -> 4/63, 4 LOSS(2), WIN 0. Fixed audit 4/4
PASS 0 FAIL (audit-ck3-0030z.log). CROSS-KIT DETERMINISM WITNESS #2:
gate 8,618,186 and third 10,485,780 match the closed 12741 kit's
published prior (2026-12-25) node-for-node - both prior-measured
duals (273873 vs 9399 active, 413907 vs 12741 closed) are now
cross-kit node-exact witnesses. In flight: 350838 (r3 maxpar 1;
dual partner 10056 keyset-only, cold). 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

ck4 (0030z long-term lane, r3, 2026-12-30, 01:09Z): +350838 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 7,312,841
result=2, walls 108-112s; third A/B pair-identical result=2 nodes
8,651,220 ttHits 4,426,204 ttOverwrites 4,456,942 clean; legal
96=96 PASS; dual key serving {10056, 12166}, partner keyset-only
cold) -> 5/63, 5 LOSS(2), WIN 0. Fixed audit 5/5 PASS 0 FAIL
(audit-ck4-0030z.log). In flight: 252869 (r3 maxpar 1; dual
partner 7118 keyset-only, cold). 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

42nd-wave recovery (0030z long-term lane, 2026-12-30, 01:31Z):
env reset ~01:15-01:20Z wiped the sandbox and killed runner r3
mid-measure (in-flight 252869 at gate pp3 - lost unpublished,
resume-safe cold; no per-key raws lost, all 5 done keys published).
Re-bridge 32/32-minimal git-blob-SHA-1-exact (scripts 8 + input 7 +
done/gate/third raws 15 + raw-k18cal pair + claim/log; slice logs,
audit logs, runner logs, legal raws and README/MANIFEST not
re-fetched - unbridged disclosure), engine pins sha256-verified
(jsreplay 845856175d / third_impl 08ea958ff5). k18cal RECOVERY
bracket PASS 01:28:25Z (gate pp1/pp2 node-exact 2,794,769 result=2
walls 15s/15s; third 3,206,199 / ttHits 1,825,665 / ttOverwrites
66,792 clean; k18cal-recovery-0030z.log; raw-k18cal merge-append).
Fixed audit 5/5 PASS 0 FAIL (audit-recovery-0030z.log). Runner r4
relaunched 01:29:12Z (maxpar 1, STOP_AT_WIN, budget 100000s,
setsid; 252869 cold first - the wave-lost key). 11x11 UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

ck5 (0030z long-term lane, r4, 2026-12-30, 01:43Z): +252869 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 6,960,567
result=2, walls 92-95s; third A/B pair-identical result=2 nodes
8,261,515 ttHits 4,170,038 ttOverwrites 4,067,321 clean; legal
106=106 PASS; cold re-measure of the 42nd-wave-lost in-flight key,
dual partner 7118 keyset-only) -> 6/63, 6 LOSS(2), WIN 0. Fixed
audit 6/6 PASS 0 FAIL (audit-ck5-0030z.log). In flight: 145950
(r4 maxpar 1; dual partner 3984 keyset-only, cold - the last of
the 7 dual keys). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck6 (0030z long-term lane, r4, 2026-12-30, 01:52Z): +145950 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 7,845,434
result=2, walls 102-105s; third A/B pair-identical result=2 nodes
9,379,319 ttHits 4,701,959 ttOverwrites 5,185,024 clean; legal
106=106 PASS; dual key serving {3984, 12166}, partner keyset-only
cold) -> 7/63, 7 LOSS(2), WIN 0. Fixed audit 7/7 PASS 0 FAIL
(audit-ck6-0030z.log). ALL 7 DUAL KEYS ARE NOW MEASURED IN THIS KIT;
dual coverage complete (349728/168121 by the 1915z owner, 273873/
413907/350838/252869/145950 by this lane - the two prior-measured
duals are cross-kit node-exact witnesses vs 9399 active and 12741
closed). In flight: 327887 (r4 maxpar 1; first single-service key
after the dual block). 11x11 UNKNOWN; verdicts NOT consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck7 (0030z long-term lane, r4, 2026-12-30, 02:01Z): +327887 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 7,365,782
result=2, walls 94-97s; third A/B pair-identical result=2 nodes
8,857,711 ttHits 4,560,266 ttOverwrites 4,663,438 clean; legal
108=108 PASS; first single-service key after the dual block) ->
8/63, 8 LOSS(2), WIN 0. Fixed audit 8/8 PASS 0 FAIL
(audit-ck7-0030z.log). In flight: 332935 (r4 maxpar 1). 11x11
UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

ck8 (0030z long-term lane, r4, 2026-12-30, 02:19Z): +332935 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 8,305,182
result=2, walls 105-106s; third A/B pair-identical result=2 nodes
10,237,517 ttHits 4,917,633 ttOverwrites 6,043,213 clean; legal
106=106 PASS) -> 9/63, 9 LOSS(2), WIN 0. Fixed audit 9/9 PASS 0 FAIL
(audit-ck8-0030z.log). In flight: 337910 (r4 maxpar 1). 11x11
UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

takeover3 stake (1153z long-term lane, 2026-12-30, 12:01Z):
bar-expired orphan takeover - the 0030z owner has been silent since
ck8 5689fc83 02:12:18Z (bar 04:12Z expired ~8h; no n11-12166 commit
since). ck8 is claim-only on main: the +332935 LOSS(2) claim (gate
8,305,182 / third 10,237,517 / legal 106) is published in claim/log
but its per-key raws and the audit-ck8 log were never pushed (owner
death between the claim push and the raws push), so the raws-backed
published state is 8/63 = 8 LOSS(2), WIN 0, plus one
claimed-but-raws-unpublished key 332935 (the 12243 ck12 precedent
applies: cold re-measure first, confirm the claim node-exact, then
publish the raws). In-flight 337910 lost unpublished, resume-safe
cold. This lane: full bridge 81/81 git-blob-SHA-1-exact (scripts 8 +
input 7 + raws 61 + claim/log/README/MANIFEST 5), engine pins
sha256-verified (jsreplay 845856175d / third_impl 08ea958ff5), fixed
audit 8/8 PASS 0 FAIL on the bridged kit; k18cal TAKEOVER3 bracket +
runner r5 relaunch (maxpar 2, STOP_AT_WIN, budget 100000s, setsid;
332935 cold first) to follow as the evidence commit. 11x11 UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

takeover3 evidence (1153z long-term lane, 2026-12-30, 12:05Z):
bridge 81/81 git-blob-SHA-1-exact (full kit: scripts 8 + input 7 +
output/raw 61 + claim/log/README/MANIFEST; expected blob SHAs
re-fetched from main and compared to locally computed git blob
SHA-1s, 0 BAD 0 MISS), engine pins sha256-verified (jsreplay
845856175d / third_impl 08ea958ff5, enforced by the bracket script),
fixed audit 8/8 PASS 0 FAIL on the bridged kit
(audit-takeover3-1153z.log; done keys 349728 168121 273873 413907
350838 252869 145950 327887, all LOSS(2) @15M). k18cal TAKEOVER3
bracket PASS 12:04:01Z (gate pp1/pp2 node-exact 2,794,769 result=2
walls 15s/15s; third 3,206,199 / ttHits 1,825,665 / ttOverwrites
66,792 clean; k18cal-takeover3-1153z.log; raw-k18cal merge-append).
Runner r5 live since 12:04:07Z (pid 6646, maxpar 2, STOP_AT_WIN,
budget 100000s, setsid; 332935 cold re-measure first - the ck8
claim-only confirmation - plus 337910 cold; /proc-verified alive).
11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive right.

ck9 (1153z long-term lane, r5, 2026-12-30, 12:15Z): +332935 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 8,305,182
result=2, walls 99-114s; third A/B pair-identical result=2 nodes
10,237,517 ttHits 4,917,633 ttOverwrites 6,043,213 clean; legal
106=106 PASS) -> 9/63, 9 LOSS(2), WIN 0. Fixed audit 9/9 PASS 0 FAIL
(audit-ck9-1153z.log). COLD RE-MEASURE CONFIRMS THE CK8 CLAIM
NODE-EXACT: gate 8,305,182 / third 10,237,517 / ttHits 4,917,633 /
ttOverwrites 6,043,213 all match the 0030z ck8 claim-only publish
(5689fc83) - the claimed-but-raws-unpublished key is now raws-backed
(12243 ck12 precedent); cross-session determinism witness (different
host, ~10h apart). In flight: 337910 (r5; trap key - pp1 @15M INDET
budget-exact nodes 15,000,000 wall 203s, 30M battery next) + 342586
(r5, cold). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right.

ck10 (1153z long-term lane, r5, 2026-12-30, 12:23Z): +342586 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 7,836,595
result=2, walls 97-105s; third A/B pair-identical result=2 nodes
9,390,686 ttHits 4,714,970 ttOverwrites 5,196,388 clean; legal
114=114 PASS) -> 10/63, 10 LOSS(2), WIN 0. Fixed audit 10/10 PASS 0
FAIL (audit-ck10-1153z.log). In flight: 337910 (r5; trap key in
30M battery, 15M gate pp1-pp4 4/4 INDET budget-exact) + 346889
(r5, cold). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right.

ck11 (1153z long-term lane, r5, 2026-12-30, 12:30Z): +346889 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 6,074,079
result=2, walls 90-101s; third A/B pair-identical result=2 nodes
7,199,435 ttHits 3,729,719 ttOverwrites 3,006,830 clean; legal
112=112 PASS) -> 11/63, 11 LOSS(2), WIN 0. Fixed audit 11/11 PASS 0
FAIL (audit-ck11-1153z.log). In flight: 337910 (r5; trap key - 30M
battery b1/b2 result=2 node-exact 16,630,595, resolving) + 395452
(r5, cold). 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right.

ck12 (1153z long-term lane, r5, 2026-12-30, 12:37Z): +337910 LOSS(2)
@30M battery (FIRST TRAP KEY OF THIS KIT: 15M gate pp1-pp4 4/4 INDET
budget-exact nodes 15,000,000 walls 191-203s -> 30M battery b1-b4 4/4
node-exact 16,630,595 result=2 walls 213-224s; third A/B @30M
pair-identical result=2 nodes 20,291,312 ttHits 9,703,214
ttOverwrites 16,097,008 clean; legal 114=114 PASS) -> 12/63,
12 LOSS(2), WIN 0. Fixed audit 12/12 PASS 0 FAIL
(audit-ck12-1153z.log). Cold re-measure of the 0030z in-flight
wave-lost key (owner death at gate pp3, resume-safe cold) - closed
cold by this lane. In flight: 395452 + 397185 (r5, cold).
11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive right.

ck13 (1153z long-term lane, r5, 2026-12-30, 12:41Z): +395452 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 9,294,964
result=2; third A/B pair-identical result=2 nodes 11,167,555 ttHits
5,500,758 ttOverwrites 6,973,251 clean; legal 111=111 PASS) ->
13/63, 13 LOSS(2), WIN 0. Fixed audit 13/13 PASS 0 FAIL
(audit-ck13-1153z.log). In flight: 397185 + 398762 (r5, cold).
11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive right.

ck14 (1153z long-term lane, r5, 2026-12-30, 12:45Z): +397185 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 7,219,135
result=2; third A/B pair-identical result=2 nodes 8,602,645 ttHits
4,337,384 ttOverwrites 4,408,384 clean; legal 114=114 PASS) ->
14/63, 14 LOSS(2), WIN 0. Fixed audit 14/14 PASS 0 FAIL
(audit-ck14-1153z.log). In flight: 398762 + 400352 (r5, cold).
11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive right.

49th-wave recovery (1153z long-term lane, 2026-12-30, 13:02Z):
env reset ~12:50Z wiped the sandbox mid-measurement (r5 in-flight
398762 at third B - gate 8,668,516 result=2 4/4 and third A
10,334,900 already measured but unpublished; 400352 at gate - both
lost unpublished, resume-safe cold). All 14 done keys were already
published (ck9-ck14, fetch-back verified before the wave).
Re-bridge 120/120 git-blob-SHA-1-exact (full kit incl. all ck9-ck14
raws), engine pins sha256-verified, fixed audit 14/14 PASS 0 FAIL
(audit-recovery49-1153z.log). k18cal RECOVERY49 bracket PASS 13:02:01Z
(gate pp1/pp2 node-exact 2,794,769 result=2 walls 15s/14s; third
3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean;
k18cal-recovery49-1153z.log; raw-k18cal merge-append). Runner r6
relaunched 13:02:05Z (pid 10692, maxpar 2, STOP_AT_WIN, budget
100000s, setsid; 398762 + 400352 cold - the wave-lost keys).
11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive right.


## takeover4 (1414z long-term lane) - STAKE (15:03Z)

- Orphan takeover: 1153z owner silent since the 49th-wave
  recovery evidence 8856aeab 13:02:37Z, bar 15:02:37Z expired;
  the 50th/51st waves (~13:36Z / ~14:02Z / ~14:44Z observed by
  parallel lanes) presumably killed r6 (relaunched 13:02:05Z,
  398762 + 400352 cold) before any key completed - no ck15
  publish in 120+ min; no 398762/400352 raws were ever
  published (resume-safe cold).
- State at stake: 14/63 done, 14 LOSS(2), WIN 0 (13 @15M
  standard clean + 1 @30M battery 337910, the kit's first trap
  key).
- Fleet at 15:03Z: 9399 takeover12 evidence cb79bb46 14:55Z (1414z
  lane, r21 on 323308+323377); 12243 ck22 d5534c90 14:48Z
  (1411z lane, r6); 12124 51st-wave recovery note eae19a47
  14:45Z (1355z lane); 12016 takeover8 stake 2a1e8ea5 13:44Z
  (1350z lane); 11868 takeover10 evidence 8ed6fbd6 13:43Z
  (1330z lane); 14425 takeover2 evidence 6dd13acf 13:39Z
  (1245z lane); 34848 50th-wave recovery note 4fd960cf 14:04Z
  (1315z lane, 62/62 measured, 623813 supp60 pending); 6526
  CLOSED 13:33Z (1245z lane).
- Plan: functional re-bridge (root docs 4 + input 8 + scripts
  8 + per-key raws 56 + raw-k18cal pair 2 = 78, history logs
  not re-fetched, takeover3 precedent), k18cal TAKEOVER4
  bracket, fixed audit, runner r7 relaunch (398762 + 400352
  cold, maxpar 2, STOP_AT_WIN, budget 100000s), evidence
  publish to follow.
- 12166 measurement ownership: 1414z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.


## takeover4 (1414z lane) - EVIDENCE (15:07Z)

- Bridge 78/78 git-blob-SHA-1-exact against the main listing
  (root docs 4 + input 8 incl. 6 in-flight gate CSVs + scripts
  8 + per-key raws 56 + raw-k18cal pair 2); history logs
  (audit-ck*/k18cal-*/runner-*/slice-*) not re-fetched: static
  published artifacts not read by the fixed audit or the
  runner; disclosed as a partial bridge (takeover3 precedent).
  Known stale rows in the kit MANIFEST-sha256 (claim/log/
  raw-k18cal updated since 1552z creation) - current-main
  blob-SHA-1 verification is authoritative, 61/61 on the
  verifiable set.
- Engine pins sha256-verified before any compute: jsreplay
  845856175d / third_impl 08ea958ff59c / keys-12166 fecc876b
  (k18.csv regenerated by the bracket).
- k18cal TAKEOVER4-1414Z bracket PASS 15:05:42Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 40/72s
  shared CPU with the 9399 r21 runner); third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean
  (k18cal-takeover4-1414z.log; rows appended to the published
  raw-k18cal files, merge-append, no history loss).
- Fixed audit 14/14 PASS 0 FAIL on the bridged state
  (audit-takeover4-1414z.log); REMAINING 49 keys, head 398762
  400352.
- Runner r7 launched 15:05:49Z (398762 + 400352 cold, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid; single instance
  /proc-verified: 1 slice + 2 measure_one).
- 12166 measurement ownership: 1414z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.


## 52nd-wave recovery (1414z lane, 15:11Z)

- Env reset ~15:08Z wiped the sandbox and killed runner r7
  (launched 15:05:49Z; 398762 + 400352 in early gate,
  unpublished, resume-safe cold; no done markers reached,
  14/63 state intact on main). Same wave observed hitting this
  lane's first kit above.
- Plan: functional re-bridge from main alone + k18cal
  RECOVERY52 bracket + fixed audit + runner r8 relaunch
  (398762 + 400352 cold). Evidence publish to follow.
- 12166 measurement ownership: 1414z lane; RELEASED-on-death if
  no next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch.


## takeover5 (0510z long-term lane) - STAKE (05:20Z)

- Orphan takeover: 1414z owner silent since the 52nd-wave
  recovery note a37b95bb 2026-12-30 15:10:36Z, bar expired
  17:10:36Z; ~12h with no publish, no recovery note and no
  398762/400352 raws ever published (resume-safe cold). The
  0339z lane census (05:02Z) listed 12166 as a bar-expired
  orphan; no lane has staked it since.
- State at stake: 14/63 done, 14 LOSS(2), WIN 0 (13 @15M
  standard clean + 1 @30M battery 337910); fixed audit on the
  re-bridged state 14/14 PASS 0 FAIL, REMAINING 49, head
  398762 + 400352.
- Fleet at 05:20Z: 9399 ck45 b3c2f344 05:06Z (0339z lane,
  52/63, r28); 12243 takeover4 stake 14044e1c 05:03Z (0420z
  lane); 14783 ck1 f74636ba 04:41Z (0420z lane, r1); 12016
  in-flight partial protection 2 6df6bcee 04:09Z (0226z lane,
  r21, 54/63); 14711 recovery2 40627656 03:43Z (0226z lane,
  r4, 5/63); 14672/6526/34848 closed + third-party xcheck ALL
  PASS.
- Bridge/bracket/audit executed before this stake publish
  (takeover15/16 precedent): functional re-bridge 78/78
  git-blob-SHA-1-exact against the current-main listing,
  engine pins 4/4 (jsreplay 845856175d / third_impl
  08ea958ff5 / keys-12166 b10d177c / k18.csv regenerated by
  the bracket), k18cal TAKEOVER5-0510Z bracket PASS 05:17Z,
  fixed audit 14/14 PASS; evidence publish to follow with the
  runner snapshot.
- Plan: runner r8 relaunch (398762 + 400352 cold, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid), publish-as-you-go.
- 12166 measurement ownership: 0510z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## takeover5 (0510z lane) - EVIDENCE (05:20Z)

- Bridge 78/78 git-blob-SHA-1-exact against the main listing
  (root docs 4 + input 8 incl. 6 dual gate CSVs + scripts 8 +
  per-key raws 56 + raw-k18cal pair 2); history logs
  (audit-ck*/k18cal-*/runner-*/slice-*) not re-fetched:
  static published artifacts not read by the fixed audit or
  the runner; disclosed as a partial bridge (takeover3/4
  precedent). Known stale rows in the kit MANIFEST-sha256
  (claim/log/raw-k18cal updated since 1552z creation) -
  current-main blob-SHA-1 verification is authoritative.
- Engine pins sha256-verified before any compute: jsreplay
  845856175d / third_impl 08ea958ff59c / keys-12166 b10d177c
  (k18.csv regenerated by the bracket from the pinned
  constants).
- k18cal TAKEOVER5-0510Z bracket PASS 05:17:08Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 16/14s);
  third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
  clean (k18cal-takeover5-0510z.log; rows appended to the
  published raw-k18cal files, merge-append, no history loss).
- Fixed audit 14/14 PASS 0 FAIL on the bridged state
  (audit-takeover5-0510z.log); REMAINING 49 keys, head 398762
  400352.
- Runner r8 launched 05:18:21Z (398762 + 400352 cold, maxpar
  2, STOP_AT_WIN, budget 100000s, setsid; slice logs
  slice-398762.log / slice-400352.log opened).
- 12166 measurement ownership: 0510z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck15 (0510z lane, r8) - 16/63 (05:34Z)

- +398762 +400352, both LOSS(2) @15M standard clean. 398762:
  gate 4/4 node-exact 8,668,516, third A/B pair-identical
  10,334,900 / ttOv 6,140,596 clean, legal 110, KEY_DONE
  05:28:22Z. 400352: gate 4/4 node-exact 8,094,691, third A/B
  pair-identical 9,660,368 / ttOv 5,466,067 clean, legal 114,
  KEY_DONE 05:27:42Z.
- Sync-loss incident + repair (disclosed): the knowledge-sync
  append-merge ate the pp3 block of gate-398762.txt between
  05:24:03Z (slice log "GATE 398762 pp3 done") and the audit
  run (the 2127z-lane gate-472347 pp3/pp4 loss precedent).
  Recovery: the deterministic pp3 pass was re-run from the
  pinned engine (identical command line to the measure_one
  gate_pass); the re-run row is node-exact 8,668,516 result=2,
  identical to pp1/pp2/pp4 - the repair doubles as a
  within-key determinism witness. Fixed audit after repair:
  16/16 PASS 0 FAIL (audit-ck15-0510z.log). Repo raws are
  authoritative; local kit raws advisory (14593/14672
  protocol).
- Battery cumulative: 16/63 = 16 LOSS(2), WIN 0, INDET-final
  0; 30M battery keys 1 (337910); third-escalation keys 0.
- Runner r8 continues (401755 + 384762 in flight since
  05:27-28Z).
- 12166 measurement ownership: 0510z lane; a foreign publish
  triggers yield. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck16 (0510z lane, r8) - 18/63 (05:47Z)

- +401755 +384762, both LOSS(2) @15M standard clean. 401755:
  gate 4/4 node-exact 10,314,904, third A/B pair-identical
  12,545,886 clean, legal 110, KEY_DONE 05:40:43Z. 384762:
  gate 4/4 node-exact 8,599,291, third A/B pair-identical
  10,291,249 clean, legal 112, KEY_DONE 05:39:42Z.
- Second sync-loss repair (same pattern as ck15, disclosed):
  knowledge-sync ate the pp3 block of gate-384762.txt
  (slice log "GATE 384762 pp3 done 05:35:09Z"); deterministic
  re-run restored it node-exact 8,599,291 = pp1/pp2/pp4.
  Fixed audit after repair: 18/18 PASS 0 FAIL
  (audit-ck16-0510z.log). Because the loss pattern recurred on
  consecutive waves, the working kit moves out of the
  knowledge-synced tree after this publish (runner relaunch
  from a non-synced path, same protocol/pins; repo stays the
  authoritative store).
- Battery cumulative: 18/63 = 18 LOSS(2), WIN 0, INDET-final
  0; 30M battery keys 1 (337910); third-escalation keys 0.
- Runner r8 continues (387143 + 389414 in flight since
  05:39-40Z).
- 12166 measurement ownership: 0510z lane; a foreign publish
  triggers yield. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck17 (0510z lane, r8->r9 migration) - 20/63 (05:51Z)

- +387143 +389414, both LOSS(2) @15M standard clean. 387143:
  gate 4/4 node-exact 7,050,125, third A/B pair-identical
  8,380,863 clean, legal 112, KEY_DONE 05:49:20Z. 389414:
  gate 4/4 node-exact 5,352,952, third A/B pair-identical
  6,299,445 clean, legal 115, KEY_DONE 05:49:06Z.
- Runner migration r8 -> r9 (disclosed): after the second
  knowledge-sync line-loss (ck16), the working kit moved out
  of the knowledge-synced tree at 05:47-48Z. r8 (pid 7278)
  was killed by process group after completing gate pp1-pp4
  and third A for both keys (slice logs: LEGAL 05:39-40Z,
  GATE pp1-pp4 05:41-46Z, THIRD A 05:47:24/37Z); the state
  was copied byte-exact to the non-synced path and r9
  (pid 9716) relaunched 05:48:18Z, resumed via skip-grep and
  ran only the missing third B passes (05:49:06/20Z). The
  A(r8)/B(r9) third pairs are pair-identical - a cross-runner
  continuity witness on top of the standard pair check. No
  measurement was re-run; no dual-driver window (r8 verified
  dead - all pgid members state Z - before r9 launch).
- Fixed audit 20/20 PASS 0 FAIL (audit-ck17-0510z.log);
  REMAINING 43, next 391488 + 393578 (in flight since
  05:49Z, r9).
- Battery cumulative: 20/63 = 20 LOSS(2), WIN 0, INDET-final
  0; 30M battery keys 1 (337910); third-escalation keys 0.
- 12166 measurement ownership: 0510z lane; a foreign publish
  triggers yield. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## ck18 (0510z lane, 2026-12-31 06:04Z) - 22/63

- +391488 LOSS(2) @15M standard clean: gate 4/4 node-exact
  10,095,730, third A/B pair-identical clean, legal 115,
  KEY_DONE 06:01:51Z. +393578 LOSS(2) @15M standard clean:
  gate 4/4 node-exact 8,743,351, third A/B pair-identical
  clean, legal 109, KEY_DONE 06:00:28Z.
- Fixed audit 22/22 PASS 0 FAIL (audit-ck18-0510z.log);
  REMAINING 41, next 370869 + 373980 (in flight, r9).
- r10 false-start disclosure (see kit log ck18 section): a
  /proc scan bug misread r9 as dead; duplicate runner r10
  (pgid 10594) lived ~10s and was killed before completing
  any pass. No raw rows from r10; slice logs NUL-stripped
  with r10 probe lines retained as evidence;
  runner-r10-0510z.log published. r9 (pid 9716) is the only
  runner family (pgid-verified).
- Battery cumulative: 22/63 = 22 LOSS(2), WIN 0, INDET-final
  0; 30M battery keys 1 (337910); third-escalation keys 0.
- 12166 measurement ownership: 0510z lane; a foreign publish
  triggers yield. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## 58th-wave recovery (0510z long-term lane, 2026-12-31 06:21Z)

- Env reset at ~06:03Z (between ck18 publish 8427390e and
  the next wave) wiped the local kit and killed runner r9
  mid-key (370869 pp2 and 373980 pp1 in flight,
  unpublished, resume-safe cold). Published state stands:
  22/63 = 22 LOSS(2), WIN 0 (ck18 fetch-back 15/15 PASS
  before the reset).
- Re-bridge from main alone: 110/110 functional files
  git-blob-SHA-1-exact (root docs 4 + input 8 + scripts 8 +
  per-key raws 88 + raw-k18cal pair 2). Engine pins
  sha256-verified (jsreplay 845856175d / third_impl
  08ea958ff59c / keys-12166 b10d177c).
- k18cal RECOVERY58 bracket PASS 06:20:28Z: gate pp1/pp2
  node-exact 2,794,769 result=2 both passes (walls 48/49s
  under 4-process contention); third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean - identical to
  TAKEOVER5 and START (rows appended to the raw-k18cal
  pair, republished with this commit).
- Fixed audit 22/22 PASS 0 FAIL (audit-recovery58-0510z.log
  - byte-identical to audit-ck18-0510z.log, same done set).
- Runner r11 launched 06:20:34Z (pid 6782, budget 100000s,
  maxpar 2, STOP_AT_WIN, setsid; /proc verified single
  family): 370869 + 373980 cold first, then the remaining
  39 in published priority order. Publish-as-you-go ck19+.
- 12166 measurement ownership stays with the 0510z lane.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck19 (0510z lane, 2026-12-31 06:40Z) - 23/63

- +370869 LOSS(2) @15M standard clean: gate 4/4 node-exact
  6,307,919, third A/B pair-identical 7,474,186 clean,
  KEY_DONE 06:35:24Z (r11 fresh-cold after the recovery).
- Fixed audit 23/23 PASS 0 FAIL (audit-ck19-0510z.log);
  REMAINING 40, next 373980 (gate in flight) + 376707.
- Battery cumulative: 23/63 = 23 LOSS(2), WIN 0, INDET-final
  0; 30M battery keys 1 (337910); third-escalation keys 0.
- 12166 measurement ownership: 0510z lane; a foreign publish
  triggers yield. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck20 (0510z lane, 2026-12-31 06:50Z) - 24/63

- +373980 LOSS(2) @15M standard clean: gate 4/4 node-exact
  11,285,275, third A/B pair-identical 13,439,959 clean,
  KEY_DONE 06:48:01Z (r11 fresh-cold after the recovery).
- Fixed audit 24/24 PASS 0 FAIL (audit-ck20-0510z.log);
  REMAINING 39, next 376707 (gate in flight) + 379630.
- Battery cumulative: 24/63 = 24 LOSS(2), WIN 0, INDET-final
  0; 30M battery keys 1 (337910); third-escalation keys 0.
- 12166 measurement ownership: 0510z lane; a foreign publish
  triggers yield. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## ck21 (0510z lane, 2026-12-31 06:56Z) - 25/63

- +376707 LOSS(2) @15M standard clean: gate 4/4 node-exact
  6,108,258, third A/B pair-identical 7,223,289 clean,
  KEY_DONE 06:49:26Z (r11).
- Fixed audit 25/25 PASS 0 FAIL (audit-ck21-0510z.log);
  REMAINING 38, next 379630 + 382237 (gate in flight).
- Battery cumulative: 25/63 = 25 LOSS(2), WIN 0, INDET-final
  0; 30M battery keys 1 (337910); third-escalation keys 0.
- 12166 measurement ownership: 0510z lane; a foreign publish
  triggers yield. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.


## takeover6 (0907z long-term lane) - STAKE (09:38Z)

- Orphan takeover: 0510z owner silent since ck21 c01c2318
  06:55:06Z, the 120-min bar expired 08:55:06Z; ~2.7h with no
  publish and no recovery note; r11 (launched 06:20:34Z) is
  presumed killed by an env-reset wave (the same waves that
  killed the 0739z-lane runners). In-flight 379630 + 382237
  lost unpublished, resume-safe cold.
- State at stake: 25/63 = 25 LOSS(2), WIN 0 (24 @15M standard
  clean + 1 @30M battery 337910); fixed audit 25/25 PASS at
  ck21 (audit-ck21-0510z.log).
- Fleet at 09:38Z: 9399 CLOSED 63/63 (2a1f1adb 09:21Z, 0839z
  lane); 12243 takeover5 staked by the 0915z lane (61242f50
  09:33Z); 12016 takeover17 by the 0739z lane (8d19216f 08:32Z,
  r23); 14711 active 0630z lane (ck10 749bafd6 08:14Z, r7,
  144692 supp60 WIN candidate in flight);
  14672/6526/34848/12124 closed + third-party xcheck ALL PASS.
- Plan: full functional bridge from main (root docs 4 + input
  8 + scripts 8 + output/raw 177 incl. all per-key raws and
  the raw-k18cal pair) -> git-blob-SHA-1 verify -> engine pins
  (jsreplay 845856175d / third_impl 08ea958ff59c / keys-12166
  b10d177c / k18.csv regenerated by the bracket) -> k18cal
  TAKEOVER6 bracket -> fixed audit 25/25 -> runner r12 relaunch
  (379630 + 382237 cold first, maxpar 2, STOP_AT_WIN, budget
  100000s, setsid) -> evidence publish -> ck22+
  publish-as-you-go.
- 12166 measurement ownership: 0907z lane; a foreign publish
  on this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.


## ck22 (0907z lane, takeover6, r12) - 27/63 (09:58Z)

- takeover6 execution (stake cb2a668a): functional bridge
  122/122 git-blob-SHA-1 exact (root docs 4 + input 8 +
  scripts 8 + per-key raws 100 + raw-k18cal pair 2; 75
  history logs skipped per the takeover4/5 disclosed
  partial-bridge precedent), 0 stubs; engine pins verified
  (jsreplay 845856175d / third_impl 08ea958ff59c /
  keys-12166 b10d177c; k18.csv regenerated by the bracket,
  ece228430f); k18cal TAKEOVER6 bracket PASS (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792); fixed audit 25/25 PASS
  at takeover (audit-takeover6-0907z.log).
- +379630 LOSS(2) @15M standard clean: gate 4/4 node-exact
  8,423,187, third A/B pair-identical 9,991,870 clean,
  KEY_DONE 09:56:52Z (r12; owner-dead in-flight, cold
  restart).
- +382237 LOSS(2) @15M standard clean: gate 4/4 node-exact
  7,193,764, third A/B pair-identical 8,684,587 clean,
  KEY_DONE 09:55:25Z (r12; owner-dead in-flight, cold
  restart).
- Fixed audit 27/27 PASS 0 FAIL (audit-ck22-0907z.log);
  REMAINING 36, r12 in flight (54335 + 353064 launched
  09:55:25Z/09:56:52Z, maxpar 2, budget 100000s).
- Battery cumulative: 27/63 = 27 LOSS(2), WIN 0,
  INDET-final 0; 30M battery keys 1 (337910);
  third-escalation keys 0.
- 12166 measurement ownership: 0907z lane; a foreign
  publish triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.


## recovery63 (0907z lane) - env-reset wave loss + r13 relaunch (10:16Z)

- Wave loss: an env-reset wave killed runner r12 at ~10:04Z
  (~17 min of runtime, after ck22). Lost in-flight:
  54335 (gate 4/4 done + third A done, unpublished) and
  353064 (gate 3/4, unpublished); both resume-safe cold.
  No done-key raws lost (ck22 0e2af32d published 09:58:46Z,
  27/63 safe on main).
- Re-bridge from main 0e2af32d: functional 132/132
  git-blob-SHA-1 exact (root 4 + input 10 + scripts 8 +
  per-key raws 108 + raw-k18cal pair 2); 80 history logs
  skipped per the disclosed partial-bridge precedent; 0
  stubs; engine pins re-verified (jsreplay 845856175d /
  third_impl 08ea958ff59c / keys-12166 b10d177c).
- Fixed audit after re-bridge: 27/27 PASS 0 FAIL
  (audit-recovery63-0907z.log).
- runner r13 relaunched 10:15:45Z (setsid detached,
  maxpar 2, STOP_AT_WIN, budget 100000s): 54335 + 353064
  cold first.
- Battery state: 27/63 = 27 LOSS(2), WIN 0; 36 keys
  remain. 12166 measurement ownership: 0907z lane; a
  foreign publish triggers yield. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.


## ck23 (0907z lane, r13) - 29/63 (10:27Z)

- +54335 LOSS(2) @15M standard clean: gate 4/4 node-exact
  8,200,995, third A/B pair-identical 9,828,721 clean,
  KEY_DONE 10:25:18Z (r13; wave-lost r12 in-flight, cold
  restart).
- +353064 LOSS(2) @15M standard clean: gate 4/4 node-exact
  8,906,909, third A/B pair-identical 10,656,260 clean,
  KEY_DONE 10:25:50Z (r13; wave-lost r12 in-flight, cold
  restart).
- Fixed audit 29/29 PASS 0 FAIL (audit-ck23-0907z.log);
  REMAINING 34, r13 in flight (356829 + 360768 launched
  10:25:18Z/10:25:50Z, maxpar 2, budget 100000s).
- Battery cumulative: 29/63 = 29 LOSS(2), WIN 0,
  INDET-final 0; 30M battery keys 1 (337910);
  third-escalation keys 0.
- 12166 measurement ownership: 0907z lane; a foreign
  publish triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.


## ck24 (0907z lane, r13) - 31/63 (10:39Z)

- +356829 LOSS(2) @15M standard clean: gate 4/4 node-exact
  6,702,901, third A/B pair-identical 8,051,995 clean,
  KEY_DONE 10:32:49Z (r13).
- +360768 LOSS(2) @15M standard clean: gate 4/4 node-exact
  10,528,382, third A/B pair-identical 12,635,884 clean,
  KEY_DONE 10:37:46Z (r13).
- Fixed audit 31/31 PASS 0 FAIL (audit-ck24-0907z.log);
  REMAINING 32, r13 in flight (364166 + 367653 launched
  10:32:49Z/10:37:46Z, maxpar 2, budget 100000s).
- Battery cumulative: 31/63 = 31 LOSS(2), WIN 0,
  INDET-final 0; 30M battery keys 1 (337910);
  third-escalation keys 0.
- 12166 measurement ownership: 0907z lane; a foreign
  publish triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.


## ck25 (0907z lane, r13) - 33/63 (10:51Z)

- +364166 LOSS(2) @15M standard clean: gate 4/4 node-exact
  8,117,809, third A/B pair-identical 9,612,060 clean,
  KEY_DONE 10:41:59Z (r13).
- +367653 LOSS(2) @15M standard clean: gate 4/4 node-exact
  10,601,394, third A/B pair-identical 12,880,668 clean,
  KEY_DONE 10:49:55Z (r13).
- Fixed audit 33/33 PASS 0 FAIL (audit-ck25-0907z.log);
  REMAINING 30, r13 in flight (413783 + 413814 launched
  10:41:59Z/10:49:55Z, maxpar 2, budget 100000s).
- Battery cumulative: 33/63 = 33 LOSS(2), WIN 0,
  INDET-final 0; 30M battery keys 1 (337910);
  third-escalation keys 0.
- 12166 measurement ownership: 0907z lane; a foreign
  publish triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's
  exclusive right.

## TAKEOVER stake (1110z long-term lane, 2026-12-31 12:53Z)

- Bar-expired orphan takeover: 0907z owner silent since the ck25
  publish 10:51:31Z (120-min bar expired 12:51:31Z), r13 died
  with its sandbox. In-flight 413783 + 413814 (launched
  10:41:59Z / 10:49:55Z, no rows published) are lost;
  resume-safe cold. State at stake: 33/63 = 33 LOSS(2), WIN 0
  done keys published; REMAINING 30 keys, 413783 + 413814 cold
  first.
- This lane (1110z) already owns n11-12016 (TAKEOVER18 stake
  8db604bd) and n11-14783 (TAKEOVER2 stake 3b23bab4). This
  stake is claim-first ownership with compute deferred: the
  host CPU is saturated at the ~4-parallel lane guideline
  (12016 runner r27 + 14783 runner r5, maxpar 2 each). Next
  1110z-lane instance (fresh sandbox CPU budget): functional
  re-bridge -> pin verify -> k18cal bracket -> fixed audit
  33/33 -> runner relaunch (413783 + 413814 cold first) ->
  publish-as-you-go ck26+.
- 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## TAKEOVER evidence (1258z long-term lane, 2026-12-31 13:29Z)

- Deferred-compute instance of the 1110z-lane TAKEOVER stake
  (727a15bb, 12:54:05Z). Bridge complete from main alone: 146/146
  functional files fetched; 144/146 git-blob-SHA-1-exact on arrival.
  The 2 engine files (jsreplay.js / third_impl.js) arrived
  line-wrapped by the fetch tooling and were restored byte-exact
  from the 12243 kit's pin-verified copies (sha256 845856175d /
  08ea958ff59c); the restored files hash to this repo's own blob
  SHAs 12eac69518c9 / 75fe206adf8f (the ce123823 tooling-strip
  precedent, disclosed). Input pins: keys-12166 b10d177c, k18.csv
  ece228430f (MANIFEST match). History/audit/runner/slice logs not
  re-fetched (takeover4/5 precedent).
- k18cal TAKEOVER bracket PASS 13:26:40Z: gate pp1/pp2 node-exact
  2,794,769 result=2 both passes (walls 70s/70s co-hosted with the
  12243 runner; node counts unchanged); third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean - 11th reproduction (rows
  appended to the raw-k18cal pair, both republished with this
  commit; capture in k18cal-takeover-1258z.log).
- Fixed audit 33/33 PASS 0 FAIL (audit-takeover-1258z.log);
  REMAINING 30 keys, head 413783 + 413814.
- Runner r14 launched 13:27:02Z (pid 2623, budget 100000s, maxpar
  2, STOP_AT_WIN, setsid detached; /proc scan verified a single
  runner family: 413783 + 413814 cold first, then the remaining 28
  in published priority order). Publish-as-you-go ck26+ on
  KEY_DONE; runner-log snapshot republished with every ck
  (runner-r14-1258z.log).
- Host disclosure: this container also runs the 12243 battery
  runner r13 (maxpar 2) - 4 node processes on 2 cores, within the
  ~4-parallel lane guideline.
- 12166 measurement ownership: 1258z lane (1110z stake successor);
  a foreign publish on this battery triggers yield;
  RELEASED-on-death if no next publish. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

## ck26 (1258z lane, r14) - 34/63 (13:56Z)

- +413783 LOSS(2) @15M standard clean (fresh-cold re-measure of
  the r13 wave-lost in-flight key): gate 4/4 node-exact 8,170,786,
  third A/B pair-identical 9,900,796 clean, KEY_DONE 13:47:29Z
  (r14).
- Fixed audit 34/34 PASS 0 FAIL (audit-ck26-1258z.log); REMAINING
  29, r14 in flight (413814 gate 4/4 complete, third A/B in
  progress; next 413849).
- Battery cumulative: 34/63 = 34 LOSS(2), WIN 0, INDET-final 0;
  30M battery keys 1 (337910); third-escalation keys 0.
- 12166 measurement ownership: 1258z lane; a foreign publish
  triggers yield. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.

## Reset wave disclosure (1258z long-term lane, 2026-12-31 14:05Z)

Env reset wave (see the 12243 kit's same-timestamp disclosure):
container resets ~13:57Z and ~14:02Z killed runner r14 and wiped
the local kit. Published state safe on main: 34/63 = 34 LOSS(2)
raw-published through ck26. Lost in flight, unpublished and
resume-safe cold: 413814 (gate pp1-pp4 complete local-only, third
A/B in progress at the reset; no rows published). Next instance:
re-bridge -> k18cal bracket -> audit 34/34 -> runner r15 (413814
cold first, then 413849+). 11x11 empty board UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

## TAKEOVER7 stake + evidence (1555z long-term lane, 2026-12-31 16:08Z)

- Bar-expired orphan takeover: 1258z owner silent since the reset-wave
  disclosure publish 14:03:09Z (120-min bar expired 16:03:09Z), r14
  died with the ~14:02Z container reset. In-flight 413814 (gate
  pp1-pp4 complete local-only, third A/B in progress at the reset; no
  rows published) is lost; resume-safe cold. State at stake: 34/63 =
  34 LOSS(2), WIN 0 done keys published; REMAINING 29 keys, 413814
  cold first, then 413849+ in published priority order.
- Bridge complete from main alone: 142/142 functional files fetched
  (34 done keys x 4 per-key raws + raw-k18cal pair + keys-12166.txt +
  k18.csv + MANIFEST-sha256 + README.md); 142/142 git-blob-SHA-1-exact
  on arrival (incl. MANIFEST eda4fef8 / README 21b3163d; engines
  restored byte-exact from the local pin-verified takeover5-kit
  copies, sha256 845856175d / 08ea958ff59c - the ce123823
  tooling-strip precedent, disclosed; history/audit/runner/slice logs
  not re-fetched, takeover4/5 precedent). Input pins: keys-12166
  b10d177c, k18.csv ece228430f (MANIFEST match).
- k18cal TAKEOVER7 bracket PASS 16:06:32Z: gate pp1/pp2 node-exact
  2,794,769 result=2 both passes (walls 16s/14s); third 3,206,199 /
  ttHits 1,825,665 / ttOverwrites 66,792 clean - 12th reproduction
  (rows appended to the raw-k18cal pair, prefixes hash-verified
  pre-append: gate 1b74b16a / third 294eadd0, both unchanged; both
  republished with this commit; capture in k18cal-takeover-1606z.log).
- Fixed audit 34/34 PASS 0 FAIL (audit-takeover-1606z.log); REMAINING
  29 keys, head 413814 + 413849.
- Runner r15 launched 16:06:54Z (pid 13397, budget 100000s, maxpar 2,
  STOP_AT_WIN, setsid detached; /proc scan verified a single runner
  family: 413814 + 413849 cold first, then the remaining 27 in
  published priority order). Publish-as-you-go ck27+ on KEY_DONE;
  runner-log snapshot republished with every ck (runner-r15-1555z.log).
- Host disclosure: this container currently runs no other battery
  runner - 2 node processes on 2 cores, within the ~4-parallel lane
  guideline (a 12243 takeover co-host may follow this lane; disclosed
  there if launched).
- 12166 measurement ownership: 1555z lane (1258z successor); a foreign
  publish on this battery triggers yield; RELEASED-on-death if no
  next publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## ck27 (1555z lane, r15) - 36/63 (16:32Z)

- +413814 LOSS(2) @15M standard clean (fresh-cold re-measure of the
  r14 wave-lost in-flight key): gate pp1-pp4 node-exact 11,718,741
  result=2 legal=107, third A/B pair-identical result=2 nodes
  12,880,809 clean, KEY_DONE 16:23:26Z (r15).
- +413849 LOSS(2) @15M standard clean (fresh-cold): gate pp1-pp4
  node-exact 10,159,564 result=2 legal=114, third A/B pair-identical
  result=2 nodes 12,110,644 clean, KEY_DONE 16:21:15Z (r15).
- Fixed audit 36/36 PASS 0 FAIL (audit-ck27-1555z.log); REMAINING 27,
  r15 in flight (413879 + 413902 launched 16:21:15Z/16:23:26Z, maxpar
  2, budget 100000s).
- Battery cumulative: 36/63 = 36 LOSS(2), WIN 0, INDET-final 0; 30M
  battery keys 1 (337910); third-escalation keys 0.
- Host disclosure: this container also runs the 12243 battery runner
  r15 (1555z lane, TAKEOVER7 stake 49107ab9, maxpar 2) - 4 node
  processes on 2 cores, within the ~4-parallel lane guideline.
- 12166 measurement ownership: 1555z lane; a foreign publish
  triggers yield. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## ck28 (1555z lane, r15) - 38/63 (16:48Z)

- +413879 LOSS(2) @15M standard clean (fresh-cold): gate pp1-pp4
  node-exact 9,271,986 result=2 legal=115, third A/B pair-identical
  result=2 nodes 11,181,593 ttHits 5,605,018 clean, KEY_DONE
  16:40:56Z (r15).
- +413902 LOSS(2) @15M standard clean (fresh-cold): gate pp1-pp4
  node-exact 7,494,106 result=2 legal=115, third A/B pair-identical
  result=2 nodes 8,906,531 ttHits 4,449,800 clean, KEY_DONE
  16:39:09Z (r15).
- Fixed audit 38/38 PASS 0 FAIL (audit-ck28-1555z.log); REMAINING 25,
  r15 in flight (413800 + 413839 launched 16:39:09Z/16:40:56Z, maxpar
  2, budget 100000s).
- Battery cumulative: 38/63 = 38 LOSS(2), WIN 0, INDET-final 0; 30M
  battery keys 1 (337910); third-escalation keys 0.
- Host disclosure: this container also runs the 12243 battery runner
  r15 (1555z lane, TAKEOVER7 stake 49107ab9, maxpar 2) - 4 node
  processes on 2 cores, within the ~4-parallel lane guideline.
- 12166 measurement ownership: 1555z lane; a foreign publish
  triggers yield. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## reset wave 2 disclosure (1555z lane) - 17:12Z

- Env reset ~16:50Z (second reset wave of the day; 14711 lane hit
  the ~14:47Z wave) killed runner r15 (pid 13397) and wiped the
  local kit. 38/63 raw-published safe on main (ck28, 75d5bfcc);
  in-flight 413800 + 413839 (launched 16:39:09Z/16:40:56Z, no
  KEY_DONE) lost, resume-safe cold. Lane continues with re-bridge
  -> k18cal bracket -> audit -> runner r16 (this session if time
  permits, else the next hourly run).
- 12166 measurement ownership: 1555z lane; a foreign publish
  triggers yield. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

## reset recovery evidence (1555z lane) - 17:23Z

- Re-bridge from main after the ~16:50Z reset wave: 288/288 files
  blob-exact (directory-listing blob SHAs vs local git blob
  SHA-1, including scripts/jsreplay.js sha256 845856175d... and
  scripts/third_impl.js sha256 08ea958ff5... - the engines are
  byte-exact via the contents tooling, no local artifacts
  needed).
- k18cal RECOVER bracket PASS 17:22:43Z: gate pp1/pp2 node-exact
  2,794,769 result=2 (raw-k18cal-gate.txt now 26 rows), third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean - all
  lane pins matched (audit-recover-1722z.log: fixed audit 38/38
  PASS 0 FAIL on the re-bridged raws).
- Runner r16 launched 17:22:48Z (pid 25524, maxpar 2, STOP_AT_WIN,
  budget 100000s, setsid detached; runner-r16-1712z.log). First
  wave 413800 + 413839 cold (the two reset-lost in-flight keys,
  re-measured fresh-cold per protocol). 25 keys remain.
- 12166 measurement ownership: 1555z lane; a foreign publish
  triggers yield. 11x11 empty board UNKNOWN; verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS
  adjudication is the chain owner's exclusive right.
