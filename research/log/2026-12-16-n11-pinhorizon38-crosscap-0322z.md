# n11 pin-horizon batch 38 cross-cap session log (0315z, 2026-12-16)

Session of the 0315z long-lane run. Two outputs: (1) an independent
third-party xcheck of the b36 cross-cap kit that reached the same
conclusions as the parallel 0311z sibling xcheck (not published,
duplicate; recorded below), and (2) batch 38, the third cross-cap
closure batch (r740 group, both far rows), claimed, measured, and
published.

## 1. Independent b36 xcheck (duplicate of the 0311z sibling, not published)

The session built a complete X0-X5 xcheck of the b36 kit
(`research/experiments/n11-pinhorizon36-crosscap-0250z-20261216/`,
claim a921473f) from primary sources: X0 (40 kit output files
byte-exact vs the bank via git blob SHA against a fresh API listing)
+ X1 (published verifier re-run 3x byte-identical on independently
staged kit, PINHZ36_OK checks=107 BAD=0) + X2 (fresh implementation,
90 checks: partner ledgers re-read from lane raws, far rows
node-exact on gate fields4-8 and third fields 3-8,10-, byte-level
strengthening far-vs-partner third differs only at rowid+wallS) +
X3/X4 (41 checks: claim-before-measure 02:35:07Z < 02:35:30Z, claim
doc byte-identical on main, UNSTAGED, fleet pins re-hashed, cheapest
cross-cap selection re-derived from lane raws) + X5 (7 checks: fresh
03:15:18Z walk, 6,546 lines, open set 7 groups / 10 far rows).
Total 285 checks BAD=0, every script run twice byte-identical.

While this xcheck was being staged for publication, the parallel
0311z session published its own b36 xcheck kit
(`research/experiments/n11-pinhz-b36-xcheck-0311z-20261216/`,
3d2c2bd6 / c67c3136 / 809c5b8d, 195 checks BAD=0, 03:16:57Z -
03:17:07Z). The two independent xchecks agree on every layer
(X0 40/40 byte-exact, X1 PINHZ36_OK 107 x3, X2 partner node-exact,
X3/X4 claim audit, X5 open set). Per the no-duplicate rule the
locally produced kit was NOT pushed; the agreement is recorded here
as a cross-validation fact (two independent xcheck implementations,
same conclusions).

Session erratum (pre-publication, disclosed): the first X3/X4 draft
transcribed the third_impl.js fleet pin with a dropped '0'
(a054680cc vs a0546800cc) — the same lesson as the 0245z session
(hand-written constants) — and counted resume STARTs in the X4
order check. Both fixed to re-derive from primary sources before the
recorded runs.

## 2. Batch 37 race (not touched)

The session prepared a batch-37 claim (r8793==r1632, r43784==r1033)
but the push hit a non-fast-forward; the fresh main showed the
parallel 0253z continuation had claimed the identical batch 37 at
03:21:13Z (00593845). Per the claim-first rule, batch 37 was not
touched by this session.

## 3. Batch 38: r740 group closure (published)

Claim-before-measure: commit 25501e7f (03:21:49Z, single added file
research/log/2026-12-16-n11-pinhorizon38-crosscap-claim-0322z.md)
< PINHZ38_START 03:22:07Z.

Scope: both far rows of the cheapest remaining cross-cap group after
batch 37 — the r740 group (3-member: partner r740 + far r30418 +
far r49628, key 1152921505160503296:32768, legal 78), partner gate
13,844,050 < r1749 14,876,707 < r1768 14,993,767. Partner ledger
re-read from _n11-150th-class31600-lane/output/ (gate 4-pass
agreement and third A/B pair identity re-verified before pinning).
Both far rows UNSTAGED (no lane dir for classes 31584/31328; no
markers on the mount per the 03:15:18Z walk).

Measurement (driver measure_pinhz38.sh, deterministic adaptation of
the published b36 driver, sha256
3e25e98ae733ae329cd29db8a0429e5c7ea1b123bd6fd4751be8c6ea64a47e25;
setsid background launch, single invocation, no resumes):

- r30418: gate 4/4 @15M node-exact result=1 nodes=13,844,050 ==
  partner ledger (GATE_PARTNER_MATCH); third A/B pair @30M
  node-identical result=1 nodes=16,695,205 == partner ledger
  (THIRD_PARTNER_MATCH).
- r49628: gate 4/4 @15M node-exact result=1 nodes=13,844,050 ==
  partner ledger; third A/B pair @30M node-identical result=1
  nodes=16,695,205 == partner ledger.
- PINHZ38_CONFLICT 0. PINHZ38_DONE (2 rows) 03:29:22Z, rc=0. Wall
  time 7 min 15 s.

Kit: research/experiments/n11-pinhorizon38-crosscap-0322z-20261216/
(35 files: output 27 + input 4 + scripts 2 + README + MANIFEST).
Verifier PINHZ38_OK checks=75 BAD=0, 3 runs byte-identical, stderr
empty.

## State after this session

Cross-cap closure progress: 4 of 8 groups closed (b36: r1020,
r2037, r2055; b38: r740). Remaining open set (expected after b37
completes): 4 groups / 6 far rows — r1749 (far r39243/r56312,
partner gate 14,876,707), r1768 (far r27534/r39955, partner gate
14,993,767), r634 gate-only (far r3338, class 14102 staged=YES),
r2026 INDEF-third (far r30015). The open set must be re-derived
from a fresh walk before any next claim (b37 completion by the
parallel session will remove r1632/r1033 groups).

## Epistemic status

result=1/2 values are per-row df-pn gate results at the pinned cap,
NOT board verdicts. Verdicts are NOT consumed; all rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner-only.
The 11x11 empty board remains UNKNOWN. check.py/build.py not run (no
repo checkout; customary disclosure). PC unreachable (scheduled
task).

Generated by Mistral Vibe.
