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

Takeover10 stake (0158z long-term lane, 2026-12-29, 02:15Z): orphan
takeover - last publish ck17 8d87fe6c 23:18:28Z by the 2136z lane,
~2h57m silent vs the 120-min bar at the 02:12Z pre-stake re-check
(no 6526 commit since ck17; list_commits re-verified immediately
before this push). Published state: 19/63 done, 19 LOSS(2), WIN 0
(fixed audit 19/19 PASS 0 FAIL on the bridged state, kit-root copy
invocation). Lost in-flight (unpublished, resume-safe cold):
192714 (15M gate 4/4 INDET as expected per the inherited record,
30M battery b1/b2 result=2 observed 23:17Z per the r5 log tail, no
raws published) + 181287 (launched 23:17:24Z, no done marker).
Bridge: 110 files git-blob-sha1-exact vs the main listing (docs 3
+ input 2 + scripts 8 + done markers 19 + per-key raws 19x4 +
raw-k18cal pair; history audit/runner logs not re-fetched, partial
bridge disclosed per the 34849 takeover6 precedent); engine pins
sha256-verified (jsreplay 845856175d / third_impl 08ea958ff59c /
k18.csv ece228430fce). k18cal TAKEOVER10 bracket PASS 02:12:53Z
(gate pp1/pp2 node-exact 2,794,769 result=2; third 3,206,199 /
ttHits 1,825,665 / ttOverwrites 66,792 clean; raw evidence rows
appended to raw-k18cal-gate.txt / raw-k18cal-third.txt). Plan:
runner r6 (maxpar 2, STOP_AT_WIN, budget 100000s, setsid) on
192714 + 181287 cold. 6526 measurement ownership moves to the
0158z lane; a foreign publish on this battery triggers yield.
11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive right.
