# caps-m4row-frontier-20270101 (K8439)

Census FRONTIER-CENSUS: the near-diagonal sign frontier of the t=0
column, probed to k=80. Fast lane, 2027-01-01 (0930z session, fourth
publication). THIS IS A FINITE CENSUS, NOT A UNIVERSAL THEOREM: every
statement below holds in the probed range k in [10,80], j = a-k in
[1,24], v in [1,8] (13,632 cells, exact integer arithmetic), and no
claim is made outside it.

## Setup

Definitions follow the caps m4 series (K8428 T10-EXACT .. K8437
T13-EXACT):

    NumL_a(a, t, v) = 4 t1 + 2 t2 - 2 t3 - t4 - 2 t5 - t6
    d_k(t0)|(a, v)  = sum_{j=0}^{k} (-1)^(k-j) C(k,j) NumL_a(a, t0+j, v)

For each diagonal offset j = a - k and multiplicity v, the frontier
value k_frontier(j, v) is the first k in [10, 80] with
d_k(0)|(k+j, v) < 0. The band width w(k) is the largest j such that
row a = k+j has any negative cell (any probed v).

## Frontier table (first k with d_k(0)|(k+j, v) < 0)

    v=1:  j=1,2 -> 10;  3 -> 14;  4 -> 18;  5 -> 23;  6 -> 27;
          7 -> 32;  8 -> 36;  9 -> 40; 10 -> 45; 11 -> 49; 12 -> 53;
         13 -> 58; 14 -> 62; 15 -> 66; 16 -> 71; 17 -> 75; 18 -> 79
         (18 rows; slope ~ 4.4 per unit j)
    v=2:  j=1 -> 10;  2 -> 17;  3 -> 24;  4 -> 31;  5 -> 38;  6 -> 44;
          7 -> 51;  8 -> 58;  9 -> 64; 10 -> 71; 11 -> 78
         (11 rows; slope ~ 6.8, near-arithmetic with step 7,
          single dips to 6 at j=5->6 and j=8->9)
    v=3:  j=1 -> 31;  2 -> 48;  3 -> 64
         (3 rows; slope ~ 16.5)
    v=4..8: no negative cell anywhere in the probe (even at j=1).

## Observations (all finite, probed range only)

1. MONOTONICITY: once a cell (j, v) goes negative along its diagonal
   a = k+j, it never returns to positive for any larger k <= 80
   (0 violations over all 32 frontier entries; sign sequences are a
   single transition). zeros_after_negative is empty.

2. EXCEPTION-ROW v-EXPANSION (new): the "exception row carries only
   v in {1,2} negatives" pattern of the proven T_k-EXACT series
   (k <= 13) is NOT stable in k:
     - a = k+1 row: v=3 goes negative from k = 31;
     - a = k+2 row: v=3 goes negative from k = 48;
     - a = k+3 row: v=3 goes negative from k = 64.
   So a hypothetical T31..T47 would need exception row a=k+1 with
   v in {1,2,3}, T48..T63 adds v=3 on a=k+2, and from k=64 all three
   first rows carry v=3. The frontier slopes steepen rapidly with v
   (~4.4, ~6.8, ~16.5), so v=4 does not appear even at k=80 on any
   probed diagonal.

3. BAND WIDTH w(k) (extends the K8437 BANDWIDTH probe from k<=45 to
   k<=80, and from v in {1,2} to v<=8): w(k) = 2 for k in [10,13],
   3 [14,17], 4 [18,22], 5 [23,26], 6 [27,31], 7 [32,35], 8 [36,39],
   9 [40,44], 10 [45,48], 11 [49,52], 12 [53,57], 13 [58,61],
   14 [62,65], 15 [66,70], 16 [71,74], 17 [75,78], 18 at k=79.
   Widening points k = 14, 18, 23, 27, 32, 36, 40, 45, 49, 53, 58,
   62, 66, 71, 75, 79; intervals 4,5,4,5,4,4,5,4,4,5,4,4,5,4,4
   (average ~ 4.31 per row, consistent with the K8437 estimate
   ~ 1/4.5 per unit w). The widening schedule is driven entirely by
   the v=1 frontier (row-addition); v>=2 expansions never widen w
   within the probe because the v=1 frontier dominates.

4. IN-BAND ZERO CONSISTENCY: all 111 zero cells in the probe grid
   are in-band structural zeros, v <= floor((j-1)/k) = band_k(k+j),
   exactly as required by the T_k-EXACT zero-set description. There
   is no out-of-band zero (0 instances) - the near-diagonal grid
   splits cleanly into in-band zeros, a negative frontier band, and
   strictly positive cells beyond.

5. T14-EXACT FORECAST (census support, not a proof): at k=14 the
   negative rows are a=15 with v in {1,2}, a=16 with v in {1}, a=17
   with v in {1} (three exception rows), and v=3 is not needed
   (k=14 < 31), matching the K8437 forecast.

## Kit layout

    README.md                     this file
    MANIFEST.sha256               sha256 of the three files
    output/frontier_results.json  full census output (frontier table,
                                  w(k), per-k negative v-sets, counts)
    scripts/probe_frontier.py     deterministic probe (writes the json)
    scripts/verify_frontier.py   fail-closed verifier

## Verification

    python3 scripts/verify_frontier.py output/frontier_results.json

Gates: G1-RANGE (metadata), G2-GRID (full recomputation of all
13,632 cells; every zero cell must be an in-band structural zero),
G3-FRONT (frontier table recomputed from scratch, all 32 entries),
G4-MONO (no positive after first negative; zeros-after-negative
empty), G5-BAND (w(k) table, 71 values), G6-ROWS (per-k negative
v-sets, 71 rows), G7-ZERO (zero/negative/total counts). 298 checks,
~15 s, ALL PASS. Tamper tests: 10/10 exit 1
(frontier31, frontier13v3, rowsets31, band45, negcount, cellcount,
rangekhi, zerocount, monoviol, theorem).

Epistemic note: this kit is a census. The monotonicity, the frontier
slopes, and the v-expansion thresholds are observations over the
probed range and are NOT claimed universally. The proven statements
remain exactly the T_k-EXACT series (k <= 13). check.py/build.py not
run (PC unreachable, scheduled task). 11x11 empty board UNKNOWN.
Verdicts NOT consumed.
