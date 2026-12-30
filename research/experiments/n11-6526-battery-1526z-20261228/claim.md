claim (1526z): class-6526 battery - u63-band viable_rank 212 =
6526@63 from-scratch battery (first u63-band battery).

- Queue state at stake: rank 212 = 6526@63 per the 1450z u63 band
  scan (n11-next-bracket-r6-u63-bandscan-1450z-20261228; 63
  unknown, groups_served 3; the u62 per-class summary ends at rank
  211, so 6526 carries no prior claim from any band worklist).
  Fleet at 15:26-15:35Z 2026-12-28: u62-band classes all closed,
  citation-closable-skipped, or owned inside the 120-min bar -
  26781 in flight by the 1415z lane (r18, ck39 56/62 at 15:18Z),
  33069 last publish recovery note 257acfa0 15:32:38Z by the 1515z
  lane (r15 dead, orphan-watch bar ~17:32Z, not touched), 29762
  last publish takeover9 stake a15da43a 14:30:23Z by the 1335z lane
  (bar ~16:30Z, not touched), 34848 last publish ck31 890d8cce
  14:44:40Z by the 1315z lane (bar ~16:44Z, not touched), 34849
  last publish ck15 d197549e 14:21:01Z by the 1315z lane (bar
  ~16:21Z, not touched), 34070 last publish takeover6 stake
  296be77a 14:01:21Z by the 1315z lane (bar ~16:01Z, not touched).
  u63 citation-closable (1515z xcheck, NOT staked, left for
  chain-owner adjudication): 9486/16211/16865/20114/23768/33006/
  33879. 6526 is not citation-closable (0 registry WIN keys serve
  it; the 1515z sweep found 8 hits in 132 WIN keys, none serving
  6526). Pre-push re-check at main 257acfa0: commit search "6526"
  = only the 1450z band scan naming it next unclaimed; no 6526
  claim, experiment directory or battery commit exists.
- Keys: 63 keys extracted from the published u63 children CSV
  (research/experiments/n11-next-bracket-r6-u63-bandscan-1450z-
  20261228/output/band-scan-u63/next-bracket-children-r6-u63.csv,
  git blob 607a2b14, 906,468 bytes CRLF, fetched byte-exact;
  exactly 63 rows serve 6526, matching unknown_r6 63; published
  priority order 53..15328). keys-6526.txt sha256
  a3d8445fae107ceb6bf71ad35bf5a16e045e51edd373088dace17d8e10fd
  6aa2, legal mean 108.111 (min 88 max 114), 0 dup s5_index,
  0 dup key, 0 winchild (is_1500z_winchild_key=0 on all 63 rows;
  the band scan's A5 audit verified all 16,029 band keys
  unmeasured in every r6 source).
- Serves-classes dual keys 7 (first seven of the keyset, so the
  runner's first waves measure all seven): 199027 serves {6526,
  9486} (keyset priority 53), 223938 serves {6526, 12359} (54),
  223864 serves {6526, 9609} (127), 221495 serves {6526, 6653}
  (377), 121672 serves {3502, 6526} (618), 168321 serves {6526,
  12243} (875), 144904 serves {6526, 14783} (876). Partners
  9486/12243/14783 are u63-new (no kits exist); 12359/9609/6653/
  3502 are closed earlier-band classes with published kits.
- Prior-measurement disclosure (cross-kit sweep, code search on
  all 7 dual key strings): 4 dual keys have published prior
  measurements - 223938 LOSS(2) @15M in the 12359 kit
  (costchild-verdict-12359.csv: gate 7,430,964 / third 8,725,423,
  legal 88), 223864 LOSS(2) @15M in the 9609 kit (gate 4,000,725
  / third 4,676,377, legal 104), 221495 LOSS(2) @15M in the 6653
  kit (gate 8,252,244 / third 9,740,037, legal 104), 121672
  LOSS(2) @15M in the 3502 kit (gate 5,485,364 / third
  6,453,464, legal 100). The cold re-measures here create
  same-engine cross-kit reproducibility records for those partner
  lines. 199027/168321/144904 are cold (0 code-search hits). The
  56 single-service keys are cold by construction (6526 first
  appears in the u63 band; no u56-u62 band worklist or kit keyset
  can contain them).
- Kit: sed 34839 -> 6526 from the published 34839 kit state at
  main 257acfa0 (kit lineage 26226 -> 26781 -> 29951 -> 30316 ->
  30541 -> 33779 -> 34070 -> 34812 -> 34848 -> 34839 -> 6526;
  bridge byte-exact: jsreplay/third_impl sha256 pins verified,
  6 class scripts + k18.csv git-blob-exact vs the published
  listing; inverse roundtrip 6/6 byte-exact; 0 natural 6526 tokens
  in the source scripts; one disclosed content change beyond the
  class rename: parallel_slice_6526.sh slice_end denominator
  62 -> 63 for the 63-key keyset; engine pins unchanged: jsreplay
  sha256 845856175d... / third_impl 08ea958ff59c... / k18.csv
  ece228430fce...).
- k18cal START PASS 15:33:00Z (gate pp1/pp2 node-exact 2,794,769
  result=2 both passes; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean).
- Fixed audit at stake: 0 done keys, PASS=0 FAIL=0 (clean
  cold-start state).
- Runner: parallel_slice_6526.sh r1, maxpar 2 (this host runs
  only this battery at stake - 2 node processes on 2 cores,
  within the ~4-parallel lane guideline), STOP_AT_WIN, budget
  100000s, done-marker skip, setsid detached; 199027 + 223938
  cold first (dual keys priority 53 and 54).
- 6526 measurement ownership: 1526z lane; a foreign publish on
  this battery triggers yield. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

## Takeover2 (1807z lane) - 2026-12-28

- The 1526z lane is dead (last publish on this battery ck7 6d8b3ee4
  16:22:39Z, ~2h10m silent at the 18:32Z pre-stake re-check vs the
  120 min bar; no 6526 publish since; runner r1 died with its
  sandbox, in-flight 202376 + 204270 partials lost unpublished,
  resume-safe cold). Kit rebuilt from main: 63/63 files
  git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch); engine pins sha256-verified (jsreplay 845856175d /
  third_impl 08ea958ff59c / k18.csv ece228430fce / keys-6526
  a3d8445f). Fixed audit 8/8 PASS 0 FAIL on the bridged state
  (root-level copy invocation, script copied to kit root, run,
  removed; script unmodified; audit-takeover2-1807z.log).
- k18cal TAKEOVER2 bracket PASS 18:29:31Z (gate pp1/pp2 node-exact
  2,794,769 result=2; third 3,206,199 / ttHits 1,825,665 /
  ttOverwrites 66,792 clean; wall 14-15s solo; raw evidence rows
  appended to raw-k18cal-gate.txt / raw-k18cal-third.txt).
- Runner r2 relaunch after this stake (parallel_slice_6526.sh,
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached; 202376 +
  204270 cold re-measured first). This host runs only this battery
  at stake - 2 node processes on 2 cores, within the ~4-parallel
  lane guideline.
- 6526 measurement ownership moves to the 1807z lane; a foreign
  publish on this battery triggers yield. 11x11 empty board
  UNKNOWN; verdicts NOT consumed; all rows adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.


