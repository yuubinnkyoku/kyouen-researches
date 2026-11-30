# K1472 — Structure of the sporadic conic 6-subsets at q = 32: C_{q−1} orbits, Vieta characterization, and the affine-3-flat theorem

This directory is the machine kit for K1472. It continues K1469
(`research/experiments/ag2q-conic-6subset-census-monomial-20261130/`),
which recorded the sporadic conic 6-subsets of the monomial hyperovals
M_4, M_8 (translation) and M_6 (Segre) at q = 32 exhaustively but left
their structure open.

## Contents

| file | role |
|---|---|
| `probe_k1472.py` | primary experiment: S1 census reproduction, S2 orbit structure, S3 Vieta necessary, S4 Vieta sufficient (full 8-subset enumeration), S5 enrichment statistic, S6 flats theorem, S7 subspace survey |
| `verify_k1472.py` | fully independent verification (V1–V7): second primitive modulus (41 = x^5+x^3+1, runtime-searched; probe uses 37 = x^5+x^2+1), carryless shift-XOR arithmetic + Fermat inverses, sparse-g conic fitting, last-column-first kernel elimination, echelon-basis subspace enumeration |
| `out/probe_k1472.json` | probe output, 7/7 PASS, 2 runs byte-identical, sha256 `e266084f…` |
| `out/verify_k1472.json` | verify output, 7/7 ALL_OK, 2 runs byte-identical, sha256 `a9e4645c…` |
| `fresh_run.sh` | rerun both scripts twice from scratch |

## Results (see PROOF.md for statements and proofs)

1. **Lemma SY** (proved): sigma_lambda(x,y,z) = (lambda^d x, lambda y, z)
   fixes M_d for every d and every lambda in GF(q)*, so every census bin
   is a union of free C_{q−1}-orbits; at q = 32 (31 prime, no bin
   4 <= k <= 30 can contain an invariant conic) all orbit sizes are 31:
   21824 = 704·31, 992 = 32·31, 620 = 20·31 (d = 4, 8);
   16368 = 528·31, 1023 = 33·31, 930 = 30·31 (d = 6).
   Combined with the Frobenius (which also fixes every M_d setwise) the
   k = 8 family collapses to 4 orbits (d = 4/8) and 6 orbits (d = 6).
2. **Proposition V** (proved at (32,4), both directions machine-exhaustive):
   the k = 8 conics of M_4 correspond to 8-subsets T with e1 = e2 = e5 =
   0 — and in fact e3 = 0 as well.
3. **Theorem F** (proved at (32,4), both directions machine-exhaustive;
   universal flat->conic direction proved for all h): the sporadic
   k = 8 family of M_4 is EXACTLY the family of affine 3-flats
   (cosets of 3-dimensional GF(2)-subspaces) of GF(32):
   155 subspaces × 4 cosets = 620 flats = 620 k = 8 conics, the conic
   of a flat T = v + U being given by the shifted subspace polynomial
   g(x) = P_U(x) + P_U(v) with support {0,1,2,4,8}.  None of the 155
   subspaces has a vanishing x^2 coefficient (so k = 9 never occurs at
   q = 32).
4. **Prediction (unverified)**: at q = 128 (h = 7, d = 4 valid,
   gcd(2,7) = 1) the flat construction gives at least
   11811·16 = 188976 conics meeting M_4 in 8 or 9 points, of which
   >= 2032 (from the 127 a2 = 0 subspaces) meet it in 9.
5. **Subspace survey** (exhaustive, h in {4,5,6,7}): 3-dim subspaces
   with vanishing x^2 subspace-polynomial coefficient: 0 (of 15),
   0 (of 155), 9 (of 1395), 127 (of 11811). The naive "only the GF(8)
   subfield" guess is false (h = 7 has no GF(8) subfield yet has 127).
6. **Enrichment observation** (finite): the fraction of affine
   5-subsets of M_d whose conic meets M_d in >= 6 points is 100% for
   d = 2 (conic + nucleus), 63.05% for d = 4, 60.67% for d = 6, versus
   the random-sparse-polynomial model value 57.57%.

## Relation to the 11×11 board

None: this kit works in PG(2, 2^h). The standard 11×11 empty board, its
19 roots, the two-stone roots {60, 27}, the third move {100, 108}, S2
and all closure classes remain UNKNOWN at all times; no verdict is
consumed.
