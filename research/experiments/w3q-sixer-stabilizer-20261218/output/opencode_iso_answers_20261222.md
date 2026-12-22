# opencode q=2 isomorphism-class brief: model answers (2026-12-22)

Brief: `opencode_brief_iso_20261222.md`. Models: muse-ember-1.1-free and deepseek-v4.1-flash-free via opencode CLI.
External facts mentioned by muse (Dickson 1914/15, Karaoglu 2021, Vikulova 2024) were not all verified here; the Vikulova arXiv:2312.17032 statements were checked against the abstract/HTML.

## muse-ember-1.1-free (final answer)

Full answer also saved to `output/opencode_iso_answers_20261222.md`.

## 1. Is 36 known/plausible? Red flags?

Yes — published, not new. Dickson, "Projective classification of cubic surfaces modulo 2", *Ann. of Math.* (2) 16 (1914/15), 139–157, classified nonsingular cubics in PG(3,2) up to PGL(4,2); Karaoğlu, *Turkish J. Math.* 45 (2021) 2492–2510, Thm 3.1 quoting Dickson: verbatim "There are 36 nonsingular cubic surfaces over F₂", with a complete set of representatives. Betten–Karaoğlu (*Des. Codes Cryptogr.* 87, 2019) classifies only 27-line (split) surfaces — over F₂ there are none (P²(F₂) has no 6 points in general position), so it's silent on the total; Loughran–Trepalin is minimal surfaces/inverse Galois, not a census. Das gives Aut-weighted masses, not class counts.

No substantive red flag: absence of C1–C5, C9, C10 is forced by P_C(2)=0 (e.g. split needs a 6-arc in P²(F₂), impossible); Σ1/|Aut|=16 with 19/36 classes having |Aut|≤2 is plausible; Burnside independently gives 36. One nit: "142 = 36 + 106 singular form-orbits" counts the zero form, so strictly 105 nonzero singular orbits + {0}.

## 2. GL₄(F₂)-orbits vs isomorphism classes; stabilizer vs Aut

For *smooth* cubics there is no pitfall — it's a theorem, characteristic-free: adjunction gives K_X=O_X(−1), so the embedding is the complete anticanonical embedding |−K_X|. Any abstract isomorphism preserves K, hence induces an F₂-linear map on H⁰(X,−K), i.e. an element of PGL₄(F₂); conversely such matrices restrict to isomorphisms. So orbits = F₂-isomorphism classes and stabilizer = Aut_{F₂}(X), exactly.

Caveats that matter: (i) this is Aut over F₂, *not* geometric Aut — orders can jump hugely over F₄ (below); (ii) scalar ambiguity F∘M=λF is vacuous only because F₂\*={1} (also GL₄(F₂)=PGL₄(F₂)) — over F₄ λ≠1 is essential, and for q>2 forms must be projectivised; (iii) smoothness must be geometric — their sieve's 960 forms singular only over F₈ show trace keys/F₂-partials don't suffice, and the count 322,560=|GL₄(F₂)|·2⁴ certifies the set a posteriori; (iv) the −K argument fails for singular cubics, so the 106 singular form-orbits aren't necessarily iso classes.

## 3. The Aut=720 orbit, and next steps

It's exactly S₆ — known. Vikulova (arXiv:2312.17032, *Finite Fields Appl.* 98, 2024), Thm 1.3/1.4: over F₂, |Aut|≤720 with equality iff Aut≅S₆ and the surface is x²t+y²z+z²y+t²x=0. Your rep 66880 is *literally* this equation (terms a²d+ad²+b²c+bc²), and I checked the 720 stabilizers' element orders {1:1, 2:75, 3:80, 4:180, 5:144, 6:240} — identical to S₆ (not SL₂(9)). Structurally: over F̄₂ it's the Fermat surface (geometric Aut PSU₄(F₂)≅PSp₄(3), order 25,920, Dolgachev–Duncan); the F₂-form is a Frobenius twist in W(E₆) whose fixed subgroup in PSU₄(F₂) is the maximal subgroup S₆. Over F₄ Aut jumps to 25,920. Cross-check: your C17 Aut-48 orbit contains the Fermat form, matching Vikulova Prop. 1.6, Aut_{F₂}(Fermat)≅C₂×S₄. Also note (1.1) passes through all 15 points of PG(3,2), consistent with t=5.