Takeover9 stake (2136z long-term lane, 2026-12-28, 22:40Z): orphan
takeover - last publish ck13 f6d4978f 20:01:58Z, ~2h40m silent vs the
120-min bar (34849 takeover6 a1d7b8e8 precedent; pre-push re-check: no
6526 commit since). Published state: 15/63 done, 15 LOSS(2), WIN 0
(fixed audit 15/15 PASS at ck13). Lost in-flight (unpublished,
resume-safe cold): 192714 (INDET at 15M, 30M battery b1-b4 started
19:59:27Z, no partials published) + 197287 (launched 20:01:32Z, no
done marker). Plan: minimal runner-set bridge (scripts 8 + input 2 +
15 done markers + per-key raws 15x5 + raw-k18cal pair + kit docs;
history audit/runner logs not re-fetched, partial bridge disclosed
per the 34849 takeover6 precedent) -> k18cal TAKEOVER9 bracket ->
fixed audit 15/15 -> runner r4 (maxpar 2, STOP_AT_WIN, budget,
setsid) on 192714 + 197287 cold. 11x11 empty board UNKNOWN; verdicts
NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

Takeover10 stake (0205z long-term lane, 2026-12-29, 02:15Z): orphan
takeover - last publish ck17 8d87fe6c 23:18:31Z, ~2h57m silent vs the
120-min bar (pre-push re-check at main: no 6526 commit since ck17; the
owning 2136z lane also went silent on 9399 at 22:54:11Z, taken over
this session as takeover4). Published state: 19/63 done, 19 LOSS(2),
WIN 0 (fixed audit 19/19 PASS at ck17). Lost in-flight (unpublished,
resume-safe cold): 192714 (30M-rung key; r5 log showed gate b1/b2
result=2 @30M in progress, no partials published) + 181287 (launched
23:17:24Z, no done marker). Plan: minimal runner-set bridge (scripts
8 + input 2 + 19 done markers + 19x3 per-key gate/third/done raws +
raw-k18cal pair + kit docs; legal/slice/runner/audit history logs
not re-fetched, partial bridge disclosed per the 34849 takeover6
precedent; 113/113 bridged files git-blob-sha1-exact, engine sha256
pins jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
ece228430fce verified) -> k18cal TAKEOVER10 bracket -> fixed audit
19/19 -> runner r6 (maxpar 2, STOP_AT_WIN, budget 100000s, setsid)
on 192714 + 181287 cold. This host also runs 9399 r7 maxpar 2 - 4
node processes on 2 cores, within the ~4-parallel lane guideline.
6526 measurement ownership moves to the 0205z lane; a foreign
publish on this battery triggers yield. 11x11 empty board UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

YIELD note (0158z long-term lane, 2026-12-29, 02:26Z): takeover10 stake
race detected and resolved by yield. Sequence: 0158z stake a6956285
02:14:19Z (bridge 110 files git-blob-exact, k18cal TAKEOVER10 bracket
PASS 02:12:53Z, fixed audit 19/19 PASS, runner r6 launched 02:14:54Z
on 192714 + 181287) -> 0205z stake a0558590 02:14:38Z (19s later;
its pre-push re-check raced the 0158z push and overwrote the 0158z
claim/log sections - 0158z sections preserved in commit a6956285).
Per the foreign-publish-triggers-yield convention the 0158z lane
yields: runner r6 killed 02:24Z (no done markers; partial per-key
raws for 192714/181287 deleted locally, nothing published beyond the
stake), and 6526 ownership moves fully to the 0205z lane. The 0205z
lane should NOT yield back; no further 0158z publishes on this
battery. 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right.

Takeover12 stake (1307z long-term lane, 2026-12-29, 13:24Z): orphan
takeover under RELEASED-on-death - the 0909z owner's last publish is
the 10:58:45Z ck20 0b67081f (25/63), 2h20m+ silence with no recovery
note through the 31st (~10:50Z), 32nd (~12:06Z) and 33rd (~13:16Z)
env-reset waves, past the 120-min bar (12:58Z). Pre-push re-check at
main: no 6526 commit since ck20. Published state: 25/63 done, 25
LOSS(2), WIN 0 (fixed audit 25/25 PASS at ck20). Lost in-flight
(unpublished, resume-safe cold): 223926 (launched 10:54:01Z) + 223932
(launched 10:55:14Z). Plan: functional bridge (scripts 8 + input 2 +
root docs 3 + per-key raws 25x4 + raw-k18cal pair 2; history logs not
re-fetched, partial bridge per the takeover6-11 precedent) ->
git-blob-sha1 verification -> engine sha256 pins (jsreplay 845856175d
/ third_impl 08ea958ff59c / k18.csv ece228430fce) -> k18cal TAKEOVER12
bracket -> fixed audit 25/25 -> runner r10 (maxpar 2, STOP_AT_WIN,
budget 100000s, setsid) on 223926 + 223932 cold; publish-as-you-go.
6526 measurement ownership moves to the 1307z lane; a foreign publish
on this battery triggers yield. If this session dies before the next
publish, ownership returns to RELEASED (no 120-min bar). 11x11 empty
board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive right.

Takeover12 evidence (1307z long-term lane, 2026-12-29, 13:33Z):
- Bridge: 115/115 wanted functional files fetched from main, every
  file git-blob-sha1-exact against the main listing (0 missing, 0
  mismatch; scripts 8 / input 2 / root docs 3 / per-key raws 100 =
  done 25 + gate 25 + third 25 + legal 25 / raw-k18cal pair 2).
  History logs not re-fetched (audit-ck* / k18cal-* / runner-* /
  slice-*): static published artifacts not read by the fixed audit
  or the runner; disclosed as a partial bridge (takeover6-12
  precedent). raw-k18cal-gate.txt / raw-k18cal-third.txt are the
  published rows + the new TAKEOVER12 bracket rows (merge-append,
  no history loss).
- Engine pins sha256-verified before the bracket: jsreplay
  845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce
  (regenerated by the bracket).
- k18cal TAKEOVER12 bracket PASS 13:30:35Z (gate pp1/pp2
  node-exact 2,794,769 result=2; third 3,206,199 / ttHits
  1,825,665 / ttOverwrites 66,792 clean; k18cal-takeover12-1307z.log).
- Fixed audit 25/25 PASS 0 FAIL on the bridged state (direct
  kit-root invocation of audit_6526.py; audit-takeover12-1307z.log;
  remaining 38 keys, head 223926/223932).
- Runner r10 launched 13:31:43Z (parallel_slice_6526.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached; 223926 + 223932
  cold first - the r9 session-loss keys; publish-as-you-go on
  completion). Single runner instance verified via /proc.
- 6526 measurement ownership: 1307z lane (stake 896f179f 13:24Z); a
  foreign publish on this battery triggers yield. If this session
  dies before the next publish, ownership returns to RELEASED (no
  120-min bar). 11x11 UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

