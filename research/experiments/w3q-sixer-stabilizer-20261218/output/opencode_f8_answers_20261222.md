# opencode F8 base-change brief: model answers (2026-12-22)

Brief: `opencode_brief_f8_20261222.md`. Models: deepseek-v4.1-flash-free and muse-ember-1.1-free via opencode CLI.
Model statements about literature were not verified here.

## deepseek-v4.1-flash-free (final answer)

## 1. Red flags / interpretation

**(a) Field theory.** Correct. \(F_4\subset F_8\) is false because \(2\nmid 3\); their compositum is \(F_{2^{\mathrm{lcm}(2,3)}}=F_{64}\). Thus \(X_{F_4}\cong Y_{F_4}\) only implies \(X_{F_{64}}\cong Y_{F_{64}}\), not \(X_{F_8}\cong Y_{F_8}\); conversely \(F_8\)-isomorphism also does not imply \(F_4\)-isomorphism. The observed “no common nontrivial pair” among the 36 classes is empirical and supported: all 9 \(F_4\)-merged groups have distinct \(F_8\) tangent profiles, and the 5 \(F_8\)-profile collisions occur between \(F_4\)-distinct classes.

**(b) Split \(F_8\) class.** This is not merely consistent; it is confirmed by the literature and the mass formula.

- Karaoglu, *Non-Singular Cubic Surfaces over \(\mathbb F_{2^k}\)* (Turkish J. Math. 45, 2021), Theorem 4.4 and the Tekirdağ 1 example: the two Dickson surfaces with 27 lines over \(F_8\) have 13 Eckardt points, are the same \(F_8\)-class, and the projective stabiliser has order 192.
- Betten’s classification table for split cubic surfaces (q≤97) gives exactly one \(q=8\) class, with Eckardt count 13.
- Mass check: \(P_{C_1}(q)=(q-2)(q-3)(q-5)^2\), so
  \[
  \text{mass}_{C_1}(8)=\frac{P_{C_1}(8)}{51840}
  =\frac{270}{51840}=\frac1{192}.
  \]
  Since the explicit Tekirdağ 1 class already has \(|\mathrm{Aut}_{F_8}|=192\), it consumes the entire mass. So uniqueness is actually forced, not conditional: the split \(F_8\) class is unique, with 13 Eckardt points and \(\mathrm{Aut}_{F_8}\) of order 192.

Minor warning: the 45-Eckardt “Fermat/Hirschfeld” surface belongs over \(F_4/F_{4^k}\), not to the \(q=8\) split class.

**(c) The 5 collision groups.** There is no obstruction to their being \(F_8\)-isomorphic, and the split group \(\{66912,67195\}\) definitely is. For the other four, the current data do not prove it.

Key point: every collision group already lies inside a single \(F_8\)-Frobenius class: \(C_1,C_3,C_{16},C_{17},C_{19}\), respectively. Therefore the abstract Frobenius action on the 27-line incidence graph, the 45 tritangent planes, rational-line counts, and hence the \(F_8\)-zeta function/point counts over all \(F_{8^k}\), are already identical within each group. Pure 27-line/tritangent combinatorics will not separate them.

Karaoglu’s \(F_8\) type/Aut table is consistent with the remaining collisions merging (matching Aut orders 576, 2160, 144, 144 in the relevant types), so I would expect all five groups to merge, giving 30 \(F_8\)-classes among the 36. However, her “type” \((e,f,g,h)\) explicitly does not guarantee equivalence, and the literature only asserts uniqueness/isomorphism for the split class. Thus “at least 30” is still the honest rigorous statement until an explicit map or sharper coordinate-sensitive invariant is found.

Cheap things worth trying before a full frame search:

