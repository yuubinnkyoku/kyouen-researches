# n11 14168 lane third-party inflight preverify (00:55Z snapshot): ALL PASS

Read-only live snapshot and independent re-derivation of the 14168 lane
(mount `_n11-177th-class14168-lane/output/`, driver live under the
parallel session's reclaim 04f5c9e1 lineage; r5883 in flight at
snapshot time). This session is NOT the lane owner; nothing was
written to the lane dir; no exploration was re-run. Precedents:
third-party inflight preverify 14161 (3abfc488, this session, same
pattern), ad398fa2 (14171); the owner-side 14168 preverify d604b5d9
(23:16Z) covered 25 rows - the lane has advanced since and this
preverify independently re-derives the current state.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (including
14168) are UNKNOWN at all times. No verdict is consumed by this
preverify; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes/wall_s are df-pn bookkeeping,
not win/loss distance.**

## Result: PREVERIFY_OK=95, PREVERIFY_BAD=0 (2 runs byte-identical)

Snapshot: 402 files bounded at ~00:54Z; 30 gate-done rows, 29
third-done rows, all 59 done markers are pinned worklist rows
(probe-worklist sha `202992f5434aeeaa...`, class-14168 segment: 58
rows; 28 pending at snapshot).

- **Gate rows (30 = 6W/24L/0I)**: every `.done` verdict re-derived
  from its 4/4 pp replays at the done cap - result and node count
  node-exact against the done marker, key/legal/budget equal to the
  pinned worklist row (30/30 PASS).
- **Third rows (29 = 6W/23L/0I)**: every third row re-derived from
  its A/B raws - pair node-identical (fields 1-8,10-, wall
  excluded), verdict/nodes equal to the third.done marker, status
  clean, nodes < cap (29/29 PASS). No third-INDET row in the current
  14168 state (unlike 14161's r5778).
- **Two-impl agreement: 29/29** resolved-third rows (gate verdict ==
  third verdict on every row).
- **Lane log**: 42 START lines for worklist rows, all key/legal agree
  with the pinned worklist.
- **Hash manifest**: sha256 of all 239 consumed files recorded
  (output/hashes-manifest.txt); snapshot listing in
  output/snapshot.txt.

## Cross-class dupkey partner finding (machine-derived)

One done 14168 row has a dupkey partner in the pinned worklist:

- **r5871 == r1275 (class 12857): cross-class, cross-lane node-exact
  agreement, both implementations.** r1275 (12857 lane raws on this
  mount): gate WIN(1) @7,055,066 @15M 4/4 pp node-exact; third WIN(1)
  @8,238,527 @15M pair-identical. r5871 (14168): gate WIN(1)
  @7,055,066 @15M 4/4 node-exact; third WIN(1) @8,238,527 @15M
  pair-identical. Same key 1152921504607895584:67108866, identical
  node counts on gate AND third, measured independently by two
  different lane drivers. New closed-dup-group candidate for the
  next coverage census (adjudication belongs to the census lane).

## Files

- `preverify_14168.py` - snapshot-bounded from-scratch verifier (exit
  0, 2 runs byte-identical; snapshot stable within the minute).
- `output/preverify-output.txt` - full output, PREVERIFY_OK=95
  PREVERIFY_BAD=0.
- `output/snapshot.txt` - bounded dir listing (402 entries).
- `output/hashes-manifest.txt` - sha256 of all 239 consumed files.

check.py / build.py were not run (repo not fully fetched; convention
disclosure as in prior kits). No knowledge item was created or
changed. User's computer unreachable (scheduled task run).
