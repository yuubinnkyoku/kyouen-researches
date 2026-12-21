# n11 14170 inflight preverify kit (10:50Z edition, lane owner per reclaim b9642804)

Read-only, snapshot-bounded, from-scratch re-derivation of every done row in the
14170 lane (`_n11-178th-class14170-lane/output/`) from the raw replays, run while
the lane driver is live (relaunched 10:38:22Z by this session, deadline 12:45Z).
Nothing is written to the lane dir.

This kit replaces the local-scratch `preverify_14170.py` lost in the ~09:44Z env
reset. Per the lesson recorded then ("publish important scripts BEFORE running
them"), the script itself was published to main first (commit 32b5c1f4), then
run twice. The script is adapted from `preverify_14171.py` (14171 closeout
preverify kit b9e44c92, 171 OK) with **S8 added**: machine check of the pinned
dup-partner predictions (`dup-partner-predictions.txt`, pinned 09:04:00Z by the
claim-7d38da26 session; third-party remaining-queue pin verification aab72372;
earlier-verified pairs carry expectations from the dup-group verify kit
de8a7c1f and supplements E 0fee1943 / F 877cd268).

## Result (run 1 / run 2)

- `PREVERIFY_OK=178 PREVERIFY_BAD=0` (both runs), exit 0 both; the two runs are
  byte-identical (same sha256).
- Snapshot: 52 gate-done rows, 52 third-done rows (r5912-r5962 complete at
  snapshot; driver on r5963).
- Gate distribution 10W/40L/2I; third 8W/39L/5I; **two-impl agreement 47/47
  resolved-third rows, 0 conflicts**.
- INDET rows, honest in-lane scope with external closures:
  - r5919 gate WIN(1) @24,981,947 / third INDET @30M -> 237th third-60M kit
    (WIN(1) @30,197,281 @60M)
  - r5931 gate WIN(1) @26,656,768 / third INDET -> kit 89859915
    (WIN(1) @31,921,560 @60M)
  - r5952 gate LOSS(2) @29,529,339 / third INDET -> kit 616fb772
    (LOSS(2) @35,827,250 @60M)
  - r5950 full-INDET @30M -> indef-100M kit 216f91f6 (gate LOSS(2) @36,145,025
    @100M 4/4 + third A/B node-identical LOSS(2) @42,860,613 @100M)
  - r5961 full-INDET @30M -> **indef-100M battery IN FLIGHT** (prereg
    1bfc6cce published before launch; launched 10:41:43Z by this session);
    two-impl OPEN at snapshot time
- S8 dup partners: r5929==r1278 (gate+third), r5947==r597 (gate),
  r5954==r649 (gate), r5960==r5794 (gate+third) all byte-exact MATCH from
  primary raws; r5967==r5910 / r5969==r2779 not yet reached, pinned expectations
  re-verified byte-exact against partner lanes' current raws; r5964==r5853 OPEN
  mutual (14165 side unmeasured at snapshot).

## Files

- `preverify_14170.py` -- published before first run (32b5c1f4); sha256
  d2cf4d7c4633695a81c4253bed8a22c0b71bf107165982270470448e4539a4c0
- `output/preverify-output.txt` -- run 1
- `output/preverify-output-run2.txt` -- run 2 (byte-identical to run 1)
- `output/snapshot.txt` -- snapshot listing (754 entries)
- `output/hashes-manifest.txt` -- sha256 manifest of every file read (445)
- `MANIFEST-sha256` -- pins for all kit files

Epistemic state: 11x11 empty board UNKNOWN; class 14170 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only; nodes are df-pn bookkeeping, not win/loss or distance.
