# opencode F4 base-change brief: model answers (2026-12-22)

Brief: `opencode_brief_f4_20261222.md`. Models: muse-ember-1.1-free and deepseek-v4.1-flash-free via opencode CLI.
Model statements about literature/back-computed values were not all verified here.

## muse-ember-1.1-free (final answer)

## 1. Red flags / plausibility — no fatal flaw; one implementation-trust caveat

**Frame search (73248 ≁ 73250).** As coded in `f4_isom_search.py` it is genuinely exhaustive: fix an independent 4-frame $P_i\in X_S(\mathbb F_4)$; every isomorphism sends $P_i\mapsto c_iQ_i$ for an ordered independent tuple $Q_i\in X_T(\mathbb F_4)$, $c_i\in\mathbb F_4^*$; hence $M=[c_iQ_i][P_i]^{-1}$ ranges over $25\cdot24\cdot23\cdot22=303{,}600$ tuples $\times\,81$ scalings (27 projective classes — redundancy harmless). The 3-point filter can only discard non-isomorphisms; the final check is full coefficient proportionality $T(Mx)=\lambda S(x)$, so positives are solid. The JSON shows `timeout:false`, $n_Q=303600$ — no silent truncation. **Caveat:** one implementation, one direction, one GF(4) encoding (INV $=[0,1,3,2]$ is correct for this encoding, $2\cdot3=1$). A bug in `rank4`/`mat_inv`/`norm` would be invisible. Before treating the negative as proved, run the reverse search and planted-transform controls (§3).

**Frobenius = square.** Correct up to conjugacy in $W(E_6)$: over $\mathbb F_4$ the Frobenius is $g^2$, and distinct square classes legitimately obstruct $\mathbb F_4$-isomorphism (an $\mathbb F_4$-linear iso conjugates $\mathrm{Frob}_4$). Internally validated by $|X(\mathbb F_4)|=17+4t_2$ and line counts $=\#1$-cycles $+2\#2$-cycles for all 36. The key case is right: $C15$ has order 5, $C25$ order 10, both square to $C15$.

**Mass argument for $C1$.** Correct but *load-bearing only for a claim you don't need*. $|\mathrm{Aut}_{\mathbb F_4}(\mathrm{Fermat})|=25920$ is the characteristic-2 exception (Dolgachev–Duncan, quoted as Vikulova Thm 1.2; $\mathrm{Aut}\cong\mathrm{PSU}_4(\mathbb F_2)$, not the char$\ne2,3$ monomial group of order 648). $P_{C1}(4)=2$ (Das Table 1) is safe: $C1$ is uniquely identified by size 1 / trace 7, immune to the table-swap worries elsewhere. Fermat contributes $1/25920$, saturating the $C1$ mass, so $C1$ is globally one $\mathbb F_4$-class. But the explicit transvection $66880\to66881$ already merges $C16,C17$; the count 25 does not depend on this citation.

**"36 → 25" logic** is complete *if* stated as: different square class ⇒ non-iso; different $\mathbb F_4$ tangent profile ⇒ non-iso; same-profile groups have explicit $M$; the sole same-profile unmerged pair has the exhaustive negative. Scope it precisely: these are the 25 classes *hit by base change*, not all $\mathbb F_4$ classes (total mass $\sum_C|C|P_C(4)/51840=256$, so there are $\ge256$ $\mathbb F_4$-classes overall).

**24 vs 25 profiles: entirely plausible.** Completeness at $q=2$ was an empirical accident on 36 surfaces. The profile is a coarse 1-point histogram (only 5 types here). I checked spot cases: even the histograms of $|X\cap\ell|$ over all 357 $\mathbb F_4$-lines and $|X\cap H|$ over all 85 planes *coincide* for this pair. All such local counts are governed by $\mathrm{Frob}_4=g^2$; separation needs 2-point correlations (§3).

## 2. Literature

- **Dickson (Ann. Math. 1914–15):** $\mathbb F_2$ only — 36 nonsingular, 141 total. No $\mathbb F_4$ count.
- **Betten–Karaoğlu (Des. Codes Cryptogr. 87, 2019, 931–953):** classification of *split* surfaces (27 rational lines) for $q\le97$ only. Table: $q=2{:}\,0,\ 3{:}\,0,\ 4{:}\,1$ (45 Eckardt pts — your Fermat), $5{:}\,0,\ 8{:}\,1$ (13 Eckardt), $13{:}\,4,\ 16{:}\,5$. Not a total $\mathbb F_4$ census.
- **Karaoğlu (Turk. J. Math. 45, 2021, 2492–2510), Thm 4.2:** exactly your setting — the 36 Dickson surfaces over $\mathbb F_{2^k}$. Her $\mathbb F_4$ distribution by #lines (27:2 reps, 9:7, 7:3, 3:6, 2:4, 1:2, 0:12; 20 types by (Eckardt, double, single, none) points) matches your data, and she asserts $F_1\cong F_9$ over $\mathbb F_4$ from split uniqueness. But she warns types $\ne$ isomorphism and never partitions the 36 into $\mathbb F_4$-classes — your 25 *refines* her 20 types; no contradiction. (Her Aut orders are collineation stabilisers, unresolved in some cases.)
- **Das (2020):** mass per Frobenius class, not class counts. I recall no complete census of all smooth classes over $\mathbb F_4$ in the literature.

