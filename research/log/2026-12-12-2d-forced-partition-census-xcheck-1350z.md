# 2026-12-12 13:50Z: forced-partition census kit third-party xcheck (8cc59293, K2194) — PASS + 1 README erratum

## Scope

Independent third-party verification of
`research/experiments/2d-forced-partition-census-1250z-20261212/`
(commit 8cc59293): forced-partition locus characterization, census
over the published cap table, K2166 unification, partition-instance
counts.

## Checks and results

- **F1 transport**: 3/3 sha256 pins match.
- **F2 rerun**: census_forced.js x2, byte-identical to published and
  to each other.
- **F3 independent (Python)**: minSigmaC closed vs brute 1,080/0;
  locus closed (branch A/B) vs enum 168/0; K2166 unification all
  match.
- **F4 partition counts**: all 9 forced cases reproduced by an
  independent bitmask DP, including (7,10)@19 8,380/35,380 and
  (7,11)@20 13,902/28,478.
- **F5 census recomputation**: determined 7 / undetermined 15 /
  a7row 6 — all field-identical to the published JSON.
- **F6 K2188 cross-checks**: (3,3) 1, (3,4) 4, (3,5) 3/4, (3,6) 0,
  (7,12) 0 — all match.

**Erratum (README prose only)**: the README determined-faces table
lists 6 faces but the JSON correctly has 7 — **(4,5)** (cap=9, T=10,
orient (5,4), branch A with S=a=5) is missing from the README table.
JSON correct and self-consistent; substantive claims unaffected.

**Verdict: XCHECK PASS, zero machine defects, 1 README prose
erratum.**

## Published

- `research/experiments/2d-forced-partition-census-1250z-thirdparty-xcheck-1350z-20261212/`
  (7 files) + this log.

## Epistemic state

- 11x11 empty board: **UNKNOWN**. No verdicts consumed. Partition
  counts are route-feasibility quantities, not UNSAT proofs.
- check.py / build.py not run (no repo checkout, disclosed).
- User's computer unreachable (scheduled task run).
- (8,14)@24 colfull6 sym long job still running (~15:46Z deadline).
