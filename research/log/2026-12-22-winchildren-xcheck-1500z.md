# 2026-12-22 winchildren xcheck (1500z session, long-term lane)

Session: 1500z long-term lane. Task: continue the 11x11 weak-solution
long lane per the standing instruction (verify small proofs, keep
certificates independently verifiable, do not consume verdicts).

## Context at session start (15:04Z)

- Latest main checked (AGENTS.md, claims listing, recent commits). u61
  band queue head: ranks 110-123 all staked/closed/skipped (9809 staked by
  the 1450z session, in flight; 12213 closed by the 1450z session with WIN
  child 45072; 6503 closed 1230z with WIN child 162806; 8825 closed 0900z
  with WIN child 309954). Multiple battery sessions actively pushing.
- This session has no access to the battery host, so no battery was
  staked. Highest-value work doable from here: independent verification of
  the battery-era WIN children (only 907132 had a second-instance
  reproduction; 309954, 162806, 45072 did not).

## What was done

1. Engines fetched from main (closed class-6503 kit), sha256-verified
   byte-exact against the published MANIFEST pins (jsreplay.js
   845856175d3c..., third_impl.js 08ea958ff59c...). Reconstructed in the
   sandbox host (2 cores, Node.js).
2. k18cal bracket PASS: gate pp1/pp2 node-exact 88,0,15000000,2,2794769;
   third 3206199/1825665 ttOverwrites=66792 (published lineage pins).
3. 162806 (6503 WIN child, 30M resolution, full protocol): legal probe
   100; gate 4/4 INDET @15M budget-exhausted 15,000,000 x4; 30M battery
   b1..b4 WIN(1) 17,537,418 node-exact x4; third A/B @30M pair-identical
   WIN(1) 20,816,244 / ttHits 10,868,983 / ttOv 16,621,940 clean. ~23 min
   wall on 2 cores.
4. 309954 (8825 WIN child): gate 4/4 WIN(1) 4,548,564 node-exact; third
   A/B WIN(1) 5,262,380 / 2,914,322 / ttOv 1,148,317 clean.
5. 45072 (12213 WIN child): gate 4/4 WIN(1) 6,085,603 node-exact; third
   A/B WIN(1) 7,042,124 / 3,900,816 / ttOv 2,850,107 clean.
6. compare_xcheck_1500z.py transcribes the published expected values and
   machine-checks every field except wall time: **173 checks, 0 fails**.

## Result

All four battery-era WIN children now have a second-host fresh-cold
node-exact two-impl reproduction (907132 via the 0900z xcheck; 309954,
162806, 45072 via this kit). The WIN-side evidence base of the battery era
no longer depends on any single host instance.

## Epistemic state

- 11x11 empty board: UNKNOWN (unchanged). Verdicts NOT consumed; every
  row is adoption-pending scratch; WIN/LOSS adjudication is the chain
  owner's alone. This xcheck adds cross-host determinism evidence only.
- check.py/build.py not run (no repo checkout; n11-lane convention). PC
  unreachable (scheduled task).

## Lessons

- (a) The sandbox host runs the pinned JS engines at usable speed
  (gate ~200K nodes/s, third ~320K expansions/s on 1 core): a full 30M
  WIN-child protocol reproduction (gate 4x15M + battery 4x30M + third
  A/B @30M, ~160M nodes total) fits in ~23 min wall on 2 cores. Future
  sessions can use this environment for bounded verification work
  (single-key xchecks, bracket validation), not for full batteries.
- (b) The published "third A/B pair-identical X/Y" notation is
  expansion/ttHits, not A/B node counts: A and B rows are identical
  deterministic runs. Reading the per-key raw file before writing the
  comparison avoided a false expectation.
- (c) bash calls cap at 300s: the 4x15M gate stage of an INDET key must
  be split into 2-parallel batches. Planning the run layout around the
  300s ceiling before starting avoids mid-flight rework.

## Resume notes

- The u61 band queue continues past rank 123 (9809, in flight by 1450z);
  the next unclaimed class needs a claims-listing re-check before any
  stake (battery sessions are consuming the queue quickly).
- Citation-closable classes (u61: 26782/7486/9435; u62: 31765/26779/
  29201/12253) remain adjudication-pending; verdicts not consumed.
- The registry in-flight sweep can be re-aggregated when further kits
  publish verdict CSVs (12213's CSV landed at 15:25Z, after the 1450z
  addendum; next re-aggregation should pick it up: 57 rows, 1 WIN 45072).
- Artifacts: research/experiments/n11-battery-winchildren-xcheck-1500z-20261222/
  (kit), research/claims/2026-12-22-1500z-winchildren-xcheck-claim.md.
