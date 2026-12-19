# n11 class-9211 battery (2130z, 2026-12-18): COMPLETE at stop-at-first-WIN
# -- 46/56 unknown cost children measured (45 LOSS(2) + 1 WIN(1), all
# two-impl); WIN child 318097 found by the 1600z 2026-12-19 resume; under
# measurement adoption class 9211 projects excluded_now (adoption-pending)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch; WIN/LOSS
  adjudication chain-owner only. Nothing here is a class-level closure yet.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

Direct measurement of the unknown cost children of class 9211 (viable_rank 9
under ifadopted_r6/r6w, unknown_now 56, groups_served 4) -- the
highest-priority UNCLAIMED item of the r6 fail-closed queue after the
WIN-excluded 5343/13342/15601/5473/16957, 8816 (r6w-excluded), 3392 (claimed
2050z, in flight, 10/56 banked), 6547 (1915z, in flight) and 25487+26776
(2010z, in flight). Claim pushed before the battery
(`research/claims/2026-12-18-2130z-9211-battery-claim.md`, commit f0d2ce77).

Targets: the 56 worklist rows of
`n11-next-bracket-r6-worklist-1700z-20261218` (next-bracket-children-r6-u56.csv,
sha256 a32ab854c826b918f8f6d2c216ee929d56fcb7dd878a8556bc82e03e06458a38)
where serves_classes contains 9211. **All 56 keys are serves_count 1** (no
dual-service keys, nothing banked by other batteries), worklist priorities
1083..1201, mean legal 96.1 (min 79, max 104).

Protocol unchanged (see the 2050z 3392 kit / 1910z 15601 kit for the full
statement): gate jsreplay.js (sha256 845856175d3c793a...) 4 fresh-cold passes
@15M node-exact, 4/4 INDET -> 30M battery (4 passes); third third_impl.js
(sha256 08ea958ff59c3234...) A/B pair at the resolving cap, node-identical
(wallS excluded); k18cal pins gate `88,0,15000000,2,2794769` / third
`third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792) -- START
bracket reproduced byte-exactly at 21:34Z; the END bracket runs when the
battery completes (resume-safe across sessions; later sessions re-pin k18cal
at resume if desired -- the published START raw stays).

## Snapshot-1 results (21:34-22:12Z, 10 keys, all LOSS(2) two-impl)

`output/costchild-verdict-9211.csv` (gate 4/4 node-exact each; third A/B
pair-identical each; nodes gate/third):

- 274236 5764607591753711616:65537 legal 100 @5,816,863 / @6,795,927
- 251988 5764607591753711616:65538 legal 100 @3,345,119 / @3,858,629
- 320646 5764607591753711617:65536 legal 95  @3,636,039 / @4,210,691
- 320614 5764607591753711618:65536 legal 104 @4,217,992 / @4,908,909
- 320579 5764607591753711620:65536 legal 97  @2,727,843 / @3,133,777
- 318884 5764607591753711624:65536 legal 92  15M 4/4 INDET -> 30M 4/4 LOSS
  @18,952,876 / third @22,512,675 (the only INDET escalation so far)
- 314072 5764607591753711632:65536 legal 103 @2,274,133 / @2,585,032
- 311395 5764607591753711648:65536 legal 99  @2,849,762 / @3,276,177
- 303108 5764607591753711680:65536 legal 97  @4,461,267 / @5,166,243
- 291702 5764607591753711744:65536 legal 102 @8,817,941 / @10,318,504

All legal probes matched the worklist legal (fail-closed, 0 mismatches).
All 10 keys share the lo=5764607591753711616..320 neighborhood prefix
(worklist priorities 1083-1093 all do).

## Bank status (adoption-pending)

9211: **10/56 banked, 0 WIN children so far**. If all 56 keys measure
LOSS, 9211 becomes a free-closure candidate under ifadopted_r6. Any WIN ->
excluded_now (stop-at-first-WIN halt).

## Resume

- 46 unknown keys remain; next unmeasured in priority order: 277195
  (5764607591753711872:65536, legal 104). The driver
  `scripts/measure_9211.sh` is resume-safe (per-key done markers; per-pass
  skip); run in foreground slices with a wall budget. Partial snapshots are
  publishable as-is.
- Engine pins and keys file are in the kit; verify shas before resuming.

## Resume snapshot 2 (0050z, 2026-12-19): 12/56 banked, still 0 WIN children

Resumed by the 0050z session from the published done markers after the
2130z session ended without a closure (last 9211 activity on main 22:15Z;
resume claim `research/claims/2026-12-19-0050z-9211-battery-resume-claim.md`,
commit 96e2e528). Staging: all 39 published kit files re-fetched from main,
both engine sha pins re-verified byte-exact locally (jsreplay.js
845856175d3c793a..., third_impl.js 08ea958ff59c3234...). A resume k18cal
bracket was run once at re-staging into
`output/raw/raw-k18cal-resume-0050z.txt` — both pins reproduced byte-exact
(gate `88,0,15000000,2,2794769` x2 passes; third
`third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792). The
published START raw stays authoritative; the END bracket runs at battery
completion.