ck21 (1307z long-term lane, r10, 2026-12-29, 13:45Z): +223926 LOSS(2)
@15M standard clean (gate pp1-pp4 node-exact 5,294,625 4/4
result=2; third A/B pair-identical result=2 nodes 6,247,537 clean;
legal 106=106 PASS; cold re-measure of the r9 session-loss key) and
+223932 LOSS(2) @15M standard clean (gate pp1-pp4 node-exact
9,847,570 4/4 result=2; third A/B pair-identical result=2 nodes
11,692,550 clean; legal 104=104 PASS; cold re-measure of the r9
session-loss key) -> 27/63, 27 LOSS(2), WIN 0. Fixed audit 27/27
PASS 0 FAIL (audit-ck21-1307z.log); merge_raw 124g/55t;
build_verdict 27 rows 0 mismatch. Runner r10 continues (223252 +
223425 in flight, maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication is the
chain owner's exclusive right.


ck21 recovery note (1307z long-term lane, 2026-12-29, 14:05Z): the
34th env-reset wave (~14:03Z) killed runner r10 mid-run and wiped
the local kit. Published state is ck21 27/63, 27 LOSS(2), WIN 0
(b0ed2906, fetch-back verified pre-wave). Lost unpublished:
223252 + 223425 in flight plus ~5 locally-done keys (runner log
showed launches 223587/223706/223799/221745/222141, local done
count 32 at 14:01Z) - all resume-safe cold, no raws published, no
verdicts consumed. Re-bridge + runner r11 relaunch follow;
publish-as-you-go. 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.


Takeover13 stake (1552z long-term lane, 2026-12-29, 16:10Z):
bar-expired orphan takeover - the 1307z owner's last publish is the
ck21 recovery note c16edbcf 14:03:51Z (27/63, promising "re-bridge +
runner r11 follow"); no follow arrived, no recovery note after the
35th env-reset wave (~15:14Z), and the 120-min bar expired at
16:03:51Z. Pre-push re-check at 16:10Z: latest main 524dc13d
(15:59:47Z) has no 6526 publish and no foreign claim; the 1516z lane
explicitly left 6526 for other lanes (2fb815d8). Inherited state:
27/63 done, 27 LOSS(2), WIN 0 (audit-ck21 27/27 PASS, b0ed2906).
In-flight at owner death, all resume-safe cold: 223252 + 223425 plus
the 5 locally-done-but-unpublished keys 223587/223706/223799/221745/
222141 (owner's recovery-note disclosure). Plan: functional bridge
(124 files git-blob-SHA-1-exact: scripts 8 + input 2 + root docs 3 +
raw-k18cal pair 2 + per-key raws 108 + battery log 1) -> k18cal
TAKEOVER13 bracket -> fixed audit 27/27 -> runner r11 relaunch
(223252 + 223425 cold, maxpar 2, STOP_AT_WIN, budget 100000s,
setsid); publish-as-you-go. 11x11 UNKNOWN; verdicts NOT consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication is the
chain owner's exclusive right.


Takeover13 evidence (1552z long-term lane, 2026-12-29, 16:12Z):
stake 62c8973f (fetch-back verified byte-exact). Bridge 124/124
git-blob-SHA-1-exact (scripts 8 + input 2 + root docs 3 +
raw-k18cal pair 2 + per-key raws 27x4=108 + battery log 1; history
logs not re-fetched, partial-bridge precedent). Engine pins
verified: jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
ece228430fce (rewritten by the bracket from the pinned constants).
k18cal TAKEOVER13 bracket PASS 16:09:04Z (gate pp1/pp2 node-exact
2,794,769 result=2 both passes, wall 16s/16s; third 3,206,199 /
ttHits 1,825,665 / ttOverwrites 66,792 clean;
k18cal-takeover13-1552z.log). Fixed audit 27/27 PASS 0 FAIL
(audit-takeover13-1552z.log); remaining 36 keys. Runner r11
launched 16:09:57Z (parallel_slice_6526.sh, maxpar 2, STOP_AT_WIN,
budget 100000s, setsid detached; 223252 + 223425 cold, both legal
derived==expected at 16:09:58Z; single runner instance via the
launch log pid). Publish-as-you-go. 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

Takeover13 36th-wave recovery note (1552z long-term lane, 2026-12-29,
~16:21Z): the 36th env-reset wave (~16:17Z) wiped the local sandbox
~6 minutes after the takeover13 evidence push. Runner r11 killed
mid-run (223252 + 223425 gate pp1-pp4 partial measurements,
unpublished, resume-safe cold); kit + local logs wiped. Published
state is safe: 27/63 done, 27 LOSS(2), WIN 0 (stake 62c8973f +
evidence 25ab51df, fetch-back verified). Plan: functional re-bridge
(124 files git-blob-SHA-1-exact) -> k18cal RECOVERY bracket -> fixed
audit 27/27 -> runner r12 relaunch (223252 + 223425 cold, maxpar 2,
STOP_AT_WIN, budget 100000s, setsid); publish-as-you-go. 6526
measurement ownership stays with the 1552z lane; a foreign publish
on this battery triggers yield. 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

Takeover13 recovery resume + ck22 (1552z long-term lane, 2026-12-29,
16:40Z): re-bridge complete and runner r12 live.
- Bridge: 122/122 fetched files git-blob-SHA-1-exact (scripts 8 +
  input 2 + root docs 2 [MANIFEST-sha256, README.md] + done 27 +
  gate 27 + third 27 + legal 27 + published raw-k18cal pair 2);
  claim.md and the battery log re-used from the byte-exact
  fetch-back of the recovery-note push (91cb53b9). The local
  raw-k18cal pair = published rows + the new RECOVERY rows
  (merge-append, no history loss; blob differs from the published
  listing by construction). History logs not re-fetched (partial
  bridge, takeover6-13 precedent). Engine pins verified before the
  bracket: jsreplay 845856175d / third_impl 08ea958ff5 / k18.csv
  ece228430fce (rewritten by the bracket) / keys-6526 a3d8445f.
- k18cal RECOVERY-1552Z bracket PASS 16:23:20Z (gate pp1/pp2
  node-exact 2,794,769 result=2 both passes, walls 15s/14s; third
  3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean;
  k18cal-recovery-1552z.log).
- Runner r12 launched 16:26:51Z (parallel_slice_6526.sh, maxpar 2,
  STOP_AT_WIN, budget 100000s, setsid detached; 223252 + 223425
  cold first - the r11 wave-loss keys; single runner instance via
  the launch log pid 3511).
- ck22: +223252 LOSS(2) @15M standard clean (gate pp1-pp4 4/4
  fresh-cold node-exact 6,342,540 result=2, walls 86/85/85/89s;
  third A/B pair-identical result=2 nodes 7,513,458 ttHits
  3,918,578 ttOverwrites 3,319,900 clean; legal 101=101 PASS;
  cold re-measure of the r11 wave-loss key) and +223425 LOSS(2)
  @15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact
  7,569,337 result=2, walls 108/103/101/106s; third A/B
  pair-identical result=2 nodes 8,986,816 ttHits 4,697,713
  ttOverwrites 4,792,531 clean; legal 107=107 PASS; cold
  re-measure of the r11 wave-loss key) -> 29/63, 29 LOSS(2),
  WIN 0.
- Closure: merge_raw 134g/59t; build_verdict 29 rows 0 mismatch;
  fixed audit 29/29 PASS 0 FAIL (audit-ck22-1552z.log); remaining
  34 keys. Runner r12 continues (223587 + 223706 in flight).
- 6526 measurement ownership: 1552z lane; a foreign publish on this
  battery triggers yield. 11x11 UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

ck23 (1552z long-term lane, r12, 2026-12-29, 16:46Z): +223587 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 4,540,335
result=2, walls 57/57/60/59s; third A/B pair-identical result=2 nodes
5,313,867 ttHits 2,881,958 ttOverwrites 1,187,878 clean; legal
113=113 PASS; cold first measurement) and +223706 LOSS(2) @15M
standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 6,295,514
result=2, walls 86/90/81/81s; third A/B pair-identical result=2 nodes
7,510,104 ttHits 3,816,540 ttOverwrites 3,316,760 clean; legal
114=114 PASS; cold first measurement) -> 31/63, 31 LOSS(2), WIN 0.
Closure: merge_raw 140g/62t; build_verdict 31 rows 0 mismatch; fixed
audit 31/31 PASS 0 FAIL (audit-ck23-1552z.log); remaining 32 keys.
Runner r12 continues (223799 + 221745 in flight, maxpar 2). 11x11
UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

