# caps-m4row-enscan-prelim-k52-54-20270102

Third deliverable of the 0745z fast lane: first full en-scan
threshold table computation at k = 52, 53, 54, plus a 9-point
crosscheck of the K8508 E2 exit law at k = 46..54.  (First
deliverable 891f124a: k=46..48 prediction verification.  Second
19d9664a: k=49..51 prelim + a0 series to k=64.)

## Headline results

- a0(52)=204, a0(53)=209, a0(54)=214: the THRESH-FLIP
  characterization values published in K8511 are now TABLE-CONFIRMED
  (single first pass at NEXP = a0-k = 152/156/160, 7-wide
  persistence clean).  First-pass law now 20 consecutive
  (k=35..54); characterization table-confirmed through k=54.
- **K8508 E2 exit law crosschecked at k=46..54, 9/9**: the row k-4
  TABLE exit equals the base-free closed form N4*(k) =
  min{N: k^(N+k-4)(3k^3+k^2+k+1) >= 3(k-4)(k-1)^(N+k-1)} at every
  k (125,129,133,137,141,145,149,152,156).  Extends the published
  canonical census (k=9..45, 37/37) and the K8510 grid (k=46..48)
  to k=54.  At k=52 this is informative: the row k-4 count-6 range
  ends at 147, the row dips to count 2 at N=148 = N4*-1 (the
  known K8508 E3 single-final-step dip phenomenon, census {24,28}
  -> {24,28,52}), and the TABLE exit is 149 = N4* exactly - the
  row fails on N < N4* precisely as E2 claims.
- **k=52 tail-crash cluster**: row k-3 also dips at its final
  appearance (N=149 = N3-1, count 5 -> 1, a new depth for the
  K8505/K8506 row k-3 dip census {10,17,28} -> {...,52}); rows
  k-3 and k-2 leave the table at the same N=150 (first observed
  double exit); the row k-5 exit law N4*-1 (6 consecutive through
  k=51) shifts to N4*-2 at k=52 (row 47 exits 147 vs N4*=149) and
  returns to N4*-1 at k=53, 54 - the relation is intermittent, not
  a law.
- **k=53, 54 are clean**: all tail rows exit at staircase counts,
  no dips in rows k-1..k-5, row k-5 exit = N4*-1 (151, 155).
  The k=50..52 crash period does not persist.
- Series laws continue: lo = 30/31/31 (pair law 23+floor((k-37)/2)
  now 18 consecutive, k=37..54), band break width 8/8/9
  (floor((k-36)/2) now 17 consecutive, k=38..54; width 8 first at
  k=52, 9 at k=54), G6 LP > (k-1)LS 20 consecutive (bits
  523/515, 535/528, 548/541), f(55)=8 at all three k (no drop
  to 7), NEXP-N2* gap back to 2 (series 2,2,1,1,1,1,2,2,2 for
  k=46..54).
- Records: identical stalls 43 (k=52), 50 (k=54); dip depth 40
  (k=54, (71,10): 46->6), head-row dip at k=52 is (57,8): 12.

## Gates (fail-closed, all PASS)

Same structure as the k49-51 kit: P0 provenance (published T35
engine by blob SHA), P1 a0 literals (K8511 a0series values), C1
construction, A2 two-route table agreement + first-pass +
persistence + sign identity, G6 + ncp laws.  Structural quantities
recorded, not required.  The n4star mode additionally REQUIRES the
9/9 closed-form match (it is a crosscheck of a published theorem,
so a mismatch would be a reportable discovery - and it holds).

## Files

- scripts/k49_54_prelim.py - extends the published k49-51 kit
  script (19d9664a) with prelim52/53/54 modes and the n4star
  crosscheck mode (K8508 closed form transcription + 9-report
  equality gate).
- output/prelim52_report.json - k=52 run (9698 checks, PASS): the
  crash-cluster k (row k-4 dip 6->2 at N4*-1, row k-3 dip 5->1 at
  N3-1, double exit at 150, row k-5 exit N4*-2).
- output/prelim53_report.json - k=53 run (10045 checks, PASS):
  clean, stalls 42, lo 31, bw 8.
- output/prelim54_report.json - k=54 run (10398 checks, PASS):
  clean, stalls 50 (record), dip depth 40 (record), bw 9.
- output/n4star_report.json - 9/9 crosscheck (39 checks, PASS).

## Reproduce

    python3 scripts/k49_54_prelim.py <repo_root> prelim52|prelim53|prelim54
    python3 scripts/k49_54_prelim.py <repo_root> a0series
    python3 scripts/k49_54_prelim.py <repo_root> n4star \
        <published k46_report.json> <k47> <k48> \
        <published prelim49_report.json> <prelim50> <prelim51> \
        <prelim52_report.json> <prelim53> <prelim54>

The nine n4star inputs are the published outputs of the k46-48 kit
(891f124a), the k49-51 kit (19d9664a), and this kit (all
byte-verified against main).  Re-runs byte-identical (prelim52,
n4star).

## Limits

- Finite exact computations; series readings are observations.
- The k=52 dips EXTEND the published dip censuses (K8508 E3
  count-6 census was stated for k=9..45; k=52 is outside that
  verified range, so this is a new instance, not a contradiction).
  K8508/K8505 theorem wording is unchanged.
- The row k-5 exit relation is recorded as intermittent
  (N4*-1 at 7 of 9 k in 46..54, N4*-2 at k=52); no closed form is
  claimed.
- a0(55)..a0(64) remain characterization-only; NEXP predictions
  for k=55..64 rest on the unproven 20-consecutive first-pass law.
- 11x11 empty board remains UNKNOWN, no verdicts consumed, no
  WIN/LOSS adjudication.  check.py/build.py not run (no PC access,
  scheduled task).
