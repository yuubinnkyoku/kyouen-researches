# n11 6203 third-60M battery — third-party xcheck (1000z session, 2026-12-13)

Third-party independent re-run of the 0900z session's 6203 third-60M
battery kit (commit d9daf9b0, rows r2263/r2267/r2268 of class 6203;
claim: the class-6203 third-indef corroboration-gap set is EMPTY
because all three rows resolve on the pinned third_impl.js at the
60M cap with A/B pair-identical protocol fields).

## Method

- Re-run from the published kit raws only: the six third
  measurements (A/B per row) were re-executed with the pinned
  third_impl.js (sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998,
  copy-verified against the battery kit's third/ pin) at the 60M cap
  in this session's container (independent of the 0900z container).
- k18cal third-prefix chain check before any row:
  `third,k18cal,5,88,88,2,3206199,1825665` reproduced (k18cal.third.txt).
- Comparison on protocol fields 1-8,10- (wall excluded) against the
  published battery outputs, per row and per side.

## Result: ALL 3 ROWS XCHECK_MATCH (6/6 runs)

- r2263: third,2263,5,97,97,2,31135358,16080685 — A/B/published
  identical (nodes 31,135,358; quads=95670; ttOverwrites=26941054;
  memoPower=22 all identical; walls 223.70/222.9x vs published
  227.08/257.10, excluded by protocol).
- r2267: third,2267,5,94,94,1,32370119,16996850 — A/B/published
  identical (ttOverwrites=28175815).
- r2268: third,2268,5,93,93,1,30339217,16237343 — A/B/published
  identical (ttOverwrites=26144913).

The 0900z session's EMPTY-corroboration-gap claim is INDEPENDENTLY
CONFIRMED: all three gate-resolved verdicts (r2263 LOSS(2) @26,185,778
gate-30M; r2267 WIN(1) @27,507,768; r2268 WIN(1) @25,817,476) now have
two-implementation agreement at the 60M third cap, reproduced
node-exact by a second container. The .err files carry only the Node
UNDICI experimental-agent warning (identical across all six runs,
harmless).

## Files

- scripts/xcheck60m_6203.sh — the xcheck driver (bash -n OK;
  resume-safe per-side guards; k18cal abort gate).
- scripts/gen_manifest.py — unchanged fleet copy.
- output/ — k18cal.third.txt, six rNNNN.third.{A,B}.60000000 raws
  (+ .err), xcheck60m.log (XCHECK_MATCH lines per row).
- third/third_impl.js — pinned engine copy (sha256 08ea958f...).
- MANIFEST-sha256 — 17 files, self excluded.

## Epistemic state

11x11 empty board remains UNKNOWN. No verdicts consumed; rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only;
nodes are df-pn ledger counts, not distances.