- Refine the tangent-plane invariant at each \(F_8\)-point by the plane-cubic type of \(T_P\cap X\): 3 lines, line+conic with split/non-split conic, irreducible node/cusp, etc. This is cheap on the existing 585 points and goes beyond the current “(rational lines, rational points)” profile.
- Cross-ratio/intersection-position data on \(F_8\)-rational lines (useful for the 15-line triple and the 3-line pairs if enough rational points are distinguished).
- \(\mathrm{Aut}_{F_8}\) orbit structure on \(X(F_8)\); equal order alone is not proof, but different orbit decompositions would separate.
- Structured frame search rather than \(57P4\)–\(121P4\): use the rational Eckardt point and 3 concurrent lines, or 5 general rational Eckardt/line points for the 15-line group. This should reduce the search to a manageable number of frames.

Also, an \(F_8\)-isomorphism would require the two surfaces to be geometrically isomorphic over \(\overline{F_8}\); equal tangent profiles are not a guarantee of that.

## 2. Most interesting next computation

First, finish the \(F_8\) question cheaply: compute/confirm \(\mathrm{Aut}_{F_8}\) or orbit structure and run the structured frame search for the four non-split collision groups. That would replace “at least 30” with an exact count and settle the comparison with Karaoglu’s table.

For a genuinely new direction, **\(F_{16}\) base change** is the most interesting next computation. It is computationally feasible (PG(3,16): 4,369 points and 70,161 lines), contains \(F_4\), and directly tests which \(F_4\) merges persist; the literature has \(F_{16}\) split data (five split classes with Eckardt counts 3, 5, 9, 13, 45 in the classification table), giving a strong external cross-check. Note that \(F_{16}\) does not contain \(F_8\); the proper common extension for \(F_4\) and \(F_8\) is \(F_{64}\), but full line enumeration there is much heavier.

Lower priority: the pair 73248/73250 is already resolved at \(F_4\); Dickson/Karaoglu matching is useful bookkeeping; twist/descent is conceptually interesting once the \(F_8\) collisions are settled.

## 3. Literature on \(q=8\) / split \(F_8\)

Verified / directly relevant:

- F. Karaoglu, “Non-Singular Cubic Surfaces over \(\mathbb F_{2^k}\),” Turkish J. Math. 45(6) (2021) 2492–2510, DOI 10.3906/mat-2102-10. Treats the 36 Dickson \(F_2\)-forms over \(F_4,F_8,\ldots\); Theorem 4.4 states the \(F_8\) split case: 27 lines, 13 Eckardt points, unique class, Aut order 192 (Tekirdağ 1).
- A. Betten, “Classifying Cubic Surfaces over Small Finite Fields” (Irsee slides; classification table based on Betten–Karaoglu). The table gives q=8: one split class, 13 Eckardt points; q=4: one class with 45 Eckardt; q=16: five split classes; q=64: 101 classes.
- A. Betten, F. Karaoglu, “Cubic surfaces over small finite fields,” Des. Codes Cryptogr. 87 (2019) 931–953, DOI 10.1007/s10623-018-0590-2; and F. Karaoglu, A. Betten, “The number of cubic surfaces with 27 lines over a finite field,” J. Algebraic Combin. 56 (2022) 43–57, DOI 10.1007/s10801-020-01009-3.

Caveats / not verified:

- I did not find a full enumeration of all smooth cubic surfaces over \(F_8\) (not just split ones). Karaoglu 2021 studies the 36 Dickson \(F_2\)-representatives after base change; that is not a complete \(F_8\)-classification.
- Betten–Karaoglu, “Cubic surfaces with 13 Eckardt points,” is cited in Karaoglu 2021 as submitted and describes the Tekirdağ 1 family over \(F_{8^k}\); I did not verify its final publication status.
- Dickson’s original 36-class \(F_2\) list was not rechecked from the 1914/15 original; I used Karaoglu’s reproduction via Orbiter.

## muse-ember-1.1-free

The muse run on this brief did not finish within the round (it launched an internal 'explorer lane' and stalled; the job was cancelled after >10 min).
Its only text emitted before cancellation: 'Explorer lane launched for the q=8 / Betten–Karaoğlu literature and mass/Eckardt cross-checks; synthesis follows when it reports.'
