# K1469 — Conic 6-subset census of the monomial hyperovals M_d: the conic+nucleus theorem (d = q−2 family), the tau-mirror invariance, and the discovery of abundant sporadic conic 6-subsets at q = 32

Conventions as in K1452/K1453/K1454/K1464/K1468: PG(2,q), q = 2^h, char 2,
`P(t) = (t^d, t, 1)`, `INF = (1,0,0)`, `N = (0,1,0)`, M_d = {P(t)} ∪ {INF, N}.
A 5-subset of a hyperoval is a 5-arc and determines a unique conic; the
**census** of M_d fits the conic of every 5-subset and records, for each
distinct conic, k = |C ∩ M_d| when k ≥ 6. Since a 6-arc cannot lie on two
distinct conics (Bézout: two conics share ≤ 4 points over the closure;
line-pair vs 6-arc ≤ 4), the total number of conic 6-subsets is
Σ C(k,6) over the recorded conics. By K1455 Theorem D6c the conic 6-subsets
are exactly the degenerate (all-six-pentagon-points-coincident) hexagons.

## 0. What is new

1. **Lemma CN (conic+nucleus lemma)**: if a hyperoval has the form
   M = C ∪ {n} (a conic plus its nucleus), then n is always among the six
   pentagon points of every hexagon, the six pentagon points coincide
   (all = n) iff n ∉ S, and the collapsed hexagons number C(q+1,6).
   (Same proof skeleton as K1468 Theorem CT6: 5-subsets of C are
   conic-inscribed with pentagon = nucleus; Bézout + D6c for the rest.)
2. **Theorem CN3 (the d = q−2 family)**: for every h,
   M_{q−2} = C ∪ {P(0)} with C: XY + Z² = 0 and nucleus P(0) = (0,0,1);
   explicitly C = {P(t) : t ≠ 0} ∪ {N, INF}. Hence the full K1468-style
   trichotomy holds for d = q−2 as well: P(0) is always a pentagon point,
   collapse ⟺ P(0) ∉ S, count C(q+1,6). Together with d = 2
   (C = XZ+Y² = {P(t)}∪{INF}, nucleus N) and d = 2^(h−1)
   (C = X²+YZ = {P(t)}∪{N}, nucleus INF), all three known "big-section"
   exponents are exactly the conic+nucleus presentations, and the census
   confirms each with a single conic with k = q+1 (q = 8: 9, q = 16: 17,
   q = 32: 33 — totals 84 / 12376 / 1107568 = C(q+1,6), including the new
   rows d = 6 at q = 8, d = 14 at q = 16, d = 30 at q = 32).
   Note M_{q−2} is a hyperoval for ALL h (conic + nucleus is the classic
   hyperoval: every line through the nucleus is a tangent), even though
   q−2 is not a power of two — the K1458/K1459 validity tables never
   listed d = q−2.
3. **Proposition M (mirror invariance)**: the collineation τ(x,y,z) =
   (y,x,z) maps M_{2^i} → M_{2^(h−i)} and conics to conics, so the whole
   census (k-histogram and total) is invariant under d ↦ 2^h/d. Verified
   exactly: q = 32, d = 4 and d = 8 have identical censuses.
4. **Discovery — sporadic conic 6-subsets are abundant**: at q = 32 the
   non-conic-nucleus exponents have thousands of conic 6-subsets:
   d = 4 (and by Proposition M, d = 8): 23436 conics meeting M_4 in
   k = 6 (21824), 7 (992), 8 (620) points, total 46128 conic 6-subsets;
   d = 6 (Segre, h = 5): 18321 conics, k = 6 (16368), 7 (1023), 8 (930),
   total 49569. This refutes the "no sporadic conic 6-subsets"
   extrapolation from K1458's sampling and shows degenerate hexagons of
   M_d exist far beyond the conic+nucleus families. By D6c these numbers
   are also the exact degenerate-hexagon counts (the hexagons are 6-arcs;
   arc validity verified exhaustively for every (q,d) in the grid).
