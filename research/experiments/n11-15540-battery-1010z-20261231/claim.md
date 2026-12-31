# n11-15540 battery stake claim (1015z, 1010z long-term lane)

Claim-first ownership publish for the n11-15540 battery by the 1010z
long-term lane. Queue position: u63-band viable_rank 228 = 15540@63
(1450z band scan; 1750z queue prep log
2026-12-30-1750z-n11-u63-queue-prep-227-230.md, keys staged with
sha256 pinned). Ranks 212-227 resolved at stake time (closed or owned
in flight): 6526 (212) closed 63/63 with third-party xcheck, 9399
(214) closed 63/63 = 63 LOSS(2) (0839z lane closure 2a1f1adb,
2026-12-31 09:21Z), 9486 (215) citation-closable (adjudication
route), 12166 (220) in flight (0907z lane, takeover6 + ck22 09:58Z),
12243 (221) in flight (0915z lane, takeover5, ck38 44/63 10:06Z),
14593 (224) staked by the 1619z lane, 14672 (225) closed 63/63 with
third-party xcheck (e71278cd), 14711 (226) in flight (0630z lane, r7,
12/63, WIN-candidate 144692 under supp60 ladder - chain-owner
adjudication pending, not touched by this lane), 14783 (227) in
flight (0915z lane takeover, 7/63 at ck4 e72053f2). 15540 is the
lowest-rank unclaimed u63-band class. The battery queue below 15540
(prep published by the 1750z/1758z sessions): 16081 (229); 16211
(230) leaves the battery queue (citation-closable, adjudication
route); further prepped: 17118, 20116, 23769, 28405, 29226, 29198.

Not-citation-closable verification (1750z prep note + this session's
independent re-verification, scripts/prep_15540.py, working-copy
identity by reproducing keys-14593.txt sha256 9808b511 byte-exact
from the frozen u63 children CSV, 1619z xcheck lineage): exactly 63
serving rows (matching unknown_r6 63), 0 dup s5_index, 0 dup key,
0 winchild, 0 overlap with the 1515z 132-key WIN sweep, 0 overlap
with the post-1515z WIN keys
304116/496101/383911/885619/562666/292020. The 1515z
citation-closable witnesses 528015/546106 (16211), 560171 (16865),
655216 (20114), 753379 (23768) are NOT in the 15540 keyset (0
matches, machine-checked). Keys file (s5_index key legal, priority
order) sha256
311dea26badb99f0ec99f32699281a037e4726e696178d57fb35c56795529bd4
(2,717 bytes), accepted byte-exact from the 1750z staging; legal
98..115 mean 109.508, published priority range 554..15980. A battery
is the correct route.

In-flight overlap (this session, updated to the current fleet;
kid-level against the published keys files of each in-flight
battery): 0 overlap with the 12016 (0417ff4f), 14711 (aaf73ca0),
12243 (3b76cba1), 12166 (b10d177c) and 14783 (be215c32) keysets.
No in-flight battery shares any key with 15540; no in-flight
battery can produce a WIN key serving 15540 and vice versa. 9399
left the in-flight set at stake time (closed 63/63).

Serves-classes dual keys 9 (disclosure; all verified
fresh-cold this session - no gate/third/done raws for any of the
9 kids exist anywhere on main, machine-checked via filename
search, so there is no prior measurement and no witness
obligation):

- 524576 {15540, 16211} p554 legal 106 - partner citation-closable
  (adjudication route, no battery kit); fresh-cold.
- 524460 {15540, 30390} p555 legal 108 - partner not staked;
  fresh-cold.
- 524382 {15540, 34283} p556 legal 108 - partner not staked;
  fresh-cold.
- 524279 {15540, 34917} p557 legal 98 - partner not staked;
  fresh-cold.
- 494013 {15540, 34934} p558 legal 102 - partner not staked;
  fresh-cold.
- 521752 {15540, 34897} p561 legal 108 - partner not staked;
  fresh-cold.
- 522448 {15540, 34178} p573 legal 108 - partner not staked;
  fresh-cold.
- 523078 {15540, 30081} p589 legal 108 - partner not staked;
  fresh-cold.
- 524195 {15540, 34946} p661 legal 108 - partner not staked;
  fresh-cold.

