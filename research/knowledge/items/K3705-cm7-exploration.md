# K3705: c=j-7 line exploration (empirical, NOT proved) - 3rd COLLAPSE line, (z0,P)-universality BREAKS

**Status: EMPIRICAL EXPLORATION (finite grids, engine pin 447f639d, nothing proved).**
**Kit**: `research/experiments/cm7-exploration-2026z-20261228/` (probe_cm7.py,
probe_slices78.py, NOTES-cm7exp.md, engine.py, output/{probe7_b1..b4.txt,
probe_slices78.txt}, MANIFEST-sha256).
**Log**: `research/log/2026-12-28-cm7-exploration.md`.

## Findings (all empirical)

Cell: C_b(m,j,z) = H(m+b+2j+z-7, (m,b,1^j), z), sigma = (m+b+j)%2.

1. **c=j-7 COLLAPSES (3rd collapse line, as the s-parity pattern predicts).**
   Alive band: m in [max(b,2), b+8] (verified b=1..4); every row outside is
   PURE(sigma) (b<=4, m<=22, j<=12, z<=40: 0 rows not classified
   FIT/ECHO/PURE).
2. **Right band: z0 = (b+7)-|m-7|**, alive iff z0 >= 6 (i.e. m <= b+8);
   w(j) has **2-slope decay** (slow z0-2*floor((j+1)/2) for j<=5, fast
   z0-2j+4 for j>=5, agreeing at j=5) - the cm6-type decay appears on an
   odd-s line; the c=j-5 j-plateau does NOT continue.
3. **(z0,P)-universality BREAKS (first time in the series).** Rows with
   equal z0 have different death indices j_max: z0=7 rows die at j=4
   ((b=1,m=2)), j=6 ((b=2,m=3)), j=7 ((b=1,m=8)). The death condition is
   NOT w(j)<0. A third parameter (or an inductive child-based rule) is
   needed - the main obstacle for the master theorem.
4. Echo = full parity chain (up to length 4); misfire PURE rows persist
   (e.g. (b=1,m=5): E6 P E4 P E2 P).
5. **Boundary slices (empirical)**: A9 all-ones (c=k-9): **k>=5 pure
   parity - earliest all-ones death in the series**; base rows k<=4 with
   finite supports. S8 single (c=-8): **m>=9 pure parity (dead; S7 was
   alive)**; base rows m<=8 with echo chains up to length 4 (m=7:
   2@{2,4,6,8}). Both look self-closable (prove_slices7.py next).

## Series picture after this item

| line | slope of z* in m | status |
|---|---|---|
| c=j-3 | -1 | collapse, PROVED (K3693) |
| c=j-4 | +1 | alive, PROVED (K3699) |
| c=j-5 | -1 | collapse, PROVED (K3704) |
| c=j-6 | +1 | alive 2-slope, PROVED (K3703) |
| c=j-7 | -1 | collapse (this item, empirical) |

Next steps recorded in NOTES section 7: death-condition analysis (main
obstacle), prove_slices7.py (A9/S8, easy), left-edge z0 formula, then
prove_cm7.py. After that, the s-parity alternation law
(collapse iff s odd) becomes a series-level conjecture with 5 data points.

## Epistemic boilerplate

All content is EMPIRICAL on finite grids, NOT proved. 11x11 root status
UNKNOWN, unchanged. This lane consumes no verdicts. All rows
adoption-pending scratch. WIN/LOSS judgments are the chain owner's sole
prerogative. check.py/build.py not run.
