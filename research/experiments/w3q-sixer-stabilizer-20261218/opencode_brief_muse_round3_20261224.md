# OpenCode brief: arithmetic statistics & root-cycle separation — theory, literature, critique (2026-12-24)

You are a research subagent (`muse-ember-1.1-free`). Review/critique two new round-3
results; use the web if available and mark [verified]/[unverified] carefully.
Repo root (READ-ONLY): `C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches`
Experiment dir: `...\research\experiments\w3q-sixer-stabilizer-20261218`
Your output dir (write ONLY here): `C:\Users\yuubi\zeta_round3\`

## HARD CONSTRAINTS

- Do NOT modify/create/delete anything in the repo; no git mutations.
- Write ONLY under `C:\Users\yuubi\zeta_round3\`: `muse_round3_answer.md` (and scratch
  files if necessary). No repo changes.

## Result A: arithmetic statistics of configuration points over all cubic surfaces

For a smooth cubic surface over F_q with Frobenius class C and
X_S = #S(F_q) for S = 27 lines, 36 double sixes, 45 tritangent planes, 72 sixers,
using Das' class polynomials P_C(q) (in `output/field_spectrum.json`) and
pi_S(C)=#fixed points of g on S, we computed exact moments
E[X_S] = sum_C |C| P_C(q) pi_S(C)/(51840 q^4), E[X_S^2], E[t X_S] (t = trace).

Results (to be reviewed; files: `config_point_statistics.py`,
`output/config_point_statistics.json`):
- Means for all q: E[#lines]=1, E[#tritangents]=1, E[#double sixes]=1-q^-1,
  E[#sixers]=1-q^-1+q^-4.
- E[X^2] = [3,-1,1,-2,3] for lines; [3,-6,4,-1,1] ds; [3,-2,4,-4,1] tri;
  [5,-10,11,-16,23] sixers (coefficients of q^0,q^-1,q^-2,q^-3,q^-4).
- E[tX] = [2,0,0,-1,1] lines; [1,-1,0,0,2] ds; [1,0,0,-1,2] tri; [2,-2,1,-1,3] sixers.
- Haar (q->inf) limits: E[X]=1 for all; E[X^2]=(3,3,5,3); E[tX]=(2,1,2,1).
- Verified at 24 q values and at q=2 against the 36-orbit census.

Questions:
1. Are these exact means known in the literature? E.g. "average number of F_q-rational
   lines on a smooth cubic surface is 1" (and tritangents 1; double sixes 1-1/q;
   sixers 1-1/q+1/q^4)? Search Das (arXiv:2002.11183), Bergvall–Gounelas, BFL,
   Swinnerton-Dyer, Manin, or others; give exact source/statement or say "not found".
2. Derive/explain the simple means (character theory / Burnside / orbit counting):
   why 1,1,1-1/q,1-1/q+1/q^4? Are they consequences of known transitivity/incidence
   counts (e.g. average fixed points via Chebotarev)? Can you find an elementary
   derivation from the P_C formula (e.g. which characters pair with P_C expansion)?
3. Critique: is E[tX] truly covariance? (E[t]=1, so Cov = E[tX]-E[X].) Check
   positivity/variance, q->infinity limits, and whether "form-weighted = mass-weighted".
   Any risk of confusing #forms vs #isomorphism classes? Any known published second
   moments? Any overclaim?

## Result B: root cycle type vs reflection charpoly across Weyl groups

Our computation (`weyl_root_separation.py`, `output/weyl_root_separation.json`):
W(A4)=S5, W(A5)=S6, W(B4), W(B5), W(B6), W(D4), W(D5), W(D6). Table:
| group | order | classes | roots | distinct charpoly | distinct root cycle type |
A4 120 7 20 7 7; A5 720 11 30 11 9; B4 384 20 32 14 12; B5 3840 36 50 24 18;
B6 46080 65 72 40 35; D4 192 13 24 9 5; D5 1920 18 40 16 14; D6 23040 37 60 28 13.
E6: 25 classes, 25 distinct reflection charpolys (K3054), 25 distinct root cycle
types (K3062/K3064). Conclusion: root cycle type is NOT a generally finer invariant;
in B4/B5/B6/D5/D6 rootct and charpoly cross-cut; in D4 charpoly refines rootct;
only A4 and E6 (among these) both separate. In E6 sixers ≅ 72 roots (K3064), giving
the earlier "sixer zeta separates all 25" its conceptual explanation.

Questions:
1. Literature: is there a known result on whether W-conjugacy classes are determined
   by fixed points on the root system / root cycle type? (e.g. Carter's "Conjugacy
   classes in the Weyl group" 1972, admissible diagrams; Springer theory; "fixed
   roots"; "regular elements"; "eigenvalues on reflection representation"). Is our
   finding (root cycle type generally coarser than charpoly; E6 exceptional) plausible
   / known / new? Cite sources.
2. Explain structurally: root cycle type = fixed-root counts of all powers; why is it
   generally coarser than the reflection charpoly (which has all eigenvalues)? Is
   there a known formula for #fixed roots of g in terms of eigenvalues/eigenvectors?
   Can a Carter-diagram collision be read off from root fixed counts in D4 (e.g.
   three A3-type classes, nine charpoly types)? Check our D4 collision group sizes
   [2,2,3] etc. against Carter Lemma 27.
3. Critique our script/table: correctness of conjugacy classes (union-find over
   generators), charpoly for signed permutations and A_n (permutation rep minus
   trivial), root encodings; any missing group (F4? G2? E7/E8?) that would change
   the conclusion; what would be the cleanest way to phrase the E6 specialty.
4. Follow-up ideas (2–4, ranked): e.g. W(F4)/W(G2), E7/E8 via Carter classes,
   rootct+charpoly joint invariant, arithmetic uses of root fixed counts (e.g. number
   of roots fixed by Frobenius = ?).

## Deliverable

`C:\Users\yuubi\zeta_round3\muse_round3_answer.md` with sections: A (stats/literature/
critique), B (Weyl groups/literature/critique), follow-ups. State model name at top;
mark [verified]/[unverified]; be concise and critical.
