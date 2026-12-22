# n11 battery-era WIN-children xcheck (1500z, 2026-12-22): independent
# fresh-cold reproduction of all three battery-era WIN children (162806,
# 309954, 45072) on a second host instance, two-impl, node-exact

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All rows here and in the source batteries
  are adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
  alone. This kit adds cross-host determinism evidence only.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The n11 battery era has produced exactly three STOP_FIRST_WIN WIN children
so far: 907132 (class 31157, 0750z closure), 309954 (class 8825, 0900z
closure), 162806 (class 6503, 1230z closure) and 45072 (class 12213, 1450z
closure). 907132 already has a second-host fresh-cold node-exact
reproduction (0900z cross-host xcheck, compare_xcheck.py 6 checks 0 fails).
This kit provides the missing second-instance reproductions for the other
three, in one session, on a third environment (the 1500z sandbox host
instance: 2 cores, Node.js, engines fetched from main and sha-verified
before any run):

- **162806** (key 4035260450496053248:8, legal 100, class-6503 WIN child,
  dual-service 4364+6503, 30M resolution): full protocol reproduction.
  legal probe 100; gate pp1..pp4 @15M 4/4 INDET budget-exhausted
  15,000,000 nodes each (node-exact); 30M battery b1..b4 fresh-cold
  **WIN(1) 17,537,418 node-exact x4**; third A/B @30M pair-identical
  **WIN(1) expansion 20,816,244, ttHits 10,868,983, ttOverwrites
  16,621,940, clean**. Every field matches the published closure claim and
  costchild-verdict-6503.csv row.
- **309954** (key 1441151880759607296:262208, legal 90, class-8825 WIN
  child, single-service, 15M resolution): legal probe 90; gate pp1..pp4
  @15M **WIN(1) 4,548,564 node-exact x4**; third A/B @15M pair-identical
  **WIN(1) expansion 5,262,380, ttHits 2,914,322, ttOverwrites 1,148,317,
  clean**. Matches the published 8825 closure and per-key raws.
- **45072** (key 1297036709862572032:16385, legal 92, class-12213 WIN
  child, single-service, 15M resolution): legal probe 92; gate pp1..pp4
  @15M **WIN(1) 6,085,603 node-exact x4**; third A/B @15M pair-identical
  **WIN(1) expansion 7,042,124, ttHits 3,900,816, ttOverwrites 2,850,107,
  clean**. Matches the published 12213 closure verdict CSV and raw-third
  rows.

k18cal bracket PASS on this host instance before any key measurement: gate
pp1/pp2 both node-exact `88,0,15000000,2,2794769`, third
`2,3206199,1825665` ttOverwrites=66792 (published lineage pins).

Machine comparison: scripts/compare_xcheck_1500z.py transcribes the
published expected values from the closure claims / verdict CSVs / per-key
raws and checks every replay and third field except wall time:
**173 checks, 0 fails** (output/compare-out.txt).

## Staging and determinism

- Engines fetched from main (closed class-6503 kit), sha256-verified
  byte-exact against the published MANIFEST pins before any run:
  jsreplay.js 845856175d3c..., third_impl.js 08ea958ff59c....
- Every measurement is a separate fresh process (fresh 2^22 TT), fresh
  cold-start, fixed caps, no steering possible (sha-pinned deterministic
  engines). Wall times differ across hosts; node counts, verdicts, ttHits
  and ttOverwrites do not.
- scripts/run_xcheck_1500z.sh documents the exact command sequence used
  (gate rows in the raws were produced by the same commands, run
  2-parallel on 2 cores; ordering within a raw file is not part of the
  comparison - each row carries its pass tag).

## Honest timeline

The 162806 stage (gate 4x15M + battery 4x30M + third A/B @30M) was
computed after the 1230z closure values were public; the 309954 stage
after the 0900z closure; the 45072 stage after the 1450z closure ckB.
No pre-registration is claimed: this is a post-publication reproduction,
which is exactly what an independent verification is. Determinism is
guaranteed by the sha-pinned engines and fresh cold-starts, not by
sequencing.

## Session log

research/log/2026-12-22-winchildren-xcheck-1500z.md.
Claim: research/claims/2026-12-22-1500z-winchildren-xcheck-claim.md.
