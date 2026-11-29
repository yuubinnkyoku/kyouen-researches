# PROOF MEMO — exact complete-cap minima in AG(2,q) and complete-arc minima in PG(2,q) for prime q = 7, 11, 13

Scope: **q prime only** (the C/Python tools do arithmetic in Z/q = GF(q); they are
NOT valid for prime powers q = 8, 9, 16, 25, 27, 32). The lemma table
(`lemma_bounds.py`) is pure counting and valid for every prime power.

Definitions as in K1410: cap, secant, attacked point, complete = maximal
(addable <=> unattacked).

## 1. Lower bounds: K1410 Lemmas A / B2 / C, reimplemented

`scripts/lemma_bounds.py` reimplements the three published necessary conditions
from scratch (secant incidence bound A; direction-class matching capacity B2;
secant-pair concurrency bound C with the exact max-sum-class-profile DP):

  (A)   C(k,2)(q-2) >= q^2 - k
  (B2)  C(k,2) <= (q+1) * floor(k/2)
  (C)   (C(k,2)(q-2) - (q^2-k)) * floor(k/2) >= 2 * P2min,
        P2min = C(M,2) - k*C(k-1,2) - maxsum, M = C(k,2)

Calibration (`out/lemma_bounds.json`, `calibration` in `out/results.json`): the
first-admissible k reproduces the published situation for q = 4 (4), 5 (5),
8 (6), 9 (6), 16 (8; k=8 needs the published bb16 exhaustive step), 32 (10;
10 <= min <= 15, K1410). Exclusions used here:

  q=7:  k<=4 by A, k=5 by C.        q=11: k<=5 by A.        q=13: k<=5 by A, k=6 by C.
  q=17,19: k<=6 by A, k=7 by C.

## 2. Exhaustion step: triangle normalization (new, sound for existence)

`scripts/exhaustive_complete.c` (binary `ecc`) enumerates **every k-cap that
contains the fixed triangle F = {(0,0),(1,0),(0,1)}** and tests each for
completeness (bitmask of attacked points over all C(k,2) secant lines).

*Soundness of exhaustion.* Let S be any complete k-cap in AG(2,q), k >= 3. S is
not collinear, so it contains three non-collinear points T. Some affine
g transformation g in AGL(2,q) maps T to F, and g(S) is again a complete k-cap
(AGL(2,q) maps lines to lines, hence caps to caps and secants to secants, and
is a bijection on points, so every off-cap point stays attacked). g(S)
contains F, so it is enumerated; if the enumeration reports `EXHAUSTED
complete=0`, no complete k-cap of that size exists. Conversely any WITNESS
printed is a k-cap containing F whose completeness is re-verified by the
independent Python verifier.

Enumeration details: candidates are the points off the three sides of F
(q^2 - 3q + 3 of them); DFS in increasing candidate index maintains the cap
condition (mod-q cross-product collinearity test) and an incremental attacked
bitmask; a leaf is complete iff the attacked mask covers all non-cap points.
The search is deterministic: two runs are byte-identical (committed as
`out/ecc_q13_k7_run1.txt` / `_run2.txt`; the q=11 k=6 double run is inside
`out/ecc_runs.log`).

Results:

  q=11, k=6: EXHAUSTED, leaves = 39,216 6-caps containing F, complete = 0
             (double run identical). **No complete 6-cap in AG(2,11).**
  q=13, k=7: EXHAUSTED, leaves = 1,429,940 7-caps containing F, complete = 0
             (double run identical). **No complete 7-cap in AG(2,13).**
  q=7,  k=6: WITNESSES exist (complete 6-caps), consistent with lemmas.

Leaf counts sanity: 39,216 and 1,429,940 are the exact numbers of k-caps
through a fixed triangle for (q,k) = (11,6), (13,7); both runs end with
`EXHAUSTED`, i.e. full traversal, not a timeout.

## 3. Witnesses (existence / upper bounds)

