# K1478 — d=4 e0-gap audit of the K1474 census, plus an independent full-grid cross-check of the Segre-type d=6 (M_6) census at q=32 and q=128

## Context and relation to prior items

A parallel lane published K1475 (research/experiments/
ag2q-segre-d6-conic-census-monomial-20261130, committed 2026-11-30T19:57Z):
the Segre-type d=6 monomial curve M_6 = {(t^6,t,1)} + INF + N quadric
census for q = 8..128, with a family (orbit-weighted) algorithm at q=128
and a stated limitation that q=128 is family-only.  Independently, another
lane used the number K1475 again for an m-ovoid moment sieve (commit
2026-11-30T20:26Z): the identifier K1475 is currently double-assigned in
main.  K1476 (M_6 arc theorem: odd h => M_6 is an arc, so degenerate
quadrics have k <= 4 and every k >= 5 quadric is a conic) and K1477
(collinear-triple count map for M_d) are also taken.  This kit therefore
publishes as K1478 and deliberately does NOT re-publish the d=6 census as
a headline; its two parts are:

  Part A (primary, new): the d=4 e0-gap audit of K1474.
  Part B (secondary, new as a cross-check): a full, non-family,
       direct-grid census of k >= 8 quadrics on M_6 at q = 32 and q = 128,
       run under a different modulus, layout and algorithm, confirming
       K1475's published q=128 numbers and closing its family-only
       limitation with an enumeration-level check.

## Part A — d=4 e0-gap audit of K1474 (status: computed EXHAUSTIVE)

K1474 counted k >= 8 quadrics on M_4 = {(t^4,t,1)} + INF + N via 8-hit
grid cells.  A cell in an e=0 grid row with exactly 7 hits also gives
k = 7 + [e=0] = 8 (Lemma 1 below), so such cells would be a completeness
gap in K1474.  The audit reruns the d=4 census with thresholds that
separate e=0 rows and records hist_e0[7] (and the b=0 analogue):

* q=32: b=1 and b=0 sectors; q=64: b=1,2,4 and b=0; q=128: b=1 and b=0.
* Result: hist_e0[7] = 0 and b0_hist_e0[7] = 0 in EVERY sector checked,
  at all three field sizes, in both implementations (probe S3 and
  verifier V6, different moduli, different grid layouts).
* The 8-hit histograms reproduce K1474's published values exactly:
  q32: hist8=0 (b=1), b0=620; q64: 768/576/576 (b=1/2/4), b0=11,160,
  b0_e0_8=72; q128: hist8=4,608, hist_e0_8=128, b0=188,976,
  b0_e0_8=2,032.
* Accounting note: the value-8 cells inside e=0 rows (128 at q=128,
  72 at q=64) are k = 9 quadrics, not k = 8; this is consistent with
  K1474's published k-histograms and requires no erratum.

Conclusion: K1474's totals are complete; no k=8 quadric was missed.  This
closes the remaining task (a) of the K1474/K1469 follow-up list.

## Part B — independent full-grid d=6 census, q=32 and q=128
(status: computed EXHAUSTIVE; headline numbers already in K1475,
independently re-derived here)

Same curve and notation as K1475.  All quadrics F = aX^2+bXY+cXZ+eY^2+
fYZ+g0Z^2 with k = |F=0 cap M_6| >= 8 are counted by complete finite
enumeration:

| q | sector A (a=1,b=1) | sector B (a=1,b=0) | sector C (a=0,b=1) | total k>=8 | k-histogram |
|---|---|---|---|---|---|
| 32 | 775 (= 31 x 25 normalized) | 0 | 155 | 930 | {8: 930} |
| 128 | 359,156 (= 127 x 2,828) | 1,016 | 48,260 | 408,432 | {8: 376,047; 9: 27,940; 10: 4,445} |

Sector D (a=b=0) is excluded by proof (line pair, k <= 4).  Unlike
K1475's family algorithm, this is a direct grid enumeration over all
(e,f,c,g0) cells with FULL capture: all 2,828 + 1,016 + 48,260 = 51,904
normalized solutions at q=128 were extracted and individually
classified (all conics; K1476's arc theorem makes this structural).
Where K1475's and this kit's numbers overlap, they agree (930 at q=32,
408,432 / {8,9,10} at q=128), and this kit adds the per-sector B/C
decomposition and the Frobenius orbit statistics on the normalized
4-tuples (e,f,c,g0):

* q=32: A: 5 orbits of size 5; C: 31 orbits of size 5; B: empty.
* q=128: A: 404 orbits, all size 7; B: 146 orbits (1 GF(2)-fixed +
  145 of size 7); C: 6,896 orbits (2 GF(2)-fixed + 6,894 of size 7);
  orbit sums reproduce the totals exactly.

## Proof chain (Lemmas 1-6; valid for any q=2^h with gcd(6,q-1)=1)

1. Point count: F(P(t)) = a t^12 + b t^7 + c t^6 + e t^2 + f t + g0,
   F(INF)=a, F(N)=e, so k = #roots(g) + [a=0] + [e=0].  (Verified per
   solution by direct evaluation.)
