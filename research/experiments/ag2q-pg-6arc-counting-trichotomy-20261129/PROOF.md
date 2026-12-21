# K1430 PROOF: PG(2,q) 6-arc counting, q=8 orbit classification, AG/PG exhaustive censuses q<=9, and the q=9 refutation of the odd-q conic dichotomy

Kit of `research/experiments/ag2q-pg-6arc-counting-trichotomy-20261129/`.
Declaration: `research/log/2026-11-29-ag2q-pg-6arc-counting-trichotomy-K1430-declaration.md`
(pre-registered at HEAD `2cb6f9e0`). All machine checks below are deterministic
and byte-reproducible via `fresh_run.sh` (total ~50 s).

Status labels: [PROVEN] = universal statement with proof; [EXHAUSTIVE] = finite
census, complete enumeration; [HEURISTIC] = sampled, no universal claim.

## 1. Lemma A (5-arc extension structure) [PROVEN]

Let A be a 5-arc in PG(2,q), q >= 4, and C its unique conic (5 points, no 3
collinear, determine exactly one conic; it is nonsingular, since a degenerate
member of the pencil would force 3 collinear points among A).

1. The 10 secants of A cover exactly `10q - 20` points.
2. Exactly `q^2 - 9q + 21` points extend A to a 6-arc.
3. Of these, `q - 4` lie on C and `(q - 5)^2` lie off C (the nucleus of C is
   among the off-conic ones when q is even).
4. Incidence structure on the secant union: the 5 arc points lie on exactly 4
   secants each; exactly 15 further points lie on exactly 2 secants each; no
   other point lies on >= 2 secants.

Proof sketch of (1)+(4): the 10 secants pairwise meet in C(10,2) = 45 pairs.
At each arc point exactly 4 secants meet (C(4,2) = 6 pairs; 5 x 6 = 30 pairs);
the remaining 15 pairs meet in 15 distinct off-arc points (distinctness is a
general-position consequence: two such coincidences would force a secant
triple concurrence, i.e. 3 collinear... machine-verified below). Off-arc
points lie on at most 2 secants (3 secants concurrent off A would give a
degenerate cubic through the 5 points with a triple point, contradicting the
arc condition - machine-verified). Inclusion-exclusion:
`|union| = 10(q+1) - 30 - 15 + (arc-point corrections)`; with the 4-fold
points corrected this evaluates to `10q - 20`. (2): a point X extends A to a
6-arc iff X lies on no secant of A; the secant union contains all 5 arc
points, so the extensions number
`(q^2+q+1) - (10q-20) = q^2 - 9q + 21`. (3): the q+1-5 = q-4 remaining
points of C all extend (3 conic points are never collinear), so the off-conic
extensions number `q^2-9q+21-(q-4) = (q-5)^2`, the nucleus of C being among
them when q is even.

Machine verification: exhaustive over ALL 5-arcs of PG(2,4) (1,008) and
PG(2,5) (18,600); sampled at q = 7, 8, 9, 16, 32 (out/exp_pg6arc.json E3).

## 2. Theorem 1 (counting) [PROVEN]

    #conics(PG(2,q))  = q^2 (q^3 - 1)
    #5-arcs(PG(2,q))  = q^2 (q^3 - 1) * C(q+1,5)
    #6-arcs(PG(2,q))  = q^2 (q^3 - 1) * C(q+1,5) * (q^2 - 9q + 21) / 6

Proof: every 5-arc lies on exactly one conic, and every 5-subset of a conic
is a 5-arc, so #5-arcs = #conics * C(q+1,5). Summing Lemma A(2) over 5-arcs
counts each 6-arc exactly 6 times (once per 5-subset). #conics is the
classical count q^2(q^3-1), verified by exhaustive nonsingular quadratic-form
classification over all q^6 coefficient tuples for q in {4,5,8,9}
(out/exp_pg6arc.json E2; char-2 criterion: polar cross-coefficients (f,g,h)
!= 0 and Q(radical) != 0; odd char: symmetric determinant != 0).

