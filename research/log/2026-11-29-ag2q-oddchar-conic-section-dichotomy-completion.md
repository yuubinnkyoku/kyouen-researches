# Completion — ag2q-oddchar-conic-section-dichotomy (K1422, fast lane)

- Date: 2026-11-29
- Declaration: b87c4d85 (head pin 86883d63, K1422 confirmed unused at declaration)
- Kit: ee137ea7 (25 files); MANIFEST README-hash fixup: cf37b437 (stale hash
  after a post-compute README edit; no other byte changed, disclosed here)
- Standard 11×11 board: always UNKNOWN; no verdict consumed.

## What was delivered

Odd-q counterpart of K1421, resolving K1421 open problem (iii) "奇数qでの
二分法の対応物". For AG(2,q), q odd:

- Lemma 1 [PROOF]: no (q+2)-arc for q odd (elementary: every tangent count
  T=0 via incidence double-count, then parity at an external point).
- Lemma 2 [PROOF]: exactly 0 or 2 tangents from a point off a conic.
- Theorem 2 [PROOF]: size-q cap ⟹ u ≤ 1 (else S ∪ {∞d1, ∞d2} is a
  (q+2)-arc).
- Theorem 3 [PROOF + Segre S1]: u = 1 ⟹ S ∪ {∞d} is a conic with ℓ_∞
  tangent ⟹ S is the parabola-type section.
- Theorem 4 [PROOF]: S = C ∩ AG, t = |C ∩ ℓ_∞|: |S| = q+1−t, u(S) = t, and
  complete for q ≥ 2t+2; key bound: an adjoinable affine point forces
  q ≤ 2t+1. Boundaries machine-verified: (t=1, q=3) and (t=2, q=5)
  incomplete; (t=2, q=3) has u=3.
- Theorem 5 [PROOF + Segre S2] (main): q odd ≥ 5: size-q cap complete ⟺
  u = 1; the complete ones are exactly the parabola-type sections (D = q).
  This closes the dichotomy for ALL odd q ≥ 5, whereas the even-q analogue
  (K1421) is open below q=16.
- Counts [PROOF]: #conics = q²(q−1)(q²+q+1); perT =
  [q³(q−1)²/2, (q+1)q²(q−1), (q+1)q³(q−1)/2]; #complete size-q caps =
  q²(q²−1); #size-q caps = (q+1)q²(q−1)(q²−q+2)/2 with injectivity via
  5-point conic uniqueness; #u=0 size-q caps = (q+1)·perT[0]. q=3 exception
  disclosed (naive formula 288 vs machine 72; all 72 size-3 caps u=1
  incomplete; 54 complete size-4 caps = external sections, u=0).

## Verification

- Dual independent implementations: gfodd.js (Node) generated all outputs;
  verify_odd.py (Python, own field arithmetic: int % for prime fields,
  (a,b)-pair GF(p^e), conics rebuilt by 5-point linear solve) re-verified
  everything: 33/33 PASS, including exhaustive re-verification of every one
  of the 51,744 published q=7 caps (cap/u/completeness/conic containment)
  and the Segre S1/S2 machine confirmation at q=5 (3,100/3,100 6-arcs are
  conics; 18,600/18,600 5-arcs lie in a conic).
- fresh_run.sh from a clean out/: FRESH-RUN-OK + ALL: PASS (33 checks).
- Fetch-back after publication: all 25 kit files byte-identical to the
  locally verified bytes (small files 24/24 string-identical;
  dfs7_caps.txt 1,012,704 bytes identical), i.e. the published bytes are
  exactly the fresh-run-verified bytes.
- Development bug disclosure (all fixed pre-publication): uOf early-break;
  GF(p^e) reduction sign (t^e ≡ −m vs +m); isSquare; MCMC re-add.
- Literature disclosure: S1/S2 cited via Hirschfeld monograph pointers, not
  re-verified against original papers in this session.

## Concurrency record

The 4 commits between session-start HEAD d8397d1e and declaration-time HEAD
86883d63 were all n11 k17 long-lane work (no topic overlap); K1422 was
unused. No push conflicts occurred.

## Remaining open (next candidates)

- Even-q K1421 remainder (i)/(ii) stay with the even-q lane; the odd-q side
  is closed for q ≥ 5. Small-q boundary structure (t=2, q=5 incomplete
  witness extensions; q=3 combinatorics) is machine-mapped only.
- Possible follow-up: count size-k caps for k ≠ q±{0,1} via the same
  conic-section bookkeeping (fast lane candidate).
