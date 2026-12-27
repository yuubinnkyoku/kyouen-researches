# n11 20111 closure xcheck (2100z, 2026-12-26): independent data-level audit of the published 20111 battery closure raws - 16/16 checks PASS

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's exclusive right.
- This is a **data-level audit only**: every check re-derives
  claims from the published raw files on main (gate/third/legal/
  done/stop/verdict/merged/k18cal). No engine was re-executed
  (this session had no native execution), so node-exactness here
  means internal consistency of the published raws, not an
  independent re-measurement. Cross-host re-measurement remains
  the stronger xcheck (see the 14497/7626/13190 WIN xchecks).

## What was audited

The 20111 battery closure (1845z session, STOP_AT_WIN terminal
3/62, 1 WIN child 556378): all 3 done keys' 5-file raw sets, the
merged raws, the verdict CSV and the k18cal brackets, as
published on main.

## Results: 16/16 PASS

- 556378 WIN(1) @15M: gate pp1-pp4 node-exact 5,612,674
  result=1 4/4; third A/B pair-identical verdict 1, nodes
  6,569,309 / ttHits 3,563,200 / ttOv 2,381,894; legal 98=98.
- 566234 LOSS(2) @15M: gate 4/4 node-exact 11,453,227 result=2;
  third A/B pair-identical 13,665,041 / ttHits 7,151,997;
  legal 102=102.
- 665373 LOSS(2) @30M battery: gate @15M 4/4 INDET
  budget-exhausted (nodes=15,000,000); 30M battery b1-b4
  node-exact 20,099,395 result=2 4/4; third A/B @30M
  pair-identical 24,284,372 / ttHits 12,247,473; legal 104=104.
- Verdict CSV: 3 rows, 0 gate-vs-third mismatch, third_pair
  identical on all rows; caps and node counts consistent with
  the raws (556378/566234 @15M, 665373 @30M).
- Merged raws: 16 gate rows / 6 third rows, keys in published
  priority order (665373, 556378, 566234).
- k18cal: 3 brackets (START r1 + START r2 post-env-reset + END),
  gate pp1/pp2 node-exact 2,794,769, third 3,206,199 / ttHits
  1,825,665 on all three.
- STOP_FIRST_WIN 556378 19:58:33Z consistent with the done
  marker; 566234/665373 in-flight completions after the stop
  (launch-race precedent) consistent with their later done
  timestamps (20:11:22Z / 20:18:40Z).
- Keys membership: the 3 kids are the top-3 priority keys of
  keys-20111.txt (sha256 981d12d6..., reproduced byte-exact in
  the 2045z queue kit).

## Files

- output/closure-audit-20111.csv (16 checks, all PASS)
- MANIFEST-sha256

Tip at fetch: 935b1a17633ff6267526449c31efaa6b5c61b2f9.
