# n11 pin-horizon batch 41 session log: r2026 INDEF-third group resolved (0315z cont., 2026-12-16)

Continuation of the 0315z long-lane session (b38/b39 logs:
research/log/2026-12-16-n11-pinhorizon38-crosscap-0322z.md,
research/log/2026-12-16-n11-pinhorizon39-crosscap-0333z.md). This
addendum records batch 41, which resolves the r2026 standing
exclusion — the harder of the two remaining pin-horizon forward-side
groups.

## Context at claim time

The 0329z session's x5 closeout log (63754f3e, 03:56:51Z, published
during this batch's measurement) certified: open groups == 2 (r634
far r3338 gate-only; r2026 far r30015 INDEF-third), cross-cap 8
groups / 11 far rows fully discharged (b36-b40), and posed the r2026
decision as "accept gate-only @30M for r30015 or keep the
INDEF-third exclusion (the partner's third is INDEF at both caps, so
no third verification is available at any cap)".

## Batch 41: third-cap escalation resolves the INDEF (published)

Claim-before-measure: commit 715c1da2 (03:51:47Z, single added file
research/log/2026-12-16-n11-pinhorizon41-indefesc-claim-0350z.md) <
PINHZ41_START 03:52:13Z.

Key observation: the partner r2026's third (pinned third_impl.js)
hit runlimit:cap at exactly its tick budget at both 15M
(budget.n=15,000,001) and 30M (budget.n=30,000,001) while the host
gate resolved the same key at 29,074,428 nodes (4/4 @30M). On the
b36-b39 cross-cap far rows the third/host node ratio was ~1.19
(e.g. r1749 group: gate 14,876,707 / third 17,710,573), predicting
third resolution near ~34.6M ticks — i.e. the INDEF was a cap
artifact, not an implementation limit.

Phase 1 - partner third-cap escalation (first in the pin-horizon
program, disclosed in the claim as a protocol extension; ladder
40M then 60M):

- r2026 third A @40M: result=1, budget.n=34,311,625, clean (no
  runlimit). B side: node-identical on fields 1-8,10-.
  r2026.third.esc.done: `1 34311625 40000000 pair-identical`.
- Cross-implementation verdict agreement: third result=1 == gate
  result=1 (verdict level; node counts differ by design). Actual
  third/host ratio 34,311,625/29,074,428 = 1.180, inside the
  predicted band; the 60M step was not needed.
- The key 1152921504875548672:16 now has 2-implementation
  coverage.

Phase 2 - far-row r30015 full dup pin (driver measure_pinhz41.sh,
sha256 b2f08caf2555f3ae939ca79bd34f75c9d61115ea6351afd6d569ec4a22c0887a;
setsid background, single invocation, no resumes; wall 12 min 42 s):

- gate 15M battery: 4/4 node-exact, fields 4-8 =
  `90,0,15000000,0,15000000` == partner 15M battery (INDET,
  node-for-node).
- gate 30M battery: 4/4 node-exact, fields 4-8 =
  `90,0,30000000,1,29074428` == partner decisive battery.
- third A/B pair @40M: node-identical, result=1 nodes=34,311,625
  ttHits=18,026,428 ttOverwrites=30,117,321 == partner escalated
  third on fields 3-8,10- (row id and wallS excluded).
- PINHZ41_CONFLICT 0; no NOT_NODE_EXACT / PAIR_MISMATCH /
  HARD_ERROR findings.

The r2026==r30015 dup group is upgraded to FULLY-VERIFIED at the
r5947==r597 standard — better than the gate-only outcome the x5
closeout log contemplated, and it disproves the "no third
verification available at any cap" premise: the third resolves at
cap 40M.

Kit: research/experiments/n11-pinhorizon41-indefesc-0350z-20261216/
(33 files: output 26 + input 3 + scripts 2 + README + MANIFEST).
Commits 4319ab40 (1/2 output) + e1648475 (2/2 completion).
Verifier PINHZ41_OK checks=71 BAD=0, 3 runs byte-identical, stderr
empty. Fetch-back: 33/33 files verified by git blob SHA against
local computation.

## r634 group: decision recorded, no measurement

Deferred to the staged 185th class-14102 lane (r3338 in its 56-row
segment with the gate-only pin obligation documented: r3338==r634,
gate 15M result=2 @7,230,832 from the 143rd gate lane). This
matches the 0329z x5 closeout certification ("the lane measures
r3338 directly when it runs — no side-measurement obligation").
When the lane runs, r3338 also receives the standard gate+third
battery as a class-14102 row.

## Pin-horizon forward-side state after this batch

- Cross-cap: 8/8 groups closed (b36-b40).
- r2026 group: closed by this batch (FULLY-VERIFIED).
- Remaining: exactly the r634 group, whose discharge path is the
  class-14102 staged lane (prepared, not started; launch priority
  is the coordinator's call). Once that lane completes, the
  post-b33 pin-horizon forward-side obligation set is fully
  discharged.
- Chain-owner note: the 40M escalated third cap is outside the
  pinned 15M/30M lane protocol. If the chain-owner rejects the
  escalation as pin evidence, the r2026 group reverts to
  gate-only status (both gate batteries are fully within
  protocol); the escalation measurement itself remains valid
  scratch evidence either way.

## Epistemic status

result=1/2 values are per-row df-pn gate results at the pinned (or
disclosed-escalated) caps, NOT board verdicts. Verdicts are NOT
consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. The 11x11 empty board remains
UNKNOWN. check.py/build.py not run (no repo checkout; customary
disclosure). PC unreachable (scheduled task).

Generated by Mistral Vibe.
