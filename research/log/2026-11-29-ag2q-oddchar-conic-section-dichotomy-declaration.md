# Declaration — ag2q-oddchar-conic-section-dichotomy (K1422, fast lane)

- Date: 2026-11-29
- Repo HEAD at declaration: 86883d63874a6fa5fd72f8656ecf79a6485480e0
  (verified: latest main; the 4 commits since d8397d1e are all the n11 k17
  adoption-reaudit long-lane work, no overlap with this topic; K1422 unused,
  K1421 is the latest fast-lane item)
- Kit directory (to follow): research/experiments/ag2q-oddchar-conic-section-dichotomy-20261129/
- Standard 11×11 board: always UNKNOWN; this kit consumes no verdicts and
  makes no claims about it.

## Scope

Odd-q counterpart of K1421 (even-q size-q cap dichotomy): characterize
size-q caps of AG(2,q), q odd, via the K1418 direction u
(#undecided directions), conic-section structure, completeness, and
closed-form counts. Theory developed and machine-verified in-session;
the theorems were derived before the kit's predictions below were
re-generated and independently verified (publish-then-execute record:
this declaration is pushed before the kit).

## Pre-registered predictions (all computed by gfodd.js and independently
verified by verify_odd.py before this declaration was written)

exh3 (exhaustive AG(2,3), all 512 subsets): size-3 caps 72, joint
{"1,0":72}; perSize caps {0:1, 1:9, 2:36, 3:72, 4:54}; size-4: 54 complete,
all u=0.

exh5 (exhaustive AG(2,5), all C(25,5)=53,130 subsets): size-5 caps 6,600,
joint {"0,0":6000, "1,1":600}; PG(2,5) conics 3,100, perT [1000,600,1500];
6-arcs 3,100/3,100 conics (Segre oval @ q=5); 5-arcs 18,600/18,600 in a conic.

conic census: nConics = q²(q−1)(q²+q+1) = 234/3100/16758 (q=3/5/7);
perT = [q³(q−1)²/2, (q+1)q²(q−1), (q+1)q³(q−1)/2] = [54,72,108] /
[1000,600,1500] / [6174,2352,8232]; identities sumT = perT[1]+2·perT[2] =
(q+1)·nConics·(q+1)/N and perT[2] = C(q+1,2)·nConics·C(q+1,2)/C(N,2), exact.

dfs7 (exhaustive DFS, AG(2,7)): 51,744 size-7 caps, joint
{"0,0":49392, "1,1":2352}, all 51,744 contained in a conic, complete 2,352,
perT [6174,2352,8232], nConics 16,758; identity (q+1)·perT[0]+perT[1] =
51,744 = total.

sections (witness conic sections, q ∈ {3,5,7,9,11,13,25}):
tangent: size q, u=1, D=q, complete ⟺ q ≥ 5;
external: size q+1, u=0, D=q+1, complete (all tested q);
secant: size q−1, u=2 (u=3 at q=3), D=q−1, complete ⟺ q ≥ 7.

samples (MCMC, heuristic only): q=11 parabola init max u=1 stayed complete
({1,1:600}); q=11 external-minus init max u=0 stayed incomplete
({0,0:600}); q=13 parabola init max u=1 stayed complete ({1,1:600}); q=13
external-minus init max u=0 stayed incomplete ({0,0:600}).

## Theorems to be published (full proofs in the kit PROOF.md)

- Lemma 1 [PROOF]: no (q+2)-arc in PG(2,q) for q odd (elementary
  tangent-count: T=0, then parity at an external point).
- Lemma 2 [PROOF]: exactly 0 or 2 tangents from a point off a conic (q odd).
- Theorem 2 [PROOF]: size-q cap ⟹ u ≤ 1 (else S ∪ {∞d1, ∞d2} is a
  (q+2)-arc).
- Theorem 3 [PROOF, cites Segre S1]: u = 1 ⟹ S ∪ {∞d} is a conic and S is
  the parabola-type section.
- Theorem 4 [PROOF]: for S = C ∩ AG, t = |C ∩ ℓ_∞|: |S| = q+1−t, u(S) = t,
  and complete for q ≥ 2t+2 (key bound: adjoinable affine point ⟹
  q ≤ 2t+1); boundaries t=1/q=3 and t=2/q=5 machine-verified incomplete;
  q=3, t=2 has u=3.
- Theorem 5 [PROOF, cites Segre S2]: q odd ≥ 5: size-q cap complete ⟺ u=1;
  complete ones are exactly the parabola-type sections (D=q). Closes the
  odd-q analogue of K1421 fully for q ≥ 5 (K1421's even-q analogue remains
  open below q=16).
- Counts [PROOF]: #conics = q²(q−1)(q²+q+1); perT as above;
  #complete size-q caps = q²(q²−1); #size-q caps =
  (q+1)q²(q−1)(q²−q+2)/2 (injectivity via 5-point conic uniqueness);
  #u=0 size-q caps = (q+1)·perT[0]. q=3 exception disclosed (formula gives
  288 ≠ 72 machine; all 72 size-3 caps u=1 incomplete).

## Verification protocol

- Two independent implementations (Node gfodd.js; Python verify_odd.py, own
  field arithmetic, conics rebuilt by 5-point linear solve), 33 checks.
- fresh_run.sh gate: wipes out/, regenerates, verifies; must print
  FRESH-RUN-OK and ALL: PASS (33 checks).
- Kit bytes will be fetched back after push and re-verified (sha256 against
  MANIFEST-sha256.txt) before the completion log.
- Disclosure: 4 development bugs fixed pre-publication (uOf early-break,
  GF(p^e) reduction sign, isSquare, MCMC re-add); S1/S2 cited via
  Hirschfeld monograph pointers, not re-verified against originals;
  machine-confirmed at q=5 exhaustively.
