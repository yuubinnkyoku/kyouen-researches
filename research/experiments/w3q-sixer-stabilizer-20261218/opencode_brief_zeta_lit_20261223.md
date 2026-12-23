# OpenCode brief: zeta functions of cubic surfaces — theory, literature, critique (2026-12-23)

You are a research subagent for a mathematics project. Work carefully, distinguish known
theorems from your own reasoning, and cite sources where possible. Repo root (absolute):
`C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches`
Experiment directory (absolute):
`C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches\research\experiments\w3q-sixer-stabilizer-20261218`

## Hard constraints

- Treat existing files as READ-ONLY. Create ONLY this new file:
  `output/opencode_zeta_lit_muse_answer.md` (add nothing else; do not touch run.py, K items,
  logs, scripts, or any other file; do not run git commands that modify state; do not delete).
- You may read the data files in `output/` and run read-only Python (`uv run --locked python`).
- If you have web/search tools, use them; if not, say so and flag memory-based statements.
- Do not make up references or DOIs. If uncertain, say "unverified".

## Background / our setup

Smooth cubic surfaces over finite fields F_q. For a smooth cubic surface X/F_q:
- b0=1, b1=b3=0, b2=7, b4=1; Picard rank 7 (all of H^2 is algebraic; basis: 27 lines);
- Frobenius acts on Pic(X) preserving the intersection form and fixing the canonical class K;
  on E6 = K^perp (rank 6) it acts through the reflection representation of W(E6), i.e. via an
  element g in W(E6), determined up to conjugacy by the permutation of the 27 lines;
- known in our project: #X(F_q) = q^2 + 1 + q*t(C), where t(C) = 1 + chi6(C) and chi6 is the
  6-dimensional reflection character of W(E6), C = class(g);
- expected zeta function: Z_X(T) = 1 / ((1-T)(1-q^2 T) * det(1 - q T g | Pic(X)))
  = 1 / ((1-T)(1-q^2 T) * L_C(qT)), with L_C(u) = (1-u)*det(1-u g | E6), degree 7.
- Our data: 25 classes C1..C25 of W(E6); character table reconstructed in
  `output/w_e6_character_table.json`; class power map `output/class_power_map.json`;
  per-class order/trace/cycle type `output/field_spectrum.json`; 36 F2 cubic surfaces
  (`output/f2_isomorphism_classes.json`); 64-field tower q=2..2^64 + 5 extra fields.

Preliminary (lead) computations with the correct reflection character suggest:
- For each of the 25 classes the degree-6 characteristic polynomial chi_C(x) on E6 factors
  into cyclotomic polynomials (orders 1..12 only);
- all 25 characteristic polynomials / L_C appear to be pairwise distinct (so the zeta
  function would determine the W(E6) class);
- the 25 cyclotomic profiles are e.g. C1: Phi1^6; C16: Phi1^5*Phi2; C14: Phi9;
  C11: Phi3^3; C10: Phi2^2*Phi3*Phi6.

## Tasks

1. **Derive the zeta formula from first principles** (Lefschetz trace formula, Poincaré
   duality, rank 7 Picard lattice, g in W(E6), K fixed). Check signs and the functional
   equation: for P(T) = det(1 - qTg|Pic) we expect
   P(T) = (-q^7 det(g)) * T^7 * P(1/(q^2 T))? Verify the correct normalization and state the
   exact identity. Also confirm that "all roots of L_C are roots of unity" is exactly the
   statement that the Frobenius eigenvalues on H^2 are q times roots of unity, and explain
   why this holds for cubic surfaces (maximal Picard rank / all H^2 algebraic). Is this
   standard? What is the right terminology (supersingular Del Pezzo? maximal Picard number)?

2. **Literature check.** Find and report what is known about zeta functions of smooth cubic
   surfaces over finite fields. Starting points (verify, do not trust blindly):
   - P. Swinnerton-Dyer, "The zeta function of a cubic surface over a finite field",
     Proc. Cambridge Philos. Soc. 63 (1967), 55-64? (verify journal/year/pages);
   - Manin, "Cubic Forms" (chapter on zeta functions / 27 lines?);
   - any modern treatment: "zeta functions of Del Pezzo surfaces", "Frobenius action on the
     Picard group of a cubic surface", "25 conjugacy classes of W(E6) zeta functions".
   Try to determine: did Swinnerton-Dyer (or others) classify the possible zeta functions,
   and how many are there (25? fewer?)? Do they correspond to W(E6) conjugacy classes?
   Give exact citations/URLs where you found them. If you cannot access the web, say so
   explicitly and mark everything as "memory / unverified".

3. **Cross-check our table against known W(E6) data if you can find it.** For example, the
   character table / conjugacy class data of W(E6) (ATLAS of Finite Groups? GAP CTblLib?
   Carter's "Finite Groups of Lie Type" tables? Geck-Pfeiffer "Characters of Finite Coxeter
   Groups"?). Is it known whether the 25 classes of W(E6) are separated by the eigenvalues of
   the reflection representation (i.e. by their characteristic polynomial on E6)? Any
   theorem/counterexample for other Weyl groups? Report what you find.

4. **Critique our preliminary claims.** Read `output/w_e6_character_table.json` if useful and
   re-derive a couple of L-polynomials from the data (the script to read is up to you; you may
   write temporary files under the OS temp dir, not in the experiment dir).
   - Is there any hidden assumption in "g in W(E6)" (could Frobenius act by an isometry in
     the full O(Pic) that is not in W(E6), e.g. sign twist)? How do our 25 classes and the
     known t(C) values constrain this?
   - Is "distinct L_C for all 25 classes" enough to say the zeta function determines the
     Frobenius class? What about the field of definition / F_q- isomorphism class?
   - Any issue with q=2..2^64 data, gcd-type periodicity, or the 5 extra fields (d=72,90,120,180,360)?
   - What would be the most defensible wording for a knowledge item (status: theorem vs
     computation vs verification)?

5. **Novel follow-up ideas.** Suggest 2-4 concrete, non-obvious follow-up research questions
   about cubic-surface zeta functions / W(E6) that we could compute with the existing data
   (e.g.: isospectral families, average zeta/moments, product formulas over all 36 F2 forms,
   twists of zeta functions, zeta functions of the 27-line/line-configuration strata,
   relations to modular forms / Artin L-functions, zeta of blow-ups of P^2 at 6 points,
   distribution of cyclotomic profiles, etc.). Rank them by feasibility and novelty.

## Deliverable

Write `output/opencode_zeta_lit_muse_answer.md` with sections:
1. Zeta formula and functional equation (derivation + exact identity).
2. Literature findings (with URLs/DOIs, explicit verified/unverified flags).
3. Cross-checks against known W(E6) data (if found).
4. Critique of preliminary claims / correctness caveats.
5. Follow-up ideas (ranked).
Keep it concise but technically precise. State your model name (muse-ember-1.1-free, via
opencode CLI) at the top.