2. M_6 is a hyperoval (odd h): complete line census over all q^2+q+1
   canonical lines, both moduli, max intersection 2.  Hence line pairs
   give k <= 5 and every k >= 8 quadric is a nondegenerate conic (also
   the content of K1476's theorem).
3. Sector decomposition (exhaustive, disjoint): normalize a!=0 -> a=1
   (b!=0 -> b=1: sector A; b=0: sector B); a=0, b!=0 -> b=1 (sector C);
   a=b=0 -> line pair (excluded).
4. sigma_lambda = diag(lambda^6, lambda, 1) preserves M_6 (t -> lambda t)
   and acts freely on sector A since lambda^5 = 1 has no solution for
   q=32,128; each sector-A normalized solution represents exactly q-1
   quadrics.  Sectors B, C are covered exactly once by their census.
5. Grid census: for fixed (a,b,e,f), each root t != 0 picks the line
   c t^6 + g0 = KK(t) in the (c,g0) plane; s = t^6 is a bijection of
   GF(q)*.  Thresholds: A: e!=0 -> value>=8, e=0 -> value>=7;
   C: e!=0 -> value>=7, e=0 -> value>=6.  t=0 is a root iff g0=0.
6. tau-mirror: tau = (X,Y,Z)->(X,Z,Y) maps M_6 to M_{d'} with
   d' = 6^{-1} mod (q-1) (26 resp. 106); k(F,M_6) = k(F^tau, M_{d'})
   with coefficients (a,b,c,e,f,g0) -> (e,b,f,a,c,g0).  Verified on all
   q=32 solutions and the recorded q=128 examples.

## Verification architecture (independence)

probe_d4audit.py (primary): own GF from primitive moduli, standard grid
FLAT[psi][inv][g0] (cell c*q+g0); q=32: every normalized solution
re-verified (k, root multiset, polar type, conic point count 33,
tau-mirror, lambda-orbit freeness over all q-1 multipliers); q=128: full
capture of all 51,904 normalized solutions, all classified conic, first
64 per sector additionally re-verified (root multiset, point count 129,
tau-mirror); S0 hyperoval line census; S3 d=4 audit with hard-coded
K1474 constants.

verify_d4audit.py (ALL_OK, 35/35 checks): second primitive modulus per
field; log/exp multiplication instead of MUL tables; TRANSPOSED grid
(cell g0*q+c) with its own table; 128 sample rows per sector cross-checked
cell-by-cell against a fully independent direct construction (for each
t and c, g0 is forced); q=32 complete DIRECT sector enumeration (root
histogram per (e,f,c) over all t, no grid): 25/0/155, 930, {8:930},
all conic, orbit structures (5,{5:5}) / (31,{5:31}); q=128 transposed-grid
census reproduces 2,828/1,016/48,260, the k-histogram, total 408,432,
all conic, orbit structures as above; V5 re-checks the probe's recorded
solutions/examples inside the probe's own fields with the verifier's
carryless implementation; V6 reproduces the d=4 audit against
hard-coded K1474 constants.

Determinism: both scripts run twice, byte-identical outputs (sha256 in
MANIFEST.md).  fresh_run.sh is staged (probe1/probe2/verify1/verify2/
compare) because a single full pass exceeds a 300 s command budget.

## Scope limits

* Part A is a finite complete audit at q=32/64/128 only (the K1474
  census fields), not a statement about all q.  The b=0 e=0 rows cannot
  contain 7-root cells for a structural reason (the g-polynomial has
  degree <= 4 there), so the observed zeros are expected; the machine
  check is the recorded evidence.
* Part B overlaps K1475's headline by design (cross-check); the q=64
  d=6 case (h even, M_6 not an arc, 7 b-representatives needed) remains
  open, as in K1475.
* The group-theoretic explanation of the orbit counts (404/146/6,896
  at q=128; N_norm=4,608 in K1474) remains open.

## Development bugs (disclosed)

1. Earlier probe iteration: junk line in the lambda spot check; fixed
   (freeness now asserted over all lambda).
2. Earlier verifier iteration: frobenius_orbits ran on 5-tuples (orbits
   escaped); fixed to 4-tuples.  V6 check-name format bug; fixed.
   frob_norm helper type mismatch; removed in the rewrite.
3. The lane sandbox hit its 300 s command budget and reset, destroying
   the working tree; both scripts were rebuilt from the recorded design
   and all numbers re-derived fresh (this is the published code).
4. Verifier rewrite bugs found and fixed during this session, both
   caught by the kit's own independent channels: (a) make_tflat fused
   log(kk^g0) as log(kk)+log(g0), invalid because XOR is field addition,
   not multiplication (caught by the direct-row cross-check); (b)
   census_v captured (e,f,g0,c,v) while consumers unpacked (e,f,c,g0,v)
   (caught because the mis-keyed quadrics classified as line pairs,
   contradicting the hyperoval ground truth that k>=8 forces a conic).
5. K-number collision: this kit was originally prepared as K1475 before
   discovering that a parallel lane had published K1475 (segre-d6) at
   19:57Z and a second lane had reused K1475 (m-ovoid) at 20:26Z; it
   was renumbered K1478 and re-scoped to the non-duplicative parts.
   The K1475 double assignment in main is recorded here; this kit does
   not modify the other lanes' items to avoid simultaneous-write
   conflicts.
