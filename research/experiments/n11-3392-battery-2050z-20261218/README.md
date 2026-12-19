# n11 class-3392 battery (2050z+2335z, 2026-12-18): IN-PROGRESS snapshot 2 --
# the highest-priority r6 fail-closed queue item 3392@56, 19/55 unknown cost
# children measured (10 by this 2335z resume), ALL LOSS(2) two-impl (3392
# banks 20/56 with the 1745z dual key; battery continues from done markers)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. Nothing here is a class-level closure yet.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 3392 (viable_rank 7
under ifadopted_r6/r6w, unknown_now 56, groups_served 4) -- the
highest-priority UNCLAIMED item of the r6 fail-closed queue after
5343/13342/15601 (all excluded via measured WIN children, 1730z/1745z/1910z),
5473 (claimed 1855z), 16957 (claimed 1905z), 6547 (in flight 1915z) and
25487+26776 (claimed 2010z). Claim pushed before the battery
(`research/claims/2026-12-18-2050z-3392-battery-claim.md`, commit 0e882257).

Targets: the 56 worklist rows of
`n11-next-bracket-r6-worklist-1700z-20261218` (next-bracket-children-r6-u56.csv,
sha256 a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38)
where serves_classes contains 3392, MINUS the dual key 116023 already
measured LOSS(2) two-impl by the 1745z battery (gate @5,362,059 / third
@6,266,158; banks 1/56 toward 3392 AND 6547). 55 unknown keys remain, all
serves_count 1, priorities 519..1072, mean legal 97.6.

Protocol unchanged (see the 1910z 15601 kit for the full statement): gate
jsreplay.js (sha256 8458...) 4 fresh-cold passes @15M node-exact, 4/4 INDET
-> 30M battery; third third_impl.js (sha256 08ea9...) A/B pair at the
resolving cap, node-identical (wallS excluded); k18cal pins
gate `88,0,15000000,2,2794769` / third
`third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792) -- START
bracket reproduced byte-exactly at 20:41Z; the END bracket runs when the
battery completes (resume-safe across sessions; later sessions re-pin
k18cal at resume if desired -- the published START raw stays).

## Snapshot-1 results (20:41-21:04Z, 9 keys, all LOSS(2) two-impl)

`output/costchild-verdict-3392.csv` (gate 4/4 node-exact each; third A/B
pair-identical each; nodes gate/third):

- 116015 1153484454560269313:4    legal 97  @3,985,192 / @4,641,410
- 116035 1153484454560269313:8    legal 104 @4,572,252 / @5,361,713
- 116025 1153484454560269313:16   legal 99  @4,794,621 / @5,584,202
- 116026 1153484454560269313:32   legal 96  @6,364,809 / @7,440,162
- 116027 1153484454560269313:64   legal 88  @6,987,766 / @8,175,699
- 116036 1153484454560269313:128  legal 96  @5,558,518 / @6,599,427
- 115999 1153484454560269313:8192 legal 100 @3,656,829 / @4,256,836
- 116037 1153484454560269313:16384 legal 104 @4,120,855 / @4,794,337
- 116038 1153484454560269313:32768 legal 100 @5,129,148 / @6,003,585

All 9 keys share lo=1153484454560269313 (worklist priorities 519-532 do);
all resolved decisively at 15M (no INDET escalation yet), node cost
3.7M-7.0M.

## Snapshot-2 results (2335z resume session, 23:41-00:15Z, 10 new keys, all
LOSS(2) two-impl)

Resumed from the published snapshot-1 done markers (claim
`research/claims/2026-12-18-2335z-3392-battery-resume-claim.md`, commit
5ce93893). Engines re-staged from this kit and sha-verified; a resume k18cal
bracket was re-run in the fresh environment BEFORE measuring
(`output/raw/raw-k18cal-resume-2335z.txt`): gate pin
`88,0,15000000,2,2794769` 2 passes node-exact, third pin
`third,k18cal,5,88,88,2,3206199,1825665` node-exact (ttOverwrites=66792) --
the published START raw stays authoritative.

`output/costchild-verdict-3392.csv` now 19 rows (gate 4/4 node-exact each;
third A/B pair-identical each; all resolved at 15M, no 30M escalation yet):

- 116043 1153484454560269313:65536     legal 88  @7,494,344 / @8,686,146
- 116045 1153484454560269313:131072    legal 100 @4,519,833 / @5,245,250
- 116008 1153484454560269313:262144    legal 98  @3,570,179 / @4,121,449
- 116039 1153484454560269313:16777216  legal 101 @4,638,819 / @5,446,886
- 116040 1153484454560269313:33554432  legal 100 @7,229,472 / @8,584,687
- 116041 1153484454560269313:67108864  legal 87  @7,846,882 / @9,187,386
- 116042 1153484454560269313:134217728 legal 104 @3,884,896 / @4,530,375
- 116014 1153484454560269313:268435456 legal 97 @3,929,550 / @4,550,537
- 109297 1153484454560269313:536870912 legal 98 @5,053,806 / @5,906,327
- 116044 1153484454560269313:137438953472 legal 104 @4,273,012 / @4,962,181

Machine verification before publication: for every done key, 4 gate passes
byte-identical on (id,stones,legal,is_or,budget,result,nodes), third A/B
pair-identical on fields 1-8,10- (wallS excluded), legal probe == worklist
legal, gate result == third result; the snapshot-1 rows reproduce the
published CSV byte-exactly (19/19 keys, 0 failures).

## Bank status (adoption-pending, after snapshot 2)

3392: 1/56 (dual 116023, 1745z) + 19/56 = **20/56 banked, 0 WIN children
so far**. 36 unknown keys remain; next unmeasured in priority order: 116046
(:274877906944, legal 100 -- legal probe + gate input already staged, gate
pp1-pp4 + third A in the raw transcript, third B pending).

## Bank status (adoption-pending, snapshot 1)

3392: 1/56 (dual 116023, 1745z) + 9/56 (this snapshot) = **10/56 banked,
0 WIN children so far**. If all 55 unknown keys measure LOSS, 3392 becomes
a free-closure candidate under ifadopted_r6. Any WIN -> excluded_now.

## Resume

- 46 unknown keys remain; next unmeasured in priority order: 116043
  (:65536, legal 88). The driver `scripts/measure_3392.sh` is resume-safe
  (per-key done markers; per-pass skip); run in foreground slices with a
  wall budget. Partial snapshots are publishable as-is.
- Engine pins and keys file are in the kit; verify shas before resuming.
