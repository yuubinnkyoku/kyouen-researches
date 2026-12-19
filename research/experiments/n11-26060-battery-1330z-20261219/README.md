# n11 class-26060 battery (1330z, 2026-12-19): direct df-pn measurement of
the 57 unknown cost children of class 26060 - viable_rank 45 under
ifadopted_r6/r6w, the next unclaimed r6 fail-closed queue item after 16635
(1315z, COMPLETE); 22886 claimed by the parallel 1255z session (long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** Every row here is adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's only.
- "26060 excluded_now" would be a PROJECTION conditional on measurement
  adoption, not a class-level closure.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## Target and keys

Class 26060: viable_rank 45 in the u57 worklist kit
(`n11-next-bracket-r6-u57-worklist-0530z-20261219`), unknown_now 57.
Keys: the 57 class-26060 rows of
`next-bracket-children-r6-u57.csv` (priorities 5..2626). **2
dual-service keys disclosed**: 799516 (`1152956688995749888:0`, legal
82, serves 25487+26060; 25487 in flight 2010z) and 534523
(`1153238163972456448:0`, legal 80, serves 15831+26060; already
measured LOSS(2) two-impl by the 1245z 15831 battery - re-measured
fresh-cold here as a same-session node-exact cross-check). Priorities 5
and 7, measured first. The other 55 keys are serves_count 1
(class-exclusive; no 1500z winchild key). Machine cross-checked at
staging: orderExact 57/57 on s5_index/key/legal (keys written directly
from the CSV extraction; a first hand-transcribed attempt failed the
orderExact check and was discarded); 0 key-level overlap against every
other u57 row; 0 duplicate keys. Mean legal 95.8 (min 80, max 104).

Claim pushed before the battery:
`research/claims/2026-12-19-1330z-26060-battery-claim.md` (commit
0569c68).

## Protocol (n11 lane convention, unchanged)

- k18cal bracket before and after; pins: gate
  `88,0,15000000,2,2794769` (2 passes node-exact), third
  `third,k18cal,5,88,88,2,3206199,1825665` (ttOverwrites=66792).
  START bracket: PASS (both pins byte-exact). END bracket: run
  manually at halt (known stop-exit gap).
- gate: 4 fresh-cold passes @15M node budget, node-exact on replay
  fields; 4/4 INDET -> 30M battery (4 passes).
- third: pinned third_impl.js A/B pair at the resolving cap,
  node-identical on fields 1-8,10- (wallS excluded); third INDET at the
  gate's resolving cap -> A30/B30 escalation @30M (mechanized).
- STOP_AT_WIN=1 only. Engines: same pins as all prior batteries
  (jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c...), staged
  from the published 1030z 7397 kit (6c49e0dd lineage), sha-verified
  in-session before any measurement (byte-exact).

## Status (COMPLETE - 49/57 measured, WIN child 816226, stop-at-first-WIN halt)

- k18cal START bracket: PASS (both pins byte-exact). Resume bracket
  (1700z session, post env-reset): PASS (`raw-k18cal-resume-1700z.txt`;
  gate pin `88,0,15000000,2,2794769` node-exact on both passes, third
  pin `third,k18cal,5,88,88,2,3206199,1825665` byte-exact,
  ttOverwrites=66792). Second resume bracket (1815z, post second
  env-reset): PASS (`raw-k18cal-resume-1815z.txt`; same pins,
  gate node-exact on both passes, third byte-exact,
  ttOverwrites=66792). Third resume bracket (2030z session,
  cross-session resume after the 1900z session moved to class-17061):
  PASS (`raw-k18cal-resume-2030z.txt`; same pins, gate node-exact on
  both passes, third byte-exact, ttOverwrites=66792).
- 49/57 keys measured, 48 LOSS(2) two-impl + **1 WIN child 816226**
  (verdict CSV 49 rows, 0 gate==third mismatches, 0 pair
  mismatches): the 2 dual-service keys
  (799516 LOSS(2) - serves 25487+26060; **534523 LOSS(2) -
  same-session node-exact cross-check vs the 1245z 15831 kit PASS:
  gate @2,100,457 / third @2,368,698 both exact**), then 450281,
  816236, 773011, 775823, 778632, 781340, 783988, 786441, 788842,
  791095, 793299, 795514, 801480, 803421, 804979, 806161, 807886,
  809586, 811142, 815408, 722488, 49538, 724961, 815600, 815527,
  815474, 815927, 613086, 269239, 815934, 815849, 815753, 815665,
  163227, 537138, 669851, 816225, 816232, 763726, 672249, 562301,
  816234, 816233, 816229, 816228, 816227 - all
  LOSS(2). **WIN child 816226**
  (`1161928704935460864:67108864`, legal 92, worklist priority 48):
  gate 4/4 fresh-cold node-exact WIN(1) @5,989,235 @15M, third A/B
  pair-identical WIN(1) @7,009,135 / 3,685,213,
  ttOverwrites=2,816,849; independently re-verified in-session
  (`raw-rv-816226.txt`: gate rv1 fresh-cold node-exact WIN
  @5,989,235, third rvA/rvB node-exact on all fields except wallS)
  -> STOP_AT_WIN halt at 49/57 (21:01:49Z). Heaviest key so far: 537138 (gate @14,125,805 / third
  @16,768,842 nodes - **the first 30M-escalation key of this battery**:
  third A/B INDET at the gate's 15M cap (runlimit, 15,000,001 nodes
  both), mechanized A30/B30 escalation @30M resolved LOSS(2) with
  A30==B30 node-identical; build_verdict NOTE row present). Prior
  heaviest 724961 (gate @10,743,792 / third @12,592,438, resolved
  @15M; one host timeout kill mid third-B disclosed, resume-safe
  skip grep completed the pair on relaunch).
