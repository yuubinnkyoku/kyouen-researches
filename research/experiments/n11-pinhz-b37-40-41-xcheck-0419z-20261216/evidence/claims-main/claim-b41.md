# n11 pin-horizon batch 41 claim: r2026 group INDEF-third resolution attempt via third-cap escalation + far-row r30015 dup pin (0315z cont., 2026-12-16 0350z)

Claim-before-measure for the r2026 group, one of the two remaining
standing pin-horizon groups after the cross-cap program (b36-b40,
with b37-reclaim and b40 in flight by the 0329z session as of this
claim).

## Scope (exactly-2-member group)

- Partner: r2026 (serving class 22637, probe worklist line 2027,
  s5_index 719957, key 1152921504875548672:16, legal 90), measured
  by the 210th class-22637 lane: gate 15M battery 4/4 node-exact
  INDET (fields 4-8 = `90,0,15000000,0,15000000`), gate 30M battery
  4/4 node-exact decisive result=1 nodes=29,074,428
  (`90,0,30000000,1,29074428`); third third_impl.js A-side INDEF at
  both caps (15M: budget.n=15,000,001 runlimit:cap; 30M:
  budget.n=30,000,001 runlimit:cap), third.done marked `indef`, no
  B-side per lane convention for INDEF thirds.
- Far: r30015 (serving class 22309, probe worklist line 30016, same
  s5_index 719957, same key, legal 90). UNSTAGED: no class-22309
  lane directory exists; no r30015 markers in the 03:15:18Z
  whole-mount walk (6,546 lines). First measurement.

## Plan (two phases, this session)

Phase 1 - partner third-cap escalation (protocol extension,
disclosed): the third's 30M run exhausted exactly its tick budget
(runlimit:cap at budget.n=30,000,001) without resolving, while the
host gate resolved the same key at 29,074,428 nodes. On the
cross-cap far rows measured in b36-b39 the third/host node ratio
was ~1.19 (e.g. r1749 group: gate 14,876,707 / third 17,710,573),
predicting third resolution near ~34.6M ticks. This batch runs the
pinned third_impl.js on the partner key at cap 40,000,000 (A side;
B side + pair-identity check if A resolves). If A is INDEF at 40M,
escalate once more to cap 60,000,000. If still INDEF at 60M, record
the tightened bound and skip the far-row third (gate-only fallback
question remains open for the chain-owner).

Phase 2 - far-row r30015 full dup pin: gate 15M battery 4 passes
(expected 4/4 node-exact INDET, matching the partner's 15M
battery), gate 30M battery 4 passes (expected 4/4 node-exact
result=1 nodes=29,074,428, matching the partner's decisive
battery), and, iff Phase 1 resolved, third A/B pair at the same
escalated cap (expected node-identical to the partner's escalated
third on fields 3-8,10-, row id and wallS excluded).

Expected ledgers pinned verbatim from the 210th lane raws
(re-read on the knowledge mount this session; 4-pass agreement
re-verified per battery).

## Group disclosures

- Both members of the group are exactly these two rows (string key
  comparison, 1731z erratum 83cf1608 convention).
- The 40M/60M third caps are NOT part of the pinned 15M/30M lane
  protocol; this is the first third-cap escalation in the
  pin-horizon program. It is disclosed as such and the
  chain-owner may reject the escalated third as pin evidence; the
  gate batteries at 15M/30M remain fully within protocol.
- Verdicts are NOT consumed; all rows remain adoption-pending
  scratch; result=1/2 is a per-row engine result, not a board
  verdict. No WIN/LOSS claims are made.
- The 11x11 empty board remains UNKNOWN.

## r634 group (the other standing exclusion) - decision recorded, no measurement

The X5R36 strategy question for r634 (gate-only partner, far r3338,
class 14102 staged=YES) is answered by the staged 185th
class-14102 lane README: r3338 IS in the lane's segment (rows
3284-3339, full class) with the pin obligation documented
(PIN OBLIGATION gate-only: r3338==r634, gate 15M result=2
@7,230,832 from the 143rd gate lane). Decision: defer r634's far-row
pin to the 185th lane (prepared, not started; launch priority is
the coordinator's call); no side measurement this session. When the
lane runs, r3338 additionally receives the standard gate+third
battery as a class-14102 row, potentially upgrading the key beyond
the partner's gate-only status.

Session: 0315z long-lane continuation (same session as b38/b39).