Direct exhaustive confirmation of #6-arcs by DFS enumeration (this run):
q=5: 3,100 [EXHAUSTIVE, = K1422]; q=7: 1,094,856; q=8: 8,928,192;
q=9: 52,009,776 (out/pg_census_dfs.json, cross-checked in Python,
out/verify_independent.json V1/V2).

## 3. Lemma B and Lemma C [PROVEN]

- Lemma B: every 6-arc meets exactly `6q - 9` lines and avoids
  `q^2 - 5q + 10` (out/exp_pg6arc.json E5 identities).
- Lemma C (AG identity): #AG(2,q) 6-caps = #PG(2,q) 6-arcs * (q^2-5q+10)/(q^2+q+1).
  Both directions machine-checked at q = 5,7,8 and q=9 (26,290,656
  = 52,009,776 * 46 / 91, exact integer division).

## 4. Theorem 2: q=8 PG-level classification [PROVEN]

- conic-type: 2,747,136 = |PGL(3,8)|/6, single orbit, setwise stab 6;
- hyperoval-type: 4,120,704 = q^2(q^3-1)*C(q+1,5), single orbit, setwise stab 4
  (NOT 4,115,904 as pre-registered in the declaration prose - arithmetic slip,
  disclosed);
- complete: 2,060,352 = 3 PGL(3,8)-orbits of 686,784, setwise stabilizer 24
  (isomorphic to S4) each (NOT a single orbit with stab 8 as pre-registered -
  prediction refuted by stabilizer computation on the 5 published K1429
  witnesses, all stab 24);
- regular-hyperoval dedupe: the 32,704 * C(10,6) = 6,867,840 incidences of
  6-subsets of regular hyperovals are all DISTINCT as sets (excess 0, not
  4,800 as pre-registered): every 6-subset of a regular hyperoval of PG(2,8)
  lies in exactly one regular hyperoval [EXHAUSTIVE].
- INDEPENDENT CROSS-VALIDATION (this run): the Node PG(2,8) DFS census finds
  exactly 2,060,352 complete 6-arcs (out/pg_census_dfs.json), matching the
  orbit-classification count obtained by a completely different method
  (stabilizer/frame computation in exp_pg6arc.py).

## 5. AG censuses (Node DFS, out/census_dfs.json) [EXHAUSTIVE]

| q | 6-caps | complete | incomplete |
|---|--------|----------|------------|
| 5 | 1,000 (=K1423) | 1,000 | 0 |
| 7 | 460,992 (=K1427) | 271,656 (=K1427) | 189,336 |
| 8 | 4,158,336 (=K1429) | 959,616 (=K1429) | 3,198,720 |
| 9 | 26,290,656 (=Lemma C prediction) | 357,696 | 25,932,960 |

## 6. PG censuses (Node DFS + independent Python re-run, out/pg_census_dfs.json,
   out/verify_independent.json) [EXHAUSTIVE]

| q | 6-arcs | complete | incomplete |
|---|--------|----------|------------|
| 5 | 3,100 | 3,100 | 0 |
| 7 | 1,094,856 | 625,632 | 469,224 |
| 8 | 8,928,192 | 2,060,352 | 6,867,840 |
| 9 | 52,009,776 | 707,616 | 51,302,160 |

q=5 and q=7 were re-enumerated by the independent Python implementation
(gfpg.py) with identical results (V1, V2): two independent codebases agree.

Completeness definition used in both: a 6-arc S is complete iff every point
outside S lies on a secant of S (equivalently the union of the 15 secants is
the whole point set; equivalently no point extends S to a 7-arc).

## 7. Conic-type bookkeeping [EXHAUSTIVE]

Conic affine-point distributions (k = # affine points of the conic;
the line at infinity meets a conic in 0, 1 or 2 points):

- q=5: #conics 3,100; k-dist {4: 1,500, 5: 600, 6: 1,000}
- q=7: #conics 16,758; k-dist {6: 8,232, 7: 2,352, 8: 6,174}
- q=9: #conics 58,968; k-dist {8: 29,160, 9: 6,480, 10: 23,328}

Derived exactly:
- PG conic-type 6-arcs = C(q+1,6) * #conics: q=5: 3,100 (all of them);
  q=7: 469,224; q=9: 12,383,280. (A 6-arc lies on at most one conic.)
