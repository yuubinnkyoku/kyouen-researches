# 2027-01-02 0245z fast lane: caps m4 k=36 TT-POS + G4 certificate prelim

Sixth deliverable of the 0245z fast-lane session (caps m4 row),
after T33-EXACT (K8488, 857ec134), T34-EXACT (K8489, cee0a009),
T35-EXACT (K8493, 79e42333), the k=36 depth-3 pin log (7d1e1c6f)
and the k=36 E_N scan prelim (101de35e).  This pre-verifies the
remaining certificate structure that the future T36-EXACT kit
will need (its G3 and the certificate half of G4), on the
published T35 kit machinery.  Every check below passed on the
first attempt - the T36 kit's certificate design carries over
from T35 unchanged.

## TT-POS-T36 prelim (G3 structure)

Object: P_36(a,s) = 36^35 Q_36(a,(a-36+s)/36) with
s = 36v-(a-36); mult power 35 = deg(Q_36); 36 integer
s-coefficient polynomials C36_i, deg_a <= 36.

- C36 family degree validation: Newton forms over
  a = 37..73 (37 points) validated at a in {74, 75, 128, 165}
  (36/36 coefficients) - integrality everywhere.
- C36_i certificates at base 38 = k+2: ALL 36 coefficients
  all-nonneg Newton AND Taylor, const > 0 - the k+2 base
  convention extends to k=36 unchanged.
- Exception (37,36) closed at s_min = 35 (v=1 gives s=35):
  P_36(37, 35+w) all-POSITIVE Newton AND Taylor - the
  three-negative head row closure extends.
- NumL(36) sign census a in [37,72) x v in [0,100): zero on
  band_36, strictly positive above - clean.
- regime (ii) first nonempty at a = 71 exactly as forecast
  (band_35(71) = 1 > band_36(71) = 0).

## k=36 band census extension (finite observation)

d_36(a,v) sign table a = 37..45, v = 0..6 (engine, two-path
spot-checked): a=37 v in {1,2,3} negative (the SIXTH EVER
three-negative row, v=3 pinned in 7d1e1c6f) and v >= 4
positive; a=38..40 v in {1,2} negative (the three-row
two-negative block, v=3 positive at all three); a=41..44 v=1
negative only (FOUR consecutive single-negative rows); a=45
clean from v=1.  The FIRST EVER eight-row band w(36) = 8 is
fully confirmed with exactly the K8493 forecast shape
(depth-3 head + three-row depth-2 block + four singles),
including the new fourth single-negative row.

## G4 certificate prelim (out-regime chain at k=36)

Using the S-side convention (mult power 35 = divisor = deg
Q_36; bivariate identity and family degree validation were
verified in the E_N scan prelim 101de35e and re-used here):

- S35_i certificates at a = 128 = a0(36): ALL 36 coefficients
  all-nonneg Newton AND Taylor, const > 0 (36 points,
  deg_a <= 35).
- E128_i = 36^92 P_i - 36*35^92 S_i certificates at a = 128:
  ALL 36 coefficients all-nonneg Newton AND Taylor,
  const > 0 (37 points, deg_a <= 36).
- Exponential bound 35^(a-36) * 36^92 <= 35^92 * 36^(a-36)
  for a in [128,168), equality exactly at a = 128.
- Chain spot checks c_i >= 36^(a-128) E128_i > 0 at
  a in {128, 133, 148} x i in {0, 18, 35}.
- PAIR-35-36 identity 35(36v-m) - 36(35v-m) = m.

Together with 101de35e (E_N scan: N=92 first pass, degenerate
pair at N=91/90, staircase (k+2)-i) and 7d1e1c6f (depth-3 pin,
a0(37)=132), the T36-EXACT kit's entire G3/G4 certificate
structure is now pre-verified; the remaining T36 work is the
kit's own independent from-first-principles implementation
(slices, census, DKX, tamper battery) and the universal proof
write-up.  The T36 kit remains the owner of the universal
proof; nothing here is a universal claim.

## Session notes

All computation ran from the PUBLISHED T35 kit bytes fetched
fresh from main (K8493, commit 79e42333, main-guard-safe
import).  check.py/build.py not run (PC unreachable,
scheduled task).  11x11 empty board UNKNOWN; verdicts NOT
consumed; WIN/LOSS adjudication is the chain owner's
prerogative.