Kit lineage: sed 14783 -> 15540 from the published 14783 kit
(n11-14783-battery-0420z-20261231, itself sed 14672 lineage,
MANIFEST-sha256-pinned); the 6 class scripts (audit / build_verdict
/ k18cal / measure_one / merge_raw / parallel_slice) are
inverse-roundtrip byte-exact against the published 14783 files
(verified this session, sed 15540->14783 | cmp); engine pins
unchanged (jsreplay 845856175d / third_impl 08ea958ff5 / k18.csv
ece228430f), slice denominator stays 63.

k18cal START bracket PASS 10:15:11Z: gate pp1/pp2 node-exact
2,794,769 result=2 (walls 16/15s); third 3,206,199 / ttHits
1,825,665 / ttOverwrites 66,792 clean - identical to the fleet pins
and every prior bracket. Fixed audit at start: done-keys=0 PASS=0
FAIL=0, REMAINING 63 (audit-start-1010z.log).

Runner r1 launched 10:15:15Z (pid 1118, maxpar 2, budget 100000s,
done-marker skip, STOP_AT_WIN, setsid detached; /proc verified a
single runner family, own pgid/sid). First wave 524576 (dual p554)
+ 524460 (dual p555), both fresh-cold. Publish-as-you-go ck1+ on
KEY_DONE; runner-log snapshot republished with every ck.

15540 measurement ownership: 1010z lane; a foreign publish on this
battery triggers yield; RELEASED-on-death if no next publish.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain owner's
exclusive right.

## TAKEOVER stake (1350z long-term lane, 2026-12-31 13:58Z)

- Bar-expired orphan takeover: the 1010z owner's last publish on this
  battery is the stake commit 1e1e932e 10:18:10Z (0/63 done keys
  published; runner r1 launched 10:15:15Z). The 120-min bar expired
  12:18:10Z; 1.6h+ silent past the bar with zero KEY_DONE publishes
  under the publish-as-you-go convention (fleet keys resolve in
  minutes-to-tens-of-minutes; a live r1 would have published ck1+
  long before 12:18Z) - the 1010z sandbox is dead (the same
  generation-loss pattern the 1110z lane disclosed for 12016/14783
  at the ~12:10-12:20Z env reset). In-flight 524576 + 524460 (r1
  maxpar 2 first wave) were lost unpublished - runner-r1-1010z.log
  shows only the two LAUNCH lines, no KEY_DONE; no per-key raws exist
  on main; resume-safe cold.
- State at stake: 0/63 done keys, 0 LOSS(2), 0 WIN, REMAINING 63,
  524576 + 524460 cold first (dual keys p554/p555, both verified
  fresh-cold by the 1010z stake - no gate/third/done raws for any
  of the 9 dual kids exist anywhere on main, machine-checked by the
  1010z prep).
- Bridge complete from main alone before this stake: 19/19 kit files
  fetched git-blob-SHA-1-exact (scripts 9 + input 2 + output/raw 5 +
  README/claim/log/MANIFEST); engine/input pins sha256-verified on
  the bridged files: jsreplay 845856175d, third_impl 08ea958ff5,
  keys-15540 311dea26, k18.csv ece228430f (all MANIFEST pin match).
- Pre-push re-check at main tip c20acc45 (13:55:26Z): no takeover
  claim or foreign publish on 15540 exists (path-filtered
  list_commits shows only the 1010z stake; commit search "15540"
  total=5, nothing after 10:18:10Z; the active 1258z lane is
  publishing 12243/12166 only). k18cal TAKEOVER bracket + fixed
  audit 0/0 + runner r2 relaunch (524576 + 524460 cold first) to
  follow as the evidence commit.
- 15540 measurement ownership: 1350z lane (1010z stake successor);
  a foreign publish on this battery triggers yield;
  RELEASED-on-death if no next publish. 11x11 empty board UNKNOWN;
  verdicts NOT consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.

## TAKEOVER evidence (1350z long-term lane, 2026-12-31 14:00Z)

- Bridge 19/19 git-blob-SHA-1-exact, MANIFEST sha256 pins all match
  (disclosed in the stake). k18cal TAKEOVER bracket PASS 13:58:09Z:
  gate pp1/pp2 node-exact 2,794,769 result=2 both passes (walls
  14s/14s); third 3,206,199 / ttHits 1,825,665 / ttOverwrites
  66,792 clean - identical to the START bracket and the fleet pins
  (2nd reproduction on this battery; rows merge-appended to the
  raw-k18cal pair, both republished with this commit, zero history
  loss). Capture in k18cal-takeover-1350z.log.
- Fixed audit 0/0: done-keys=0 PASS=0 FAIL=0, REMAINING 63
  (audit-takeover-1350z.log).