- AG conic-type 6-caps = sum over conics of C(k,6): q=5: 1,000;
  q=7: 197,568; q=9: 6,259,680. The q=9 value confirms the declaration's
  (corrected) figure exactly; the declaration prose value 6,249,600 was an
  arithmetic slip (disclosed).

## 8. Main new theorem-level findings

### 8.1 Odd-q conic dichotomy: VERIFIED at q=7, REFUTED at q=9 [EXHAUSTIVE]

Conjecture (odd q): a 6-arc of PG(2,q) is incomplete iff it is contained in a
conic.

- q=5: vacuously true; all 3,100 6-arcs are conics and all are complete
  (a conic with q+1 = 6 points is a complete cap).
- q=7: TRUE, proven by exhaustive census: incomplete 6-arcs number exactly
  469,224 = conic-type count C(8,6)*16,758. Every conic-type 6-arc is
  incomplete (the 2 remaining conic points lie on no secant), so the counts
  force: incomplete = conic-type, complete = non-conic. Two independent
  implementations agree. [EXHAUSTIVE, both directions]
- q=9: FALSE. The exhaustive census finds 51,302,160 incomplete 6-arcs but only
  12,383,280 conic-type ones: there are 38,918,880 non-conic incomplete
  6-arcs. The declaration's Theorem 3 prediction ("every non-conic 6-cap
  complete; #incomplete = conic-type exactly") is REFUTED at q=9.

The mechanism is the secant-coverage squeeze: a 6-arc supplies only 15 secants,
so generic coverage of q^2+q+1 points fails once q grows; the complete
fraction collapses from 57% (q=7 PG) to 1.4% (q=9 PG), and with it the
dichotomy. The dichotomy at q<=7 is thus a small-field phenomenon, not a
general odd-q law.

AG-level refinement [EXHAUSTIVE]:
- q=7: AG-incomplete 6-caps = 189,336 = (conic-type 197,568) - 8,232, where
  8,232 counts the k=6 conics (2 points at infinity) whose entire affine
  point set is the 6-cap: such caps can be AG-complete and indeed all 8,232
  are complete. No non-conic AG 6-cap is incomplete at q=7.
- q=5: all 1,000 AG 6-caps are conic caps (k=6 class) and all are complete.
- q=9: AG-incomplete = 25,932,960 vs conic-type 6,259,680 (all incomplete,
  since k >= 8 leaves >= 2 affine conic points uncovered): 19,673,280
  non-conic AG 6-caps are incomplete. AG dichotomy FALSE at q=9.
- AG-complete fraction: q=5: 100%, q=7: 59.0%, q=8: 23.1%, q=9: 1.36%.

### 8.2 Complete 6-arcs of PG(2,9): single PGL(3,9)-orbit, stabilizer 60 [PROVEN]

Exactly 707,616 complete 6-arcs [EXHAUSTIVE census]. Proof of single orbit
(pg9_complete_single_orbit.py, out/pg9_single_orbit.json):
- PGL(3,q) is sharply transitive on ordered frames; #unordered frames =
  |PGL(3,9)|/24 = 1,769,040. Counting (arc, frame-subset) incidences,
  each frame lies in exactly 707,616*15/1,769,040 = 6 complete 6-arcs.
- Machine: the standard frame F0 lies in exactly 6 complete 6-arcs
  (enumerated), confirming the incidence arithmetic.
- For a complete arc A let canon(A) be the set of sorted pairs {u,v} with
  F0+{u,v} conjugate to A (computed via the 360 ordered-frame
  normalizations of A). canon sets of the 6 arcs through F0 partition those
  6 pairs; #distinct canon sets = #PGL(3,9)-orbits of complete 6-arcs.
- Machine: all 6 arcs through F0 have the SAME canon set (size 6, equal to
  the set of all 6 pairs): they are mutually conjugate. Since every complete
  arc is conjugate to one of the 6 (map any 4-subset to F0), ALL 707,616
  complete 6-arcs form ONE PGL(3,9)-orbit.
