# n11 dup-key group preverify r5755==r1272 / r5871==r1275 (third-party, read-only, 24/24 PASS)

Session: 2026-12-09 ~03:45Z long-term-lane session. This closes the
carry-over item "reflect dup group candidates r5755==r1272 and
r5871==r1275 into the next census" from the 00:50/00:55Z preverify
kits: both groups are now machine-confirmed from primary on-disk
lane outputs, published as
`research/experiments/n11-dup-group-preverify-r5755-r5871-20261209/`
for the next census to cite.

## Findings (all from primary sources, no snapshot reuse)

- r5755 (14161 lane) == r1272 (12857 lane): input.csv byte-identical
  (sha256 3685da02f7fe7b5d...), worklist key
  1152921504607895584:66:92 identical, gate 4/4 node-exact WIN(1)
  @9,974,293 @15M on both sides, third A/B pair-identical WIN(1)
  @11,769,370 (second 6,310,944) on both sides, done markers equal.
- r5871 (14168 lane) == r1275 (12857 lane): input.csv byte-identical
  (sha256 2b694bd09a2038f2...), worklist key
  1152921504607895584:67108866:92 identical, gate 4/4 node-exact
  WIN(1) @7,055,066 @15M on both sides, third A/B pair-identical
  WIN(1) @8,238,527 (second 4,536,006) on both sides, done markers
  equal.
- 24 checks (12 per group: D1 input-sha, K worklist-key, G1-G4 gate
  node-exact per pass, GD done-equal, TA/TB third node-identical,
  TP A/B pair-identical x2, TD third-done-equal): 24 PASS, 0 FAIL.
  Determinism re-run byte-identical.

## Effect

Two additional closed dup-key groups beyond the 56 groups of the
2345Z census edition, for the next census's own re-gather to apply.
Both duplicate sides are already two-impl closed, so this is pure
bookkeeping/compute-saving (no owed computation either side) and a
cross-lane determinism check of the pinned engine (only row-id and
wall-clock fields differ, by design).

No closeout-queue reordering is claimed; the census parser decides
queue effects. Verdicts are NOT consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. Standard 11x11 empty board and every closure class
(incl. 14161/14168/12857) remain UNKNOWN.

(check.py/build.py not run; no repo checkout; computer unreachable.)
