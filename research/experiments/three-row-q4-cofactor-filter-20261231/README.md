# three-row-q4-cofactor-filter-20261231 (1135z fast lane)

3xM q=4: cofactor-filter first-occurrence / absence-bound engine for the five
mult values the 1000z frontier lane deferred as "needs a smarter cofactor
filter": **105, 140, 147, 189, 99**. Executed by the 2026-12-31 1135z fast
lane under the declaration
`research/log/2026-12-31-1135z-fast-lane-cofactor-filter-declaration.md`
(commit 6879d649).

**Scope-collision notice.** The 1132z lane declared the same mults and caps
(whale2 all-anchor + scan_10@1e18, commit 9ae056cb, 11:27:45Z) seven minutes
before this lane's declaration (11:34:58Z); both lanes independently took
over the 1000z lane's deferred list and neither declaration listed the other.
Per claim-first, **canonical publication (K item numbering and
ladder_table.txt rows 99/105/140/147/189) is deferred to the 1132z lane.**
This kit and the results log
`research/log/2026-12-31-1300z-fast-lane-cofactor-filter-results.md` publish
this lane's independently obtained, fully verified numbers only as a
cross-check resource. They must not be double-promoted: whoever promotes
first (expected: the 1132z lane) owns the K item and the ladder rows.

## Results (output/out_main_extract.txt; full-run sha256 in MANIFEST.md)

| mult | K_min | previous bound | this run | result |
|-----:|------:|---------------:|---------:|--------|
| 105 | 6 | absent <= 1e15 | cap 1e18 | **FOUND s = 34877811059082433** (first occurrence; 8 occurrences <= 1e18) |
| 140 | 6 | absent <= 1e15 | cap 1e18 | **FOUND s = 1223534701686657** (first occurrence; 1182 occurrences <= 1e18) |
| 147 | 6 | absent <= 1e15 | cap 1e20 | ABSENT <= 1e20 |
| 189 | 6 | absent <= 1e15 | cap 1e17 | ABSENT <= 1e17 |
| 99  | 10 | absent <= 1e17 (scan_10) | cap 1e18 | ABSENT <= 1e18 |

Winner factorizations (of s^2+8):

- mult 105: 3^2 · 17^6 · 97^4 · 137^2 · 3370034386513  (D = 210, S = 0)
- mult 140: 17^6 · 41 · 97^4 · 51593 · 331190201  (D = 280, S = 0)

Run stats (STATS line): 85 groups, 655271 tuples, 4869044 candidates,
111718 fully factored, 1190 hits; 2m18s wall. The full occurrence lists
(8 hits for 105, 1182 for 140, all <= 1e18) are the HIT lines of the full run log (see MANIFEST.md for its sha256 and the reproduction command).

## Method (scripts/engine.js, self-describing header)

Closed form (K8269, proved): mult(s) = (D-S)/2, D = prod over split primes
p = 1 (8) with p^f || s^2+8 of (f+1), S = 1 iff all split exponents even;
inert (3 mod 8) odd exponent forces mult = 0. For each target mult M and each
S-side, D = 2M+S; every factorization of D into factors >= 2 gives an
exponent pattern, and every s with mult(s) = M realizes one of them.

For each pattern the engine enumerates a prefix of the largest exponents as
tuples of distinct split primes, builds the 2^ell CRT classes of
x^2 = -8 (mod prod q_i^{f_i}), and walks candidates s <= cap; each
candidate's s^2+8 is fully factored (prefix primes stripped) and judged by
the closed form. Enumeration uses the **v2 ordering-fold bound**: at level k
inside a maximal run of j equal exponents f at 1-based position m,
effExp(k) = f·(j-m+1) and
q_k <= (n / (prodSoFar · Rmin(k)))^(1/effExp(k)), n = cap^2+8, where Rmin(k)
is the largest-exponent-first minimal split-prime product of the tail
entries. Validity: every hit is covered by its smallest-run-members tuple,
which satisfies the fold bound (proof sketch in the engine header). Prefix
length is chosen by a cost model (walkEst·250us + tupleEst·15us); the S=1
sides are trivially closed for all five mults (D = 211, 281, 5·59, 379, 199:
prime-impossible or p^59 > cap^2+8). Walks are grouped only on exact
(cap, prefix, effExp, rmin) matches; candidate duplicates are removed by a
global seen-set. Fully deterministic (fixed Pollard-Brent c-sequence, no
timestamps): re-runs are byte-identical.

