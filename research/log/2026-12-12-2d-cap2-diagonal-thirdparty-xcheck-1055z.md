# 2026-12-12 2d cap2 diagonal kit third-party xcheck (1055z session)

Third-party verification of the cap2 kit
(`research/experiments/2d-cap2-diagonal-20261212`, K2168 + K2169,
published 10:21-10:37Z), published as
`research/experiments/2d-cap2-diagonal-thirdparty-xcheck-1055z-20261212/`
(72 files; fetch-back git blob SHA 72/72 byte-exact).

## What was verified

- MANIFEST-sha256 rehash 34/34 (incl. the corrected colprof5k2.js entry).
- **All 29 published output JSONs rerun** with their recorded engine
  (colprof4k2.js / colprof5k2.js) at the same (a,b,T): status, nodes,
  sumPruned, checks, nCol, nCirc equal; SAT witnesses byte-exact.
  Includes the heavy rows: (9,9)@18 UNSAT 748,423 nodes /
  12,590,010,320 checks (119s on the verifying machine vs 261s recorded;
  node count invariant), (9,9)@17 SAT 79,518n witness byte-exact,
  and the cross-engine agreement rows (7,7)@14 = 15,452n and
  (8,8)@16 = 102,907n under both engines.
- Independent Python witness verifier (README-spec-only 4x4 determinant
  test, cocircular+collinear, column-cap <= 2, bounds): all 18 SAT
  witnesses PASS.
- git blob SHA transport 35/35.

Result: `XCHECKCAP2_1055Z_OK=241 BAD=0` (deterministic verifier, two
consecutive runs byte-identical, exit 0). K2168 (cap2(a,a)=2a-1 a=1..9,
cap2(a,a+1)=2a a=2..6) and the K2169 machine values ((2,2)=3,
(2,3)=(2,4)=4) independently confirmed; hence cap(9,9) >= 17 stands.
Zero conflicts.

## Note

While this verification ran, the 2d session published further kits
(K2170 pairsum relaxation 1040z, K2172 boundary relaxation, K2173
R1/R2 dichotomy 1051z) and the n11 session published the 1050z
raw-record addendum (OB-e r6884==r912 discharged). Those are not
covered by this kit; the n11 1050z addendum is this session's next
verification target.

## Epistemic state

11x11 empty board UNKNOWN. cap2 results are k<=2-restricted 2D capacity
results (cap2 <= cap; UNSAT complete only for the k<=2 subspace).
check.py/build.py not run (no repo checkout in sandbox; convention).
The user's computer was not reachable (scheduled task run).
