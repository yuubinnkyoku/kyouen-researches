# Exploratory 100M battery results (r735, r750, r985)

All three gate-indef-30m rows resolve at the 100M budget, with
two-implementation agreement (gate df-pn binary + third_impl.js).
Measurement records only: verdicts are NOT consumed, the rows remain
adoption-pending scratch, and the standard 11x11 empty board remains
UNKNOWN.

| row | class | key (lo:hi) | legal | gate 100M (4/4 node-exact) | third A/B pair 100M (node-identical) |
|-----|-------|-------------|-------|---------------------------|--------------------------------------|
| r735 | 31600 | 1152921505162592256:32768 | 95 | **WIN(1)** @ 32,945,919 nodes | WIN(1) @ 39,376,032 nodes |
| r750 | 31600 | 1152921538966585856:2214592512 | 95 | **WIN(1)** @ 40,378,802 nodes | WIN(1) @ 48,250,683 nodes |
| r985 | 25835 | 1152921504606983168:8 | 91 | **WIN(1)** @ 33,210,132 nodes | WIN(1) @ 39,762,602 nodes |

## Gate battery (4 independent fresh-cold passes @100M)

Replay fields 4-8 (legal,is_or,budget,result,nodes), identical across
all 4 passes of each row:

- r735: `95,0,100000000,1,32945919` (pp1-pp4; wall 241-247 s per pass)
- r750: `95,0,100000000,1,40378802` (pp1-pp4; wall 254-296 s per pass)
- r985: `91,0,100000000,1,33210132` (pp1-pp4; wall 188-261 s per pass)

Result code 1 = WIN (df-pn proof for the row), 0 = INDET. All three
rows were INDET at the 30M runlimit in the pinned lane batteries
(4/4 node-exact there too); each resolves just above the 30M cap at
100M, consistent with the 158th-host precedent (r818 LOSS @ 31.2M,
r847 WIN @ 33.2M gate nodes).

## Third-implementation A/B pairs (@100M cap)

Fields 1-8,10- compared (wallS excluded); A and B sides byte-identical
per row:

- r735: `third,r735x100m,5,95,95,1,39376032,20389337,...` (A==B)
- r750: `third,r750x100m,5,95,95,1,48250683,24218137,...` (A==B)
- r985: `third,r985x100m,5,91,91,1,39762602,20271822,...` (A==B)

The third implementation resolves the same WIN(1) verdict for all
three rows (its own node bookkeeping differs from the gate binary, as
with k18: 3,206,199 vs 2,794,769 nodes).

## Calibration on this host (before any row)

- Gate binary (sha256 36542394eb3f7ab0...), k18 2 passes:
  `88,0,15000000,2,2794769` both, equal to the lane150 pinned
  expectation.
- third_impl.js (sha256 08ea958ff59c3234...), k18 1 pass:
  `third,k18cal,5,88,88,2,3206199,1825665` prefix, equal to the
  lane150 pinned expectation.
- Both lanes' pinned assets are sha-identical (31600 and 25835 lanes
  carry the same binary and the same third_impl.js).

## What this does and does not mean

- The three rows leave the gate-indef-30m state: at a 100M budget
  each has a 4/4 node-exact WIN(1) gate proof and a node-identical
  WIN(1) third-impl pair. These are the strongest measurement records
  these rows have had.
- Nothing here consumes a verdict: adoption of WIN for these rows
  belongs to the chain owner's consolidation (the 160th-ledger
  process). All rows stay adoption-pending scratch.
- The 11x11 empty board, the 19 roots, the two-stone root {60,27},
  the third move {100,108}, S2 and every closure class remain
  UNKNOWN.
