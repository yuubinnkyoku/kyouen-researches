# opencode geometric-fingerprint brief: model answers (2026-12-22)

Brief: `opencode_brief_geom_20261222.md`. Models: muse-ember-1.1-free and deepseek-v4.1-flash-free via opencode CLI.
Model statements about literature/back-computed values were not all verified here.

## muse-ember-1.1-free (final answer)

## 1. Plausibility and red flags

**Plausible, but it is a finite fingerprint, not a theorem.** Point-type histograms (lines through a point, Eckardt points, sixers, Aut-action) are the standard currency of the Hirschfeld/Betten–Karaoğlu finite-field classification programme, so a refined histogram separating all classes is methodologically normal. It becoming *complete* on this list is less miraculous than it looks: class + $|\mathrm{Aut}|$ already separates 30/36, leaving only 5 collision groups (11 orbits: C13, C14, C15, and C20 at $|\mathrm{Aut}|=1,2$). The $b$-marginal alone (distribution of $b$, forgetting $a$) already gives 35 distinct values — the only collision is C14/72226 vs C20/68105 — so the tangent profile is mostly "distribution of $|T_PX\cap X(\mathbf F_2)|$", plus $a$ to break that last pair. Nothing suggests this persists as a general statement for larger $q$; state it as *separating fingerprint for the 36-class $\mathbf F_2$ census*, verified computationally.

**Definitions are sound.** The $q=2$ line trap is handled correctly: testing a binary cubic at 4 distinct $\mathbf F_4$-points of the line forces it to vanish identically. I re-checked all reps/lines against the full 5-point $\mathbf{PG}(1,4)$ test — no discrepancies. The char-2 gradient (even exponents drop out) is correct, and over $\mathbf F_2$, GL=PGL and scalars are trivial, so "form stabilizer" = $|\mathrm{Aut}_{\mathbf F_2}(X)|$ is fine.

**Weak points to fix/flag:**
- *Non-split tritangents and sixers are imported from class functions*, not computed from the 15 rational planes. The key (order, trace, 27-cycle type) is indeed unique among the 25 $W(E_6)$ classes, so the map is legitimate — but a direct enumeration over $\mathbf F_{4096}$ (which splits all lines for the occurring classes) is cheap and should be run before publishing those counts. Fortunately the 36-distinct claim does not depend on it: the profile is computed directly.
- Only **18 of the 25** $W(E_6)$ classes occur over $\mathbf F_2$ (C1–C5, C9, C10 have $P_C(2)=0$). "Classes C6..C25" in the brief elides this.
- $(a,b)$ is **not** a geometric type of the tangent section (see §2): it conflates genuinely different configurations. Completeness survives this conflation empirically, but a refined invariant (splitting type over $\bar{\mathbf F}_2$ of $T_PX\cap X$) would be more canonical.

## 2. Meaning of $(a,b)$

$T_PX\cap X$ is a singular plane cubic over $\mathbf F_2$ in the Fano plane (7 rational points); $b$ counts how many of those points lie on $X$, $a$ how many *rational* line components it has. Only 9 types occur:

- **(3,7)** — *star tritangent plane*: 3 rational lines through $P$; $P$ is an **Eckardt point**. Union has $1+3\cdot2=7$ points. Classical name ✓.
- **(3,6)** — *triangle tritangent vertex*: $T_P$ is a tritangent plane whose 3 rational lines form a triangle and $P$ is a vertex (2 rational lines through $P$); union has $3\cdot3-3=6$ points. Classical ✓.
- **(1,5)** — one rational line $L\ni P$ in $T_P$, *tangent* to the residual smooth conic at $P$: $3+3-1=5$.
- **(1,4)** — **two different geometries**: (i) $L\ni P$ transverse to a smooth residual conic (second intersection rational): $3+3-2$ (24 points); (ii) $L\subset T_P$ with $P\notin L$ (8 points, $P$ on no rational line), residual conic singular at $P$ and split over $\mathbf F_4$ into a conjugate line-pair: $3+1=4$. This conflation is the clearest evidence that $(a,b)$ ≠ geometric type.
- **(1,3)** — $L\ni P$, residual conic singular at $P$ with no $\mathbf F_2$-point besides $P$ (split over $\mathbf F_4$ in the samples checked).
- **(0,k)**, $k=1,2,3,4$ — no rational component at all; $b$ is pure arithmetic of the singular cubic over $\mathbf F_2$. Over $\bar{\mathbf F}_2$ these lump together irreducible nodal/cuspidal cubics, line+conic defined over extensions, and 3 conjugate lines (e.g. the $(0,1)$ point on C11 is a star centre of 3 lines conjugate over $\mathbf F_8$). Classical names exist for the *geometric* types (nodal/cuspidal tangent section, line–conic section) but not for $(0,k)$ or $(1,\cdot)$ as such; those are modern rational-refinements.