5. **Bound (observed at the boundary)**: for a conic C with a₁ ≠ 0 the
   restriction F(P(t)) is a polynomial of degree ≤ 2d, so C meets
   {P(t)} in at most 2d points and |C ∩ M_d| ≤ 2d + 2; the k = 8 = 2d
   conics at (32,4)/(32,8) saturate the finite-point part of the bound.

## 1. Lemma CN and Theorem CN3

**Lemma CN.** Let C be a nondegenerate conic with nucleus n and
M = C ∪ {n} ⊆ PG(2,q). Then for every hexagon S ⊆ M: (0) the 5-subset
S ∖ {n} lies on C, so its pentagon point is the nucleus n (K1454
Theorem P) — n is always one of the six pentagon points; (i) all six
pentagon points coincide (at n) iff n ∉ S (if n ∉ S then S ⊆ C and every
5-subset is conic-inscribed; conversely a conic D ⊇ S with n ∈ S would
satisfy |D ∩ C| ≥ 5, forcing D = C by Bézout — but n ∉ C); (ii) if
n ∈ S the six pentagon points are pairwise distinct (D6c) and exactly
one equals n; (iii) collapsed hexagons = C(q+1,6).

**Theorem CN3.** For q = 2^h and d = q − 2: t^{q−2} = t^{-1} for t ≠ 0,
so P(t) = (t^{-1}, t, 1) satisfies XY + Z² = t^{-1}·t + 1 = 0; N = (0,1,0)
and INF = (1,0,0) satisfy it too (0 + 0); that is (q−1) + 1 + 1 = q+1
points, i.e. the whole conic C: XY + Z² = 0. The polar matrix of
F = XY + Z² is [[0,1,0],[1,0,0],[0,0,0]]; its kernel is (0,0,1) = P(0),
and P(0) ∉ C. Hence M_{q−2} = C ∪ {P(0)} and Lemma CN applies. M_{q−2}
is a hyperoval for every h (classic: conic + nucleus; every line through
the nucleus is a tangent, so no line meets C ∪ {n} in three points).
Machine: q = 8 (d=6), 16 (d=14), 32 (d=30): single conic XY+Z² with
k = q+1, total C(q+1,6), exhaustive; collapse cross-check 84 / 12376 by
two independent pentagon routes.

The three conic+nucleus presentations are dual under the coordinate
permutations (x,y,z) ↦ (y,x,z) etc.: the three conics XZ+Y², X²+YZ,
XY+Z² and nuclei N, INF, P(0) are the τ-orbit structure of the three
families d = 2, 2^(h−1), q−2.

## 2. Census method and correctness

Every 5-subset of M_d is a 5-arc (M_d is a hyperoval; arc validity — no
three collinear points — is itself verified exhaustively for every (q,d)
in the grid, including the newly used d = q−2 rows and Segre d = 6 at
q = 32), so the Veronese 5×6 kernel is 1-dimensional: a unique conic.
Fitting all C(q+2,5) of them and counting k = |C ∩ M_d| gives every
conic with k ≥ 6 exactly once (canonical normalized coefficient key).
Total conic 6-subsets = Σ C(k,6) because a 6-arc lies on at most one
conic (Bézout/line-pair argument). By K1455 D6c (hexagons of a
hyperoval are 6-arcs) the census total is also the number of degenerate
hexagons (all six pentagon points coincident); this is cross-checked
directly by pentagon enumeration at q = 8 (d = 2,4,6: 84 each) and
q = 16 (d = 2,8,14: 12376 each), matching the census totals exactly.
At q = 32 the sporadic totals 46128/49569 are D6c-derived (direct
pentagon enumeration of all C(34,6) ≈ 1.3M hexagons was not run).

## 3. Census table (EXHAUSTIVE q ≤ 32)

