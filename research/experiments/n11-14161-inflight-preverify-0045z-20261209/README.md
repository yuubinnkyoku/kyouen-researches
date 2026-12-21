# n11 14161 lane third-party inflight preverify (00:45Z snapshot): ALL PASS

Read-only live snapshot and independent re-derivation of the 14161 lane
(mount `_n11-220th-class14161-lane/output/`, driver live under the
parallel session's reclaim 04f5c9e1 lineage; r5779 third side in flight
at snapshot time). This session is NOT the lane owner and NOT the
14161 owner session; nothing was written to the lane dir; no
exploration was re-run. Precedents: third-party inflight preverifies
ad398fa2 (14171), b2f8ca92 (14161), 8da547d8 (14170, owner-side).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (including
14161) are UNKNOWN at all times. No verdict is consumed by this
preverify; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes/wall_s are df-pn bookkeeping,
not win/loss distance.**

## Result: PREVERIFY_OK=130, PREVERIFY_BAD=0 (2 runs byte-identical)

Snapshot: 561 files bounded at ~00:44Z; 42 gate-done rows, 41
third-done rows, all 83 done markers are pinned worklist rows
(probe-worklist sha `202992f5434aeeaa...`, class-14161 segment: 58
rows; 16 pending at snapshot).

- **Gate rows (42 = 8W/34L/0I)**: every `.done` verdict re-derived
  from its 4/4 pp replays at the done cap - result and node count
  node-exact against the done marker, key/legal/budget equal to the
  pinned worklist row (42/42 PASS).
- **Third rows (41 = 6W/34L/1I)**: every resolved third row
  re-derived from its A/B raws - pair node-identical (fields 1-8,10-,
  wall excluded), verdict/nodes equal to the third.done marker,
  status clean, nodes < cap, facts equal to the worklist (40/40
  PASS). The single INDET row is r5778 (below).
- **Two-impl agreement: 40/40** resolved-third rows (gate verdict ==
  third verdict on every row).
- **r5778 (the lane's first third-INDET row)**: gate re-derived as
  **WIN(1) @29,379,147 @30M, 4/4 pp node-exact** (key
  1153062242095202336:66, legal 105, matching the e34920cf prereg); third
  A-side runlimit:cap at both caps (15,000,001 @15M; 30,000,001,
  second 15,105,256 @30M); third.done `0 30000001 30000000 indef`.
  The external 60M battery for this row is preregistered (e34920cf,
  00:30:23Z) and in flight by the 14161 owner session - not touched
  here.
- **Lane log**: 47 START lines for worklist rows, all key/legal agree
  with the pinned worklist.
- **Hash manifest**: sha256 of all 335 consumed files recorded
  (output/hashes-manifest.txt); snapshot listing in
  output/snapshot.txt.

## Cross-class dupkey partner findings (machine-derived)

Three done 14161 rows have dupkey partners in the pinned worklist:

1. **r5755 == r1272 (class 12857): cross-class, cross-lane node-exact
   agreement, both implementations.** r1272 (12857 lane raws on this
   mount): gate WIN(1) @9,974,293 @15M 4/4 pp node-exact; third
   WIN(1) @11,769,370 @15M pair-identical. r5755 (14161): gate WIN(1)
   @9,974,293 @15M 4/4 node-exact; third WIN(1) @11,769,370 @15M
   pair-identical. Same key 1152921504607895584:66, identical node
   counts on gate AND third, measured independently by two different
   lane drivers. This dup group is machine-confirmed WIN(1)
   node-exact end-to-end (a new closed-dup-group candidate for the
   next coverage census; census adjudication belongs to the census
   lane).
2. **r5772 == r583 (class 13758)**: r5772 re-derived here as LOSS(2)
   @2,912,845 @15M (gate 4/4 node-exact, third LOSS(2) @3,337,342
   pair-identical, two-impl agree); the r583=r5772 group was already
   closed LOSS(2) node-exact in the 2345Z coverage census - this
   preverify independently re-derives the 14161 side and is
   consistent.
3. **r5779 == r636 (class 14103)**: r5779 gate re-derived here as
   WIN(1) @7,307,912 @15M 4/4 node-exact (third side in flight at
   snapshot). The r636 raws are not on this mount; partner agreement
   not checked here (honest note; 14103 closeout data lives with its
   own kits).

## Files

- `preverify_14161.py` - snapshot-bounded from-scratch verifier (exit
  0, 2 runs byte-identical; snapshot stable within the minute).
- `output/preverify-output.txt` - full output, PREVERIFY_OK=130
  PREVERIFY_BAD=0.
- `output/snapshot.txt` - bounded dir listing (561 entries).
- `output/hashes-manifest.txt` - sha256 of all 335 consumed files.

check.py / build.py were not run (repo not fully fetched; convention
disclosure as in prior kits). No knowledge item was created or
changed. User's computer unreachable (scheduled task run).
