# n11 pin-horizon batch 41: r2026 INDEF-third group resolved via third-cap escalation + far-row r30015 full dup pin (0315z cont., 2026-12-16 0350z)

Session: 0315z long-lane continuation (same session as b38/b39).
Claim-before-measure: commit 715c1da2 (03:51:47Z) <
PINHZ41_START 03:52:13Z.

## Scope

The r2026 standing-exclusion group (exactly 2 members, string key
comparison):

- Partner r2026 (serving class 22637, probe worklist line 2027,
  s5_index 719957, key 1152921504875548672:16, legal 90), measured
  by the 210th class-22637 lane: gate 15M battery 4/4 node-exact
  INDET, gate 30M battery 4/4 node-exact result=1 nodes=29,074,428;
  third INDEF at both caps (runlimit:cap at budget.n 15,000,001 /
  30,000,001), third.done `indef`, no B-side per lane convention.
- Far r30015 (serving class 22309, probe worklist line 30016, same
  s5_index, same key, legal 90). UNSTAGED before this batch (no
  class-22309 lane; no markers in the 03:15:18Z whole-mount walk).
  First measurement.

## Phase 1: partner third-cap escalation (protocol extension, disclosed)

The 30M third exhausted its tick budget without resolving while
the host gate resolved the same key at 29,074,428 nodes. On the
b36-b39 cross-cap far rows the third/host node ratio was ~1.19,
predicting third resolution near ~34.6M ticks. The pinned
third_impl.js was run on the partner key at cap 40,000,000:

- A side: result=1, budget.n=34,311,625, clean (no runlimit).
- B side: node-identical on fields 1-8,10- (wallS excluded).
- r2026.third.esc.done: `1 34311625 40000000 pair-identical`.
- Cross-implementation verdict agreement: third result=1 == gate
  result=1 (verdict level; node counts differ by design).
- Actual third/host ratio 34,311,625/29,074,428 = 1.180, inside the
  predicted band. The 60M ladder step was not needed.

This is the first third-cap escalation in the pin-horizon program.
The 40M cap is outside the pinned 15M/30M lane protocol and is
disclosed as such in the claim; the chain-owner may reject the
escalated third as pin evidence, in which case the group reverts to
gate-only status (both gate batteries below remain fully within
protocol).

## Phase 2: far-row r30015 full dup pin

- gate 15M battery: 4 independent fresh-cold passes, 4/4
  node-exact, fields 4-8 = `90,0,15000000,0,15000000` — identical to
  the partner's 15M battery (INDET, node-for-node).
- gate 30M battery: 4/4 node-exact, fields 4-8 =
  `90,0,30000000,1,29074428` — identical to the partner's decisive
  battery.
- third A/B pair at the escalation cap 40M: node-identical on
  fields 1-8,10-, result=1 nodes=34,311,625 ttHits=18,026,428
  ttOverwrites=30,117,321 — identical to the partner's escalated
  third on fields 3-8,10- (row id and wallS excluded).
- PINHZ41_CONFLICT 0; no NOT_NODE_EXACT / PAIR_MISMATCH /
  HARD_ERROR findings. Wall time 12 min 42 s (single invocation,
  setsid background, no resumes).

The r2026==r30015 dup group is upgraded to FULLY-VERIFIED at the
r5947==r597 standard, and the key 1152921504875548672:16 now has
2-implementation coverage (host gate result=1 @29,074,428 + third
result=1 @34,311,625, verdict-level agreement).

## r634 group (the other standing exclusion): decision, no measurement

Deferred to the staged 185th class-14102 lane: r3338 is inside the
lane segment (rows 3284-3339, full class) with the gate-only pin
obligation documented (r3338==r634, gate 15M result=2 @7,230,832,
143rd gate lane). When the lane runs, r3338 also receives the
standard gate+third battery as a class-14102 row. No side
measurement this session; launch priority is the coordinator's call.

## Contents

- output/ (26 files): measure.log + partner escalation 3 files +
  far row 2 gate batteries (16 files) + gate fields 2 + done 1 +
  third pair 2 + third.done 1.
- input/ (3 files): r30015.input.csv (printf form) + worklist
  lines for r2026 and r30015 (pinned worklist
  sha256 202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa).
- scripts/ (2 files): measure_pinhz41.sh (sha256-pinned in the
  verifier) + verify_pinhz41.py (PINHZ41_OK checks below).
- MANIFEST-sha256.

## Verification

verify_pinhz41.py: PINHZ41_OK, 3 runs byte-identical, stderr empty.
Primary sources only: kit output, partner lane raws re-read from
the knowledge mount, the pinned worklist, the pinned driver.

## Disclosure

- Verdicts are NOT consumed; all rows remain adoption-pending
  scratch. result=1/2 is a per-row engine result, not a board
  verdict. No WIN/LOSS claims are made.
- The 11x11 empty board remains UNKNOWN.
- check.py/build.py not run (no repo checkout; customary
  disclosure).
