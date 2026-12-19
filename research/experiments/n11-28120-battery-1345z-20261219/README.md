# n11 class-28120 battery (1345z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 28120 - viable_rank 46 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after 26060
(1330z, in flight) (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "28120 excluded_now" (if it ever appears here) is a PROJECTION
  conditional on measurement adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 28120: viable_rank 46 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57.
Keys: the 57 class-28120 rows of
`next-bracket-children-r6-u57.csv` (priorities 4..2632). **1
dual-service key: 858353 (`1152939096809672720:0`, legal 84, priority 4)
serves 28120+28604** (if WIN, both classes take the excluded projection;
if LOSS, 28604's unknown count drops to 56). The other 56 are
serves_count 1 (class-exclusive); no 1500z winchild key. Machine
cross-checked at staging: staged `input/keys-28120.txt` matches the 57
CSV rows exactly in priority order (orderExact 57/57 on
s5_index/key/legal); 0 key-level overlap against every other u57 row; 0
duplicate keys within the class. Mean legal 95.9 (min 80, max 104).

Claim pushed before the battery:
`research/claims/2026-12-19-1345z-28120-battery-claim.md` (commit
708389be).

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  START bracket: PASS (both pins byte-exact). END bracket: run
  manually at halt (known 2315z/2330z stop-exit gap).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields; 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET at the
  gate's resolving cap -> A30/B30 escalation @30M (mechanized).
- STOP_AT_WIN=1 only. Engines: same pins as all prior batteries
  (jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...), staged
  from the published 1315z 16635 kit (8c120987 lineage), sha-verified
  in-session before any measurement (byte-exact).

## Status (HALT at STOP_FIRST_WIN: 34/57 keys done, 33 LOSS(2) + 1
WIN child (138064); env-reset disclosed and recovered; 2030z
cross-session resume disclosed)

- k18cal START bracket: PASS (gate 2 rows `88,0,15000000,2,2794769`
  node-exact; third `third,k18cal,5,88,88,2,3206199,1825665`
  ttOverwrites=66792).
- **6/57 keys measured: 6 LOSS(2), all two-impl** (verdict CSV 6 rows,
  0 gate==third mismatches, 0 pair mismatches):
  - 858353 (dual-service 28120+28604, legal 84): LOSS(2) @15M, gate
    4/4 node-exact @7,661,760; third A/B pair-identical @8,883,016.
    Under measurement adoption 28604's unknown count drops 57 -> 56.
  - 839537 (legal 90): LOSS(2) @15M @3,860,009; third @4,483,643.
  - 841711 (legal 93): LOSS(2) @15M @4,656,770; third @5,437,348.
  - 843936 (legal 85): LOSS(2) @15M @9,765,761; third @11,458,924.
  - 847848 (legal 96): LOSS(2) @15M @6,503,953; third @7,829,828.
  - 432327 (legal 88): **INDET 4/4 @15M -> 30M battery 4/4 fresh-cold
    node-exact LOSS(2) @17,855,837 @30M**; third A/B pair-identical
    LOSS(2) @21,335,082 @30M clean (first 30M-escalation key of this
    battery).
- Legal probe: legalDerived == expected 6/6; 0 LEGAL_MISMATCH rows.
- Slice discipline disclosure: host-timeout kills mid-key (slices 2-6,
  during 432327's 15M INDET passes and 30M battery); the resume-safe
  per-pass skip grep re-used all completed gate rows, no malformed raw
  lines, no re-measurement of any completed pass.
- No WIN child yet; battery continues (STOP_AT_WIN=1 armed).

## Env-reset disclosure (checkpoint 2, ~14:41Z)

- A sandbox environment reset (Koyeb remote execution failure, the same
  class as the 1215z/1330z sessions' resets) destroyed the local work
  dir after checkpoint 1 was published; 6 keys measured post-checkpoint
  (849066/850981/852816/854646/857864/857904, all LOSS(2) two-impl)
  were lost unpublished.
- Recovery: the kit was restaged from the published checkpoint 1
  (commit 5dfbc26a; all 31 files sha256-verified against the published
  MANIFEST, engine pins byte-exact) and the 6 lost keys were
  re-measured fresh-cold post-reset. Zero published measurement was
  lost (every-checkpoint discipline, 0625z/0648z lessons).
- **Cross-environment reproducibility**: all 4 lost keys whose
  pre-reset node counts were captured in the session transcript
  (849066 @4,372,758; 850981 @3,549,838; 852816 @5,326,623; 854646
  @7,871,347) reproduced **node-exact** post-reset (fresh-cold,
  rebuilt environment). Independent confirmation of the 1910z
  resume-safe protocol result.

## Checkpoint 2 status (14/57)

- 14 keys done, **all LOSS(2) two-impl** (verdict CSV 14 rows, 0
  gate==third mismatches, 0 pair mismatches). 13 resolved @15M;
  432327 via the 30M battery path (see checkpoint 1 rows).
- New keys since checkpoint 1 (all LOSS(2) @15M): 849066 (legal 94)
  @4,372,758; 850981 (95) @3,549,838; 852816 (103) @5,326,623; 854646
  (98) @7,871,347; 857864 (91) @3,924,577; 857904 (93) @5,569,780;
  783262 (94) @2,863,479; 344004 (90) @4,844,575.
- Legal probe 14/14 derived == expected; 0 LEGAL_MISMATCH rows.
- No WIN child yet; battery continues (STOP_AT_WIN=1 armed).

## 2030z cross-session resume (checkpoint 3, 23/57)

- The 1830z session resumed the battery (checkpoint 1 at 16/57,
  ba4da18b: 857960 LOSS(2) @15M, 858015 LOSS(2) via 30M escalation
  @15.4M nodes, both two-impl; resume k18cal bracket PASS) and ended
  with 858111 mid-flight (4/4 gate passes published LOSS(2), third
  pair pending). No 28120 activity on main between ba4da18b (18:35Z)
  and this session's claim (092b30a4; HEAD at claim check 07279a07 -
  the same session's own 26060 closure).
- Audit-first re-parse of the published raw BEFORE the claim: 76 gate
  replay rows = 17 keys (15 x 4 LOSS(2) passes + 432327/858015 with
  4 INDET @15M + 4 LOSS(2) @30M), **0 WIN children**, 32 third rows
  16 pairs, verdict CSV 16 rows 0 mismatches - no closure-by-audit
  opportunity, measurement resume.
- Staging: 62-file kit fetched via the github_app connector +
  file_system bridge; the published 1345z MANIFEST is STALE (55
  entries; the 1830z checkpoint-1 push did not regenerate it) - the
  4 differing files (README, verdict CSV, raw-gate-passes,
  raw-third) are the known checkpoint-modified files and were
  integrity-verified by a build_verdict.py rebuild from the fetched
  raw transcripts (byte-exact after the usual CRLF restore; sha256
  11febb0253f04301afa9366702d9a49378ec6cf7935a4912e46d6589240bf77a).
  Engine pins byte-exact before any measurement. This checkpoint
  regenerates the MANIFEST (disclosed fix of the 1830z staleness).
- k18cal resume bracket (2030z): PASS (`raw-k18cal-resume-2030z.txt`;
  gate both passes node-exact `88,0,15000000,2,2794769`, third
  byte-exact `third,k18cal,5,88,88,2,3206199,1825665`,
  ttOverwrites=66792).
- 7 keys measured this session, all LOSS(2) two-impl @15M: 858111
  (mid-key completion: legal re-derived 85 == expected, third A/B
  pair-identical @4,388,626), 858031 (gate @3,832,879 / third
  @4,460,688), 858444 (gate @8,142,500 / third @9,713,860), 695208
  (gate @3,563,621 / third @4,114,628), 23801 (gate @3,751,821 /
  third @4,442,720), 858485 (gate @12,000,216 / third @14,349,301),
  858375 (gate @6,575,545 / third @7,636,390). Verdict CSV 23 rows,
  0 mismatches. Three foreground slice timeouts (295s host cap)
  mid-key disclosed; the resume-safe skip grep completed 858444,
  23801 and 858485 cleanly with zero re-measurement.
- Next key in flight: 858311. 34 keys remain.

## 2030z checkpoint 4 (28/57) + environment reset disclosure

- **Environment reset (~21:44Z, post checkpoint 3)**: the Koyeb
  remote host failed mid-slice and the local work dir was lost (the
  lane's recurring reset class). Lost unpublished: the pre-reset
  858311 gate passes only (the slice failed before filesystem sync).
  Re-staged from the published checkpoint-3 kit (83 files MANIFEST
  sha256 ALL-VERIFIED; verdict CSV CRLF-restored to the MANIFEST sha
  exactly, confirmed again by a build_verdict.py rebuild;
  engines byte-exact). Post-reset resume bracket PASS
  (`raw-k18cal-resume-2030z-2.txt`; both pins byte-exact,
  ttOverwrites=66792). 858311 re-measured fresh-cold from scratch.
  Zero published measurements lost (every-checkpoint discipline).
- 5 keys measured since checkpoint 3, all LOSS(2) two-impl: 858311
  (heavy key: gate 4/4 @12,848,109 @15M; third A/B INDET at the 15M
  cap (runlimit, 15,000,001 nodes both, pair-identical) ->
  mechanized A30/B30 escalation @30M resolved LOSS(2) @15,027,059
  node-identical, ttOverwrites=10,832,755; build_verdict NOTE row -
  the first third-INDET escalation of this battery), 858181 (gate
  @7,949,981 / third @9,366,859), 858742 (gate @5,363,088 / third
  @6,323,319), 579566 (gate @3,972,912 / third @4,649,414), 245370
  (gate @6,199,513 / third @7,311,860). Verdict CSV 28 rows, 0
  mismatches. One foreground slice timeout mid-key disclosed
  (858181 at pp2); the skip grep completed it cleanly.
- Next key in flight: 583818. 29 keys remain.

## 2030z checkpoint 5 (33/57, session end state)

- 5 keys measured since checkpoint 4, all LOSS(2) two-impl @15M:
  583818 (gate @7,231,854 / third @8,653,995), 858707 (gate
  @9,270,427 / third @10,864,544), 858623 (gate @4,195,430 / third
  @4,868,791), 858539 (gate @6,089,245 / third @7,215,554), 508259
  (gate @2,762,760 / third @3,194,196). Verdict CSV 33 rows, 0
  mismatches. Node counts machine cross-checked against the verdict
  CSV. Mid-key at session end: 138064 (gate pp1-pp3 published in
  raw-gate-passes.txt, all LOSS(2); pp4 + third pair pending - the
  next session's skip grep completes it).
- Session ends IN PROGRESS at 33/57; 0 WIN children in 33 measured
  keys. The 2030z claim (092b30a4) stays open; the next session
  resumes from this checkpoint without re-claiming.

## 2030z checkpoint 6 (34/57, STOP_FIRST_WIN halt: WIN child 138064)

- The continuation session (same 2030z claim, 092b30a4; no
  re-claim) completed the mid-key 138064
  (`1153502046746316816:0`, legal 90, class-exclusive per the u57
  staging audit): **gate 4/4 node-exact WIN @12,369,699 @15M**
  (pp4 fresh-cold, wall 67s; pp1-pp3 already published at ck5),
  **third A/B pair-identical WIN @14,781,764 @15M clean** (no
  runlimit; ttOverwrites=10,587,460 both passes; wall 41.23s /
  42.91s). Two independent implementations agree (jsreplay.js
  exact-replay gate + third_impl.js); legal probe derived 90 ==
  expected. STOP_AT_WIN=1 halt fired at 34/57 (stop-first-win
  marker + k18cal END run manually per the known stop-exit gap).
- **Correction of the ck5 prose**: the checkpoint-5 note described
  138064's published pp1-pp3 rows as "all LOSS(2)". That was a
  transcription error in the README prose only: the published raw
  rows (unchanged since ck5, blob byte-verified 20/20 at ck5
  fetch-back) are result=1 (WIN), node-exact 12,369,699 each.
  jsreplay.js L369: 0 UNKNOWN / 1 WIN / 2 LOSS. The raw transcript
  was always correct; only the ck5 prose was wrong. No measurement
  is affected.
- k18cal END bracket (manual, at halt): PASS -- gate both passes
  node-exact `88,0,15000000,2,2794769` (appended to
  raw-k18cal-gate.txt), third byte-exact
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792
  (appended to raw-k18cal-third.txt); k18cal-end.done marker.
- Verdict CSV rebuilt: 34 rows (33 LOSS(2) + 138064 WIN), 0
  gate==third mismatches, 0 pair mismatches; the 858311 NOTE row
  (third-INDET escalation) unchanged. Node counts in this section
  machine cross-checked against the verdict CSV before push.
- **Epistemic status (unchanged discipline)**: 138064 is a measured
  WIN child of class 28120, adoption-pending. If the chain owner
  adopts the measurement, class 28120 takes the excluded_now
  projection under ifadopted_r6/r6w (the same projection class as
  26060's WIN child 816226, 1330z battery). **11x11 empty board:
  UNKNOWN.** No class-level closure is claimed here; verdict
  consumption is the chain owner's only. The remaining 23 keys are
  not needed for the projection under STOP_FIRST_WIN discipline.
- Kit-gap fix (disclosed by the 2215z session's claim audit):
  input/gate-138064.csv and output/raw/legal-138064.txt were listed
  in the ck5 MANIFEST but not included in the e6e655b7 push. Both
  are published in THIS checkpoint (sha256 529efaac... /
  b31bac21..., matching the ck5 MANIFEST values exactly), closing
  the gap.
- Parallel-run disclosure: the 2215z session pushed a resume claim
  (044f3252, 22:27:47Z) for this same mid-key AFTER this
  continuation's measurement completed (138064 KEY_DONE +
  STOP_FIRST_WIN at 22:24:24Z, unpublished at their claim time).
  This checkpoint publishes the completed measurement; the 2215z
  claim's target is thereby moot. Any 2215z-side re-measurement is
  an independent confirmation (deterministic engines, node-exact
  expectation).

## Verdict CSV reference rows (for join cross-checks)

- 858353: gate @15M `84,0,15000000,2,7661760`; third
  `third,858353,5,84,84,2,8883016,4981413`
- 839537: gate @15M `90,0,15000000,2,3860009`; third
  `third,839537,5,90,90,2,4483643,2466336`
- 432327: gate @30M `88,0,30000000,2,17855837`; third
  `third,432327,5,88,88,2,21335082,11222319`
- 138064 (WIN): gate @15M `90,0,15000000,1,12369699`; third
  `third,138064,5,90,90,1,14781764,7720916`

## Files

- `scripts/measure_28120.sh` -- the 7397-lineage driver (class id and
  header replaced; K28120 markers, NKEYS=57, keys-28120.txt);
  resume-safe (per-key done markers + append-only raw transcripts,
  per-pass skip grep anchored on data rows).
- `scripts/jsreplay.js`, `scripts/third_impl.js` -- pinned engines
  (sha256 in the MANIFEST; lane pins).
- `scripts/build_verdict.py` -- verdict CSV builder (7397 lineage,
  class id replaced).
- `input/keys-28120.txt` -- the 57 keys in priority order.
- `input/gate-*.csv`, `input/k18.csv` -- engine inputs.
- `output/costchild-verdict-28120.csv` -- 34 rows, 0 mismatches.
- `output/raw/` -- append-only raw transcripts, done markers, legal
  probes, k18cal brackets.

## Reproduce

```sh
# stage the pinned engines (byte-exact, sha256 in this MANIFEST), then:
bash scripts/measure_28120.sh [budget_seconds]
# k18cal END at halt (stop-exit gap): run the k18cal block manually.
python3 scripts/build_verdict.py
```