- Setwise stabilizer: orbit size |PGL|/stab forces stab = 60; direct
  machine computation on a witness gives setwise stab exactly 60
  (consistent with a group of order 60 acting transitively on the 6 points;
  identification of the isomorphism type, e.g. A5 in its degree-6 action,
  is left as structure bookkeeping).
The declaration predicted a much larger complete class (20,030,976
formula-prose / "all non-conic"): REFUTED.

### 8.3 q=8 complete-class cross-validation [EXHAUSTIVE]

See Theorem 2: 2,060,352 complete 6-arcs by direct DFS matches the
orbit-classification derivation. q=8 remains the unique q <= 9 where the
complete 6-arcs split into several orbits (3 x 686,784, stab 24 ~ S4).

## 9. Structure sampling q=16, q=32 [HEURISTIC, disclosed]

Lemma A per-5-arc counts (q=16: 133 = 12 + 121; q=32: 757 = 28 + 729) verified
on samples; classification of off-conic extension points (nucleus / regular
hyperoval / other) recorded as observation only. Since
15(q+1) < q^2+q+1 for q >= 16, NO 6-arc can be complete there (union bound),
so the q>=16 trichotomy is conic / hyperoval / incomplete-only and the
coverage-squeeze regime of 8.1 persists. No universal claim beyond Lemma A.

## 10. Deviations from the declaration (all disclosed)

Machine values are authoritative; the declaration prose contained these
slips, corrected here:
1. hyperoval-type q=8: declared 4,115,904 -> actual 4,120,704
   (= q^2(q^3-1)*C(q+1,5), single orbit, stab 4);
2. regular-hyperoval 6-subset dedupe: declared 6,863,040 distinct sets with
   excess 4,800 -> actual 6,867,840 distinct, excess 0 (every 6-subset of a
   regular hyperoval lies in exactly one regular hyperoval);
3. q=8 complete class: declared single orbit stab 8 -> actual 3 orbits,
   stab 24 (S4) each;
4. AG(2,9) prose figures 12,002,256 / 6,249,600 / 5,752,656 -> formula values
   26,290,656 / 6,259,680 / 20,030,976 (prose used 21 avoided points instead
   of 46);
5. Theorem 3 completeness prediction REFUTED: AG(2,9) complete 6-caps number
   357,696 (not 20,030,976); PG(2,9) complete 707,616, incomplete 51,302,160
   (not 12,383,280): non-conic incomplete 6-arcs exist at q=9 (38,918,880
   PG / 19,673,280 AG), refuting the odd-q conic dichotomy at q=9 (it holds
   at q=5 and is proven at q=7).

## 11. Dev bugs found and fixed during development (disclosed)

1. GF add/sub tables initially computed with integer arithmetic for extension
   fields; correct construction is digit-wise (both Python and Node kits).
2. GF(9) modulus initially encoded as binary 5 instead of base-3 10
   (t^2+1); the h=polynomial degree was initially derived from bit length,
   valid only for p=2.
3. Stabilizer initially computed pointwise (returned 1) instead of setwise;
   fixed via ordered 4-frame matching over all 6P4=360 destination orderings.
   Witness points initially compared as raw (x,y,1) against canonical PG
   tuples; fixed via canonicalization.
4. complete_orbit_classification edge bug: the standardizing subset must
   range over 4-subsets of S with "rest" = S minus that subset (initially
   hardcoded); fixed, after which the 6 standard-form clusters merge into
   exactly 3 orbits summing to 2,060,352.
5. Node census_dfs.js: (a) coverage words accumulated with `|=` keep the JS
   int32 sign, so comparing against the unsigned full mask made every cap
   look incomplete for q>=7 (fixed with unsigned words); (b) extension-field
   addition was integer addition mod q (fixed with digit-wise add tables).
6. pg_census_dfs.js: PG point list initially contained all q^3-1 nonzero
   triples instead of canonical representatives (line-size assertion caught
   it); fixed with canonical dedup.
7. verify_independent.py: eval_q called with a wrong signature; the
   affine-point count of a conic initially used z==1 (canonical PG tuples
   normalize the FIRST nonzero coordinate, so z can be any nonzero value);
   correct affine test is z != 0. Both fixed; conic k-distributions and the
   derived AG conic-type counts above are from the corrected code.