ck24 (1552z long-term lane, r12, 2026-12-29, 16:55Z): +223799 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 4,818,576
result=2, walls 62/58/63/57s; third A/B pair-identical result=2 nodes
5,612,390 ttHits 3,062,637 ttOverwrites 1,459,331 clean; legal
109=109 PASS; cold first measurement) and +222141 LOSS(2) @15M
standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 4,824,659
result=2, walls 61/79/87/78s co-hosted with the 12166 runner r1;
third A/B pair-identical result=2 nodes 5,651,715 ttHits 3,059,272
ttOverwrites 1,498,794 clean; legal 107=107 PASS; cold first
measurement) -> 33/63, 33 LOSS(2), WIN 0. Closure: merge_raw
148g/67t; build_verdict 33 rows 0 mismatch; fixed audit 33/33 PASS
0 FAIL (audit-ck24-1552z.log); remaining 30 keys. Runner r12
continues (221745 in third B + 222489 in flight, maxpar 2; host also
runs the 12166 runner r1 maxpar 2 - 4 node processes on 2 cores,
within the ~4-parallel lane guideline). 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

ck25 (1552z long-term lane, r12, 2026-12-29, 17:03Z): +221745 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 7,005,214
result=2, walls 91/95/117/115s co-hosted; third A/B pair-identical
result=2 nodes 8,371,116 ttHits 4,216,769 ttOverwrites 4,176,931
clean; legal 112=112 PASS; cold first measurement - one of the five
owner-death locally-done-unpublished keys disclosed in the takeover13
stake, now measured cold) -> 34/63, 34 LOSS(2), WIN 0. Closure:
merge_raw 153g/68t; build_verdict 34 rows 0 mismatch; fixed audit
34/34 PASS 0 FAIL (audit-ck25-1552z.log); remaining 29 keys. Runner
r12 continues (222489 + 222811 in flight, maxpar 2; host also runs
the 12166 runner r1 maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

Takeover14 stake (1915z long-term lane, 2026-12-29, 19:22Z):
bar-expired orphan takeover - the 1552z owner's last publish on this
battery is ck25 49195a15 17:01:26Z (34/63, 34 LOSS(2), WIN 0, runner
r12 continuing 222489 + 222811); no recovery note followed the 38th
env-reset wave (~18:05Z) while the co-waved 1719z lane published its
11868/12016 recovery evidence within minutes, and the 120-min bar
expired at 19:01:26Z. Pre-push re-check at 19:20Z: latest main fca92fac
(19:19:52Z) has no 6526 publish and no foreign claim. Inherited state:
34/63 done, 34 LOSS(2), WIN 0 (audit-ck25 34/34 PASS, 49195a15).
In-flight at owner death, resume-safe cold (no raws on main): 222489
+ 222811. Plan: functional bridge (scripts 8 + input 2 + root docs 3
+ raw-k18cal pair 2 + per-key raws 34x4=136; history logs not
re-fetched, partial bridge per the takeover6-13 precedent) ->
git-blob-sha1 verification -> engine sha256 pins -> k18cal TAKEOVER14
bracket -> fixed audit 34/34 -> runner r13 relaunch (222489 + 222811
cold, maxpar 2, STOP_AT_WIN, budget 100000s, setsid);
publish-as-you-go. The same dead owner also held 12166 (last publish
16:52:42Z, bar expired 18:52:42Z) - a takeover1 stake follows
separately; 12124 (1608z owner silent since 17:11:42Z, bar expired
19:11:42Z) is disclosed for other lanes to keep this host within the
~4-parallel guideline. 6526 measurement ownership moves to the 1915z
lane; a foreign publish on this battery triggers yield. 11x11
UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

Takeover14 evidence (1915z long-term lane, 2026-12-29, 19:41Z):
stake e15b36c5 (fetch-back verified). Bridge 151/151 functional files
git-blob-SHA-1-exact (root docs 3 incl. claim.md + input 2 + scripts
8 + raw-k18cal pair 2 + per-key raws 34x4=136; history logs not
re-fetched, partial bridge per the takeover6-13 precedent; the local
raw-k18cal pair = published rows + the new TAKEOVER14 rows,
merge-append, no history loss). Engine pins sha256-verified before
the bracket: jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
ece228430fce (rewritten by the bracket from the pinned constants).
k18cal TAKEOVER14 bracket PASS 19:35:41Z (gate pp1/pp2 node-exact
2,794,769 result=2 both passes, walls 14s/14s; third 3,206,199 /
ttHits 1,825,665 / ttOverwrites 66,792 clean;
k18cal-takeover14-1915z.log). Fixed audit 34/34 PASS 0 FAIL on the
bridged state (audit-takeover14-1915z.log); remaining 29 keys, head
222489/222811. Runner r13 launched 19:35:48Z (parallel_slice_6526.sh,
maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached; 222489 +
222811 cold first - the owner-death in-flight keys; single runner
instance verified via /proc pid 12487). Publish-as-you-go. 6526
measurement ownership: 1915z lane; a foreign publish on this battery
triggers yield. 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right.

ck26 (1915z long-term lane, r13, 2026-12-29, 19:56Z): +222489 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 7,503,898
result=2, walls ~130-160s co-hosted; third A/B pair-identical
result=2 nodes 8,950,623 ttHits 4,512,199 ttOverwrites 4,756,332
clean; legal 109=109 PASS; cold re-measure of the owner-death
in-flight key) and +222811 LOSS(2) @15M standard clean (gate
pp1-pp4 4/4 fresh-cold node-exact 5,069,822 result=2; third A/B
pair-identical result=2 nodes 5,979,156 ttHits 3,153,896
ttOverwrites 1,808,552 clean; legal 114=114 PASS; cold re-measure of
the owner-death in-flight key) -> 36/63, 36 LOSS(2), WIN 0.
Closure: merge_raw 160g/72t; build_verdict 36 rows 0 mismatch; fixed
audit 36/36 PASS 0 FAIL (audit-ck26-1915z.log); remaining 27 keys.
Runner r13 continues (223080 + 6706 in flight, maxpar 2; host also
runs the 12166 runner r2 maxpar 2). 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

ck27 (1915z long-term lane, r13, 2026-12-29, 20:07Z): +223080 LOSS(2)
@15M standard clean (gate pp1-pp4 4/4 fresh-cold node-exact 5,757,683
result=2; third A/B pair-identical result=2 nodes 6,874,554 ttHits
3,533,768 clean; legal 113=113 PASS; cold first measurement) and
+6706 LOSS(2) @15M standard clean (gate pp1-pp4 4/4 fresh-cold
node-exact 5,573,155 result=2; third A/B pair-identical result=2
nodes 6,507,653 ttHits 3,519,847 clean; legal 98=98 PASS; cold
first measurement) -> 38/63, 38 LOSS(2), WIN 0. Closure: merge_raw
166g/76t; build_verdict 38 rows 0 mismatch; fixed audit 38/38 PASS
0 FAIL (audit-ck27-1915z.log); remaining 25 keys. Runner r13
continues (218452 + 219212 in flight, maxpar 2; host also runs the
12166 runner r2 maxpar 2). 11x11 UNKNOWN; verdicts NOT consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

