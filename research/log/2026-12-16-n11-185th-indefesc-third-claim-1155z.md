# n11 185th class-14102 lane indef-row third-cap escalation claim (1155z, 2026-12-16)

Claim-before-measure for the four INDEF rows left by the completed
185th class-14102 lane (LANE14102_DONE 09:09:52Z, 56/56 rows,
harvest kit n11-185th-lane-harvest-0910z-20261216). No prior claim
covers these escalations (commit search r3294/r3333/r3310/r3326
returns only audit/harvest kits; the only third-cap escalation
precedent is pin-horizon batch 41, claim 715c1da2).

## Scope (4 rows, lane raws re-read on the knowledge mount this session)

- r3294 (indef-third; gate decisive): key 1154328879490400290:0,
  legal 100. Gate 30M battery 4/4 node-exact result=2 nodes=26,587,382
  (r3294.done "2 26587382 30000000"). Third A INDET at both caps
  (15M and 30M runlimit:cap, budget.n=30,000,001), third.done
  "0 30000001 30000000 indef", no B side per lane convention.
- r3333 (indef-third; gate decisive): key 1189231776602522624:64,
  legal 87. Gate 30M 4/4 node-exact result=1 nodes=26,138,845.
  Third A INDET at both caps, third.done "0 30000001 30000000 indef".
- r3310 (complete-INDEF): key 1154346471676444704:0, legal 91. Gate
  INDET at 15M and 30M (done "0 30000000 30000000 indef"). Third A
  INDET at 30M (runlimit:cap).
- r3326 (complete-INDEF): key 1189236174649032704:64, legal 99. Gate
  INDET at both caps, third A INDET at 30M.

## Plan (third-impl only this session; disclosed environment limit)

Phase 1 - indef-third rows r3294/r3333: pinned third_impl.js
(sha256 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998,
mount lane copy re-hashed this session) A side at cap 40,000,000;
if A resolves (result 1 or 2), B side at the same cap plus pair
node-identity check on fields 1-8,10- (wallS excluded). If A is
INDET at 40M, one further escalation to 60,000,000 (b41 ladder
disclosure). Prediction, disclosed as a prediction only: the lane's
25 resolved rows put third/gate node ratio in 1.146..1.206, so
r3294 third ~30.5-32.0M and r3333 third ~30.0-31.5M ticks; both
under the 40M cap.

Phase 2 - complete-INDEF rows r3310/r3326: third A side at cap
40,000,000 as ladder data (B side + pair check iff A resolves).
The gate-side escalation (indef100m battery precedent, e.g.
_n11-r1009-indef100m-battery-20261208) is NOT possible this
session: every host_bin copy on the mount is dirent-only this turn
(open() ENOENT, re-verified on 4 lane/bank/kit copies), so no gate
pass can run. Disclosed as an environment limitation, not a
protocol choice. Cross-impl agreement for r3310/r3326 therefore
cannot be certified this session even if the third resolves; the
gate battery remains open for a session with binary access.

Calibration: k18cal third pass (pin prefix
"third,k18cal,5,88,88,2,3206199,1825665") before any measurement.
The k18cal gate passes are skipped (binary unavailable), disclosed.

## Disclosures

- The 40M/60M third caps are outside the pinned 15M/30M lane
  protocol. This is the third-cap escalation protocol extension of
  b41 (claim 715c1da2), applied here to lane-residue rows for the
  first time. The chain-owner may reject escalated thirds as
  two-impl evidence; the lane's own 15M/30M raws are unchanged.
- Verdicts are NOT consumed; all rows remain adoption-pending
  scratch; result=1/2 is a per-row engine result, not a board
  verdict. No WIN/LOSS claims are made.
- The 11x11 empty board remains UNKNOWN.
- Outputs go to a fresh bank dir on the knowledge mount; the 185th
  lane directory is read-only for this session (no lane raw is
  modified).
- Parallel-run etiquette: latest main re-fetched before this push;
  the 1150z session holds the class-8247 lane resume claim and the
  1105z census session is active; neither overlaps this scope.

Session: 1155z long-term lane.
