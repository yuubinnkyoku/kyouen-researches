# caps-m4row-crossorder-20270102

0830z fast lane, second deliverable: threshold CROSS-ORDER census
(k=9..60) and dip block structure (k=46..60), both against the
published T35-EXACT engine (blob SHA pinned, fail-closed provenance).
This kit answers the 0745z session's open question "can the k=56
two-step exit dip be explained as a near-tie configuration of the
t-thresholds?" with a structural finding: the threshold crossing
order itself is dichotomous, and every dip - two-step or not - is a
contiguous j-block crash.

## Census mode (k=9..60, exact rational arithmetic)

For every k and every row i, sort the thresholds t_j = ncS[i][j] /
ncP[i][j] ascending and record the j-crossing order:

- **k=9, 10: INVERTED regime** - head rows cross in j-ASCENDING
  order, the last 1-2 rows in j-descending order.
- **k=11..60: modern dichotomy** - head rows 0..desc_end cross in
  EXACTLY j-descending order, tail rows asc_start..k-1 in EXACTLY
  j-ascending order, with a single mixed transition band in between
  (width 1..4).  Machine-verified at all 50 k.
- **Closed-form boundaries are exact on k=35..60 (26/26)**:
  desc_end = ceil(k/2)+1, asc_start = floor((k+12)/2), band width
  4 (even k) / 3 (odd k).  Below k=35 the band is shifted by at
  most 1 at a few k (recorded per-k).
- **The first jmax-violation row lo lies INSIDE the transition band
  at every k=20..60 (41/41)** - machine-verified.  For k=12..60 lo
  lies in the band or at band_top+1 (k=16, 19 only exceptions).
  This gives the K8496 lo pair law 23+floor((k-37)/2) a structural
  home: lo is pinned inside a width-3/4 band whose position grows
  as k/2, exactly where the crossing order mixes.

## Dipblocks mode (k=46..60, 15 published tables)

Inputs: the byte-verified published outputs of the four earlier
prelim/threshold kits plus this session's k58-60 kit (15 reports,
k=46..60).  Gates: rebuilt model table == published table at all 15
k (independent model-route re-verification).  Then for every count
anomaly (154 total):

- **All 154 crossed sets F(N-1)-F(N) are contiguous j-blocks**
  (machine-verified, 154/154).  Dips are block crashes, not
  scattered crossings.
- **The two-step exit dip is a recurring head-region phenomenon**:
  6 instances - k=56 row 9; k=59 rows 7, 8; k=60 rows 7, 8, 10.
  All sit in the j-DESCENDING region.  Shape at every instance: a
  small contiguous block (size 2..15) crashes at exit-2, then a
  large contiguous block (size 30..46) crashes at exit-1.  The
  k=56 unique-instance reading of K8513 is superseded.
- Tail-region dips (k=52, 58, 59, 60 tail crashes) are also
  contiguous j-blocks, crossed from the j-ascending side.

## Files

- scripts/crossorder_census.py - census + dipblocks modes, both
  fail-closed on P0 provenance; dipblocks additionally fail-closed
  on the 15 table equalities.  159174 + 87309 checks, re-runs
  byte-identical (census, dipblocks).
- output/census_report.json - k=9..60 per-row kind strings, band
  structure, lo, closed-form flags (PASS, 159174 checks).
- output/dipblocks_report.json - 154 anomaly rows with crossed
  j-ranges, contiguity, region kind, exit-relative location, and the
  6 two-step instances (PASS, 87309 checks).

## Reproduce

    python3 scripts/crossorder_census.py <repo_root> census
    python3 scripts/crossorder_census.py <repo_root> dipblocks <15 report paths k=46..60>

## Limits

- Finite exact computations over k=9..60 (census) and k=46..60
  (dipblocks).  The dichotomy, the closed-form band boundaries
  (k=35..60), the lo-in-band reading, and the block-crash structure
  are OBSERVATIONS (machine-verified finite censuses), not
  universal theorems; a hand proof of the threshold-order
  monotonicity would be the natural next step and is not attempted
  here.
- The census uses the canonical base a0(k)-2 (THRESH-FLIP
  characterization a0 values; table-confirmed through k=60 by the
  companion k58-60 kit, characterization-only beyond).
- 11x11 empty board remains UNKNOWN, no verdicts consumed, no
  WIN/LOSS adjudication.  check.py/build.py not run (no PC access,
  scheduled task).