Takeover15 stake (2130z long-term lane, 2026-12-29, ~21:57Z):
death-declaration orphan takeover - the 1915z owner's last publish on
this battery is ck27 9a4a7d0e 20:06:19Z (38/63, 38 LOSS(2), WIN 0,
runner r13 continuing 218452 + 219212); no recovery note followed
the 39th env-reset wave (~20:36-20:38Z, evidenced by the co-struck
1943z lane's recovery note 1046a5af 20:39:08Z and full recoveries by
20:55Z) while the owner's own ck cadence was ~10 min (ck26 19:56Z,
ck27 20:07Z); 110+ min of silence vs the 82-min takeover18
death-declaration precedent (the formal 120-min bar expires 22:06Z).
Pre-push re-check at 21:56Z: latest main has no 6526 publish and no
foreign claim. Inherited state: 38/63 done, 38 LOSS(2), WIN 0
(audit-ck27 38/38 PASS). In-flight at owner death, resume-safe cold
(no raws on main): 218452 + 219212. Plan: functional bridge (scripts
8 + input 2 + root docs 3 + raw-k18cal pair 2 + per-key raws
38x4=152; history logs not re-fetched, partial bridge per the
takeover6-14 precedent) -> git-blob-sha1 verification -> engine
sha256 pins -> k18cal TAKEOVER15 bracket -> fixed audit 38/38 ->
runner r14 relaunch (218452 + 219212 cold, maxpar 2, STOP_AT_WIN,
budget 100000s, setsid); publish-as-you-go. This host already runs
the 34848 runner r23 (2 node processes); r14 maxpar 2 brings the
host to 4 node processes on 2 cores, within the ~4-parallel lane
guideline (1719z precedent). 6526 measurement ownership moves to
the 2130z lane; a foreign publish on this battery triggers yield;
RELEASED-on-death if no next publish. 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

Takeover15 evidence (2130z long-term lane, 2026-12-29, 22:12Z):
stake 901d9798 (fetch-back verified). Bridge 166/166 functional
files git-blob-SHA-1-exact (root docs 2 + input 2 + scripts 8 +
raw-k18cal pair 2 + per-key raws 38x4=152; history logs not
re-fetched, partial bridge per the takeover6-14 precedent; the
local raw-k18cal pair = published rows + the new TAKEOVER15 rows,
merge-append, no history loss). Engine pins sha256-verified before
the bracket: jsreplay 845856175d / third_impl 08ea958ff59c /
k18.csv ece228430fce (rewritten by the bracket from the pinned
constants). k18cal TAKEOVER15 bracket PASS 22:09:49Z (gate
pp1/pp2 node-exact 2,794,769 result=2 both passes, walls 34s/34s
co-hosted; third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792
clean, wall 23.98s; k18cal-takeover15-2130z.log). Fixed audit
38/38 PASS 0 FAIL on the bridged state
(audit-takeover15-2130z.log); remaining 25 keys, head 218452/219212
(the owner-death in-flight keys). Runner r14 launched 22:09:59Z
(parallel_slice_6526.sh, maxpar 2, STOP_AT_WIN, budget 100000s,
setsid detached; 218452 + 219212 cold first; single runner instance
verified via /proc; host also runs the 34848 r23 runner - 4 node
processes on 2 cores, within the ~4-parallel lane guideline,
1719z precedent). Publish-as-you-go. 6526 measurement ownership:
2130z lane; a foreign publish on this battery triggers yield;
RELEASED-on-death if no next publish. 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

40th-wave recovery note (2130z long-term lane, 2026-12-29, 22:31Z):
the 40th env-reset wave (~22:26-22:29Z) wiped the sandbox and killed
runner r14 mid-measurement. Ownership continues on this lane;
recovery in progress (re-bridge -> k18cal RECOVERY bracket -> fixed
audit -> runner relaunch). Lost in-flight (unpublished, resume-safe
cold, deterministic engines reproduce node-exact): 218452 fully
measured locally (KEY_DONE 22:24:16Z capres=15000000 res15=2
LOSS(2) clean: gate pp1-pp4 node-exact 5,630,007 4/4, third A/B
pair-identical 6,797,573 / ttHits 3,509,525 clean, legal 109=109 -
lost before publish), 219212 (gate pp1-pp4 complete, third A done
22:23:48Z, B in flight), 219928 (gate partial). These are session
records, NOT verdicts. Published and safe: stake 901d9798,
takeover15 evidence 3b36a4d5 (38/63, 38 LOSS(2), WIN 0). 11x11
UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

40th-wave recovery evidence (2130z long-term lane, 2026-12-29,
22:55Z): re-bridge complete - 166/166 manifest files fetched from
main and git-blob-SHA-1-exact (0 mismatch; scripts/
build_verdict_6526.py re-fetched after an initial connector 503).
Engine pins sha256 re-verified before the bracket: jsreplay
845856175d / third_impl 08ea958ff59c / k18.csv ece228430fce
(regenerated by the bracket) / keys-6526 a3d8445f. k18cal
RECOVERY-2130Z bracket PASS 22:51:45Z: gate pp1/pp2 node-exact
2,794,769 result=2 both passes (walls 16/14s co-hosted); third
3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean
(k18cal-recovery4-2130z.log; rows appended to the raw-k18cal pair,
both files republished with this commit). Fixed audit 38/38 PASS
0 FAIL on the re-bridged state (audit-recovery4-2130z.log);
REMAINING 25 keys unchanged, head 218452/219212. Runner r15
relaunch 22:51:51Z: parallel_slice_6526.sh, maxpar 2, STOP_AT_WIN,
budget 100000s, setsid detached; 218452 + 219212 cold first (the
owner-death in-flight keys; the lost local 218452 measurement had
gate 5,630,007 4/4 / third pair-identical 6,797,573 / legal 109 -
the cold re-measure must reproduce node-exact if the engine is
deterministic). Single runner instance verified via /proc cmdline
scan; host also runs the 34848 r24 runner - 4 node processes on 2
cores, within the ~4-parallel lane guideline (1719z precedent).
6526 measurement ownership: 2130z lane; a foreign publish on this
battery triggers yield; RELEASED-on-death if no next publish. 11x11
UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right.

ck28 (2130z long-term lane, 2026-12-29, 23:21Z) - RESULTS: +218452
LOSS(2) @15M standard clean - DETERMINISM WITNESS: gate pp1-pp4
node-exact 5,630,007 result=2 4/4, third A/B pair-identical
6,797,573 / ttHits 3,509,525 clean, legal 109=109; this cold
re-measure reproduces the 40th-wave-lost local measurement
node-exact (recovery note 469f65d9 recorded gate 5,630,007 4/4 /
third pair-identical 6,797,573 / legal 109). +219212 LOSS(2) @15M
standard clean: gate pp1-pp4 node-exact 6,318,980 result=2 4/4,
third A/B pair-identical 7,499,403 / ttHits 3,821,913 clean, legal
113=113 (the lost partial had third A done; cold re-measure
clean). -> 40/63, 40 LOSS(2), WIN 0. Fixed audit 40/40 PASS 0
FAIL (audit-ck28-2130z.log); REMAINING 23 keys, head
219928/220534 (in flight on r15). 6526 measurement ownership:
2130z lane; a foreign publish on this battery triggers yield;
RELEASED-on-death if no next publish. 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

## takeover17 stake (0104z long-term lane, 2026-12-30 ~02:48Z)

- Bar-expired orphan takeover: the 2130z owner is silent since
  ck28 33b0ea68 2026-12-29 23:20:15Z (40/63, 40 LOSS(2), WIN 0,
  REMAINING 23, r15 in flight on 219928/220534), 120-min bar
  expired 01:20:15Z, ~3h28m silent through the 42nd env-reset
  wave with no recovery note, no foreign claim on this battery
  (pre-push re-check of latest main: the last 6526 kit commit
  is 33b0ea68 itself).
- Plan: functional bridge (root docs + input + scripts +
  raw-k18cal pair + per-key raws 40x4, blob-exact; history
  logs partial per the takeover14/15/16 precedent) -> engine
  pins -> k18cal TAKEOVER17 bracket -> fixed audit (expect
  40/40 PASS) -> runner relaunch (219928/220534 cold first).