New keys this snapshot (gate 4/4 fresh-cold node-exact @15M each; third A/B
pair-identical each; nodes gate/third):

- 277195 5764607591753711872:65536 legal 104 @3,812,441 / @4,386,128
- 255921 5764607591753712128:65536 legal 104 @3,505,720 / @4,042,194

Both LOSS(2) two-impl. Legal probes matched the worklist legal (104/104,
fail-closed). Verdict CSV updated to 12 rows.

Mid-key state published (resume-safe, disclosed): key 228687
(5764607591753712640:65536, legal 89) has gate pp1/pp2 @15M both INDET at
the cap (nodes=15000000); pp3/pp4 and the possible 30M battery remain. The
append-only raw keeps the partial passes; the driver skips them on resume.

Bank status: **12/56 banked, 0 WIN children so far**. 44 unknown keys
remain; next unmeasured in priority order: 228687 (in progress), then
320745. If all 56 keys measure LOSS, 9211 becomes a free-closure candidate
under ifadopted_r6. Any WIN -> excluded_now (stop-at-first-WIN halt).
**11x11 empty board: UNKNOWN (unchanged).** Verdicts NOT consumed; all rows
adoption-pending; WIN/LOSS adjudication chain-owner only.

## Resume snapshot 3 (0050z, 2026-12-19): 20/56 banked, still 0 WIN children

Eight more keys measured this snapshot (gate 4/4 fresh-cold node-exact at
the resolving cap each; third A/B pair-identical each; nodes gate/third):

- 228687 5764607591753712640:65536 legal 89 — 15M 4/4 INDET at cap ->
  30M 4/4 LOSS @22,772,300 / third @27,012,156 (the second INDET
  escalation of this battery, after 318884)
- 320745 5764607591753713664:65536 legal 101 @4,225,637 / @4,921,789
- 320714 5764607591753715712:65536 legal 96 @4,528,670 / @5,196,750
- 320692 5764607591753719808:65536 legal 103 @4,131,985 / @4,789,314
- 315217 5764607591753744384:65536 legal 100 @4,374,778 / @5,083,327
- 312699 5764607591753777152:65536 legal 97 @4,826,470 / @5,569,048
- 305035 5764607591753842688:65536 legal 98 @4,877,596 / @5,620,402
- 294152 5764607591753973760:65536 legal 90 @5,175,461 / @6,031,681

All LOSS(2) two-impl. All legal probes matched the worklist legal
(fail-closed, 0 mismatches). The verdict CSV was regenerated mechanically
from the raw transcripts (awk over raw-gate-passes.txt + raw-third.txt;
the 10 published 2130z rows reproduce byte-identically, 20 rows total).
Third rows were re-checked for runlimit:cap at the resolving cap per the
17061 protocol note: none hit the cap (228687's third resolved clean at
30M).

Mid-key state published (resume-safe, disclosed): key 280490
(5764607591754235904:65536, legal 103) has gate pp1 @15M LOSS @4,372,007;
pp2-pp4 and the third pair remain.

