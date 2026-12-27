# Anomaly resolution: 887434/886543 cross-key counter identity

Disclosed in the ck5 commit message (b8330bc9): keys 887434 and
886543 share every search counter (gate nodes 3,631,345 4/4,
third nodes 4,220,451, ttHits 2,321,776, ttOverwrites 395,829)
despite different keys (lo 1152921573326325890 vs
1152921573326325763) and different legal counts (107 vs 94).
Resolved 0752z 2026-12-27: NOT a measurement bug; both LOSS(2)
proofs are sound.

## Investigation (locally reproduced, 0745-0752Z)

- Keys re-verified from keys-29762.txt: 886543 -> lo
  1152921573326325763 (points {0,1,11,36,60}, legal 94);
  887434 -> lo 1152921573326325890 (points {1,7,11,36,60},
  legal 107). The positions differ (stone 0 vs stone 7), the
  canonical D4 keys differ (lane0 0x803 vs 0x882), and
  legalDerived matches expected on both (94/94, 107/107, engine
  probes). Not a key collision, not a lo->position bug.
- quads=95670 is a startup global (total forbidden quadruples
  over all 121 points), position-independent; it is identical
  on every key and is not evidence of position sharing.
- cap=2,000,000 cold probes (third_impl, fresh TT each): both
  keys ttHits 1,033,950 / ttOverwrites 863 identical at the cap.
- 20,000-entry solve() canonical-key traces (instrumented
  copy, cap=20,000): the two traces differ ONLY in the root
  entry (5:803,10000010,0,0 vs 5:882,10000010,0,0) and are
  identical from entry 2 onward.

## Mechanism

Both roots are 5-stone AND nodes (B to move). In both searches
the child ordering (TT-status, then child legal count, then
canonical key) selects the same first child: 886543's move 7
and 887434's move 0 both produce the SAME 6-stone position
{0,1,7,11,36,60} (canonical 883,10000010,0,0, the union of the
two roots). That child is a proven A-loss (result 2), so each
AND root returns LOSS(2) immediately after proving this single
subtree (first-loss cutoff). The entire measurement is the
proof tree of the shared 6-stone position, hence identical
nodes/ttHits/ttOverwrites across the two keys. The gate
equality (3,631,345 4/4 on both keys) follows by replica
parity: the pinned jsreplay proves the same shared refutation.

## Consequences

- ck1 (886543) and ck5 (887434) LOSS(2) rows stand; every
  invariant held within each key (gate 4/4 node-exact, third
  A/B pair-identical, legal derived==expected). No rework.
- Node counts for these two keys measure the shared refutation
  subtree, not per-key difficulty; the ledger records them as
  measured (no adjustment).
- Side product: the 6-stone position {0,1,7,11,36,60} (A to
  move) is proven A-loses with a 4,220,451-node third proof /
  3,631,345-node gate proof at 15M caps, memo-power 22.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.
  All rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.