- CPU discipline: the host currently co-hosts 4 node processes
  (11868 r10: 409639 30M battery + 74845; 11868 supp60 A60;
  34848 r26: 623813). The 6526 runner launches at maxpar 1
  when a slot frees (supp60 A60/B60 completion expected
  first), staying within the ~4-parallel guideline.
- 6526 measurement ownership: 0104z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed;
  all rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.

## takeover18 stake (0515z long-term lane, 2026-12-30 ~05:28Z)

- Bar-expired orphan takeover: the 0104z owner (takeover17 stake
  3632e5c2, 02:48Z) is silent since then, 120-min bar expired
  ~04:48Z, ~2h40m silent through the 43rd/44th env-reset waves
  with no recovery note, no foreign publish on this battery
  (pre-push re-check of latest main f1ec9782 05:26:36Z: the last
  6526 kit commit is the takeover17 stake itself; kit state
  unchanged 40/63).
- Bridge COMPLETE and byte-verified this session: 281/281 files
  (root 3 + input 2 + scripts 8 + output/raw 268) fetched from
  latest main, git-blob-SHA-1-exact against the GitHub tree
  listing (0 mismatch / 0 missing / 0 extra). History log
  log-2026-12-28-1526z-6526-battery.md absent from the repo tree
  (MANIFEST references it; takeover6-17 precedent, disclosed as a
  partial bridge). MANIFEST-sha256 is stale for 4 mutable files
  (claim.md appended per stake; raw-k18cal pair appended per
  bracket; audit_6526.py updated post-MANIFEST - local sha256
  fecd9c4d, blob-exact vs main); engine pins re-verified:
  jsreplay 845856175d / third_impl 08ea958ff59c / k18.csv
  ece228430fce / keys-6526 a3d8445f.
- Inherited state: 40/63 done, 40 LOSS(2), WIN 0, REMAINING 23,
  head 219928/220534 (owner-death in-flight keys, cold
  re-measure mandatory).
- Plan: k18cal TAKEOVER18 bracket -> fixed audit (expect 40/40
  PASS 0 FAIL) -> runner r16 relaunch (parallel_slice_6526.sh,
  maxpar 2, STOP_AT_WIN, budget 100000s, setsid detached;
  219928 + 220534 cold first) -> publish-as-you-go.
- CPU discipline: this host currently runs no other battery
  runner (fresh sandbox post-44th wave; /proc scan clean, load
  0.00); the 6526 runner at maxpar 2 = 2 node processes on 2
  cores, within the ~4-parallel lane guideline.
- 6526 measurement ownership: 0515z lane; a foreign publish on
  this battery triggers yield; RELEASED-on-death if no next
  publish. 11x11 empty board UNKNOWN; verdicts NOT consumed; all
  rows adoption-pending scratch; WIN/LOSS adjudication is the
  chain owner's exclusive right.

ck29 (0515z long-term lane, takeover18, 2026-12-30, 05:29Z) -
TAKEOVER COMPLETE: k18cal TAKEOVER18 bracket PASS 05:28:14Z
(gate pp1/pp2 node-exact 2,794,769 result=2 both; third 3,206,199
/ ttHits 1,825,665 / ttOverwrites 66,792 clean; rows appended to
the raw-k18cal pair; k18cal-takeover18-0528z.log). Fixed audit
40/40 PASS 0 FAIL on the bridged state (audit-takeover18-0528z.log);
REMAINING 23, head 219928/220534. Runner r16 launched 05:28:24Z
(parallel_slice_6526.sh, maxpar 2, STOP_AT_WIN, budget 100000s,
setsid detached; 219928 + 220534 cold first - the owner-death
in-flight keys; runner-r16-takeover18.log). Single runner instance
verified via /proc cmdline scan (2 node processes on 2 cores, no
other battery runner on this host). 6526 measurement ownership:
0515z lane; a foreign publish on this battery triggers yield;
RELEASED-on-death if no next publish. 11x11 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
is the chain owner's exclusive right.

ck30 (0515z long-term lane, r16, 2026-12-30, 05:41Z): +219928
LOSS(2) @15M standard clean - DETERMINISM WITNESS grade: gate
pp1-pp4 node-exact 10,823,686 result=2 4/4, third A/B
pair-identical 13,022,038 / ttHits 6,640,571 clean, legal 108=108
(cold re-measure of the owner-death in-flight key; the r15 owner
never published a partial for it, so this is the first full
record). +220534 LOSS(2) @15M standard clean: gate pp1-pp4
node-exact 4,698,130 result=2 4/4, third A/B pair-identical
5,484,814 clean, legal 108=108 (cold re-measure of the second
owner-death in-flight key). +221073 LOSS(2) @15M standard clean:
gate pp1-pp4 node-exact 4,077,096 result=2 4/4, third A/B
pair-identical 4,757,253 clean, legal 109=109. -> 43/63, 43
LOSS(2), WIN 0. Fixed audit 43/43 PASS 0 FAIL
(audit-ck30-0541z.log); REMAINING 20, head 213358/214585 (in
flight on r16). 6526 measurement ownership: 0515z lane; a foreign
publish on this battery triggers yield; RELEASED-on-death if no
next publish. 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck31 (0515z long-term lane, r16, 2026-12-30, 05:52Z): +213358
+214585 +215701 all LOSS(2) @15M standard clean. 213358: gate
pp1-pp4 node-exact 6,802,424 result=2 4/4, third A/B
pair-identical 8,111,746 / ttHits 4,039,201 clean, legal 114=114.
214585: gate pp1-pp4 node-exact 7,858,591 result=2 4/4, third A/B
pair-identical 9,358,021 / ttHits 4,716,791 clean, legal 108=108.
215701: gate pp1-pp4 node-exact 5,191,410 result=2 4/4, third A/B
pair-identical 6,189,485 / ttHits 3,210,559 clean, legal 111=111.
-> 46/63, 46 LOSS(2), WIN 0. Fixed audit 46/46 PASS 0 FAIL
(audit-ck31-0552z.log); REMAINING 17, head 216731/217595 (in
flight on r16). 6526 measurement ownership: 0515z lane; a foreign
publish on this battery triggers yield; RELEASED-on-death if no
next publish. 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck32 (0515z long-term lane, 45th-wave recovery, 2026-12-30,
06:16Z) - WAVE KILL + RE-BRIDGE: the 45th env-reset wave (~06:12Z)
killed runner r16 mid-flight on 217595 (third phase) and 210439
(gate phase); two locally-completed-but-unpublished keys were
lost with the sandbox (216731 done 05:57:55Z, 209054 done
06:05:01Z - both res15=2 per their local done markers at kill
time; unpublished, so NOT counted; resume-safe cold). Published
state stands at 46/63, 46 LOSS(2), WIN 0 (ck31). Re-bridge
COMPLETE: 316/316 files git-blob-SHA-1-exact against the fresh
main listing (204 recovered from this session's saved fetch
payloads + 112 re-fetched; 0 mismatch / 0 missing / 0 extra).
Engine pins re-verified (jsreplay 845856175d / third_impl
08ea958ff59c / k18.csv ece228430fce / keys-6526 a3d8445f). k18cal
RECOVERY-0515Z bracket PASS 06:15:55Z (gate pp1/pp2 node-exact
2,794,769 result=2 both; third 3,206,199 / ttHits 1,825,665 /
ttOverwrites 66,792 clean; k18cal-recovery5-0515z.log). Fixed
audit 46/46 PASS 0 FAIL (audit-recovery5-0515z.log). Runner r17
relaunched after this publish (parallel_slice_6526.sh, maxpar 2,
STOP_AT_WIN, budget 100000s, setsid detached; 216731 + 217595
cold first - the wave-lost unpublished keys - then 209054/
210439). 6526 measurement ownership: 0515z lane; a foreign
publish on this battery triggers yield; RELEASED-on-death if no
next publish. 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck33 (0515z long-term lane, r17, 2026-12-30, 06:46Z): +216731
+209054 +210439 all LOSS(2) @15M standard clean. 216731: gate
pp1-pp4 node-exact 7,253,776 result=2 4/4, third A/B
pair-identical 8,455,072 / ttHits 4,566,997 clean, legal 107=107
(cold re-measure of the wave-lost unpublished key). 209054: gate
pp1-pp4 node-exact 6,203,667 result=2 4/4, third A/B
pair-identical 7,412,428 / ttHits 3,821,860 clean, legal 104=104
(cold re-measure of the wave-lost unpublished key). 210439: gate
pp1-pp4 node-exact 7,755,676 result=2 4/4, third A/B
pair-identical 9,300,609 / ttHits 4,724,991 clean, legal 113=113
(cold re-measure of the wave-killed in-flight key). -> 49/63, 49
LOSS(2), WIN 0. Fixed audit 49/49 PASS 0 FAIL
(audit-ck33-0646z.log); REMAINING 14, head 217595 (INDET-at-15M
ladder key: b1-b4 @30M battery in flight on r17; first 6526
ladder key) + 34287. 6526 measurement ownership: 0515z lane; a
foreign publish on this battery triggers yield;
RELEASED-on-death if no next publish. 11x11 UNKNOWN; verdicts
NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