## Verification gates (all PASS)

1. `engine.js selftest`: 35 checks — iroot / invMod / Miller-Rabin / Pollard
   (incl. regression 43924139062409 = 1812689 × 24231481) / Hensel lifting
   (17^6, 41^4) / pattern counts (105→16, 99→12, 140→22, 147→13, 189→22,
   each cross-checked against independent full enumeration) / closed-form
   reproduction of 17 published first occurrences / mini end-to-end runs
   (mult 14 @ 1e9, mult 15 @ 1e8).
2. **Positive controls** (output/out_c1.txt, out_c2.txt, out_c3_extract.txt; s0only
   mode, 3-way split): 17/17 known first occurrences reproduced exactly —
   14@146335776, 15@21123829, 21@14749565021, 22@70399707668469,
   26@6469164347693595, 30@817162480, 33@28822504715872107,
   35@674227909592904, 42@158512925985, 56@9098353151, 60@10105964463,
   63@1065169016901, 70@303986011051617, 84@90831182509, 120@29951832888,
   126@73279847655963, 168@8082200976753. These cover the machine shapes
   {6,4,+free}, {6,2,2,+free}, {4,2,+free}, {6,+free}, {10,2,+free} and the
   12-exponent (17^10/17^12) classes.
3. **Negative controls** (output/out_neg.txt): 105/140/147/189 @ 1e15 and
   99 @ 1e14 → 0 hits, consistent with the ladder bounds published at
   declaration time (scan_6@1e15; 99's row has since moved to 1e17 by
   scan_10, and this run's 1e18 sweep is a superset of that territory).
4. **Reproducibility**: the full production run was re-executed and the
   output is byte-identical (sha256(out_main.txt) = sha256(out_main_repro.txt)
   = 70f96b109fc57dd277491509f585b874a1f886933c39c7b784141a880dcaaceb; the
   duplicate file is not republished, only its hash).
5. **New first occurrences, three-way independent verification**:
   a. engine closed form from the full factorization (D, S above);
   b. independent factorization and closed-form recomputation in
      Python/sympy `factorint` — both winners match (D=210/S=0 and
      D=280/S=0);
   c. constructive verification with the published kit's combo_verify.js
      `spanCombosBig` (scripts/verify_fo.js → output/verify_fo_output.txt;
      requires combo_verify.js / first_occurrence.js from
      ../three-row-q4-mult-first-occurrence-20261231/scripts/): all
      210 / 280 divisor-combo elements built over the split primes,
      window-reduced, converted through the Pell bijection; every canonical
      solution satisfies a2·(s−a2) = 2·a1·(s−a1)+2 in BigInt with bounds and
      pairwise distinctness; hits = mult = 105 / 140, selfConj = S = 0,
      combos = D. Input-factorization gates G1-G4 run first in the driver:
      BigInt Miller-Rabin primality of every claimed factor, product
      equality with s^2+8, residues only 1/3 mod 8, inert exponents even.
      (s = 34877811059082433 > 2^53, so the kit's Number-based factorS path
      cannot be used; the driver passes s as BigInt with the sympy-confirmed
      factorization, and G2 re-verifies the product exactly.)
6. mult 99: this run covers all 12 patterns (K_min = 10), a superset of the
   published scan_10@1e17 territory; 0 hits <= 1e18.

## Generated areas

README.md / research/knowledge/generated/ not edited. check.py / build.py
not run (PC unreachable, standard disclosure).


## Promotion update (2026-12-31 1345z lane)

The 1132z lane has been silent on main for over 2h10m since its declaration
(9ae056cb, 11:27:45Z; re-confirmed at 13:38Z against latest main 21a35637),
exceeding the 2-hour bar convention. Per the condition recorded in the
1135z results log ("if 1132z stays silent, the next execution may promote
using this kit's evidence after re-confirming claim status"), this lane's
results are now promoted canonically as **K8304**
(research/knowledge/items/K8304-mult105-mult140-first-occurrence-f2-frontier.md)
and the ladder_table.txt rows 99/105/140/147/189 are updated in-place.
If the 1132z lane (or a later run of it) publishes its independent whale2
results, they should be merged into K8304 per the AGENTS.md same-proposition
rule, not double-promoted. The 1132z scope B (scan_10@1e18 absence extension
for mults 110/154/165/198) remains with the 1132z lane and is not covered
by this promotion.
