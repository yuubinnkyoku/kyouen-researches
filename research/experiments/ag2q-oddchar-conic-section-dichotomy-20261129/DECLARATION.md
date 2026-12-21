# DECLARATION — ag2q-oddchar-conic-section-dichotomy-20261129 (K1422)

Declared before publication of the kit (publish-then-execute record; the
companion declaration log in research/log/ pins the repo HEAD at declaration
time). Pre-registered predictions; every number below was computed by
gfodd.js and independently verified by verify_odd.py before being written
here. No claim in this kit extends to the standard 11×11 board (always
UNKNOWN; no verdict consumed).

## Pre-registered predictions

exh3 (exhaustive AG(2,3), all 512 subsets):
- size-3 caps: 72, joint (u,complete) = {"1,0": 72} (all u=1, all incomplete)
- perSize caps {0:1, 1:9, 2:36, 3:72, 4:54}; size-4: 54 complete, all u=0.

exh5 (exhaustive AG(2,5), all C(25,5)=53,130 five-subsets):
- size-5 caps: 6,600, joint {"0,0": 6000, "1,1": 600}
- PG(2,5): conics 3,100, perT [1000, 600, 1500]
- 6-arcs: 3,100/3,100 are conics (Segre oval @ q=5)
- 5-arcs: 18,600/18,600 lie in ≥1 conic (Segre q-arc @ q=5)

conic census (exhaustive quadratic-form scan):
- nConics = q²(q−1)(q²+q+1): 234 / 3100 / 16758 at q=3/5/7
- perT = [q³(q−1)²/2, (q+1)q²(q−1), (q+1)q³(q−1)/2]:
  [54,72,108], [1000,600,1500], [6174,2352,8232]
- identities: sumT = perT[1]+2perT[2] = (q+1)·nConics·(q+1)/N;
  perT[2] = C(q+1,2)·nConics·C(q+1,2)/C(N,2) — exact at q=3,5,7.

dfs7 (exhaustive DFS over AG(2,7) size-7 caps):
- total 51,744; joint {"0,0": 49392, "1,1": 2352}; all 51,744 in a conic;
  complete 2,352; perT [6174, 2352, 8232]; nConics 16,758;
  prediction identity (q+1)·perT[0]+perT[1] = 51,744 = total.

sections (witness conic sections, q ∈ {3,5,7,9,11,13,25}):
- tangent: size q, u=1, D=q, complete ⟺ q ≥ 5
- external: size q+1, u=0, D=q+1, complete (all tested q)
- secant: size q−1, u=2 (u=3 at q=3), D=q−1, complete ⟺ q ≥ 7

samples (MCMC, heuristic only):
- q=11 parabola init: max u seen 1, stayed complete ({1,1:600})
- q=11 external-minus init: max u 0, stayed incomplete ({0,0:600})
- q=13 parabola init: max u 1, stayed complete ({1,1:600})
- q=13 external-minus init: max u 0, stayed incomplete ({0,0:600})

## Theorems claimed (full proofs in PROOF.md)

Lemma 1 (no (q+2)-arc, q odd), Lemma 2 (0 or 2 tangents from a point off C),
Theorem 2 (u ≤ 1), Theorem 3 (u=1 ⟹ parabola section; cites Segre S1),
Theorem 4 (u = t; complete for q ≥ 2t+2; boundaries machine-verified), 
Theorem 5 (complete ⟺ u=1 for q odd ≥ 5; cites Segre S2), closed-form counts
as above with injectivity via 5-point conic uniqueness. q=3 exception disclosed.

## Integrity

Fresh-run gate: scripts/fresh_run.sh must print FRESH-RUN-OK and
ALL: PASS (33 checks). MANIFEST-sha256.txt pins all kit files.
