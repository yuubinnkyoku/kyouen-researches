# n11-34513-battery-1500z / resume 1910z -- class 34513 cost-child battery (COMPLETE at stop-at-first-WIN)

Class 34513 (r6 fail-closed queue, viable_rank 49 under ifadopted_r6/r6w), 57
class-exclusive unknown cost children, direct df-pn measurement per the
published claim-before-battery
(research/claims/2026-12-19-1500z-34513-battery-claim.md) and the 1910z resume
claim (research/claims/2026-12-19-1910z-34513-resume-claim.md).

## Status: COMPLETE at stop-at-first-WIN, 18/57 measured

- **WIN child 960478** (key `1152921504616296448:0`, legal 83, worklist
  priority position 18) -- two-impl:
  - gate: 4/4 fresh-cold passes @15M node-exact, all result=1 (WIN)
    @7,875,243 nodes.
  - third: A/B pair at the resolving cap pair-identical (wallS excluded),
    both result=1 (WIN) @9,288,426 nodes / 4,987,425, ttOverwrites=5,094,129.
  - independent re-verification (raw-reverify-1910z.txt): fresh-cold rv1
    gate pass node-exact (result=1 @7,875,243) + rvA/rvB third pair
    node-exact on all fields (result=1 @9,288,426 / 4,987,425,
    ttOverwrites=5,094,129).
  - STOP_AT_WIN=1 halt at 19:35:36Z (18/57 done), stop-first-win.txt.
- **34513 excluded_now projection (adoption-pending)** under measurement
  adoption. Verdicts NOT consumed; WIN/LOSS adjudication is chain-owner
  only. Class-level closure is NOT claimed.
- Measured so far: 18 keys, all LOSS(2) except the WIN child 960478:
  960575/958493/958865/959231/951457(15M INDET -> 30M battery
  b1-b4 @16,721,037)/857867/439721/864118/952410/959554 (1500z session,
  checkpoints 0-3) + 959835(in-flight completion)/960066/938734/798917/
  354312/807533/940447 (1910z resume, all LOSS(2) two-impl). Remaining
  39 keys unmeasured (no measurement claim on them in this battery).
- k18cal brackets: published START (1500z) + resume-1910z + END-1910z
  (raw-k18cal-end-1910z.txt, run manually after the stop-at-first-WIN exit
  per the 2315z/2330z known-gap lesson), all pin checks byte-exact:
  gate `88,0,15000000,2,2794769`, third
  `third,k18cal,5,88,88,2,3206199,1825665`.
- costchild-verdict-34513.csv: 18 rows, gate==third verdict agreement and
  A/B pair identity 18/18 (0 mismatches), built by scripts/build_verdict.py
  (class-adapted in the 1910z commit from the published 34297 version; the
  1500z kit shipped it unadapted), deterministic 2x byte-identical,
  sha256 5d6e82ee69ff82f58c7e900b074c7fbd6de7df0badd6ebd6cce3083b94364f0c.
- Engines (sha-verified before any measurement, fail-closed pins in the
  driver): jsreplay.js
  845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df,
  third_impl.js
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.
- Session history: 1500z claim + checkpoints 0-3 (10/57 + 959835 gate
  pp1-pp3 banked, last commit db803a36 15:59:35Z); 1910z resume claim
  (audit-first re-parse of the published raw: 47 gate rows, 0 WIN) ->
  checkpoints 1-3 (959835/960066/938734/798917/354312/807533/940447 all
  LOSS(2) two-impl) -> slice 4: 960478 WIN -> halt -> manual END bracket ->
  re-verification -> verdict CSV.
- Epistemic state: 11x11 empty board UNKNOWN (unchanged). check.py /
  build.py not run (no repo checkout; n11-lane convention). PC unreachable
  (scheduled task).