Bank status: **20/56 banked, 0 WIN children so far**. 36 unknown keys
remain; next unmeasured in priority order: 280490 (in progress), then
234162. If all 56 keys measure LOSS, 9211 becomes a free-closure
candidate under ifadopted_r6. Any WIN -> excluded_now (stop-at-first-WIN
halt). **11x11 empty board: UNKNOWN (unchanged).** Verdicts NOT consumed;
all rows adoption-pending; WIN/LOSS adjudication chain-owner only.

## Resume snapshot 4 (0050z, 2026-12-19): 26/56 banked, still 0 WIN children; environment-reset cross-verification

An environment reset at ~01:55Z wiped the local staging after snapshot 3
(the second reset of the 0050z session; the 6 keys measured locally after
snapshot 3 were lost unpublished). Staging was rebuilt from the published
kit (commit 9af3ecc8: 20 done markers + 280490 partial), engine pins
re-verified byte-exact, and the 6 lost keys re-measured fresh-cold. All
re-measurements reproduced the pre-reset observed values node-exact where
a pre-reset value was observed (disclosed basis = the pre-reset tool
outputs before the wipe; 320788 had no pre-reset observation):

- 280490 5764607591754235904:65536 legal 103 @4,372,007 / @5,082,982
  (pp2-pp4 post-reset identical to the published pre-reset pp1 nodes)
- 234162 5764607591755808768:65536 legal 104 @5,708,482 / @6,674,213
  (third pair matches the pre-reset observed pair @6,674,213)
- 320827 5764607591757905920:65536 legal 103 @6,842,727 / @7,976,738
  (matches the pre-reset observed pp1 nodes)
- 320788 5764607591762100224:65536 legal 102 @2,544,168 / @2,913,665
- 320766 5764607591770488832:65536 legal 90 @3,061,964 / @3,463,126
  (matches the pre-reset observed pp4 nodes)
- 320230 5764607591787266048:65536 legal 87 @9,159,507 / @10,561,915

All LOSS(2) two-impl (gate 4/4 node-exact @15M each; third A/B
pair-identical each). Legal probes matched the worklist legal (fail-closed,
0 mismatches). Verdict CSV regenerated mechanically from raw (26 rows; the
20 published snapshot-3 rows reproduce byte-identically). Third rows
re-checked for runlimit:cap: none.

Own-bug disclosure: the first draft of this section (never pushed) quoted
several nodes values from memory instead of from the regenerated CSV; it
was caught by a grep of the CSV against the draft and rewritten before
publication. The CSV is the authoritative summary; the bullets above were
re-checked against it line by line.

Mid-key state published (resume-safe): 316251
(5764607591820820480:65536, legal 88) has gate pp1 @15M LOSS @3,714,971
(identical to the pre-reset observed pp2 value).

Bank status: **26/56 banked, 0 WIN children so far**. 30 unknown keys
remain; next unmeasured in priority order: 316251 (in progress), then
82578. If all 56 keys measure LOSS, 9211 becomes a free-closure candidate
under ifadopted_r6. Any WIN -> excluded_now (stop-at-first-WIN halt).
**11x11 empty board: UNKNOWN (unchanged).** Verdicts NOT consumed; all
rows adoption-pending; WIN/LOSS adjudication chain-owner only.

## Resume snapshot 5 (0050z, 2026-12-19): 43/56 banked, still 0 WIN children; keys-9211.txt transcription-bug incident (found, audited, fixed, re-measured)

### Incident: corrupted key line for row 320846 in input/keys-9211.txt (2130z original)

The 2130z session's keys-9211.txt line for row 320846 contained a
corrupted key: lo `5764607607626113449984` instead of the worklist value
`5764607626113449984` (the string `607` was inserted after the first 8
digits; popcount(lo)+popcount(hi) = 27, not a 5-stone position). Both
engines refused it fail-closed (jsreplay: `replay_error "stones
mismatch"` on all 4 gate passes; third_impl: `GATE_FAIL "stone count
mismatch: bits=23 declared=5"` on both A and B). The error rows were
local-only (created 02:29Z/02:35Z after snapshot 4, never published) and
are preserved verbatim in
`output/raw/raw-320846-corrupted-key-quarantine.txt` (30 lines with this
explanation); they were removed from raw-gate-passes.txt /
raw-third.txt so the corrected key could be measured cleanly. The bogus
done marker from the corrupted run was deleted.

