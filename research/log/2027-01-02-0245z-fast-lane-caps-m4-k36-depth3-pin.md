# 2027-01-02 0245z fast lane: caps m4 k=36 depth-3 pin d_36(37,3) + a0(37)

Fourth deliverable of the 0245z fast-lane session (caps m4 row),
after T33-EXACT (K8488, 857ec134), T34-EXACT (K8489, cee0a009)
and T35-EXACT (K8493, 79e42333).  This resolves the FIRST of the
two open T36 watch items recorded in the T35-EXACT README/K8493
(the depth-3 value d_36(37,3), marked "needs measurement"), and
extends the a0 outlook by one more k.

## New measurement: d_36(37,3) is NEGATIVE - the SIXTH EVER
## depth-3 value, pinned in advance of the T36 kit

    d_36(37,3) = -5064527741929811171739391818245273838934207367866859755929600000000 < 0

Method: the published T35-EXACT kit engine (K8493, commit
79e42333, main-guard-safe import; engine byte-compatible with
the K8400..K8406 kit lineage) was used from the freshly
fetched published bytes, and the value was computed by TWO
INDEPENDENT PATHS that agreed exactly:

- path 1: engine alternating-binomial sum
  diff(36, 0, 37, 3) = sum_j (-1)^(36-j) C(36,j) NumL(37, j, 3);
- path 2: independent W*Q polynomial evaluation
  sum_j (-1)^(36-j) C(36,j) pval(W_poly(37,j) * Q_37j, 3),
  with the T-FACTOR t=1..36 divisions exact at a=37 (all
  remainders zero, checked per term).

Cross-checks (all exact):

- d_36(37,1) = -879495049897842231646995656909470800994685367091200000000
  and d_36(37,2) = -1536635301828520278262455713201742786221335536100127539200000000
  reproduce the published k=36 census peek pins of 39f5f3b2
  (2/2 exact, both paths).
- d_36(37,4), d_36(37,5), d_36(37,6) are all POSITIVE (finite
  observation), so a=37 is a THREE-negative row
  (v in {1,2,3} negative, v >= 4 positive) - the SIXTH EVER
  three-negative row of the t=0 column after k=31..35, making
  the depth-3 head layer SIX consecutive, and consistent with
  the depth-3 wave law depth3(36) = max(0, floor((2*36-29)/33))
  = floor(43/33) = 1.
- A repo-wide search confirms the d_36(37,3) literal was not
  previously published anywhere in the repo (the 39f5f3b2 peek
  log pinned only v in {1,2} for a=37 and explicitly left v=3
  open).

Consequence for the T36 outlook (finite observation): the
first-ever eight-row band w(36) = 8 is now fully characterized
at its head - depth-3 head row a=37 (v in {1,2,3} negative,
v=3 pinned HERE for the first time) + two-negative block
a=38..40 + FOUR consecutive single-negative rows a=41..44 +
a=45 clean, exactly the "w=8 shape = w=7 stable shape + a
fourth single" forecast of K8493.  The T36 kit can consume
this value as its new pin (two-path re-verification inside the
kit still required, as always).

## a0(37) = 132 exact-confirmed (T37 outlook extension)

Exact integer check: 37^(A-2) <= 36^(A-1) and 36^A < 37^(A-1)
first hold at A = 132 (A = 131 fails cond2).  The published
base list a0(5..36) = 8/10/.../119/123/128 (a0(36) = 128 was
exact-confirmed in the K8493 session) extends to a0(37) = 132
as a watch item for T37; NEXP expected 95 = 132 - 37, E_N scan
base 130, band-2 slices below base 132: a=112..131 (20 slices,
band_37 = (a-38)//37, endpoint evaluated directly per the
c6440a81 lesson).

## Session notes

The sandbox workspace was reset between deliverables (local
scratch under /home/user/work lost); all verification in this
deliverable was run from the PUBLISHED bytes fetched fresh
from main (the T35 kit fetched back and re-run: 8 gates ALL
PASS, output md5 7e8aa061d73d424146c87d9244f4ba37
byte-identical, MANIFEST sha256 3/3 OK), so no result in this
log depends on unreproducible local state.  check.py/build.py
not run (PC unreachable, scheduled task).  11x11 empty board
UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication is the
chain owner's prerogative.