| q | d | type | k-histogram | conic 6-subsets |
|---|---|--------|-------------|-----------------|
| 8 | 2 | CN (XZ+Y², nucleus N) | {9: 1} | 84 |
| 8 | 4 | CN (X²+YZ, nucleus INF) | {9: 1} | 84 |
| 8 | 6 | CN (XY+Z², nucleus P(0)) | {9: 1} | 84 |
| 16 | 2 | CN (XZ+Y²) | {17: 1} | 12376 |
| 16 | 8 | CN (X²+YZ) | {17: 1} | 12376 |
| 16 | 14 | CN (XY+Z²) | {17: 1} | 12376 |
| 32 | 2 | CN (XZ+Y²) | {33: 1} | 1107568 |
| 32 | 16 | CN (X²+YZ) | {33: 1} | 1107568 |
| 32 | 30 | CN (XY+Z²) | {33: 1} | 1107568 |
| 32 | 4 | sporadic | {6: 21824, 7: 992, 8: 620} | 46128 |
| 32 | 8 | sporadic (= τ-mirror of d=4) | {6: 21824, 7: 992, 8: 620} | 46128 |
| 32 | 6 | sporadic (Segre, h=5) | {6: 16368, 7: 1023, 8: 930} | 49569 |

q = 64 sampled (60000 random 5-subset fits per valid d ∈ {2, 32}): only
the big-section conic (k = 65) appears. Note q = 64 has NO further valid
2^i exponents (gcd(i,6) = 1 only for i ∈ {1,5}), so no sporadic family
is expected there; q = 128 (valid d = 2,4,8,16,32,64,6) was not
enumerated (C(130,5) ≈ 3.9×10^8 fits) and is the main open census row.

## 4. Verification

* probe_k1469.py **6/6 PASS** (C1/C2/C3 exhaustive census with conic
  identity assertions for the CN rows, C4 exhaustive arc validity,
  C5 pentagon-collapse cross-check via the diagonal-line route,
  C6 q=64 samples). ~62 s. 2 runs byte-identical: out sha256
  `fb96528f…`.
* verify_k1469.py **4/4 ALL_OK**, fully independent: second primitive
  irreducible moduli by runtime search, carryless shift-XOR arithmetic
  with Fermat inverses, census kernel by bottom-up pivot elimination,
  pentagon by the conic-nucleus route (no diagonal lines). Reproduces
  the full census including the sporadic q=32 numbers (46128 /
  {6:21824,7:992,8:620} and 49569 / {6:16368,7:1023,8:930}) and the
  collapse cross-check at q=8 (d 2,4,6) and q=16 (d=14). ~163 s.
  2 runs byte-identical: out sha256 `fb335e6c…`.

### Development bugs disclosed

1. probe: the conic-evaluation count used integer `sum` instead of XOR
   on the first run, so no conic ever reached k ≥ 6 (all checks failed);
   fixed to XOR reduction. No claim was recorded before the fix — the
   failure pattern itself revealed that the "expected 0" sporadic
   hypothesis had never actually been computed.
2. probe (exploration): the first census grid asserted "0 conic 6-subsets
   for non-big-section d", which the corrected computation refuted
   (46128 at q=32 d=4); the assertion was replaced by recording + the
   mirror-equality and CN-identity assertions. This is the discovery of
   §0.4, disclosed as an initial wrong expectation.
3. probe (exploration): q=64 d=8 was initially sampled before noting
   gcd(3,6) = 3, i.e. M_8 is NOT a hyperoval at q = 64; the row was
   removed and only valid d ∈ {2,32} are sampled.
4. verify: GF(4) fallback — not used here (h ≥ 3), the runtime search
   finds genuine second moduli for h = 3,4,5.

## 5. Limitations and residuals

* The sporadic families (q=32 d=4/8/6) are recorded exhaustively but not
  explained by a closed-form theory (candidate structure: F(P(t)) is a
  polynomial of degree ≤ 2d in t; the k=8=2d conics saturate it). A
  structural description of the 23436/18321 conics (or a generating
  formula for their count) is open.
* The census is exhaustive for q ≤ 32 only. q = 128 (all seven valid
  exponents) is open; the degenerate-hexagon counts there are unknown.
* The q=32 sporadic totals are D6c-derived degenerate-hexagon counts;
  direct pentagon enumeration at q=32 was not run.
* K1468 Theorem CT6 is untouched (d = 2^(h−1) is a CN family; its
  trichotomy is Lemma CN with n = INF); K1468's note that sporadic
  conic 6-subsets were "not classified" is now answered at q ≤ 32.
