# n11-23769 760030 third-party xcheck (0515z, 2027-01-01) - cross-lane independent re-measurement

Third-party (cross-lane) REMEASURE-type xcheck of the n11-23769 battery
ck29 WIN(1) CANDIDATE 760030 {23769} rank33 legal 99 (published 5262a948;
same-lane fresh-cold remeasure by the 0045z long-term lane in the
n11-23769-760030-remeasure-0140z-2027-01-01 experiment, full concordance).
This 0515z long-term lane session re-measures the key fresh-cold in a new
independent process tree (11 engine runs) and compares node-exact against
the published canonical rows fetched from main this session. Precedent:
the 0430z lane's n11-12016-xcheck-remeasure-0455z-20270101 (completed
closure) and the 9399/12124/14672/6526/34848 third-party xcheck lineage.
This is the first CROSS-LANE independent re-measurement of a WIN(1)
candidate whose adjudication is pending.

## Key

- 760030 (key 1152921504607928320:268435472, legal 99, quads 95,670),
  the 13th u63 WIN candidate. Battery halted at 44/63 since ck29
  (STOP_FIRST_WIN 01:29:44Z), adjudication pending, 19 keys unmeasured.

## Protocol

- Engines: the pinned jsreplay.js (845856175d...) / third_impl.js
  (08ea958ff5...), byte-copied from the in-sandbox 31764 kit and
  sha-verified against the published pins (identical to the 23769
  battery MANIFEST pins) by the sha_pin gate inside
  scripts/xcheck_one_23769.sh before every stage (ENGINE_SHA_DRIFT
  would abort).
- k18cal START bracket before the re-measure (05:20:05Z) and END
  bracket after it (05:38:41Z): all pins reproduced (gate pp1/pp2
  2,794,769 result=2 in both brackets; third 3,206,199/1,825,665
  ttOverwrites=66,792 clean). Engine calibration PASS.
- Full evidence chain re-measured fresh-cold, one independent node
  process per run: legal probe (cap=1); gate x1-x4 @15M; 30M battery
  y1-y4 (the published resolution structure: res15=0 -> 30M battery);
  third X/Y @30M. x*/y*/X/Y tags distinguish this lane's rows from
  the battery's pp*/b*/A/B.
- Comparison: node-exact on all replay fields and all third fields
  except tag and wall_s, vs the published canonical rows
  (research/experiments/n11-23769-battery-1735z-20261231/output/raw/
  {gate,third,legal,done}-760030.txt) fetched from main this session.
- Staged execution (one engine run per bash call, pairs in parallel
  on 2 CPUs) because background processes do not survive between
  calls in this environment; disclosed in scripts/xcheck_one_23769.sh.

## Result - ALL GATES PASS (scripts/xcheck_verify_23769.py, G1-G7 + N1-N6, exit 0, deterministic byte-identical rerun)

- G1 legal: derived 99 == expected 99, quads 95,670 == published.
- G2 gate x1-x4 @15M: 4/4 res=0 nodes=15,000,000 budget-exhausted
  INDET - identical to the published pp1-pp4 rows.
- G3 battery y1-y4 @30M: 4/4 node-exact 18,787,677 result=1 -
  identical to the published b1-b4 rows.
- G4/G5 third X/Y @30M: pair-identical WIN(1) 22,132,747/11,369,809
  clean, ttOverwrites=17,938,443, memoPower=22, quads=95,670 -
  identical to the published A/B rows (walls 142.34/142.00s on this
  host vs 149.52/145.69s published under battery load and 65.87/64.25s
  in the 0045z remeasure; wall_s excluded from comparison by design).
- G6 k18cal pins reproduced in both brackets.
- G7 WIN(1) reproduced on all 6 resolving rows (y1-y4 + X/Y).
- N1-N6 negative self-tests: the verifier's comparisons FAIL on
  deliberately tampered rows (node, result, tag-set, ttOverwrites,
  empty-set tampering) - fail-closed evidence.

11 fresh-cold independent node processes (1 legal + 4 gate + 4 battery
+ 2 third) reproduce the published 23769 ck29 evidence chain for
760030 node-for-node, in a third lane, on a third sandbox instance.

## Epistemic state

- 11x11 empty board: UNKNOWN. Nothing here changes that.
- The WIN(1) verdict is NOT consumed. This cross-lane xcheck
  strengthens the candidate's evidential standing (independent
  process tree, independent lane, independent sandbox, k18cal-
  bracketed engines) but does NOT adjudicate it: WIN/LOSS
  adjudication remains the chain owner's exclusive right.
- The 23769 battery remains halted (STOP_FIRST_WIN, adjudication
  pending); the runner must not be restarted while stop-first-win.txt
  stands. 19 keys remain unmeasured.
- All rows are adoption-pending scratch.
