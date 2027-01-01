# caps-m4row-shapewave-20270101 (K8456)

Observation SHAPE-WAVE: full near-row negative sets of the caps
m=4 t=0 column d_k(0)|(a,v) for k in [17,60]. Fast lane, 2027-01-01
(1500z session).  Extends the K8437 BANDWIDTH census (v in {1,2},
k <= 45) to complete row shapes (v <= 40, k <= 60, offsets <= 14).

## Observation SHAPE-WAVE (finite computation, NOT universal)

Negative sets of d_k(0)|(k+off,v) for v in [1,40], by row offset:

    k=17  w=3 : {1,2} {1,2} {1}
    k=18..22 w=4 : {1,2} {1,2} {1} {1}
    k=23 w=5 : {1,2} {1,2} {1} {1} {1}
    k=24..26 w=5 : {1,2} {1,2} {1,2} {1} {1}
    k=27..30 w=6 : {1,2} {1,2} {1,2} {1} {1} {1}
    k=31 w=6 : {1,2,3} {1,2} {1,2} {1} {1} {1}
    k=32..35 w=7 : {1,2,3} {1,2} {1,2} {1,2} {1} {1} {1}
    k=36..37 w=8 : {1,2,3} {1,2} {1,2} {1,2} {1} {1} {1} {1}
    k=38..39 w=8 : {1,2,3} {1,2} {1,2} {1,2} {1,2} {1} {1} {1}
    k=40..43 w=9 : {1,2,3} {1,2} {1,2} {1,2} {1,2} {1} {1} {1} {1}
    k=44 w=9 : {1,2,3} {1,2} {1,2} {1,2} {1,2} {1,2} {1} {1} {1}
    k=45..47 w=10: {1,2,3} {1,2} {1,2} {1,2} {1,2} {1,2} {1} {1} {1} {1}
    k=48 w=10: {1,2,3} {1,2,3} {1,2} {1,2} {1,2} {1,2} {1} {1} {1} {1}
    k=49..50 w=11: (row 11 enters {1})
    k=51..52 w=11: row 7 widens to {1,2}
    k=53..57 w=12: row 12 enters {1} at k=53
    k=58..60 w=13: row 13 enters {1}, row 8 widens to {1,2} at k=58

Three wavefronts (finite observation):

1. BANDWIDTH wavefront (K8437, extended): w(k) = 3 (k=17),
   4 [18,22], 5 [23,26], 6 [27,31], 7 [32,35], 8 [36,39],
   9 [40,44], 10 [45,48], 11 [49,52], 12 [53,57], 13 [58,60].
   NEW expansion points 49, 53, 58 (intervals 4,4,5; full list
   14,18,23,27,32,36,40,45,49,53,58, intervals
   4,5,4,5,4,4,5,4,4,5 - the ~4.5 average-interval law of K8437
   continues to k=60).  New band rows always ENTER with shape
   {1} (single negative at v=1).
2. {1,2}-wave (NEW): row j gains the v=2 negative at
   k = 17 (j=2), 24 (j=3), 31 (j=4), 38 (j=5), 44 (j=6),
   51 (j=7), 58 (j=8) - intervals 7,7,6,7,6,7 (~6.7, i.e. 1.5x
   the bandwidth interval).  The a=k+2 row's widening at k=17
   is the first intra-band shape change ever observed (rows
   {1,2},{1} for k=10..16 become {1,2},{1,2} at k=17).
3. {1,2,3}-wave (NEW): row 1 gains v=3 at k=31, row 2 at k=48
   (interval 17).  No v >= 4 negative anywhere in
   k in [17,60] x off in [1,14] x v in [1,40].

k=17/k=18 cross-ties: the k=17 rows (a=18 {1,2}, a=19 {1,2},
a=20 {1}, a=21 clean - the FIRST k with TWO {1,2} rows) and
the k=18 rows (a=19 {1,2}, a=20 {1,2}, a=21 {1}, a=22 {1} -
the first 4-row band, shape ({1,2},{1,2},{1},{1})) were
derived here independently and agree with the K8455 T17-EXACT
exception values and k=18 peek pins EXACTLY (all 6 k=17 pins
and all 9 k=18 peek pins identical; T17-EXACT was proved by
the 1445z lane as K8455 while this census was being
assembled; T18-EXACT remains open - the first theorem that
will need a FOUR-row exception band).  All v=0 values are
exactly 0 on all 44x14 probed rows (DK-ZEROS corroboration).

Scope: finite computation, NOT a universal claim. Offsets probed
1..14, v probed 1..40, k probed 17..60. The K8437 v in {1,2}
convention could not distinguish {1} from {1,2} rows nor see
{1,2,3} rows; this census closes that gap to v <= 40.

## Verification

`scripts/verify_shapewave.py` (stdlib only, exact integer
arithmetic, deterministic, fail-closed). 5 gates ALL PASS
(~20 s, 2,790 checks, byte-identical re-run, output md5
a8b05d3bb65d16f4f83bd914c9515d50):

- G1-ENGINE: engine sanity (structural zeros) + k=16 cross-tie:
  all 8 published K8451 k=16 peek pins re-derived identically
  (independent re-derivation by this lane).
- G2-CENSUS: complete recompute of the full negative-set table
  k in [17,60] x off in [1,14] x v in [1,40] against the
  embedded expected table (616 row entries) + all v=0 zeros.
- G3-BAND: w(k) exactness + contiguity + expansion steps +
  entry shape {1} + flatness between expansions.
- G4-WAVE: {1,2}-wave widening points (pre/post), {1,2,3}
  wavefront, no v >= 4 negatives.
- G5-PINS: 30 exact pin values (k=17 forecast rows, expansion
  first-negatives d18(22,1)..d58(71,1), {1,2,3} wavefront pins
  d31(32,3)/d48(50,3), {1,2}-wave widening pins, clean pin
  d17(21,1) > 0).

Tamper 5/5 fail-closed: engine, census, wtable, wave, pin.

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.