## 3. Best next computations, in order

1. **2-point invariant for the pair (minutes, decisive certificate).** Histogram over ordered pairs $P\ne Q$ of $|X(\mathbb F_4)\cap T_PX\cap T_QX|$: 73248 gives $(0{:}78,\ 1{:}196,\ 2{:}234,\ 3{:}52,\ 5{:}32,\ 8{:}8)$, 73250 gives $(74,200,238,48,32,8)$ — separates. (Per-point refinement by tangent-neighbourhood type histogram also separates.) Recompute for all 36: expect exactly 25 distinct values, giving a human-checkable non-isomorphism proof independent of frame search. Do not claim general completeness.
2. **Bulletproof the negative:** reverse frame search 73250→73248 and a second GF(4) implementation with planted $PGL_4(\mathbb F_4)$-transform controls.
3. **The pair over $\mathbb F_{16}$** — its first possible meeting field: cubes over $\mathbb F_8$ are $C15\ne C25$, fifths over $\mathbb F_{32}$ are $C1\ne C16$, but fourth powers are both $C15$. Start with $\mathbb F_{16}$ profiles (289 pts, 2 lines); if they collide, use type-restricted backtracking iso-search (naive $289P4$ is hopeless). This decides "twists of one geometric surface" vs distinct moduli points.
4. **Full $\mathbb F_8$, then $\mathbb F_{16}$ census of the 36** (power classes → 1- and 2-point profiles → backtracking merges), cross-checked against Karaoğlu Thms 4.4–4.5 and Betten's split counts (unique split class over $\mathbb F_8$; 5 split classes over $\mathbb F_{16}$, ≥2 hit by base change). Twist census (geometric classes + $H^1(\mathrm{Gal},\mathrm{Aut}_{\bar{\mathbb F}})$) is the follow-up; a full $\mathbb F_4$ orbit census is poor value.

## deepseek-v4.1-flash-free (final answer)

## Q1 — Red flags