**Dickson/Karaoglu matching: the premise is a category error.** Dickson (1915) classified cubic surfaces over $\mathbf F_2$, so a bijection with his nonsingular types should exist — but it must be constructed by transforming equations (a $|\mathrm{GL}_4(\mathbf F_2)|=20160$ search per pair), since Dickson's tables don't record tangent profiles. Betten–Karaoğlu (2019) classify surfaces with **27 rational lines** over $\mathbf F_q$, $q\le97$ — *none* of the 36 qualify over $\mathbf F_2$ (max 15 lines). Karaoğlu's 15-line normal form applies to exactly one orbit here (C16); her 9-line work covers at most the C6 orbit and is incomplete by her own statement. There is no unified "36 Dickson/Karaoglu normal forms" list to match against.

## 3. Most interesting next computation: the base-change partition $\mathbf F_2 \to \mathbf F_4 \to \mathbf F_8$

Compute tangent/Eckardt profiles over $\mathbf F_4$ (85 points) and $\mathbf F_8$ (585 points) for all 36 reps (straightforward extension of the current code; lines over $\mathbf F_{2^k}$ tested on 4 points of the binary cubic). This determines which $\mathbf F_2$-twists die under base change — concrete, feasible, and it explains the fingerprint instead of just tabulating it. Two merges are already forced by cycle types + Betten–Karaoğlu uniqueness for 27-line surfaces:

- **C16 + C17 merge over $\mathbf F_4$**: both have Frobenius order 2, hence 27 rational lines over $\mathbf F_4$; I verified both give profile $\{(3,13):45\}$ over $\mathbf F_4$ (45 Eckardt points — the Dickson–Hirschfeld surface, the unique 27-line class over $\mathbf F_4$).
- **C6 + C11 merge over $\mathbf F_8$** (predicted): both have order 3, hence 27 lines over $\mathbf F_8$, and there is a unique 27-line class over $\mathbf F_8$.

Remaining profile collisions over $\mathbf F_4/\mathbf F_8$ should be resolved by explicit isomorphism search via 27-line configurations over $\mathbf F_{4096}$ (double-six/frame backtracking, standard). Deliverable: partition of the 36 $\mathbf F_2$-classes into $\mathbf F_4$- and $\mathbf F_8$-classes, fibres compared against geometric automorphism groups. Expected moral: merges occur only where $\mathrm{Aut}_{\bar{\mathbf F}_2}$ is nontrivial; the nine $|\mathrm{Aut}_{\mathbf F_2}|=1$ classes with trivial geometric Aut should stay distinct — turning your fingerprint into a twist census and tying it to Karaoğlu's $\mathbf F_{2^k}$ programme.

## deepseek-v4.1-flash-free (final answer)

**1. Is the tangent-plane profile a reasonable complete invariant?**

Yes, as a **separating fingerprint on the 36-element set**, not as a classification theorem.