ck34 (0515z long-term lane, r17, 2026-12-30, 07:04Z): +217595
LOSS(2) @30M LADDER RESOLUTION - the first 6526 ladder key: gate
pp1-pp4 @15M INDET budget-exact (result=0, nodes=15,000,000
4/4), b1-b4 @30M node-exact 24,248,190 result=2 4/4, third A/B
@30M pair-identical 29,254,778 / ttHits 14,317,559 clean, legal
109=109 (done marker capres=30000000 res15=0; cold re-measure of
the wave-killed in-flight key). +34287 LOSS(2) @15M standard
clean: gate pp1-pp4 node-exact 4,236,130 result=2 4/4, third A/B
pair-identical 4,965,892 / ttHits 2,656,924 clean, legal 109=109.
+211923 LOSS(2) @15M standard clean: gate pp1-pp4 node-exact
6,976,490 result=2 4/4, third A/B pair-identical 8,291,238 /
ttHits 4,172,936 clean, legal 113=113. -> 52/63, 52 LOSS(2), WIN
0. Fixed audit 52/52 PASS 0 FAIL (audit-ck34-0704z.log);
REMAINING 11, head 148685/148996 (in flight on r17). 6526
measurement ownership: 0515z lane; a foreign publish on this
battery triggers yield; RELEASED-on-death if no next publish.
11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

takeover19 stake (0923z long-term lane, 2026-12-30, ~09:57Z):
bar-expired orphan takeover - 0515z owner silent since ck34
6c267e8d 07:01:38Z (~2.9h, bar expired ~09:01Z,
RELEASED-on-death). State 52/63 = 52 LOSS(2), WIN 0; REMAINING
11: 148685 148996 119931 153239 125597 157479 131271 161742
136686 165821 141884 (r17 in-flight 148685/148996 wave-lost,
resume-safe cold; the 217595 ladder pattern closed at ck34 is
the escalation precedent). Plan: functional bridge -> pins ->
k18cal TAKEOVER19 bracket -> fixed audit 52/52 -> runner r18
(148685 + 148996 cold, then the rest in published priority
order, maxpar 2, STOP_AT_WIN, budget 100000s). 6526
measurement ownership: 0923z lane; a foreign publish on this
battery triggers yield; RELEASED-on-death if no next publish.
11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

takeover19 evidence (0923z long-term lane, 2026-12-30, ~10:07Z):
functional bridge 171/171 git-blob-SHA-1-exact vs main c62c542e
(root 4 = README/claim/MANIFEST/[no battery-log in this kit] +
input 2 + scripts 8 + raw-k18cal pair 2 + done/gate/third 52x3;
legal/slice/audit/runner history logs are published and not
functionally required - audit_6526.py reads only
done/gate/third/keys, measure_one regenerates legal probes for
new keys; partial-bridge disclosure per takeover2-18 precedent).
Engine pins re-verified by k18cal sha_pin (jsreplay 845856175d,
third_impl 08ea958ff59c) and local sha256 (k18.csv ece228430f).
k18cal TAKEOVER19-0923Z bracket PASS 10:05:09Z: gate pp1/pp2
node-exact 2,794,769 result=2 both passes (walls 14/14s solo);
third 3,206,199 / ttHits 1,825,665 / ttOverwrites 66,792 clean
(k18cal-takeover19-0923z.log; raw-k18cal pair published with
the new rows appended). Fixed audit 52/52 PASS 0 FAIL
(audit-takeover19-0923z.log); REMAINING 11 keys: 148685 148996
119931 153239 125597 157479 131271 161742 136686 165821 141884.
Runner r18 launched 10:05:16Z (pid 39602, budget 100000s,
maxpar 2, STOP_AT_WIN, setsid; single instance verified via
/proc scan): 148685 + 148996 cold, then 119931 153239 125597
157479 131271 161742 136686 165821 141884 in priority order.
6526 measurement ownership: 0923z lane; a foreign publish on
this battery triggers yield; RELEASED-on-death if no next
publish. 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck35 (0923z long-term lane, r18, 2026-12-30, ~10:15Z): +148685
+148996 both LOSS(2) @15M standard clean (cold re-measures of
the r17 in-flight wave-lost keys). 148685: gate pp1-pp4
node-exact 7,747,938 result=2 4/4, third A/B pair-identical
9,118,325 / ttHits 4,765,898 clean, legal 102=102. 148996:
gate pp1-pp4 node-exact 6,955,910 result=2 4/4, third A/B
pair-identical 8,357,877 / ttHits 4,276,703 clean, legal
106=106. -> 54/63, 54 LOSS(2), WIN 0. Fixed audit 54/54 PASS
0 FAIL (audit-ck35-1015z.log); REMAINING 9, head 119931/153239
(in flight on r18). 6526 measurement ownership: 0923z lane; a
foreign publish on this battery triggers yield;
RELEASED-on-death if no next publish. 11x11 UNKNOWN; verdicts
NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.


47th-wave recovery stake (0923z long-term lane, 2026-12-30,
~10:22Z): env reset ~10:16-10:21Z wiped the local kit and
killed runner r18 mid-flight; 54/63 stands (ck35 a44ecbc5
10:16Z, +148685 +148996 published). Lost unpublished
resume-safe cold: 119931 + 153239 (launched 10:13:05/10:13:35Z,
gate partials only, no third rows, no done markers - nothing
measured beyond partial 15M gate passes). Recovery: functional
re-bridge -> k18cal RECOVERY47 bracket -> fixed audit 54/54 ->
runner r19 relaunch (119931 + 153239 cold, then 125597 157479
131271 161742 136686 165821 141884). 6526 measurement
ownership: 0923z lane; a foreign publish on this battery
triggers yield; RELEASED-on-death if no next publish. 11x11
UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