All witnesses are index lists with **point index i = y*q + x** in the
verifier convention (`verify_witness.py`); `witness_search.py` (SA) uses
i = x*q + y internally, and its outputs are transposed before verification —
the transpose (x,y) -> (y,x) is a linear bijection of AG(2,q) mapping lines to
lines, so a transposed complete cap is a complete cap; this is a convention
bridge, not an extra mathematical step.

  AG(2,7):  k=6  [0,1,7,8,17,18] and [0,1,7,8,17,23]  (ecc)   -> min = 6
  AG(2,11): k=7  SA seed 1 / seed 9 witnesses (converted)    -> min = 7
  AG(2,13): k=8  SA seed 21 / seed 22 witnesses (converted)  -> min = 8
  AG(2,17): k=10 greedy terminal (seed 201) — complete, 17/18 directions
            -> 8 <= min <= 10 (k=8 exhaustion still running at publication,
               not claimed)
  AG(2,19): k=10 greedy terminal (seed 202) — complete, 19/20 directions
            -> 8 <= min <= 10

Every witness passes `verify_witness.py`: exact line census over all q(q+1)
affine lines (cap: no line with >= 3 points; secants = C(k,2); tangents =
k(q+2-k); external = q(q+1) - secants - tangents), completeness (every
off-cap point on a secant), and direction coverage. Records:
`out/verify_outputs.json`.

## 4. Exact minima (combining 1-3)

  min complete cap AG(2,q): q=7: 6, q=11: 7, q=13: 8   (new, exact)
  (previously published by K1410: q=4: 4, 5: 5, 8: 6, 9: 6, 16: 9;
   q=32: 10 <= min <= 15)
  AG(2,17), AG(2,19): 8 <= min <= 10 (open).

## 5. PG(2,q) complete-arc minima (K1411 correspondence D1-D5)

By K1410/K1411 (D4): if C(k,2) + k(q+2-k) < q^2+q+1 then every k-arc in
PG(2,q) has an external line; by (D5) a complete k-arc with an external line
reduces to a complete k-cap in AG(2,q). Checks:

  q=7:  k<=5: 10+5*4 = 30 < 57   -> every arc of size <= 5 has an external line
  q=11: k<=6: 15+6*7 = 57 < 133  -> every arc of size <= 6 has an external line
  q=13: k<=7: 21+7*8 = 77 < 183  -> every arc of size <= 7 has an external line

Hence min complete arc in PG(2,q) >= min complete cap AG(2,q) for these q.
The witnesses for AG(2,7) k=6, AG(2,11) k=7 (both), AG(2,13) k=8 (seed 21)
cover all q+1 secant directions, so by (D2) they are complete arcs in
PG(2,q):

  min complete arc PG(2,q): q=7: 6, q=11: 7, q=13: 8   (new, exact)
  (previously published: q=4: 6, 5: 6, 8: 6, 9: 6, 16: 9)

## 6. Disclosures

Three implementation bugs were found during the work and fixed before the
committed runs; all committed outputs come from the fixed tools:

1. ecc v1 wrote the attacked bitmask with transposed indices (x*q+y instead
   of y*q+x) — detected because its q=5 k=5 witness failed the independent
   Python verification (one unattacked point);
2. collinearity/side tests used integer cross-product == 0 instead of == 0
   mod q — detected because the candidate count for q=11 was 100 instead of
   the expected q^2-3q+3 = 91;
3. an experimental SA variant double-counted each pair while initializing the
   attacked counters — detected because its claimed AG(2,17) k=9 witness had
   13 unattacked points under external verification; the committed
   `witness_search.py` (v1) has single-count initialization and passes
   internal-vs-external agreement tests.

Cross-checks: ecc q=5 k=5 witnesses verified independently (min AG(2,5)=5
consistent with K1410); the q=11 k=7 SA witness count is consistent with the
published K1389 maximal-cap census (complete 7-caps exist, none smaller);
the AG(2,13) k=8 witnesses are the first complete caps of AG(2,13) on record.

## 7. Not claimed

- No statement about q=17, 19 minima beyond 8 <= min <= 10; the k=8/k=9
  exhaustive runs were not finished.
- No ecc statement for prime-power q (tools are prime-q only).
- 11x11 board and all game-theoretic positions: UNKNOWN, untouched
  (bookkeeping only, no verdict consumed).
