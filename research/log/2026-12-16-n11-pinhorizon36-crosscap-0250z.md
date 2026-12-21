# n11 pin-horizon batch 36 (cross-cap) session log (0250z, 2026-12-16)

Session: 0145z long-lane continuation, third phase (same session as the
b34 orphan reclaim, X5R36 re-derivation, and the X5R36 kit/session-log
publications: 536b151b, 8c54e4dd, b483ab20, 3f832766, 185dd441,
cb5919ae, 49e8e70a).

## Purpose

With the same-cap qualifying obligation set fully discharged
(X5R36 certification), start closing the cross-cap exclusions: far
rows whose partner ledger spans two caps (gate @15M + third @30M).
Batch 36 takes the three cheapest exactly-2-member cross-cap groups
from the X5R36 open set.

## Execution

- Claim (before measure):
  research/log/2026-12-16-n11-pinhorizon36-crosscap-claim-0250z.md,
  commit a921473f at 2026-12-16T02:35:07Z; measurement START
  02:35:30Z.
- Partner ledgers (r1020: _n11-156th-class25835-lane, r2037/r2055:
  _n11-210th-class22637-lane) re-read verbatim from lane raws before
  the claim; gate 4/4 agreement and third A/B byte-identity
  re-verified per partner; far-row keys/legal cross-checked against
  the partner ledgers and the pinned worklist.
- Driver measure_pinhz36.sh: deterministic adaptation of the
  published b34 reclaim driver (blob 854a254b) - BANK/WORK constants,
  PINHZ36 tags, third stage moved to the partner third cap (30M),
  batch-36 row table. sha256
  edfd00cfe1c6ce370bb523e4a81c36818f5631d4f5bfa42a2015e0d38ebc1fa9.
- Measurement spanned 4 driver invocations (resume-safe):
  1. bash timeout at 295s mid-r36032 gate (r16166 complete).
  2. Koyeb container death mid-r36032 third.A; r36032 gate completed
     and third.A.30000000 (123B, complete line) survived on the
     knowledge-mount bank.
  3. The environment reset destroyed the session WORK dir and the
     local driver copy; the driver was reconstructed deterministically
     from the published b34 driver with the same patch pipeline and
     verified against the recorded sha256 pin before resuming
     (machine-verified reconstruction). r36032 third.B ran fresh and
     the pair was node-identical - i.e. third.A from the pre-reset
     run and third.B from the post-reset run agree (cross-run
     reproducibility).
  4. Final invocation completed r54199 and PINHZ36_DONE (3 rows),
     rc=0.

## Results (PINHZ36_OK checks=107 BAD=0, 3x byte-identical)

- r16166 == r1020 (key 1152956688978936832:2267742732288, legal 88):
  gate 4/4 @15M node-exact result=1 nodes=13,472,132; third pair @30M
  node-identical result=1 nodes=16,135,900. GATE/THIRD_PARTNER_MATCH.
- r36032 == r2037 (key 1152925902921797632:16, legal 103): gate 4/4
  @15M result=2 nodes=13,531,166; third pair @30M result=2
  nodes=16,219,979. GATE/THIRD_PARTNER_MATCH.
- r54199 == r2055 (key 1152921504675004416:34359739392, legal 108):
  gate 4/4 @15M result=2 nodes=13,664,306; third pair @30M result=2
  nodes=15,999,731. GATE/THIRD_PARTNER_MATCH.
- PINHZ36_CONFLICT 0; no NOT_NODE_EXACT / PAIR_MISMATCH / HARD_ERROR
  findings.

## Publication

- Kit: research/experiments/n11-pinhorizon36-crosscap-0250z-20261216/
  (50 files: output 40, input 6, scripts 2, README, MANIFEST-sha256).
- Commits: 0e2e73b8 (1/2 output), a1f9e0c8 (2/2 completion).
- MANIFEST-sha256 own sha256:
  29677a4b1df15a8f0a3edf8740fbd2b849346358214de186fa3d30b69eb8bf9d.
- Fetch-back: all 50 files verified by git blob SHA against local
  computation (50/50 match; 12 empty .err files confirmed via the
  inventory check and git empty-blob identity).
- Parallel-lane note: a b34 xcheck kit (4 commits, 02:42-02:43Z) was
  published by a sibling session during this batch's measurement; no
  interaction (disjoint scopes).

## Open set after batch 36

- Cross-cap: 5 groups / 10 far rows remain (r740 far r30418 r49628,
  r1033 far r43784, r1632 far r8793, r1749 far r39243 r56312, r1768
  far r27534 r39955).
- gate-only: r634 (far r3338, class 14102 staged=YES).
- INDEF-third: r2026 (far r30015).

## Disclosure

- r16166.input.csv is a printf-style regeneration (the driver-written
  original was lost with the WORK dir in the environment reset;
  deterministic single line, verified by the verifier against the
  driver row table). r36032/r54199 input.csv are driver-written
  originals.
- Verdicts are NOT consumed; all rows remain adoption-pending
  scratch. result=1/2 is a per-row df-pn gate result, not a board
  verdict. No win/loss claims are made.
- The 11x11 empty board remains UNKNOWN.
