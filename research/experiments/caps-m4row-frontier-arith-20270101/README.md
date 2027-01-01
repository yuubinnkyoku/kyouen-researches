# caps-m4row-frontier-arith-20270101 (K8440)

Census FRONTIER-ARITH: closed-form conjectures for the near-diagonal
sign frontier of the t=0 column, extending K8439 FRONTIER-CENSUS to
k=160. Fast lane, 2027-01-01 (0930z session, fifth publication).
THIS IS A CENSUS PLUS CONJECTURES, NOT A UNIVERSAL THEOREM.

## Conjectures (both fully confirmed in the probed range)

CONJ-FRONT1: for j >= 5,

    k_frontier(j, 1) = ceil(13j/3) + 1

i.e. the v=1 row-addition frontier (first k with
d_k(0)|(k+j, 1) < 0) follows an exact arithmetic law with slope
13/3. Confirmed 26/26 for j in [5, 30] (k up to 131). For j = 3, 4
the observed values 14, 18 sit below the law (18 = ceil(52/3)+1
would be 19); j = 1, 2 are negative already at the probe floor
k = 10.

CONJ-FRONT3: for j >= 1,

    k_frontier(j, 3) = ceil((33j + 29)/2)

slope 33/2. Confirmed 8/8 for j in [1, 8] (k up to 147).

## v=2 frontier (law not yet identified)

Observed 20 points, j in [1, 20] (k up to 138):

    10, 17, 24, 31, 38, 44, 51, 58, 64, 71, 78, 85, 91, 98, 105,
    112, 118, 125, 132, 138

intervals 7,7,7,7,6,7,7,6,7,7,7,6,7,7,7,6,7,7,6 - near-arithmetic
with step 7 and occasional 6 (LSQ slope 6.74). No closed form yet;
the 6-dips do not follow an obvious period. Next probe: j in
[21, 33] to test period-13 structure (first 13 intervals sum to
88, hinting 88/13).

## v=4

No negative cell for j in [1, 4] up to k = 160 (604 cells confirmed
non-negative). The v=4 frontier starts beyond k = 160 even at j=1.

## Consequences (finite observations)

1. The band width w(k) widening schedule is exactly the CONJ-FRONT1
   law: w(k) >= j iff k >= ceil(13j/3)+1 (for j >= 5), so
   w(k) = max{j : ceil(13j/3)+1 <= k} - a closed-form candidate for
   the K8437/K8439 BANDWIDTH observation.

2. The exception-row v-expansion thresholds of K8439 acquire
   closed-form candidates: a=k+1 row v=3 from k=31
   (= ceil((33+29)/2)), a=k+2 row v=3 from k=48, a=k+3 row v=3
   from k=64 - all three are CONJ-FRONT3 instances at j=1,2,3.

3. The frontier slopes steepen rapidly with v: 13/3 (~4.33),
   ~6.74, 33/2 (16.5), >160/1 for v=4. The steepening suggests the
   sign structure is controlled by a v-dependent dominant Taylor
   coefficient of NumL at t=0 - open theoretical question.

## Kit layout

    README.md                this file
    MANIFEST.sha256          sha256 of the four files
    output/arith_results.json  frontier table + conjecture checks
    scripts/probe_arith.py   deterministic probe (writes the json)
    scripts/verify_arith.py  fail-closed verifier

## Verification

    python3 scripts/verify_arith.py output/arith_results.json

Gates: G1-META, G2-TABLE (every frontier entry directly confirmed:
d(k_f) < 0 and d(k_f - 1) >= 0; None entries confirmed non-negative
over the whole k range), G3-CONJ1 (26 recomputed predictions),
G4-CONJ3 (8 recomputed predictions), G5-COUNTS. 983 checks, ~2.5 s,
ALL PASS. Tamper 7/7 exit 1 (table31, table13v3, conj1, conj3,
v4claim, counts, theorem).

Epistemic note: census + conjectures. CONJ-FRONT1/CONJ-FRONT3 are
supported by exact integer computation over the stated ranges and
are NOT proved universally. check.py/build.py not run (PC
unreachable, scheduled task). 11x11 empty board UNKNOWN. Verdicts
NOT consumed.