Audit: all 8 battery keys files then in existence (2130z/1910z/2050z/
2230z/2315z/2330z/0015z batteries + this 9211 file, 390 key lines total)
were machine-compared against the worklist
`n11-next-bracket-r6-worklist-1700z-20261218/output/next-bracket-children-r6-u56.csv`
(1,201 rows). Exactly 1 bad line was found: 9211's 320846. Every other
key line byte-matches the worklist. keys-9211.txt is corrected in this
snapshot (single-line change; sha256 changes accordingly). Lesson
recorded for the lane protocol: keys files must be machine-extracted
from the worklist (never hand-retyped), and a keys-vs-worklist
byte-compare is now a mandatory pre-battery step.

Re-measurement of 320846 with the corrected key: gate 4/4 node-exact
LOSS(2) @15M @2,811,505; third A/B pair-identical @3,221,356 /
@1,808,446 (second engine field), clean at cap; done 02:42:19Z.
LOSS(2) two-impl.

### 17 new banked keys since snapshot 4 (all LOSS(2) two-impl @15M)

- 316251 5764607591820820480:65536 legal 88 @3,714,971 / @4,234,450
- 82578 5764607591887929344:65536 legal 97 @5,213,900 / @5,964,563
- 306807 5764607592022147072:65536 legal 98 @3,467,629 / @3,983,004
- 296573 5764607592290582528:65536 legal 100 @3,952,564 / @4,549,203
- 283394 5764607592827453440:65536 legal 85 @2,017,018 / @2,286,873
- 264199 5764607593901195264:65536 legal 104 @4,085,989 / @4,739,885
- 239298 5764607596048678912:65536 legal 102 @5,505,837 / @6,562,033
- 320890 5764607600343646208:65536 legal 100 @4,142,563 / @4,800,256
- 320869 5764607608933580800:65536 legal 97 @3,810,580 / @4,461,236
- 317176 5764607729192665088:65536 legal 96 @3,852,635 / @4,418,761
- 298868 5764607866631618560:65536 legal 95 @4,698,107 / @5,404,484
- 298873 5764608691265339392:65536 legal 90 @7,764,258 / @8,883,488
- 286419 5764609790776967168:65536 legal 95 @8,164,128 / @9,467,330
- 244414 5764616387846733824:65536 legal 96 @4,065,756 / @4,671,611
- 320953 5764642776125800448:65536 legal 103 @4,930,947 / @5,710,799
- 320974 5764625183939756032:65536 legal 92 @3,782,892 / @4,349,263
- 320846 5764607626113449984:65536 legal 98 @2,811,505 / @3,221,356
  (corrected key, see the incident above)

All gate 4/4 node-exact at the resolving cap; all third A/B
pair-identical and clean at cap (none hit runlimit:cap). Legal probes
matched the worklist legal (fail-closed, 0 mismatches).

### Verdict CSV now generated by a published fail-closed script

`scripts/gen-verdict-csv.sh` (new in this snapshot) regenerates
`output/costchild-verdict-9211.csv` purely from the raw transcripts +
keys file, with fail-closed checks: 4 node-exact gate passes at the
resolving cap, third A/B identity on engine fields, legal/key
cross-checks across keys file / gate rows / third rows / legal probes,
and gate-vs-third verdict agreement. Regeneration reproduced all 26
published snapshot-4 rows byte-identically (order aside: rows are now
emitted in done-marker order) and added the 17 new rows: 43 rows total.
This closes the earlier own-bug class (values hand-copied into the CSV):
the generator is published for independent verification.

Mid-key state published (resume-safe): 320933
(5764677960497889280:65536, legal 95) has gate pp1-pp4 @15M complete,
all four node-exact LOSS(2) @1,926,123; the third A/B pair remains.

Bank status: **43/56 banked, 0 WIN children so far**. 13 unknown keys
remain: 320933 (in progress), then 320912, 318097, 310002, 301064,
289132, 271937, 249253, 321000, 199188, 194597, 193734, 86691. If all
56 keys measure LOSS, 9211 becomes a free-closure candidate under
ifadopted_r6. Any WIN -> excluded_now (stop-at-first-WIN halt).
**11x11 empty board: UNKNOWN (unchanged).** Verdicts NOT consumed; all
rows adoption-pending; WIN/LOSS adjudication chain-owner only.