**Frame search (sound, with two bookkeeping caveats).**
- Exhaustive *in principle*: a projectivity is determined by the images of the fixed source basis \(P_0..P_3\) together with the diagonal torus. Enumerating all ordered 4-tuples \(Q\) of \(X_T(\mathbb F_4)\) and all \(c\in(\mathbb F_4^*)^4\) covers *every* isomorphism \(M\) taking the chosen source frame into \(X_T\). \(P(25,4)=303{,}600\) is the full set of ordered quadruples of the 25 points (a superset of the independent ones; coplanar ones simply give singular \(M\) — harmless). So the verdict on \(73248/73250\) is trustworthy **if** the final \(T(Mx)=\lambda S(x)\) is an *exact polynomial identity on coefficients*, not a sample.
- Caveats: (i) "81 scalings" overcounts by the overall scalar (projective \(M\) gives \(3^3=27\)) — harmless; (ii) "all 85 points" is unexplained: these surfaces have \(\#X(\mathbb F_4)=25\) (Fermat-type profile has 45). 85 = \(17+4\cdot17\) (\(t_2=17\)), i.e. looks stale. Irrelevant to soundness if the coefficient identity is checked, but a real bookkeeping red flag.
- I'd still re-run the non-isomorphism test with a *different* source frame (or both directions) as a cheap guard against a frame-selection bug.

**Frobenius.** \(\mathrm{Frob}_4=\mathrm{Frob}_2^2\) is correct: \(x\mapsto x^4=(x^2)^2\); \(g^2\) is \(\mathbb F_4\)-linear, \(g\) only semilinear. No issue.

**Mass argument for C1 (weakest link).**
- \(51840=|W(E_6)|\), **not** \(|PGL_4(\mathbb F_4)|=987{,}033{,}600\). It is only legitimate via the *marked-surface* mass formula (\(\#\text{marked}=|W(E_6)|\sum 1/|\mathrm{Aut}|\)); state that explicitly.
- \(\mathrm{Aut}_{\mathbb F_4}(\text{Fermat})=25920\) is suspicious. Classical geometric order of the Fermat cubic is \((\mathbb Z/3)^3\rtimes S_4=648\) (no factor 5). \(25920=|W(E_6)|/2=40\cdot648\) carries a factor 5. A characteristic-2 degeneration could enlarge the automorphism scheme, but a factor-5 jump is implausible; 5 can only come from \(|W(E_6)|\). Verify Vikulova's exact statement (and whether it is a non-reduced/group-scheme order, or a different "Fermat").
- Logical gap: mass \(=2/51840\) alone does not force a single class (it could be two classes with \(|\mathrm{Aut}|=51840\), etc.). The *clean* proof that C1 is one class is: profile \(\{(3,13)\!:45\}\) is unique among the \(\mathbb F_4\) profiles, and the explicit transvection \(66880\to66881\) already merges C16,C17 — so no third class exists. Use that; keep mass as a consistency check, not the proof.
- Consistency: if \(\mathrm{Aut}=648\), one class contributes \(1/648\approx1.5\times10^{-3}\), forty times \(2/51840\approx3.9\times10^{-5}\). So either 25920 is wrong or the "mass" normalization is not the standard one — reconcile before citing.

**"The \(\mathbb F_4\) class is the square class" (inconsistent as stated).**
- 10 "square classes" (sizes 2,3,6,7,2,4,2,4,2,4; sum 36) cannot be the \(\mathbb F_4\)-isomorphism classes (25), and \(g\) and \(g^2\) fix every \(0/1\)-form, so \(\langle g^2\rangle\)-orbits on the 36 are singletons. The "square class" partition must be some other (coarser) invariant. Clarify; the phrase is wrong/misleading.

**Is 36→25 reasonable?** Yes, arithmetic checks: 8 pairs + 1 quad = 20 forms → 9 classes; the non-merged pair → 2 classes; 14 singletons → \(9+2+14=25\). Plausible. Failure of the tangent profile at \(q=4\) is *expected*: it is coarse local data; completeness at \(q=2\) was lucky, so a collision pair that is genuinely non-isomorphic is exactly the first expected failure.

## Q2 — Literature
I cannot reliably recall a published count for the \(\mathbb F_4\) isomorphism classes, and I would not trust a name-drop. Dickson/Karaoglu/Betten are cited for small-field enumerations (the 36 at \(q=2\) fits that tradition), but I know of no verified table for \(q=4\) or for the 36→25 base-change collapse specifically. Concrete independent check instead of literature: compute the full \(\mathbb F_4\) mass \(\sum 1/|\mathrm{Aut}|=\#\{\text{smooth forms}\}/|PGL_4(\mathbb F_4)|\) and confirm the 25-class fiber sizes; that is a self-contained validation. Treat "25920" and any literature count as unverified until re-derived.

## Q3 — Best next computation
1. **Cheapest separator of 73248/73250:** the full \(\mathbb F_2\)-Frobenius cycle type on the 27 lines, not just \(\#\mathrm{Fix}(g^2)\). Since \(\#\mathrm{Fix}(g^2)=(\#1\text{-cycles of }g)+2(\#2\text{-cycles of }g)\), two surfaces can match the \(\mathbb F_4\)-count yet differ in \(\#1\)-cycles (\(=\mathbb F_2\)-rational lines) or in the \(g\)-action. Compute \(g\)-cycle type and \(\mathbb F_2\)-line count for both; also compare \(\mathrm{Aut}_{\mathbb F_4}\) orders and the Frobenius action on \(H^2_{\text{ét}}/\)27-line permutation module (characteristic polynomial). Any difference is a global invariant that local tangent data misses.
2. **Twist census via \(\mathrm{Aut}_{\overline{\mathbb F}_4}\):** for each of the 10 collision groups compute \(|H^1(\mathbb Z/2,\mathrm{Aut}_{\mathbb F_4})|\); confirm it equals the observed fiber (2 for pairs, 4 for the quad). This explains the 25 classes *without* brute frame search and predicts future merges.
3. **\(\mathbb F_8\) / \(\mathbb F_{16}\) base change:** \(\mathbb F_8\)-Frobenius is \(g^3\) (a different coupling than squares), so it is a fresh, cheap test; \(\mathbb F_{16}\) uses \(g^4=(g^2)^2\). Compute the profile/point counts and check whether 73248/73250 ever merge — if they stay distinct over all extensions, they are genuinely different \(\overline{\mathbb F}\)-objects in the relevant sense; if they merge at some \(q\), the \(\mathbb F_4\) non-isomorphism is an arithmetic twist, which the \(H^1\) class will exhibit.