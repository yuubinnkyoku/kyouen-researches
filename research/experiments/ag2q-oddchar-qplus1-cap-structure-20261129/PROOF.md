# AG(2,q), q odd: size-(q+1) caps and the AG(2,5) complete-cap spectrum — proof notes

Kit: ag2q-oddchar-qplus1-cap-structure-20261129 (K1423, fast lane). Continues
K1422 (ag2q-oddchar-conic-section-dichotomy-20261129), whose definitions,
Lemmas 1–2 and Theorem 4 are used. Tags: [PROOF] / [CITED] / [MACHINE] as in
K1422. All machine claims are dual-verified (Node qp1.js; Python
verify_qp1.py with fully independent representations).

## Theorem A [PROOF, cites Segre's oval theorem S1]

q odd (q ≥ 3). Every cap S ⊆ AG(2,q) with |S| = q+1 is an external conic
section: S = C ∩ AG(2,q) with ℓ_∞ external to C. Consequently
u(S) = 0, D(S) = q+1, S is complete, and

    #size-(q+1) caps of AG(2,q) = #external-type conics = q³(q−1)²/2.

Proof. S has no three collinear affine points; every line of PG(2,q) meeting
ℓ_∞ carries at most... a collinear triple of S in PG(2,q) lies on some line;
if that line is ℓ_∞ it contains no affine point; otherwise it is an affine
line and the triple is a triple of S in AG. Hence S is a (q+1)-arc of
PG(2,q), and by Segre's theorem of the oval ([CITED S1], as in K1422; q=5
machine-confirmed there) S is a conic C. All q+1 points of C lie in AG, so
C ∩ ℓ_∞ = ∅ and S = C ∩ AG is the external section of C. u = t = 0,
D = q+1, and completeness hold by K1422 Theorem 4 (t = 0 case, all q ≥ 3).
The count is K1422's perT[0] = q³(q−1)²/2 (external-type conics; each gives
exactly one size-(q+1) cap, and by the theorem there are no others). □

Machine confirmation (each: exhaustive enumeration + independent verifier):
- q = 3: 54 size-4 caps, all u = 0, all complete (K1422 exh3, published).
- q = 5: all C(25,6) = 177,100 six-subsets scanned: exactly 1,000 caps,
  each byte-equal to an external section (independent conic enumeration),
  all u = 0, all complete. perT[0] = 1,000 ✓.
- q = 7: exhaustive DFS: exactly 6,174 size-8 caps, all u = 0, all complete,
  all equal to external sections. perT[0] = 6,174 ✓.
[MACHINE]

## Theorem B [MACHINE] (AG(2,5) complete-cap spectrum)

Exhaustive census of ALL caps of AG(2,5) of sizes 1..6 (245,506 subsets
scanned; sizes ≥ 7 are ruled out by Theorem A since every cap extends into a
conic section... concretely: any cap of size 7 would, by the pigeonhole
principle on the 6 directions... size-7 caps do exist as subsets? No: a cap
of size 7 in AG(2,5) would be a 7-arc, but PG(2,5) arcs have size ≤ 6
(classical; machine: all 6-arcs are conics, conics have 6 points), so
caps have size ≤ 6 and the census is complete):

    size k :  caps   complete   u-histogram
       1   :    25       0      {6:25}
       2   :   300       0      {5:300}
       3   :  2000       0      {3:2000}
       4   :  6500       0      {0:2000, 1:3000, 2:1500}
       5   :  6600     600      {0:6000, 1:600}
       6   :  1000    1000      {0:1000}

So the complete caps of AG(2,5) are exactly the 600 parabola sections
(size q) and the 1,000 external sections (size q+1): complete-cap spectrum
{5, 6} = {q, q+1}, and the minimal complete cap size of AG(2,5) is 5 = q.
(Consistent with K1422 Theorem 5: the 600 complete size-5 caps are exactly the
u=1 class.)

Minimal complete cap size data points (odd q): m(3) = 4 = q+1 (K1422 exh3),
m(5) = 5 = q (this kit), m(7) = 6 = q−1 (K1418). No trend is claimed: the
finite-geometry literature reports much smaller complete caps in AG(2,q) for
large q (sizes O(√q)); those results are not re-verified here and no
conjecture is made beyond the three data points. [MACHINE + disclosure]

## Verification summary

qp1.js (Node) generates census5.json and dfs8.json deterministically;
verify_qp1.py (Python; int % fields, frozenset lines, conics re-enumerated
from scratch by quadratic-form scan with canonical projective
representatives) recomputes everything independently: 11/11 PASS, including
a full independent re-census of all 245,506 subsets at q=5, an independent
DFS at q=7 (6,174), and independent conic counts (3,100 / 16,758).

## Bug disclosure (development, fixed before publication)

- dfs8 initial version used a wrong blocked-mask recurrence and found 0 caps
  (detected immediately by the nonzero prediction); fixed to the pair-line
  mask recurrence (same as the published K1422 dfs7).
- verify_qp1.py: projective points were initially enumerated as raw triples
  instead of canonical class representatives (conic count 0, caught by the
  same check); JSON int-vs-string key mismatches in two comparisons
  (cosmetic, values already matched); a PG-id/point-tuple representation
  mismatch in one witness check. All fixed; the published verifier passes
  deterministically from a clean out/.

## Relationship to K1422 (non-duplication)

K1422 classified size-q caps (complete ⟺ u = 1) and all conic-section types.
This kit closes the size-(q+1) slot with a full structure theorem, and adds
the AG(2,5) full per-size census (new machine data: spectrum and minimal
complete size). The size-(q−1) and smaller slots remain open (see completion
log). Theorem A is proved, not only machine-checked.