- The definition is intrinsic: for rational \(P\), \(T_PX\) is an \(\mathbb F_2\)-rational plane, and the multiset of
  \[
  (a(P),b(P))=\bigl(\#\{\mathbb F_2\text{-lines of }X\subset T_PX\},\ \#(X(\mathbb F_2)\cap T_PX)\bigr)
  \]
  is preserved by \(\mathbb F_2\)-isomorphism. Testing lines on five \(\mathbb F_4\)-points is also the right fix for the \(q=2\) trap.
- “Complete invariant” here only means **36 distinct values on the 36 known classes**. It does not prove that the profile classifies cubic surfaces over larger fields, nor does it construct a surface from the profile. Given 36 classes and a profile made of several multiset counts, injectivity is plausible but should be treated as an empirical \(36/36\) fact, not a structural theorem.
- Main interpretative trap: \(a\) is **not** the number of rational lines through \(P\). It counts all rational lines contained in \(T_PX\), including lines not through \(P\) (e.g. the opposite side of a triangle). Also \(b\) is the global number of rational points on the tangent-plane section, not a local intersection multiplicity at \(P\).
- There is no contradiction in Eckardt counts not being Frobenius-class functions. The Frobenius class in \(W(E_6)\) determines point counts, rational lines, total rational tritangents, split-tritangent **count** and sixers. But \(W(E_6)\) sees which triples of lines are tritangent (pairwise intersecting); it does not see whether those three lines are concurrent (star) or form a triangle. That extra star/triangle datum, hence the rational Eckardt count, can vary within a Frobenius class—as in C7 and C18. Indeed the split-tritangent **count** is constant within C7 and C18 in the data; only its star/triangle refinement varies. If the split count itself varied, that would be a bug.
- Likewise \(|{\rm Aut}_{\mathbb F_2}(X)|\) is not a class function; it is a form-dependent invariant. Using class + \(|{\rm Aut}|\) is legitimate, just coarse.

So: no arithmetic red flag; the main caution is not to overstate “complete” beyond the exhaustively enumerated \(\mathbb F_2\) list, and not to read \((a,b)\) as a full local analytic type.

**2. Meaning of the tangent types**

For \(P\in X(\mathbb F_2)\), let \(C_P=X\cap T_PX\). This is a plane cubic over \(\mathbb F_2\), singular at \(P\). Then \(a\) is the number of \(\mathbb F_2\)-rational line components of \(C_P\), and \(b=|C_P(\mathbb F_2)|\le 7\).

| type | \(C_P=T_PX\cap X\) | classical reading |
|---|---|---|
| \((3,7)\) | three concurrent \(\mathbb F_2\)-lines | **Eckardt point**; star tritangent plane, all 7 plane points |
| \((3,6)\) | three \(\mathbb F_2\)-lines forming a triangle | vertex of a **triangle tritangent plane**; tangent plane is tangent at all three vertices; 3 such points per triangle |
| \((1,5)\) | line + smooth conic tangent to the line at \(P\) | line+conic tangent section; two branches tangent at \(P\) (tacnode-type); \(3+3-1=5\) points |
| \((1,4)\) | line + smooth conic meeting it at \(P\) and another rational point \(R\) | **bitangent plane** section (line+conic), singular at \(P,R\); \(3+3-2=4\) points |
| \((1,3)\) | line + residual conic with only \(P\) rational (pair of conjugate \(\mathbb F_4\)-lines through \(P\); possibly \(3L\)) | non-split/triple line-section; all three rational points lie on the rational line |
| \((0,4)\) | irreducible nodal cubic, **non-split node** at \(P\) | solitary/non-split node; \(P\) plus 3 smooth rational points |
| \((0,3)\) | irreducible cubic with a **cusp** at \(P\) | cusp/unibranch section; \(P\) plus 2 smooth points |
| \((0,2)\) | irreducible nodal cubic, **split node** at \(P\) | ordinary node with two rational branches; \(P\) plus 1 smooth point |
| \((0,1)\) | three conjugate lines through \(P\) (over \(\mathbb F_8\)) | non-split star tritangent; only \(P\) is rational. A characteristic-2/higher-contact phenomenon |

No \((2,b)\) appears: two distinct rational line components of a reduced plane cubic force the residual line to be rational, hence \(a=3\); a non-reduced \(2L+M\) would be the only loophole. Note that \((a,b)\) is coarse—e.g. \((1,3)\) can hide a triple point or a non-reduced \(3L\)—so a classical name for every pair is not really available; the safe classical vocabulary is Eckardt point, star/triangle tritangent, bitangent plane, line+conic section, split/non-split node, cusp.

Matching to Dickson/Karaoğlu normal forms should be possible and is essentially forced: Dickson’s \(\mathbb F_2\) list / Karaoğlu’s reproduction has 36 nonsingular classes, and over \(\mathbb F_2\) a nonzero scalar is trivial, so projective equivalence is just \(\mathrm{GL}_4(\mathbb F_2)\). Compute the same profile for each listed normal form and match; this is an excellent hash. Check transcription/conventions if a mismatch occurs before doubting the profile.

**3. Most interesting concrete next computation**

**Base-change the 36 representatives to \(\mathbb F_4\) and run the same rational-geometry/tangent-profile census there, then group the 36 classes by actual \(\mathbb F_4\)-isomorphism.**

Why this is the best next step:

- It tests whether the tangent-profile completeness is geometric or an \(\mathbb F_2\)-small-field accident.
- It separates \(\mathbb F_2\)-forms from genuinely different geometric surfaces: how many of the 36 merge over \(\mathbb F_4\), and which profile IDs merge?
- It sees \(\mathbb F_4\)-rational lines, Eckardt points, star/triangle refinements and nonsplit tritangents that are invisible over \(\mathbb F_2\).
- It is cheap: \(q=4\) has only 85 points, 357 lines, 85 planes; no enumeration of all \(\mathbb F_4\)-forms. For each of the 36 reps, extend coefficients to \(\mathbb F_4\), enumerate \(X(\mathbb F_4)\), lines and tangent planes, and compute the \(\mathbb F_4\) tangent profile. Use the profile as a necessary condition, then certify genuine \(\mathbb F_4\)-isomorphisms for candidate pairs by explicit \(\mathrm{PGL}_4(\mathbb F_4)\) matrices—do not infer isomorphism from profile equality alone.
- A useful by-product is the comparison with \(W(E_6)\) Frobenius squares/descent classes; note that mere \(\mathbb F_4\) point counts are class functions and give no new separation, so the tangent geometry is the essential part.

The Dickson/Karaoğlu matching can be done cheaply alongside this, but it is bookkeeping; the \(\mathbb F_4\) base-change/twist computation is the scientifically substantive next question.