- **Checkpoint-2 README list slip (disclosed in the 1700z resume
  claim, commit 5a591636)**: the checkpoint-2 status list named
  803421 among the 15 done keys, but at that point 803421 was
  mid-flight (pp1/pp2 only, no done marker) and 450281 was the
  omitted 15th; the append-only raw transcripts and the verdict CSV
  are authoritative. 803421 is now fully measured (LOSS(2) two-impl,
  this checkpoint) and 450281 is restored to the list.
- **1700z resume session**: kit re-staged from the published
  checkpoint-2 state (MANIFEST sha256 ALL-VERIFIED byte-exact before
  any measurement), then 8 keys measured: 803421 (pp3/pp4 + third
  A/B completed the mid-flight key), 804979, 806161, 807886, 809586,
  811142, 815408, 722488 - all LOSS(2) two-impl @15M. One background
  driver launch was killed by the sandbox process-group cleanup
  before any pass completed (disclosed; zero effect - the resume-safe
  skip grep found no partial rows and re-ran the pass cleanly).
- **Environment reset disclosure (~13:21Z, post checkpoint 1)**: the
  sandbox execution host failed (Koyeb remote) and the local work dir
  was lost. Re-staged from the published checkpoint-1 kit (engine sha
  pins re-verified byte-exact before any further measurement; 5 done
  markers + all raw transcripts restored from main). Lost with the
  work dir: 5 unpublished keys (778632, 781340, 783988, 786441, 788842,
  all LOSS(2) pre-reset) - **all 5 re-measured post-reset from
  scratch** (fresh-cold, all LOSS(2) two-impl again). Fourth
  independent confirmation of the resume-safe protocol (cf. 1910z,
  0648z, 1030z sessions); every-checkpoint publication again meant zero
  loss of published measurements.
- **Second environment reset disclosure (~18:11Z, post checkpoint 4)**:
  the Koyeb remote host failed again and the local work dir was lost
  (second reset this session). Re-staged from the published
  checkpoint-4 kit (all 104 files MANIFEST sha256 ALL-VERIFIED; the
  verdict CSV needed a CRLF restore after the fetch normalized it to
  LF - caught by the sha check, fixed, re-verified). Lost with the
  work dir: 2 unpublished keys (269239, 815934, both LOSS(2)
  pre-reset) - **both re-measured post-reset from scratch**
  (fresh-cold, both LOSS(2) two-impl again, node counts identical to
  the pre-reset run: 3,073,488 / 3,120,442 gate). k18cal resume
  bracket post-reset: PASS (`raw-k18cal-resume-1815z.txt`; gate pin
  `88,0,15000000,2,2794769` node-exact on both passes, third pin
  byte-exact, ttOverwrites=66792). Fifth independent confirmation of
  the resume-safe protocol; every-checkpoint publication again meant
  zero loss of published measurements.
