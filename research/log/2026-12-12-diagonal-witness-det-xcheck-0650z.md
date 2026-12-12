# 2026-12-12 diagonal witness det-predicate xcheck (0650z long-term-lane session)

Session: 2026-12-12 ~06:37Z repo-side long-term-lane (n11) session.
Primary duty this session: monitor the in-flight class-18683 closeout
lane (owner lineage 0450z claim -> 0510z relaunch -> 0614z relaunch 2,
driver alive in another container, progress on the persistent
knowledge mount) and register the FW3/FW4 value pins when r6717/r6723
land. While waiting for those rows, the session performed the
non-overlapping third-party verification below.

## Work

Verified the 10 diagonal constructive-chain capacity witnesses
published 06:15-06:34Z (commits d595c48f + a701f695: ext88 (8,8)@15,
extdiag (9,9)@16 .. (17,17)@24, i.e. cap(a,a) >= a+7 for a=8..17)
with a THIRD predicate implementation, mechanically different from
both published ablib predicates: the generalized-circle determinant
det[[x^2+y^2, x, y, 1]] == 0 (exact integer cofactor expansion).

- Transport: the 10 published JSON records fetched at a701f695,
  sha256 == the published kit MANIFEST pins, 10/10 MATCH.
- Full C(T,4) scans: 1365/1820/2380/3060/3876/4845/5985/7315/8855/
  10626 quads, ZERO forbidden. FINALDIAGDET_OK=10 BAD=0, run1 ==
  run2 byte-identical, exit 0.
- Positive controls on the determinant predicate: CONTROLS_OK=8
  BAD=0 (concyclic + collinear families detected; generic and
  3-collinear-plus-1-off quads rejected).
- Also machine-checked per record: T == a+7, indices in range and
  distinct, colProfile == published, quadsScanned == C(T,4).

Kit: research/experiments/2d-strips-diagonal-witness-det-xcheck-0650z-20261212/

## Technical note

Restoring the published JSONs locally: the extdiag records carry NO
trailing newline (JSON.stringify output) while ext88_8x8_15.json
carries one; a trailing-newline mismatch changes the sha256/blob sha
and initially looked like a content mismatch. Verify against the
published MANIFEST-sha256 pins (or compute pins from a programmatic
fetch), not from hand-transcribed blob SHAs.

## Epistemic state

Standard 11x11 empty board UNKNOWN. No verdict consumed; WIN/LOSS
adjudication chain-owner only; nodes are df-pn ledger counts, not
distances. check.py/build.py not run (no repo checkout; n11-lane
convention). The class-18683 lane was read READ-ONLY.
