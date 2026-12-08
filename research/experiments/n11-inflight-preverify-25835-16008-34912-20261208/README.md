# n11 in-flight preverify 25835+16008+34912 (3 owned lanes, read-only, snapshot 17:29Z): 25835 48 gate-done / BAD=1 known r985 artifact; 16008 46 done BAD=0; 34912 41 done BAD=0

Experiment date: 2026-12-08 (~17:29Z snapshot, pushed ~17:40Z).
Session: the 16:41Z long-term-lane session that owns all three
lanes (25835 rank 1, 16008 rank 2, 34912 rank 4; reclaimed at
62bed4cb after the 16:41Z reset wave; same session as the 221st
re-parse 00dc5e28, the 234th re-parse 5787b680, the 235th
re-parse 6cb3c2ea, the 231st extended re-parse 596e06a8, the
233rd kit re-parse f448cf24, the 232nd kit re-parse a06a439f,
and the 34912 in-flight preverify 28e0081f).

Parser: the fixed `preverify_lane.py` (byte-identical to
`research/experiments/n11-lane-preverify-25835-16008-20261208/scripts/preverify_lane.py`,
commit 1228f1f1; local sha256
`707a762c1d509302dfc4267527f6ee286600e824b1f77aaf0c8b4b05397fdbf9`),
from-scratch, read-only, lane assemble/consolidate scripts NOT
used. Reports published byte-exact (sha256-verified against the
generating run before push; MANIFEST-pinned).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class (25835,
16008, 34912 included) UNKNOWN at all times. No verdict is
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only.**

## Snapshot results (17:29Z)

- **25835** (53 rows, 969-1021): 48 gate-done = 36 WIN / 10 LOSS
  / 2 gate-indef-30m (r985, r1009); 5 pending (r1017-r1021);
  r1016 gate WIN @30M (25,074,499), third pair in flight at
  snapshot. BAD=1: `r985: done=indef but transcript result=1` -
  the KNOWN artifact already flagged at bc65310c and resolved as
  no-conflict: the lane dir holds the 12-07 EXPLORATORY 100M
  transcripts (result=1) beside the stale 30M indef marker; the
  pinned 235th host kit (9a083773) reproduces those node counts
  exactly and resolves r985 WIN(1) @100M two-impl; second-host
  re-parse 6cb3c2ea. Not a new defect; disclosed for the closeout.
  External resolutions to cite at closeout: r989 -> 221st kit
  (re-parse 00dc5e28), r985 + r1009 -> 235th kit (re-parse
  6cb3c2ea).
- **16008** (55 rows, 1616-1670): 46 gate-done = 9 WIN / 37 LOSS
  / 0 indef; 9 pending (r1662-r1670). BAD=0. New since the 17:09Z
  parallel preverify: r1661 (LOSS two-impl, node-exact).
- **34912** (54 rows, 1342-1395): 41 gate-done = 41 WIN / 0 LOSS
  / 0 indef; 13 pending (r1383-r1395); r1382 gate WIN @15M,
  third pair in flight at snapshot. BAD=0. New since the 17:10Z
  preverify: r1381 (WIN two-impl, node-exact).

All measured rows re-derive with 4/4 gate node-exactness,
third-pair node-identity, worklist key agreement, and
two-implementation agreement (gate result == third result),
except the disclosed r985 marker artifact above.

check.py / build.py not run (no repo checkout in sandbox;
n11-lane convention). No knowledge item created or changed.