Next, in value/cost order: (1) identify actual stabilizer *groups* (orders don't determine them; 48 is ambiguous) and match all 36 reps to Dickson/Karaoğlu normal forms — cheap with GAP from your stabilizer enumeration; (2) compute base-change merging over F₄/F₈/F₁₆ rep-by-rep (C16 and C17 must merge into Fermat over F₄) — this converts the F₂ list into a twist census over geometric models, the real scientific content; (3) separate (class,|Aut|) collisions (e.g. C20: two Aut-1, three Aut-2 classes) via Eckardt points, Aut action on 27 lines, Hessian data. Don't brute-force q=3,4 (3²⁰ forms); use point configurations/double sixes or sampled tensors + mass Σ1/|Aut|=q⁴.

## deepseek-v4.1-flash-free (final answer)

## 1. Is 36 plausible / known? Red flags?

**Plausible and almost certainly correct as the F₂-count.** The internal checks are unusually strong and mutually independent-looking:
- Mass formula: I re-summed the orbit table — 9·1 + 10·½ + 4·¼ + ⅕ + 2·⅙ + 2·(1/12) + 1/16 + 2·(1/18) + 2·(1/24) + 2·(1/48) + 1/720 = **16.000 = 2⁴** exactly. That's a sharp constraint; a bug in smoothness or orbit detection would generically break it.
- Orbit–stabilizer (20160/|orbit|) and Burnside (fixed-point count 725 760 → 36) agree.

**Known?** I cannot certify a specific published "36" table. Loughran–Trepalin are about rational points/unirationality, not isomorphism classes; Betten/Elsenhans–Jahnel and LMFDB-style tables are the plausible homes. Treat the number as *consistent but not externally verified* — worth a literature check before quoting it as "known."

**Red flag that is NOT a bug: |Aut| = 720.** The classical char-0 bound is 648 (Fermat surface). Two reasons it does not apply here:
- 648 = 2³·3⁴ does **not divide** |PGL₄(F₂)| = 20160 = 2⁶·3²·5·7, so 648 cannot even be a subgroup order in this group.
- The extremal char-0 surface (Fermat x³+y³+z³+w³) **degenerates in char 2** (x³ = x → hyperplane), so the char-0 maximum is irrelevant. 720 | 20160, so it is admissible. This is a genuine char-2 phenomenon, not a contradiction.

**The real red flag to close: the smoothness test is only over F₂, F₄, F₈, F₁₆.** The four partials are *quadratic* forms; their common projective zeros, when 0-dimensional, have degree ≤ 2⁴ = 16 (Bézout). A singular point of degree 5–16 would be invisible to the F₂…F₁₆ sweep and would be misclassified smooth, inflating both #smooth and #classes. The count 322 560 = |PGL₄|·2⁴ is *derived from the same mass formula*, so it is not independent evidence. **Re-verify smoothness exactly** (discriminant, or a saturated elimination/resultant over the full common-zero ideal) before trusting 36 as final.

## 2. Pitfalls in GL₄-orbits ↔ isomorphism classes; is Aut the full F₂-automorphism group?

- **Bijection is valid only because the surfaces are smooth.** For a smooth cubic surface, |−K_X| = |O(1)| is a P³, so every isomorphism is induced by PGL₄ (φ*O(1) = −K_X = O(1) ⇒ linear). Hence PGL₄-orbits of *smooth* forms ↔ F₂-isomorphism classes. This fails for singular surfaces: the 106 singular Burnside orbits are **not** isomorphism classes (their isomorphisms need not be linear). Do not read "142 orbits" as a surface classification.
- **q = 2 hides the scalar subtlety.** Over F₂, GL₄ = SL₄ = PGL₄ (F₂* = 1), so "GL₄-orbit" = "PGL₄-orbit." For q > 2 you must quotient by μ_{q−1} and take the **PGL₄**-stabilizer, not GL₄.
- **Aut = Stab_{PGL₄(F₂)} *is* the full group of F₂-rational automorphisms** (all automorphisms of a smooth cubic surface are linear). So yes, it equals Aut_{F₂}(X), and the mass formula (which needs F_q-rational Aut) is correctly using it.
- **But it is *not* the geometric group Aut_{F̄₂}(X).** Base change to F̄₂ can enlarge it. "Aut = 720" is the F₂-rational group; the geometric group is ≥ 720. State this explicitly; don't call 720 "the" automorphism group.
- **36 is F₂-isomorphism classes, not geometric classes.** Geometric classes are a 4-dimensional moduli (infinite). Don't conflate "36" with a geometric classification.

## 3. What is the 720 group, and what next?

**Most likely S₆.** 720 = 6!, and PGL₄(F₂) ≅ A₈ (|A₈| = 20160 = |GL₄(F₂)|). S₆ embeds in A₈ as the stabilizer of a 2-subset of the 8-point set, of index 28 — and 20160/720 = **28**, matching the orbit size. Structurally, S₆ is the symmetry of the "six points / double-six" model (27 lines = 6 Eᵢ + 15 Lᵢⱼ + 6 conics Qᵢ indexed by 6 points), so S₆ ⊂ W(E₆) is exactly the right home; this is the natural char-2 stand-in for the (degenerate) Fermat surface, which explains why it exceeds the char-0 bound 648.
**Competing candidate: 2.A₆ ≅ SL₂(9)** (also order 720), or A₆×C₂. These are sharply distinguishable.

**Next computations, in priority order:**
1. **Identify the group.** Compute element-order profile, center, derived subgroup of the 720-stabilizer. S₆: many involutions, A₆ index 2, no central involution. 2.A₆: **unique central involution**, elements of order 4 squaring to it. This single test decides it.
2. **Compute the geometric group** — stabilizer in PGL₄(F̄₂) (equivalently realized subgroup of W(E₆), or count over F₄/F₁₆). This settles whether the F₂-rational 720 equals the geometric group and definitively closes the 648-vs-720 question.
3. **Rigorous smoothness re-check** (discriminant / exact elimination) to close the F₁₆ gap — the only place 36 could actually be wrong.
4. **Push to q = 3, 4, 5:** verify mass formula and the per-class counts against Pr[C](q); watch whether the largest group drops back to 648-class behavior once Fermat no longer degenerates (q ≥ 4).
5. **Descent bookkeeping:** map each of the 36 F₂-classes to its W(E₆) class and to geometric classes via H¹(F₂, Aut); the 36 should be the F₂-twists of the geometric classes, with the 720-orbit as the most-split, self-twist case.