- **2030z resume session (cross-session, this checkpoint)**: the
  1900z session left the battery at 42/57 (checkpoint 6, 15ce04e4)
  and moved to class-17061; the 1910z session was on class-12249.
  Audit-first re-parse of the published raw BEFORE the claim: 168
  gate replay rows = 42 keys x 4 passes, 0 WIN, 0 INDET, 86 third rows
  all pair-identical (the 2 non-LOSS third rows are the known 537138
  15M-INDET pair escalated A30/B30 @30M LOSS(2)), verdict CSV 42 rows
  0 mismatches - no closure-by-audit opportunity, measurement
  continues (claim
  `research/claims/2026-12-19-2030z-26060-resume-claim.md`, commit
  bb38aa9f). Kit re-staged from the published checkpoint-6 state (143
  files MANIFEST sha256 ALL-VERIFIED; the verdict CSV again needed a
  CRLF restore after the fetch normalized it to LF - caught by the
  sha check, fixed, re-verified; engine sha pins byte-exact before
  any measurement). Then 6 keys measured, all LOSS(2) two-impl @15M:
  562301 (the mid-flight key of checkpoint 6, legal probe already
  published; gate 4/4 node-exact @5,773,946 / third A/B
  pair-identical @6,757,830, ttOverwrites=2,568,290), 816234
  (gate @6,457,011 / third @7,507,127), 816233 (gate @4,435,463 /
  third @5,163,887), 816229 (gate @4,691,671 / third @5,467,781),
  816228 (gate @4,443,046 / third @5,169,346), 816227 (gate
  @3,786,003 / third @4,370,561). Two foreground slice timeouts
  (295s host cap) mid-key were disclosed: 816234 at pp3 and the first
  562301 slice; the resume-safe skip grep completed both keys
  cleanly on relaunch with zero re-measurement.
- Legal probes 49/49 derived == expected.
- k18cal END bracket (manual, at halt, known stop-exit gap): PASS
  (both gate passes node-exact `88,0,15000000,2,2794769`, third pin
  `third,k18cal,5,88,88,2,3206199,1825665` byte-exact,
  ttOverwrites=66792; `k18cal-end.done` present).
- Battery halted at 49/57 by stop-at-first-WIN (816226). The 8
  unmeasured keys (816231, 816230, 816030, 816235, 485542, 405886,
  315101, 214682) are all serves_count 1 (class-exclusive) and carry
  no frontier value under the WIN-child exclusion projection.
  Outcome: **26060 excluded_now under measurement adoption**
  (adoption-pending projection, NOT a class-level closure; verdicts
  NOT consumed; WIN/LOSS adjudication is the chain owner's only).
  Checkpoint published per
  the every-slice-batch discipline; the battery continues from this
  state.

## Files

- `scripts/measure_26060.sh` -- the 7397-lineage driver (class id and
  header replaced; K26060 markers, NKEYS=57, keys-26060.txt);
  resume-safe.
- `scripts/jsreplay.js`, `scripts/third_impl.js` -- pinned engines
  (sha256 in the MANIFEST; lane pins).
- `scripts/build_verdict.py` -- verdict CSV builder (7397 lineage,
  class id replaced).
- `input/keys-26060.txt` -- the 57 keys in priority order.
- `input/gate-*.csv`, `input/k18.csv` -- engine inputs.
- `output/costchild-verdict-26060.csv` -- final verdict rows (49).
- `output/raw/` -- append-only raw transcripts, done markers, legal
  probes, k18cal brackets, `raw-rv-816226.txt` (WIN-child independent
  re-verification), `stop-first-win.txt`.