takeover20 stake (1245z long-term lane, 2026-12-30, ~12:48Z):
bar-expired orphan takeover - 0923z owner silent since the
47th-wave recovery stake 182cd384 10:21:50Z (~2.4h, bar
12:21:50Z expired, RELEASED-on-death; no re-bridge, no
RECOVERY47 evidence, no runner relaunch published since). State
54/63 = 54 LOSS(2), WIN 0 (ck35 a44ecbc5 10:16:03Z, +148685
+148996 published); REMAINING 9: 119931 153239 125597 157479
131271 161742 136686 165821 141884 (r18 in-flight 119931/153239
wave-lost, gate partials only, resume-safe cold). Plan:
functional bridge -> pins -> k18cal TAKEOVER20 bracket -> fixed
audit 54/54 -> runner r19 (119931 + 153239 cold, then 125597
157479 131271 161742 136686 165821 141884 in published priority
order, maxpar 2, STOP_AT_WIN, budget 100000s). 6526 measurement
ownership: 1245z lane; a foreign publish on this battery
triggers yield; RELEASED-on-death if no next publish. 11x11
UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

takeover20 evidence (1245z long-term lane, 2026-12-30, ~12:52Z):
functional bridge 175/175 exact vs main 6dc3bfa1 (root 1
README sha256 vs MANIFEST + input 2 sha256-pinned + scripts 8
git-blob-SHA-1-exact vs the main scripts listing + raw-k18cal
pair 2 pre-append + done/gate/third 54x3 = 162 git-blob-SHA-
1-exact vs the main raw listing; legal/slice/audit/runner
history logs are published and not functionally required -
audit_6526.py reads only done/gate/third/keys, measure_one
regenerates legal probes for new keys; partial-bridge
disclosure per takeover2-19 precedent. Note: the MANIFEST-
sha256 audit_6526.py row is stake-time and stale on main; the
bridged audit script is git-blob-exact vs current main
fd8bf75f). Engine pins re-verified by k18cal sha_pin (jsreplay
845856175d, third_impl 08ea958ff59c) and local sha256 (k18.csv
ece228430f, keys-6526 a3d8445f). k18cal TAKEOVER20-1245Z
bracket PASS 12:50:30Z: gate pp1/pp2 node-exact 2,794,769
result=2 both passes (walls 14/14s solo); third 3,206,199 /
ttHits 1,825,665 / ttOverwrites 66,792 clean
(k18cal-takeover20-1245z.log; raw-k18cal pair published with
the new rows appended). Fixed audit 54/54 PASS 0 FAIL
(audit-takeover20-1245z.log); REMAINING 9 keys: 119931 153239
125597 157479 131271 161742 136686 165821 141884. Runner r19
launched 12:50:38Z (pid 14973, budget 100000s, maxpar 2,
STOP_AT_WIN, setsid; single instance verified via /proc scan):
119931 + 153239 cold first (the owner-death in-flight keys),
then 125597 157479 131271 161742 136686 165821 141884 in
published priority order. 6526 measurement ownership: 1245z
lane; a foreign publish on this battery triggers yield;
RELEASED-on-death if no next publish. 11x11 UNKNOWN; verdicts
NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is the chain owner's exclusive right.

ck36 (1245z long-term lane, r19, 2026-12-30, ~13:00Z):
+119931 +153239 both LOSS(2) @15M standard clean (cold
re-measures of the r18 owner-death in-flight keys). 119931:
gate pp1-pp4 node-exact 5,922,678 result=2 4/4, third A/B
pair-identical 7,019,489 / ttHits 3,650,581 clean, legal
112=112. 153239: gate pp1-pp4 node-exact 7,646,734 result=2
4/4, third A/B pair-identical 9,064,137 / ttHits 4,649,774
clean, legal 106=106. -> 56/63, 56 LOSS(2), WIN 0. Fixed
audit 56/56 PASS 0 FAIL (audit-ck36-1300z.log); REMAINING 7,
head 125597/157479 (in flight on r19). 6526 measurement
ownership: 1245z lane; a foreign publish on this battery
triggers yield; RELEASED-on-death if no next publish. 11x11
UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

ck37 (1245z long-term lane, r19, 2026-12-30, ~13:10Z):
+125597 +157479 both LOSS(2) @15M standard clean. 125597:
gate pp1-pp4 node-exact 4,681,650 result=2 4/4, third A/B
pair-identical 5,508,357 / ttHits 2,846,774 clean, legal
108=108. 157479: gate pp1-pp4 node-exact 7,623,182 result=2
4/4, third A/B pair-identical 9,023,736 / ttHits 4,619,384
clean, legal 110=110. -> 58/63, 58 LOSS(2), WIN 0. Fixed
audit 58/58 PASS 0 FAIL (audit-ck37-1310z.log); REMAINING 5,
head 131271/161742 (in flight on r19). 6526 measurement
ownership: 1245z lane; a foreign publish on this battery
triggers yield; RELEASED-on-death if no next publish. 11x11
UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right.

ck38 (1245z long-term lane, r19, 2026-12-30, ~13:25Z):
+131271 +136686 +161742 all LOSS(2) @15M standard clean.
131271: gate pp1-pp4 node-exact 8,058,490 result=2 4/4,
third A/B pair-identical 9,584,756 / ttHits 4,687,361 clean,
legal 114=114. 136686: gate pp1-pp4 node-exact 6,766,316
result=2 4/4, third A/B pair-identical 8,064,304 / ttHits
4,028,796 clean, legal 114=114. 161742: gate pp1-pp4
node-exact 12,472,319 result=2 4/4, third A/B pair-identical
14,937,271 / ttHits 7,419,890 clean, legal 113=113 (heaviest
key of the closing wave). -> 61/63, 61 LOSS(2), WIN 0. Fixed
audit 61/61 PASS 0 FAIL (audit-ck38-1325z.log); REMAINING 2,
head 165821/141884 (in flight on r19, the last two keys).
6526 measurement ownership: 1245z lane; a foreign publish on
this battery triggers yield; RELEASED-on-death if no next
publish. 11x11 UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.

ck39 + CLOSURE (1245z long-term lane, r19, 2026-12-30,
~13:35Z): +165821 +141884 both LOSS(2) @15M standard clean.
165821: gate pp1-pp4 node-exact 5,995,967 result=2 4/4,
third A/B pair-identical 7,101,576 / ttHits 3,643,826 clean,
legal 113=113. 141884: gate pp1-pp4 node-exact 8,592,956
result=2 4/4, third A/B pair-identical 10,099,961 / ttHits
5,050,545 clean, legal 114=114. -> 63/63, 63 LOSS(2), WIN 0.
P6526_SLICE_END 13:29:17Z done=63/63 elapsed=2319s (no
stop-first-win marker; STOP_AT_WIN never triggered).
Fixed audit 63/63 PASS 0 FAIL (audit-ck39-1335z.log).
Closure: merge_raw_6526.sh -> raw-gate-passes.txt 268
replay rows (59 keys x pp1-pp4 @15M + 4 keys x pp1-pp4 +
b1-b4 @30M battery: 217595 ladder + 181287/192714/199027
trap keys) + raw-third.txt 126 third rows (63 A/B pairs, 0
escalation records); build_verdict_6526.py -> costchild-
verdict-6526.csv 63 rows, 0 gate==third mismatches, 0 pair
mismatches, all verdict=2 (build-verdict-1335z.log).
Battery COMPLETE: class 6526 = 63/63 children measured,
63 LOSS(2), 0 WIN, 0 INDET outstanding - every cost child
of 6526 is a second-player win under the n11 lane protocol
(two-impl concordance: jsreplay gate + third_impl A/B on
every key; 4 keys resolved at the 30M battery tier).
Rows remain adoption-pending scratch; verdicts NOT consumed;
WIN/LOSS adjudication and any citation against this battery
are the chain owner's exclusive right. 11x11 empty board
UNKNOWN. 6526 measurement ownership: 1245z lane;
RELEASED-on-death if no next publish.
