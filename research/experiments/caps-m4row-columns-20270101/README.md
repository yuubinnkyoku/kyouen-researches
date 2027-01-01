# caps-m4row-columns-20270101 (K8443 + K8444)

Full-column census COLUMNS of the caps m=4 row t=0 column, plus the
FRONTIER-STAIR dictionary that connects the K8401 staircase program
with the K8439/K8440/K8441/K8442 near-diagonal frontier program.
Fast lane, 2027-01-01 (1155z session). The census parts are FINITE
OBSERVATIONS; the FRONTIER-STAIR identity is an UNCONDITIONAL
proposition (pure reparametrization, hand proof in K8443). See the
K-items for the exact epistemic split.

## New results

1. FRONTIER-STAIR (K8443, proved): k_frontier(j,v) = A_{j+1}(v) - j.
   The near-diagonal frontier (K8439/K8440/K8442) and the K8401
   staircase A_j(v) are the same object up to the bijection a = k+j.
   Corollaries: slope identity sigma_stair = sigma_frontier + 1
   (16/3 = 13/3+1, 54/7 = 47/7+1, 35/2 = 33/2+1); CONJ-FRONT1 is
   equivalent to the v=1 staircase closed form; the K8442 v=2
   residue law converts to the staircase law
   A_i(2) = (54(i-1) + e_{(i-1) mod 7})/7; the v=3 slip law regime 1
   converts to A_i(3) = ceil((35i-6)/2); the published frontier
   entries capped at the k=10 sweep floor resolve to the true
   values k_f(1,1)=5, k_f(2,1)=9, k_f(1,2)=5.

2. Complete column census (K8444): 1,755 boards, 412,425 cells.
   Windows: v=1 a in [6,345] (340 boards), v=2 [6,575] (570),
   v=3 [6,405] (400), v=4 [6,450] (445). Every t=0 column
   d_k(0)|(a,v), k = 0..a+1, evaluated exactly (NumL row, then
   in-place forward difference table).

3. Band contiguity: in ALL 1,755 boards the negative set is exactly
   the contiguous band [a+1-j*(a), a+1] with k_hi = a+1 (0
   violations). Extends the K8401 BAND-CHARACT equality check to
   v=1 (a<=345) and v=4 (a<=450) for the first time, and to larger
   windows for v=2 (a<=575) and v=3 (a<=405).

4. DK-ZEROS invariant: below the band, zeros occur exactly at the
   structural block k in [0, floor((a-1)/(v+1))] and every cell
   between the block and k_lo is strictly positive (0 violations,
   all boards). Column-side form of the K8442 in-band zero formula;
   equivalently NumL_a(a,t,v) has a t=0 root of multiplicity exactly
   floor((a-1)/(v+1))+1 in every censused board.

5. v=1 staircase, first extraction: A_j(1) for j = 1..65. Closed
   form A_j(1) = ceil(13(j-1)/3) + j holds 60/60 for j in [6,65];
   exceptions j in {1,2,3,5} (exactly the exterior of the
   CONJ-FRONT1 domain j >= 5 under the dictionary). Confirms
   CONJ-FRONT1 independently for j in [5,64].

6. v=2 staircase to j=75: K8401 pinned values reproduce 26/26; the
   converted e-law holds 73/73 for i in [3,75] (exceptions
   A_1 = A_2 = 6); LAW-COLA A_{7m-1} = 54m-11, A_{7m} = 54m-4 for
   m = 1..10 (now a corollary of the K8442 law); the K8401
   STAIR-GAPS observation is resolved: 7-gaps sit exactly at
   staircase indices i with (i-1) mod 7 in {2,6}, shifted to
   (i-1) mod 7 = 3 inside the bump window i in [17,52]
   (positions 7,10,14,18,21,25 for i <= 26; the K8401 note "17" is
   a typo for 18 - its own pinned A_17-A_16 = 8).

7. v=3 staircase to j=23: K8401 pins reproduce 9/9; closed form
   A_j(3) = ceil((35j-6)/2) holds 22/22 for j in [2,23] (exception
   A_1 = 6) - exactly the slip-law regime 1 of K8442; the first
   slip (frontier j=23, staircase i=24) falls just outside this
   window, consistent with K8442.

8. v=4: negative cells exist only for a in [6,17]; j*(a) <= 1 in
   every board (band [a,a+1] at a in {6,7}, top-cell-only band
   [a+1,a+1] for a in [8,17], empty for a >= 18, matching the
   K8400 T0-BAND-VANISH side); A_1(4) = 6 and no A_j(4) for j >= 2
   in the window; the v=4 frontier table is empty. Consistent with
   NOFRONT-V4 (K8441), which closes j in [2,6] universally; this
   census adds finite evidence for j >= 7 (a <= 450).

9. Independent cross-validation: a complete second implementation
   (NumL row -> difference table -> column records; the
   frontier-deep kit uses an O(j) incremental evaluator instead)
   reproduces the K8401 staircase pins (26+9), the K8440 published
   frontier tables (26+34+8 points), and the K8442 v=1/v=2/v=3
   laws in the overlap windows (60/73/22 points).

## Kit layout

    README.md                  this file
    MANIFEST.sha256            sha256 of every kit file
    scripts/probe_columns.py   deterministic census generator
                               (single run writes the published JSON,
                               byte-identical on regeneration)
    scripts/verify_columns.py  fail-closed verifier (meta, band 1..4,
                               laws, xcheck, tamper, all)
    output/columns_census.json published census: per-board records
                               [a, k_lo, neg_count, zeros_below],
                               staircase and frontier tables, meta

## Verification

    cd scripts && python3 verify_columns.py all      # ~77 s
    python3 verify_columns.py meta | band 1..4 | laws | xcheck | tamper

Gates: META (structure, counts, derived-table consistency, v=4
negative set), BAND v (independent recompute of every board for v:
record match, contiguity, k_hi = a+1, exact structural-zero
positions, strict positivity below the band, staircase match),
LAWS (K8401 pins 26+9, K8440 published tables 26+34+8, v=1 CF
60/60 + exceptions, v=2 e-law 73/73 + LAW-COLA m<=10, v=3 CF
22/22, v=4 claims, dictionary identity + floor caps + CONJ-FRONT1
60/60 + K8442 v=2 law 73/73 + v=3 regime-1 22/22), XCHECK
(independent per-cell finite differences at 9 staircase boundaries
+ v=4 boundary cells + the A_2(2) exception), TAMPER (8 in-memory
mutations, each must break its gate; 8/8 exit 1).

Regeneration: python3 probe_columns.py out.json is deterministic
(md5-identical across runs, no timestamps).

Epistemic note: the census, the converted staircase laws and the
closed forms are finite observations over the stated windows, not
universal theorems. The FRONTIER-STAIR identity itself is an
unconditional universal proposition. check.py/build.py not run
(PC unreachable, scheduled task). 11x11 empty board UNKNOWN.
Verdicts NOT consumed. WIN/LOSS adjudication is the chain owner's
exclusive right.
