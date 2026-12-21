# n11 14165 inflight preverify kit (10:50Z edition, lane owner per reclaim b9642804)

Read-only, snapshot-bounded, from-scratch re-derivation of every done row in the
14165 lane (`_n11-176th-class14165-lane/output/`) from the raw replays, run while
the lane driver is live (relaunched 10:38:17Z by this session, deadline 12:45Z).
Nothing is written to the lane dir.

This kit replaces the local-scratch `preverify_14165.py` lost in the ~09:44Z env
reset. Per the lesson recorded then ("publish important scripts BEFORE running
them"), the script itself was published to main first (commit 32b5c1f4), then
run twice. The script is adapted from `preverify_14171.py` (14171 closeout
preverify kit b9e44c92, 171 OK) with **S8 added**: machine check of the pinned
dup-partner predictions (`dup-partner-predictions.txt`, pinned 08:52:06Z before
the driver reached those rows; third-party pin verification 2bcb3210).

## Result (run 1 / run 2)

- `PREVERIFY_OK=140 PREVERIFY_BAD=0` (both runs), exit 0 both.
- Snapshot: 39 gate-done rows, 39 third-done rows (r5796-r5834 complete at
  snapshot; driver on r5835).
- Gate distribution 8W/31L/0I; third 7W/31L/1I; **two-impl agreement 38/38
  resolved-third rows, 0 conflicts**.
- The single third-INDEF row is **r5796** (gate WIN(1) @25,477,263 @30M,
  third runlimit @30M in-lane): two-impl OPEN *within the lane* and **closed
  externally** by the third-60M battery kit **210a6b6d** (third WIN(1)
  @30,404,725 @60M A/B node-identical), second-session re-parse **07335f59**.
  The script's S5 note prints the generic chain-owner message; this README
  records the external closure explicitly.
- S8 dup partners: r5813==r1285 gate byte-exact MATCH (2 5379289 15000000) and
  r5830==r588 gate byte-exact MATCH (2 4227341 15000000) re-confirmed from
  primary raws; r5838==r641 / r5844==r5791 / r5850==r5906 / r5851==r2775 not
  yet reached by the driver, pinned expectations re-verified byte-exact against
  the partner lanes' current raws; r5853==r5964 OPEN mutual (both sides
  unmeasured at snapshot).
- run1 vs run2 differ ONLY in the S1 snapshot file-count lines (571 vs 573
  files: the live driver completed r5834's third pair between the runs). Every
  verification line is byte-identical. Artifacts (snapshot.txt,
  hashes-manifest.txt) are from run 2.

## Files

- `preverify_14165.py` -- published before first run (32b5c1f4); sha256
  9843276148dc83ce462aee6a2cbba2e49395ec46ccd9cf82dbe496fb0b4492ce
- `output/preverify-output.txt` -- run 1
- `output/preverify-output-run2.txt` -- run 2
- `output/snapshot.txt` -- run 2 snapshot listing (573 entries)
- `output/hashes-manifest.txt` -- run 2 sha256 manifest of every file read (326)
- `MANIFEST-sha256` -- pins for all kit files

Epistemic state: 11x11 empty board UNKNOWN; class 14165 UNKNOWN; verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only; nodes are df-pn bookkeeping, not win/loss or distance.
