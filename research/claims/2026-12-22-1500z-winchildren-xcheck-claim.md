# claim (1500z): battery-era WIN-children xcheck - independent fresh-cold reproduction of 162806 + 309954 + 45072, all node-exact, two-impl, second host instance

- Scope: disclosed cross-host reproduction xcheck of all three battery-era
  STOP_FIRST_WIN WIN children that lacked a second-instance reproduction:
  **162806** (class-6503, 1230z closure, 30M resolution), **309954**
  (class-8825, 0900z closure, 15M resolution), **45072** (class-12213,
  1450z closure, 15M resolution). NOT a battery claim: no battery, closure,
  verdict, README or battery-state action is taken on any in-flight kit.
  907132 (class-31157) already has its second-instance reproduction (0900z
  cross-host xcheck) and is not re-measured here.
- Host instance: the 1500z sandbox host (third environment; 2 cores,
  Node.js). Engines fetched from main and sha-verified byte-exact against
  the published MANIFEST pins before any run (jsreplay.js 845856175d3c...,
  third_impl.js 08ea958ff59c...). Every measurement is a separate fresh
  process (fresh 2^22 TT), fresh cold-start, fixed caps; no steering is
  possible with sha-pinned deterministic engines.
- k18cal bracket PASS on this host before any key: gate pp1/pp2 both
  node-exact `88,0,15000000,2,2794769`, third `2,3206199,1825665`
  ttOverwrites=66792 (published lineage pins).
- Results (machine comparison compare_xcheck_1500z.py, **173 checks,
  0 fails**; every replay/third field except wall time):
  1. **162806** (key 4035260450496053248:8, legal 100): legal probe 100;
     gate pp1..pp4 @15M 4/4 INDET budget-exhausted 15,000,000 nodes each;
     30M battery b1..b4 **WIN(1) 17,537,418 node-exact x4**; third A/B
     @30M pair-identical **WIN(1) 20,816,244, ttHits 10,868,983,
     ttOverwrites 16,621,940, clean**. Full protocol reproduction of the
     6503 closure claim values.
  2. **309954** (key 1441151880759607296:262208, legal 90): gate pp1..pp4
     @15M **WIN(1) 4,548,564 node-exact x4**; third A/B @15M
     pair-identical **WIN(1) 5,262,380, ttHits 2,914,322, ttOverwrites
     1,148,317, clean**. Matches the 8825 closure and per-key raws.
  3. **45072** (key 1297036709862572032:16385, legal 92): gate pp1..pp4
     @15M **WIN(1) 6,085,603 node-exact x4**; third A/B @15M
     pair-identical **WIN(1) 7,042,124, ttHits 3,900,816, ttOverwrites
     2,850,107, clean**. Matches the 12213 closure verdict CSV and
     raw-third rows.
- With this kit, **all four battery-era WIN children (907132, 309954,
  162806, 45072) have a second-host fresh-cold node-exact two-impl
  reproduction**. No WIN child rests on a single host instance anymore.
- Honest timeline: all stages were computed after the respective closure
  values were public (post-publication reproduction, which is what an
  independent verification is); determinism is guaranteed by the
  sha-pinned engines and fresh cold-starts, not by sequencing.
- Read-only planning context: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: CLOSED (xcheck complete; artifacts
  research/experiments/n11-battery-winchildren-xcheck-1500z-20261222/)