- Runner r2 launched 13:58:15Z (pid 1134, budget 100000s, maxpar 2,
  STOP_AT_WIN, setsid detached; /proc scan verified a single runner
  family, own pgid/sid: 524576 + 524460 cold first, then the
  remaining 61 in published priority order). Publish-as-you-go ck1+
  on KEY_DONE; runner-log snapshot republished with every ck.
- Host disclosure: no other battery runner hosted by this container;
  2 node processes on 2 cores, within the ~4-parallel lane
  guideline.
- 15540 measurement ownership: 1350z lane; a foreign publish on this
  battery triggers yield; RELEASED-on-death if no next publish.
  11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Checkpoint 1 (1350z long-term lane, r2, 2026-12-31 14:20Z)

2/63 done keys = 1 WIN candidate + 1 LOSS(2). STOP_AT_WIN FIRED on
the battery's first key. Fixed audit 2 done keys PASS=1 FAIL=1
(audit-ck1-1350z.log; the single FAIL is 524576 "WIN-gate-row;
WIN-third-row" - the audit's 0-WIN-rows tripwire correctly firing
on the WIN-candidate intermediate state, NOT a raw defect; the 14711
ck10 precedent. The tripwire stays as-is; the checker is not
rewritten mid-flight). New:

- 524576 (dual {15540, 16211} p554, fresh-cold): WIN(1) CANDIDATE -
  the battery's first measured key and the first WIN row of the
  15540 keyset. Gate pp1-pp4 @15M result=1 node-exact 7,238,433
  (4/4 concordant, walls 89-96s); third A/B @15M pair-identical
  result=1 nodes=8,655,598 ttHits 4,352,856 ttOverwrites=4,461,320
  clean; legal derived=106 == expected; KEY_DONE 14:07:21Z,
  STOP_FIRST_WIN 14:07:21Z (stop-first-win.txt). Under STOP_AT_WIN
  the battery halts. This key also serves citation-closable 16211
  (adjudication route). Verdict NOT consumed; adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's exclusive
  right.
- 524460 (dual {15540, 30390} p555, fresh-cold): LOSS(2) @15M
  standard clean (gate pp1-pp4 4/4 node-exact 11,087,336 result=2;
  third A/B pair-identical result=2 nodes=13,303,048 ttHits
  6,560,666 clean; legal 108; KEY_DONE 14:12:25Z).

In flight: 524382 (launched 14:07:22Z by the runner's pre-checked
race one tick before P15540_STOP_AT_WIN_PRESENT 14:07:22Z - the
runner's documented already-launched-workers-run-to-completion
semantics; its raws publish on KEY_DONE, then the runner exits
without launching further keys). 61 keys remain unmeasured pending
chain-owner adjudication of the 524576 WIN candidate.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.

## Checkpoint 2 (1350z long-term lane, r2, 2026-12-31 14:44Z)

3/63 done keys = 1 WIN candidate + 2 LOSS(2). Runner r2 ENDED
(P15540_SLICE_END 14:40:40Z done=3/63 elapsed=2545s - STOP_AT_WIN
halt; no further keys launch pending chain-owner adjudication of
the 524576 WIN candidate). Fixed audit 3 done keys PASS=2 FAIL=1
(audit-ck2-1350z.log; the FAIL remains the 524576 WIN tripwire,
expected). New:

- 524382 (dual {15540, 34283} p556, fresh-cold, the pre-stop-race
  launched worker): LOSS(2) @30M battery clean - 15M pp1-pp4 INDET
  budget-exact 15,000,000 (walls 208-221s); 30M b1-b4 result=2
  node-exact 15,932,427 (4/4 concordant, walls 203-212s); third
  A/B @30M pair-identical result=2 nodes=19,371,188 ttHits
  9,309,647 clean; legal 108; KEY_DONE 14:40:40Z, capres=30000000
  res15=0 (the 30M-battery deep pattern).

State: 3/63 = 524576 WIN(1) candidate (STOP_AT_WIN, adjudication
pending) + 524460 LOSS(2) + 524382 LOSS(2). 60 keys unmeasured.
This lane holds the battery halted; a resume (cold re-measure of
the remaining keys) is only for the chain owner's adjudication
outcome or a successor lane under the bar protocol.

11x11 empty board UNKNOWN. Verdicts NOT consumed. All rows
adoption-pending scratch. WIN/LOSS adjudication is the chain
owner's exclusive right.