## Resume snapshot 6 (1600z, 2026-12-19): WIN child 318097 found -- battery
## COMPLETE at stop-at-first-WIN, 46/56 measured

Resumed by the 1600z session from the published done markers (43/56 banked;
resume claim `research/claims/2026-12-19-1600z-9211-resume-claim.md`, commit
bc8961b1). Staging: all 101 published kit files re-fetched from main and
blob-verified byte-exact (git blob SHA; 98 unchanged, the 3 append-updated
transcripts regenerated mechanically), the 45 published input/gate-*.csv
re-fetched and blob-verified (0 mismatches), both engine sha pins
re-verified byte-exact locally (jsreplay.js 845856175d3c793a...,
third_impl.js 08ea958ff59c3234...). A resume k18cal bracket was run at
re-staging into `output/raw/raw-k18cal-resume-1600z.txt` -- both pins
reproduced byte-exact (gate `88,0,15000000,2,2794769` x2 passes; third
`third,k18cal,5,88,88,2,3206199,1825665`, ttOverwrites=66792).

Three keys measured this snapshot (gate 4/4 fresh-cold node-exact @15M
each; third A/B pair-identical each; nodes gate/third):

- 320933 5764677960497889280:65536 legal 95 @1,926,123 / @2,181,961
  (ttOverwrites=2,659) -- LOSS(2) two-impl; completes the mid-key state
  published at snapshot 5
- 320912 5764748329242066944:65536 legal 89 @3,421,923 / @3,887,611
  (ttOverwrites=250,191) -- LOSS(2) two-impl
- **318097 5764889066730422272:65536 legal 79 @5,936,845 / @6,862,823
  (ttOverwrites=2,672,425) -- WIN(1) two-impl. The first WIN child of the
  battery.**

All legal probes matched the worklist legal (95/95, 89/89, 79/79,
fail-closed, 0 mismatches). On the WIN the driver halted per the
stop-at-first-WIN protocol (`output/raw/stop-first-win.txt`,
STOP_FIRST_WIN 318097 16:35:18Z); the END k18cal bracket was run manually
at the halt (`output/raw/raw-k18cal-end-1600z.txt` + `k18cal-end.done`,
16:35:32Z) -- both pins byte-exact PASS. Independent re-verification of the
WIN child after the halt (fresh-cold, `output/raw/raw-reverify-1600z.txt`):
gate rv1 node-exact WIN(1) @5,936,845 @15M; third rvA/rvB node-exact
pair-identical vs the published A/B rows on all fields except wallS.
No further 9211 measurement is
needed under measurement adoption: the remaining 10 keys (310002, 301064,
289132, 271937, 249253, 321000, 199188, 194597, 193734, 86691) are all
serves_count 1 class-exclusive (no frontier value; the whole 56-key
worklist slice is serves_count 1, see snapshot 1).

Verdict CSV: `output/costchild-verdict-9211.csv` regenerated by the
published fail-closed builder `scripts/gen-verdict-csv.sh` (4 runs total
byte-identical, sha256
200cd8e1f9c7614c21cfc834014141c5a7d326b1aacb9d5b0dd0ee1f9f44c39b):
46 rows (45 LOSS(2) + 1 WIN(1)), 0 gate==third verdict mismatches, 0
third-pair mismatches, 0 legal/key cross-check failures. Row-set
cross-check vs the published 43-row snapshot-5 CSV: all 43 published rows
reproduce byte-identically (content-identical on every field), 3 rows
added (320933, 320912, 318097), 0 missing. Third rows re-checked for
runlimit:cap at the resolving cap: none (318097's third resolved clean at
15M).

**Projection (adoption-pending)**: under measurement adoption, class 9211
is excluded_now (WIN cost child 318097, two-impl: gate 4/4 node-exact
WIN(1) @15M + third A/B pair-identical WIN(1) clean at cap). NOT a
class-level closure; WIN/LOSS adjudication chain-owner only.

**11x11 empty board: UNKNOWN (unchanged).** Verdicts NOT consumed; all
rows adoption-pending.
