# Anomaly resolution: 955799/956052 cross-key counter identity

Observed at ck3/ck5 of this kit (1345z session, 2026-12-27): keys
955799 and 956052 share every search counter (gate nodes 3,011,380
4/4, third nodes 3,507,777, ttHits 1,922,454, ttOverwrites 114,756)
despite different keys (lo 1152921504623626243 vs
1152921504623626498) and different legal counts (94 vs 99).
Resolved 15:14Z 2026-12-27: NOT a measurement bug; both LOSS(2)
proofs are sound. Same mechanism as the 29762-kit precedent
(anomaly-887434-886543-resolution.md, 0752z).

## Investigation (locally reproduced, 15:13-15:14Z)

- Keys re-verified from keys-34070.txt: 955799 -> lo
  1152921504623626243 (points {0,1,11,24,60}, legal 94); 956052
  -> lo 1152921504623626498 (points {1,8,11,24,60}, legal 99).
  The positions differ (stone 0 vs stone 8), and legalDerived
  matches expected on both (94/94, 99/99, engine probes). Not a
  key collision, not a lo->position bug.
- quads=95670 is a startup global (total forbidden quadruples
  over all 121 points), position-independent; identical on every
  key, not evidence of position sharing.
- cap=20,000 cold probes (third_impl instrumented copy
  _trace_impl.js, fresh TT each, canonical-key solve() traces):
  both traces are 20,001 entries, differ ONLY in the root entry
  (5:1000803,268435456,0,0 vs 5:1000902,268435456,0,0) and are
  byte-identical from entry 2 onward (20,000/20,000 entries,
  cmp-verified). Entry 2 is the same 6-stone canonical key
  6:1000903,268435456,0,0 on both.

## Mechanism

Both roots are 5-stone AND nodes (B to move). In both searches
the child ordering (TT-status, then child legal count, then
canonical key) selects the same first child: 955799's move 8 and
956052's move 0 both produce the SAME 6-stone position
{0,1,8,11,24,60} (canonical 0x1000903/0x10000000 lane pair, the
union of the two roots). That child is a proven A-loss
(result 2), so each AND root returns LOSS(2) immediately after
proving this single subtree (first-loss cutoff). The entire
measurement is the proof tree of the shared 6-stone position,
hence identical nodes/ttHits/ttOverwrites across the two keys.
The gate equality (3,011,380 4/4 on both keys) follows by
replica parity: the pinned jsreplay proves the same shared
refutation.

## Consequences

- ck1 (955799) and ck4/ck5 (956052) LOSS(2) rows stand; every
  invariant held within each key (gate 4/4 node-exact, third A/B
  pair-identical, legal derived==expected). No rework.
- Node counts for these two keys measure the shared refutation
  subtree, not per-key difficulty; the ledger records them as
  measured (no adjustment).
- Side product: the 6-stone position {0,1,8,11,24,60} (A to
  move) is proven A-loses with a 3,507,777-node third proof /
  3,011,380-node gate proof at 15M caps, memo-power 22.
- 11x11 empty board remains UNKNOWN. Verdicts NOT consumed.
  All rows adoption-pending scratch; WIN/LOSS adjudication is
  the chain owner's exclusive right.
