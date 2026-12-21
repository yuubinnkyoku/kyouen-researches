# PROOF MEMO — complete cap lower bounds in AG(2,q) and the AG/PG correspondence

Definitions. AG(2,q) with q^2 points and q(q+1) affine lines; a **cap** is a
point set S with no 3 points on a line; a **secant** of S is a line meeting S
in 2 points (a secant of a cap always meets S in exactly 2); a point p not in
S is **attacked** if some secant passes through p; S is a **complete cap** if
every p not in S is attacked (equivalently S is maximal: p is addable iff no
line through p holds 2 points of S, i.e. addable <=> unattacked).

## Lemma A (basic incidence bound)

If S is a complete cap of size k in AG(2,q), then

    C(k,2) * (q-2) >= q^2 - k .

*Proof.* Each of the M = C(k,2) secants contains exactly q-2 non-S points, so
the multiset of incidences (secant, non-S point on it) has size M(q-2); each
of the q^2-k covered points carries >= 1 incidence. QED.

## Lemma B (direction/matching structure)

Partition the M secants into the q+1 direction classes (parallel classes).

(B1) Every class is a matching on S: two secants of the same direction that
share a point A of S would both be the line through A in that direction,
hence the same line, hence the same secant. So s_c <= floor(k/2) =: h.

(B2) Capacity: M = sum_c s_c <= (q+1)*h. If violated, no k-cap exists in
AG(2,q) at all. (Example: no 7-cap exists in AG(2,5): 21 > 6*3.)

## Lemma C (secant-pair concurrency bound)

S a cap of size k, M = C(k,2), h = floor(k/2).

(C1) Two distinct secants are either parallel (same direction class) or meet
in exactly one point; they meet in a point of S iff they share an S point,
and for each A in S the k-1 secants through A give C(k-1,2) such pairs (each
pair counted once). Hence

  P2 := #{pairs of secants meeting at a non-S point}
      = C(M,2) - k*C(k-1,2) - sum_c C(s_c,2).

(C2) For p not in S with mult(p) = m >= 1: the m secants through p pairwise
meet only at p, hence have pairwise disjoint 2-point endpoint sets in S, so
2m <= k and m <= h. Also sum_{p not in S} C(mult(p),2) = P2.

(C3) For 1 <= m <= h: C(m,2) = (m/2)(m-1) <= (h/2)(m-1), hence
  sum_{covered p}(mult(p)-1) >= (2/h) * P2 .

(C4) sum_{covered p} mult(p) = M(q-2) and completeness gives #covered =
q^2-k, so M(q-2) - (q^2-k) >= 2*P2/h .

Necessary condition (integer form):
  ( M*(q-2) - (q^2-k) ) * h >= 2 * P2min,
P2min = C(M,2) - k*C(k-1,2) - maxsum, maxsum = max sum_c C(s_c,2) over class
profiles (s_c <= h, <= q+1 classes, sum s_c = M), computed exactly by DP.

## Consequences (out/bounds_table.json)

- q=4:  k<=3 excluded (A); k=4 admissible; 120 complete 4-caps exist
  (exhaustive).  **min = 4**.
- q=5:  k=4 excluded (A: 18 < 21); k=5 admissible by C with equality
  (10 = 10); witness.  **min = 5**. Also: no 7-cap exists (B2), all 1000
  6-caps are complete and cover all 6 directions (exhaustive).
- q=8:  k=5 excluded (C: 1*2 < 10); k=6 witness.  **min = 6**
  (consistent with published K1300 maximal-cap census {6,8,10}).
- q=9:  k=5 excluded (A: 70 < 76); k=6 witness.  **min = 6**.
- q=16: k<=6 excluded (A); k=7 excluded (C: 45*3 < 2*84/3 = 56); k=8
  excluded by exhaustive backtracking (bb16.js, 15,902,266 nodes); k=9
  witnesses (SA and B&B, both verified, both covering all 17 directions).
  **min = 9**.
- q=32: k<=8 excluded (A); k=9 excluded (C: 65*4 < 2*324/4 = 162); k=10
  admissible by the bounds; k=15 witness; k=14 not found by SA (141
  restarts, best energy 1) -- heuristic evidence only.  **10 <= min <= 15**.

## PG(2,q) correspondence

PG(2,q) = AG(2,q) + line at infinity l_inf (q+1 points, one per direction).

(D1) Double counting over all q^2+q+1 lines for a k-arc S in PG(2,q):
  secants = C(k,2); tangents = k*(q+2-k)  [per point of S: q+1 lines minus
  k-1 secants]; external = q^2+q+1 - C(k,2) - k(q+2-k) >= 0.
In AG(2,q): secants C(k,2), tangents k(q+2-k) = k(q+1) - 2C(k,2) (the
published K1407/K1408 sechist identity), external_AG = external_PG - 1
(the only PG line missing from AG is l_inf, external to any affine S).
Finite verification: out/census.json, out/census_q16.json (all CENSUS_PASS).

(D2) S (affine) is a complete cap in AG(2,q) iff every affine point lies on
a secant. S is a complete arc in PG(2,q) iff additionally every point of
l_inf lies on a secant, i.e. all q+1 directions are secant-covered. Hence
{complete arcs in PG(2,q) with an external line} corresponds to
{complete caps in AG(2,q) with all q+1 directions covered}.

(D3) Direction-coverage lower bound: direction classes are matchings (B1),
so #secant directions >= ceil(C(k,2)/floor(k/2)) >= k-1.

(D4) External-line existence: if C(k,2) + k(q+2-k) < q^2+q+1 then every
k-arc in PG(2,q) has an external line (D1 pigeonhole). For q=16 this holds
for all k <= 8 (k=8: 28+80=108 < 273); for q=8 (k<=5), q=9 (k<=5), q=5
(k<=5: 10+10=20 < 31), q=4 (k<=5: 10+5=15 < 21).

(D5) Reduction: a complete k-arc in PG(2,q) with an external line l maps by
a projective transformation (l -> l_inf) to a complete k-cap in AG(2,q)
(the arc points stay affine; every affine point is attacked since the arc
is complete in PG). Combined with D4 and the AG minima:

  min complete arc in PG(2,q) >= min complete cap in AG(2,q)
  whenever the smaller arcs all have external lines; and equality holds when
  an AG minimum complete cap covers all q+1 directions (then it is a
  complete arc in PG by D2).

Resulting exact minima of complete arcs in PG(2,q):
  q=4: 6 (k<=5 arcs have external lines -> AG caps of size <=5 excluded;
       the 48 complete 6-caps all cover 5/5 directions)
  q=5: 6 (600/600 complete 5-caps cover exactly 5 of 6 directions --
       exhaustive; 1000/1000 6-caps cover 6/6)
  q=8: 6 (k<=5 external -> AG exclusion; witness covers 9/9)
  q=9: 6 (k<=5 external -> AG exclusion; witness covers 10/10)
  q=16: 9 (k<=8 external -> AG exclusion; both k=9 witnesses cover 17/17)

## Witness census (out/census*.json)

For each witness: AG line census equals the closed formulas, external_PG =
q^2+q+1-C(k,2)-k(q+2-k), direction coverage recorded. The q=4 exhaustive
calibration reproduces published K1408 counts (1792 nonempty caps; complete
caps {4:120, 6:48}; K1408's "1793" includes the empty set).
