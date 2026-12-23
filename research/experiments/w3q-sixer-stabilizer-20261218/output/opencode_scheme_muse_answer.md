# Finite-scheme zeta functions for the $W(E_6)$-sets of lines, sixers and tritangent planes — theory, literature, representation theory and critique

Model: `muse-ember-1.1-free` via opencode CLI. Date of brief: 2026-12-24.

Scope and method. I read (read-only) `scheme_zeta_functions.py`,
`output/scheme_zeta_functions.json`, `output/w_e6_character_table.json`,
`output/class_power_map.json`, `sixer_fixed_counts.py`,
`tritangent_fixed_counts.py`, K3025/K3026 and the 2026-12-24 log in
`research/experiments/w3q-sixer-stabilizer-20261218/` and
`research/log/`. I recomputed, from the repo character table, class sizes
and power maps: $\mathrm{Sym}^2,\wedge^2,\mathrm{Sym}^3,\wedge^3$ and tensor
decompositions; and, from class representatives of the enumerated group,
permutation characters/cycle types for intersecting pairs (135), skew pairs
(216), double sixes (36), $\pm$root pairs (36) and the 72 $E_6$ roots.
Scratch computations were done only under `C:\Users\yuubi\zeta_round2\`.

Flags. **[V]** = I saw the source (fetched page/PDF or a substantive search
excerpt, as noted); **[U]** = memory, inference, or not found. "Computation
here" = my recomputation in this review from the repo data named above; it
is not a repo claim.

**Verdict in one paragraph.** The formula is the standard zeta function of
a finite étale $\mathbf F_q$-scheme, correctly applied, *provided* the
scheme is understood as the scheme *parametrising* the lines/sixers/planes,
not the union of the lines. $\pi_{45}=1+\chi_{20}+\chi_{24}$ is
character-theoretically known: it is the ATLAS permutation character on
$S$-cosets for the maximal subgroup $W(F_4)$ of index 45 in
$W(E_6)\cong U_4(2).2$; what is new is only its identification in the repo's
row numbering. The sixer statement is best understood through roots:
sixers $\leftrightarrow$ 72 roots, double sixes $\leftrightarrow$ $\pm$root
pairs, and I verified cycle-type equality sixers = roots for all 25
classes. Separation by cycle type is a power-profile statement
$(\pi_S(g^n))_n$, not a fixed-count statement. One genuine formula slip
found: the cyclotomic rewriting needs a sign $(-1)^{\#\text{orbits}}$
(with the standard $\Phi_1=T-1$). Headline claims need the usual proviso:
abstract classes versus classes actually occurring over the given
$\mathbf F_q$ (Das/Loughran–Trepalin exceptions at $q=2,3,5$).

---

## 1. Finite-scheme zeta theory and terminology

### 1.1 The standard definition

For a separated scheme $X$ of finite type over $\mathbf F_q$ the (Hasse–Weil)
zeta function is
$$
Z_X(T)=\exp\Bigl(\sum_{n\ge1}\#X(\mathbf F_{q^n})\frac{T^n}{n}\Bigr)
     =\prod_{x\in |X|}\frac1{1-T^{\deg x}}\in 1+T\mathbf Z[[T]],
$$
the product over closed points, $\deg x=[\kappa(x):\mathbf F_q]$
**[V**: Wan, *Lectures on zeta functions over finite fields*, arXiv:0711.3651,
Def. 2.2; Poonen, *Sieve methods…*, §1, eq. for $\zeta_X(s)=Z_X(q^{-s})$;
Harvard 571 notes, Prop. 2.7 — all state this product/log pair**]**.

If $X$ is finite étale over $\mathbf F_q$, then
$X\cong\bigsqcup_{m} c_m\cdot\mathrm{Spec}\,\mathbf F_{q^m}$ (a disjoint
union of $c_m$ copies; closed points = Galois orbits of
$\bar{\mathbf F}_q$-points, residue degree = orbit length $m$). Hence
$$
Z_X(T)=\prod_m (1-T^m)^{-c_m},\qquad
\log Z_X(T)=-\sum_m c_m\log(1-T^m)
 =\sum_n\Bigl(\sum_{m\mid n} m\,c_m\Bigr)\frac{T^n}{n},
$$
i.e. $\#X(\mathbf F_{q^n})=\sum_{m\mid n}m c_m$: an orbit of length $m$
contributes its $m$ points exactly when $m\mid n$. This is a theorem, not a
definition by analogy, so the script's formula is correct and standard.

Uniqueness: $Z_S$ determines $(c_m)$, hence the full cycle type, uniquely.
Two proofs: (i) Möbius inversion,
$n c_n=\sum_{d\mid n}\mu(n/d)\,\#S(\mathbf F_{q^d})$; (ii) unique
factorisation in $\mathbf Q[T]$ (with the sign caveat in §4.1 for the
$\Phi_d$-rewriting). Conversely cycle type determines $Z_S$. So "zeta
separates classes" $\iff$ "cycle types differ" $\iff$ the power profiles
$(\pi_S(g^n))_{n\ge1}$ differ, since
$\#\{\text{cycles of length }m\}=\frac1m\sum_{d\mid m}\mu(m/d)\,\pi_S(g^d)$.

For a permutation $g$ of a finite set $S$, $\prod_{\text{cycles}}(1-T^{|\cdot|})^{-1}$
is also called the *cycle zeta function* / *zeta function of the
permutation*; the repo's use is exactly the finite-scheme specialization.

### 1.2 Is "zeta of the 27-line / sixer / tritangent scheme" legitimate?

Yes, with this definition: for $X/\mathbf F_q$ smooth cubic, let
$\mathcal L_X,\mathcal S_X,\mathcal T_X$ be the finite schemes over
$\mathbf F_q$ *parametrising* respectively the 27 geometric lines, the 72
sixers and the 45 tritangent planes — e.g. $\mathcal L_X$ is the closed
subscheme of the Grassmannian of lines in $\mathbf P^3$ cut out by
"line $\subset X$", $\mathcal S_X$ a closed subscheme of
$\mathrm{Sym}^6(\mathcal L_X)$, $\mathcal T_X$ a closed subscheme of
$\mathrm{Sym}^3(\mathcal L_X)$ (or of the dual $\mathbf P^3$). They are
finite étale over $\mathbf F_q$ because over $\bar{\mathbf F}_q$ they are
27/72/45 distinct reduced points. Their $\mathbf F_{q^n}$-points are
lines/sixers/planes defined over $\mathbf F_{q^n}$ (**not** "six individually
rational lines"). Frobenius orbits on geometric objects = closed points.
This is precisely what the script computes. **[V for the framework;
the explicit moduli description is standard but I did not verify a single
reference that packages all three — U in that narrow sense.]**

Terminology pitfalls to state explicitly in any K item:

1. **Not the union of the lines.** The subscheme
   $\bigcup \ell_i\subset X$ is 27 copies of $\mathbf P^1$ permuted by
   Frobenius; its zeta is $\prod_{\text{orbits }\mathcal O}
   \bigl[(1-T^{|\mathcal O|})(1-q^{|\mathcal O|}T^{|\mathcal O|})\bigr]^{-1}$,
   a different function. Ours is the zeta of the *parameter* scheme.
2. **Not "orbit-counting".** The Burnside/orbit-counting number for the
   $W(E_6)$-action is $\langle\pi_S,1\rangle=1$ (transitive) for all three
   sets; that word would actively misdescribe $Z_{S,C}$.
3. **$C$ (hence $q$ and the $\mathbf F_q$-form) is part of the data.**
   Write $Z_{S,C}$ or $Z(\mathcal S_X)$. Over $\bar{\mathbf F}_q$ all
   $c_m=|S|\delta_{m1}$; the interesting content is the $\mathbf F_q$-form,
   i.e. the conjugacy class of Frobenius. $g$ itself is only defined up to
   conjugacy (choice of marking $\mathrm{Pic}_{\bar X}\cong$ lattice);
   $C=\mathrm{class}(g)$ is well defined.
4. **"Sixer over $\mathbf F_{q^n}$"** means a Galois-stable *set* of six
   geometric lines; similarly for tritangent planes. In small
   characteristic define tritangents as triples of lines with class sum
   $-K_{\bar X}$ (= the script's $h-\ell_1-\ell_2$ construction), which is
   characteristic-free, rather than by literal plane sections, where
   non-reduced sections/Eckardt coincidences need care (§4.4).

---

## 2. Literature

### 2.1 Character tables: Frame, ATLAS, GAP/CTblLib

- Frame's tables are the classical source: J. S. Frame, "The classes and
  representations of the groups of 27 lines and 28 bitangents",
  *Ann. Mat. Pura Appl.* **32** (1951). **[V**: cited with exactly this
  title in Carter, *Conjugacy classes in the Weyl group*, Compositio Math.
  25 (1972) 1–59, bibliography [4], and in arXiv:0804.1983**]**.
  Modern access: Carter's admissible diagrams for classes and the
  $\phi_{d,b}$ ($d$ degree, $b$ $b$-invariant) labels in CHEVIE, whose
  `charinfo` also carries Frame's own labels for $E_6,E_7,E_8$ **[V**:
  Chevie.jl `Chars` documentation, fetched**]**
  (https://jmichel7.github.io/Chevie.jl/stable/chars/).
  Degree sequence $1,1,6,6,10,15,15,15,15,20,20,20,24,24,30,30,60,60,60,64,64,80,81,81,90$
  is the standard one **[V**: arXiv:0804.1983, table head**]** and matches
  the repo table exactly.
- $W(E_6)\cong U_4(2).2$ (ATLAS notation; also $O_6^-(2).2$ etc.), order
  $51840=2^7\cdot3^4\cdot5$, 25 classes, "origin: ATLAS of finite groups"
  **[V**: GAP CTblLib info page for `U4(2).2`, fetched:
  https://www.math.rwth-aachen.de/homes/Thomas.Breuer/ctbllib/ctbltoc/data/U4(2).2.html**]**.
  Its maximal subgroups (orders/index): $U_4(2)$ (2),
  $2^4{:}S_5$ (27), $S_6\times2$ (36), $3^{(1+2)+}{:}2S_4$ (40),
  $3^3{:}(S_4\times2)$ (40), $W(F_4)$ (1152, index 45) **[V**, same page**]**.
  ATLAS online lists, for $U_4(2).2$, *all primitive* permutation
  representations: degrees 27, 36, 40a, 40b, 45 **[V**: ATLAS page
  https://brauer.maths.qmul.ac.uk/Atlas/clas/U42/ , fetched**]**.
  Note: 72 is absent because the sixer action is imprimitive
  (blocks = the 36 double sixes, §3).
- The ATLAS book maximal-subgroup table for $U_4(2).2$ gives the
  permutation characters: index 27: $1a{+}6a{+}20a$; index 36:
  $1a{+}15b{+}20a$ (OCR 15b uncertain); index 45: $\mathbf{1a{+}20a{+}24a}$
  **[V-search excerpt**: ATLAS PDF text layer, lines "1a+6a+20a",
  "1a+15…+20a", "1a+20a+24a" for indices 27/36/45;
  http://gaetan.chenevier.perso.math.cnrs.fr/ALG1/ATLAS.pdf — bibliographic
  ref: Conway–Parker–Wilson–Norton, *ATLAS of Finite Groups*, OUP 1985,
  $U_4(2).2$ table pp. 26–27**]**.

Consequences.

- **$\pi_{45}=1+20+24$ is consistent with, and in fact identical to, the
  known ATLAS character** for the action on cosets of $W(F_4)$
  (the tritangent-plane stabiliser, order $51840/45=1152$) **[V**, as
  above**]**. Calling it "new" should be softened to "new to this repo /
  new identification with the repo's row 13". No contradiction: degrees,
  $\|\pi_{45}\|^2=3$, $\langle\pi_{45},1\rangle=1$ all match a transitive
  action with 3 orbits on ordered pairs (§3).
- **Which 24 is row 13?** Repo rows 12 and 13 are the two sign-twist 24s
  ($\chi_{13}=\mathrm{sgn}\cdot\chi_{12}$; row 0 = sign, row 1 = trivial,
  row 3 = reflection $\chi_6$, row 2 its sign twist). At the reflection
  class $C_{16}$ (size 36, $\chi_6=4$): $\pi_{45}=15$, $\chi_{20}(\text{row }11)=10$,
  so $\chi_{24}(\text{row }13)(C_{16})=15-1-10=+4$, and row 12 gives $-4$.
  Whether ATLAS prints this one as `24a` or `24b` (and Frame: `24p`/`24n`)
  depends on the ATLAS class labelling ($2A$ etc.) vs repo $C$-labelling.
  **[U**: I did not verify the a/b identification; pin it by matching
  class sizes/orders/power maps against GAP `CharacterTable("U4(2).2")`
  or Chevie `charinfo` $\phi_{24,b}$ — a 10-minute job, recommended
  before naming it in a K item.**]** The same caveat applies to
  `15'` (row 8): candidate ATLAS `15b` from the index-36 line, **[U]**.
- **$\pi_{72}=1+6+15'+20+30$**: I found no printed line with this exact
  decomposition **[U: absence after the searches below]**. It is,
  however, forced by Frame/Carter's table plus induction from the sixer
  stabiliser $S_6$ (order 720; maximal in the derived group $U_4(2)$ at
  index 36 **[V**: CTblLib `U4(2)` page**]**, non-maximal in $W(E_6)$
  because $S_6<S_6\times2$), i.e. GAP `Ind(Frobenius/Subgroup)` territory.
  Mark as "derivable/known in principle, not located as a printed
  formula" rather than "new". The repo's own K3026/K3034 already had
  $\pi_{72}=1+\chi_6+\chi_{15'}+\chi_{20}+\chi_{30}$ before this round, so
  priority within the repo is unaffected.

### 2.2 Sixers, double sixes, tritangents as $W(E_6)$-sets

- Schläfli graph page (Brouwer, TU/e) **[V**, fetched full text:
  https://aeb.win.tue.nl/graphs/Schlaefli.html**]**: $W(E_6)$ acts
  transitively on the 72 six-cliques (sixers); a sixer stabiliser has
  orbits $1{+}20{+}30{+}20{+}1$ on sixers; "these 72 6-cliques form a root
  system of type $E_6$, where inner product $2,1,0,-1,-2$ corresponds to
  intersection size $6,3,1,0,0$" (the two disjoint orbits = antipodal
  distinguished); the antipodal quotient (double sixes, 36) is strongly
  regular $(36,20,10,12)$. Same page: 45 coplanar triples form one orbit,
  stabiliser vertex orbits $3{+}24$.
- "the double-sixes correspond to pairs of opposite roots of $E_6$"
  **[V-search excerpt**: Manivel, *Configurations of lines and models of
  Lie algebras*, arXiv:math/0507118**]**.
- Tritangent plane pairs: exactly two $W(E_6)$-orbits off the diagonal —
  for a fixed plane, 12 others meet it in a surface line (4 through each
  of its 3 lines) and 32 do not **[V-search excerpt**:
  *Cubic surfaces with a Galois invariant pair of Steiner trihedra*,
  arXiv:1006.1474, §2, Remark 2.2**]**. This matches
  $\|\pi_{45}\|^2=3$ and my computed pair counts (270 sharing a line,
  720 disjoint).
- Tritangent planes also occur as a conjugacy class of 45 involutions in
  $W(E_6)$ with centraliser $W(F_4)$ **[V-search excerpt**:
  van Geemen, arXiv:math/0101161**]** — another face of the index-45
  maximal subgroup.

### 2.3 Frobenius classes, existence over $\mathbf F_q$, numbering

- Swinnerton-Dyer 1967, *Math. Proc. Cambridge Philos. Soc.* 63, 55–71,
  DOI 10.1017/S0305004100040895 **[V]**; Manin's table (*Cubic Forms*,
  §31) with corrections in Banwait–Fite–Loughran, *Del Pezzo surfaces
  over finite fields and their Frobenius traces*, arXiv:1606.00300,
  Table 7.1 (Frame/Swinnerton-Dyer numbering, class orders, sizes,
  27-line cycle types) **[V-search excerpt]**.
- Das, *Arithmetic statistics on cubic surfaces*, arXiv:2002.11183:
  Table 1 gives, for every class (Carter/SD eigenvalue notation
  $(1^6),(1^2,4),\dots$), a polynomial in $q$ counting surfaces over
  $\mathbf F_q$ with that Frobenius class, and its vanishing locus
  **[V-search excerpt]**.
- Classification (Das; also Loughran–Trepalin line): every class occurs
  over some/excepted $\mathbf F_q$ with exceptions exactly: $C_1$ absent
  for $q=2,3,5$; $C_2,C_3$ absent for $q=2,3$; $C_4,C_5,C_9,C_{10}$ absent
  for $q=2$ (SD numbering) **[V-search excerpt**:
  arXiv:1811.06785v2, Theorem 1.1**]**. This agrees with the repo's
  `present_class_counts` ($q{=}2$:18, $3$:22, $4$:25, $5$:24) and
  `missing_classes_by_q` — a genuine cross-check of the repo class
  numbering against SD/Frame (e.g. repo $C_{18}=(1^2,4)$ has polynomial
  $(q+1)^2q(q-1)$, identical to Das's row). **[V for the matching rows I
  compared; full 25-row diff against Das Table 1 not done — U for
  completeness.]**

### 2.4 "Cycle type on sixers separates all classes" — literature status

No statement of this form was found **[U: searches for sixer/root
permutation cycle structures and class separation]**. What *is* classical:
transitivity and stabiliser orbit decompositions (§2.2), and Carter's
class representatives/eigenvalue data (§2.1). Faithfulness of the sixer
action is immediate *if* one uses sixers $\cong$ roots $W$-equivariantly
(Weyl group = its action on roots), and is in any case much weaker than
cycle-type separation (the 27-line action is faithful yet cycle types
collide). The separation statement should therefore be presented as a
new computational observation of this project (with the root explanation
of §3.5), not as a known theorem. I also found no prior "zeta function of
the sixer scheme" usage **[U]** — the finite-scheme language is standard
(§1), the application to sixers/tritangents appears to be the repo's.

---

## 3. Representation-theoretic connections

Method (computation here): characters are integral (real), so
$\langle\chi,\psi\rangle=\frac1{51840}\sum_C |C|\,\chi(C)\psi(C)$ over the
25 classes of the repo table (rows: 0 sign, 1 trivial, 3 reflection
$\chi_6$, 11 the $\chi_{20}$ of $\pi_{27}$, 8 $\chi_{15'}$, 15 $\chi_{30}$,
13 $\chi_{24}$). $\mathrm{Sym}^2/\wedge^2$ used
$\chi_{\mathrm{Sym}^2}(g)=\tfrac12(\chi(g)^2+\chi(g^2))$ etc. with
`class_power_map.json`; $\mathrm{Sym}^3/\wedge^3$ analogously with
$\chi(g^3)$. Pair/double-six/root characters were computed from one
representative per class (enumerated group, meet matrix from $e6.py$)
by counting setwise-fixed objects; decompositions by the same inner
products. All decompositions below are multiplicity-checked against
$\sum m_i d_i$ = dimension.

### 3.1 Plethysms of the small representations

Let $V_6$ = reflection (row 3), $V_6'$ = sign twist (row 2),
$\mathrm{Pic}= \mathbf 1\oplus V_6$ (7-dim).

| rep | decomposition |
|---|---|
| $\mathrm{Sym}^2 V_6$ | $1+\chi_{20}$(11) |
| $\wedge^2 V_6$ | $\chi_{15}$(6) — *not* $\chi_{15'}$(8) |
| $\wedge^3 V_6$ | $\chi_{20}$(9) — a *different* 20 |
| $\mathrm{Sym}^3 V_6$ | $\chi_6(3)+\chi_{20}(11)+\chi_{30}(15)$ |
| $\mathrm{Sym}^2 V_6'$ | $1+\chi_{20}$(11) (sign$^2=1$) |
| $\mathrm{Sym}^3 V_6'$ | $\chi_6(2)+\chi_{20}(10)+\chi_{30}(14)$ (sign twists) |
| $\mathrm{Sym}^2\mathrm{Pic}$ | $2\cdot1+\chi_6+\chi_{20}(11)$ |
| $\wedge^2\mathrm{Pic}$ | $\chi_6+\chi_{15}(6)$ |
| $\wedge^3\mathrm{Pic}$ | $\chi_{15}(6)+\chi_{20}(9)$ |
| $\chi_{20}(11)^{\otimes2}$ | $1+\chi_6+\chi_{15}(6)+\chi_{15'}(8)+2\chi_{20}(11)+\chi_{24}(13)+\chi_{30}+ \chi_{60}(17)+\chi_{64}(20)+\chi_{81}(23)$ |
| $\mathrm{Sym}^2\chi_{20}(11)$ | $1+\chi_6+\chi_{15'}(8)+2\chi_{20}(11)+\chi_{24}(13)+\chi_{60}(17)+\chi_{64}(20)$ |

So the $\pi_{45}$-constituents $20,24$ both occur in
$\mathrm{Sym}^2(\chi_{20})$ and in $\chi_{20}^{\otimes2}$, and
$\pi_{72}$ shares three constituents with $\mathrm{Sym}^3V_6$ — but no
single $\mathrm{Sym}^2/\wedge^2/\mathrm{Sym}^3$ of $V_6$, Pic or
$\pi_{27}$ *equals* $\pi_{45}$ or $\pi_{72}$ (dimensions already exclude
most: $\mathrm{Sym}^2V_6=21$, $\wedge^2\mathrm{Pic}=21$). Plethysm explains
constituent *presence*, not the permutation characters themselves.

### 3.2 Pairs of lines: Sym² vs ∧² pitfall, and the 135/216 split

For the permutation representation $\pi_{27}$,
$\mathrm{Sym}^2\pi_{27}\cong \pi_{\text{pairs}}\oplus\pi_{27}$
(diagonal $\oplus$ off-diagonal), whereas $\wedge^2\pi_{27}$ is a
*signed* permutation representation (basis $e_i\wedge e_j$ picks up
reordering signs) and is genuinely different:

- $\mathrm{Sym}^2\pi_{27}$ (378): $3\cdot1+3\chi_6+\chi_{15'}(8)+5\chi_{20}
  +\chi_{24}+\chi_{30}+\chi_{60}(17)+2\chi_{64}(20)$.
- $\pi_{\text{pairs}}=\mathrm{Sym}^2\pi_{27}-\pi_{27}$ (351):
  $2\cdot1+2\chi_6+\chi_{15'}+4\chi_{20}+\chi_{24}+\chi_{30}+\chi_{60}+2\chi_{64}$.
- $\wedge^2\pi_{27}$ (351): $2\chi_6+2\chi_{15}(6)+2\chi_{20}+2\chi_{30}
  +2\chi_{64}+\chi_{81}(23)$ — no trivial constituent at all.

Splitting pairs geometrically (computation here; 135 intersecting,
216 skew):

- $\pi_{\text{int}} = 1+\chi_6+2\chi_{20}+\chi_{24}+\chi_{64}(20)$ (135),
- $\pi_{\text{skew}} = 1+\chi_6+\chi_{15'}+2\chi_{20}+\chi_{30}+\chi_{60}(17)+\chi_{64}(20)$ (216),

summing to $\pi_{\text{pairs}}$ as required. Their cycle types on
135/216 points give 23 distinct types each, collisions
$[C_9,C_{11}]$, $[C_{10},C_{12}]$ (computation here) — a useful follow-up
datum (§5).

### 3.3 Incidence / induction explanation (the exact one)

Permutation characters are induced trivial characters:
$\pi_S=\mathrm{Ind}_{\mathrm{Stab}(s)}^W\mathbf 1$. Geometry gives
equivariant maps and hence subrepresentations:

- Plane $\leftarrow$ intersecting pair is 3-to-1 (each tritangent
  contains 3 intersecting pairs; $135/3=45$). Pullback embeds
  $\pi_{45}\hookrightarrow\pi_{\text{int}}$ with complement
  $\pi_{\text{int}}-\pi_{45}=\chi_6+\chi_{20}+\chi_{64}$ (dim 90).
- Sixers $\leftrightarrow$ skew pairs: each sixer contains 15 skew pairs,
  each skew pair lies in 5 sixers ($72\cdot15/216$). All
  $\pi_{72}$-constituents occur in $\pi_{\text{skew}}$;
  $\pi_{\text{skew}}-\pi_{72}=\chi_{20}+\chi_{60}(17)+\chi_{64}(20)$
  (dim 144).
- Line–plane incidence (each line in 5 planes, each plane has 3 lines):
  $\langle\pi_{45},\pi_{27}\rangle=2$ (common $1+\chi_{20}$) = 2 flag
  orbits (incident / not). Similarly
  $\langle\pi_{72},\pi_{27}\rangle=3$, $\langle\pi_{72},\pi_{45}\rangle=2$.
- Norms = orbits on ordered pairs: $\|\pi_{27}\|^2=3$ (equal/meet/skew),
  $\|\pi_{45}\|^2=3$ (equal/share a line/disjoint; counts 270/720 above),
  $\|\pi_{72}\|^2=5$ (equal; $\cap$-size 3, 1, 0-generic, 0-partner —
  per sixer $1+20+30+20+1$, exactly the Schläfli stabiliser orbits
  **[V**, §2.2**]**; computation here: sixer-pair intersection sizes
  3:720, 1:1080, 0:756, the 756 splitting as 720 generic + 36 partner
  pairs).

### 3.4 Double sixes and the symmetric/antisymmetric split

Partner sixers: $A\mapsto A'$ (the unique disjoint sixer meeting each
line of $A$ in exactly 5 lines / skew to exactly one) — computation here:
disjoint sixer pairs have cross-meet profile $(5^6)$ for exactly 36
pairs, $(2,2,2,5,5,5)$ for 720. The 36 double sixes give (computation here)

- $\pi_{36}=1+\chi_{15'}(8)+\chi_{20}(11)$ — matching the ATLAS index-36
  line of §2.1 **[V-search]**,
- 24 distinct cycle types, sole collision $[C_5,C_{18}]$.

The partner involution is $W$-equivariant, so
$\mathbf C^{72}=\mathbf C^{36}_{\mathrm{sym}}\oplus\mathbf C^{36}_{\mathrm{anti}}$
with $\mathbf C^{36}_{\mathrm{sym}}\cong\pi_{36}$ (pullback from double
sixes) and character $\pi_{72}-\pi_{36}=\chi_6+\chi_{30}$ (computation
here, from the two decompositions). This is the cleanest
representation-theoretic derivation of $\pi_{72}$'s shape.

### 3.5 Roots: why the sixer cycle type sees more

Computation here: acting with class representatives on the 72 roots of
$e6.py$ (the linear map on $\mathrm{NS}\otimes\mathbf Q$ is recovered
from the line permutation; roots are permuted exactly) gives
**cycle type on roots = cycle type on sixers for all 25 classes**, and
$\pm$root-pair cycle types = double-six cycle types (24 distinct,
collision $[C_5,C_{18}]$). Combined with the literature identification
sixers $\cong$ roots (§2.2), separation on sixers *is* separation on
roots.

Conceptually: $\pi_{\text{roots}}(g^n)=\#\{\alpha: g^n\alpha=\alpha\}$
counts roots in the fixed subspace of $g^n$, i.e. it reads off the
eigenvalue-1 multiplicities of all powers — close to the cyclotomic
profile of $\chi_C=\det(x-g\mid E_6)$, which *does* separate the 25
classes (K3054; Carter). By contrast the 27-line cycle type is the cycle
structure on minuscule weights, which loses information
($C_{10},C_{12},C_{23}$ share it but have distinct $\chi_C$).
Caveat: this is an explanation of the mechanism, not a proof that root
cycle types must separate in general — in other Weyl types reflection
character polynomials already collide (Carter's Lemma 27
counterexamples, e.g. $E_8$; repo log K3061), so $E_6$-separation is
partly special to $E_6$ and rests on the finite computation.

Power profiles (computation here from the cycle types;
$\pi_S(g^n)$, $n=1..\mathrm{ord}$) for the colliding classes:

| classes | profile$_{27}$ | profile$_{72}$ | profile$_{45}$ |
|---|---|---|---|
| $C_{10}$ | 0,0,3,0,0,27 | 0,6,0,6,0,72 | 1,3,13,3,1,45 |
| $C_{12}$ | 0,0,3,0,0,27 | 0,0,0,0,0,72 | 1,9,13,9,1,45 |
| $C_{23}$ | 0,0,3,0,0,27 | 2,6,2,6,2,72 | 1,3,7,3,1,45 |
| $C_{11}$ / $C_9$ | 0,0,27 (both) | 0,0,72 / 6,6,72 | 9,9,45 / 3,3,45 |
| $C_{17}$ / $C_3$ | 3,27 (both) | 2,72 / 0,72 | 7,45 / 13,45 |
| $C_{19}$ / $C_5$ | 1,7,1,27 (both) | 0,12,0,72 / 2,12,2,72 | 3,5,3,45 / 1,5,1,45 |
| $C_{18}$ / $C_{19}$ | 5,7,5,27 / 1,7,1,27 | 4,12,4,72 / 0,12,0,72 | **3,5,3,45 (both)** |

Note the fixed-count-only ($n=1$) distinct counts are 9 (27-line), 12
(45), 7 (72) **[computation here]** — the sixer zeta wins on *powers*,
not on degree size. The $C_{18}/C_{19}$ 45-collision is then unsurprising:
both have order 4, $g^2\in C_2$ for both, and $g^3\sim g$ within each
class, so their 45-profiles coincide identically; the schemes are
genuinely $\mathbf F_q$-isomorphic although the classes (even the
27-types and the $\chi_C=\Phi_1^3\Phi_2\Phi_4$ vs $\Phi_1\Phi_2^3\Phi_4$)
differ. Collisions of the three zetas cross-cut, which is why every
pair separates all 25.

---

## 4. Critique of the claims, script and data

I verified the headline numbers directly from
`output/scheme_zeta_functions.json`: distinct types 20/25/24;
27-collisions $[C_{10},C_{12},C_{23}],[C_{11},C_9],[C_{17},C_3],[C_{19},C_5]$;
45-collision $[C_{18},C_{19}]$ with type $4^{10}2\,1^3$ (both);
decompositions as in the brief; 132 (class,$n$) extension checks.
Issues, in decreasing order of importance:

### 4.1 Sign error in the cyclotomic rewriting (minor, real)

Script docstring and output `formula` claim
$\prod_m(1-T^m)^{-c_m}=\prod_d\Phi_d(T)^{-e_d}$,
$e_d=\sum_{d\mid m}c_m$. With standard $\Phi_1=T-1$,
$\prod_{d\mid m}\Phi_d=T^m-1=-(1-T^m)$, so the right side equals
$(-1)^{\sum_m c_m}Z_{S,C}(T)$. The sign is $-1$ whenever the number of
orbits is odd — for the line scheme that is *all 25 classes* (computation
here), for sixers 10 classes, tritangents 15. The stored exponents $e_d$
are correct; fix the stated equality (or define $\tilde\Phi_1=1-T$).

### 4.2 What "all 25 classes" means over a given $\mathbf F_q$

The injectivity $C\mapsto Z_{72,C}$ is a statement about the 25 abstract
classes. Over a fixed $\mathbf F_q$ only $\mathrm{present}(q)$ classes
occur (18/22/25/24 for $q=2/3/4/5$; §2.3). Restricted distinct counts
(computation here):

| $q$ | present | 27-line | 72-sixer | 45-tritangent |
|---|---|---|---|---|
| 2 | 18 | 17 (coll. $C_{12},C_{23}$) | 18 | 17 ($C_{18},C_{19}$) |
| 3 | 22 | 18 | 22 | 21 |
| 5 | 24 | 19 | 24 | 23 |

Soften headlines to: "the map from abstract $W(E_6)$-classes to sixer
cycle types is injective" and separately note the present-restricted
versions. Also: $Z_{72}$ determines the class, hence the surface zeta /
$\chi_C$, but not the $\mathbf F_q$-isomorphism class of the surface
(many surfaces share a class) — same limitation as K3055, worth one
sentence wherever the result is quoted.

### 4.3 Class identification and power maps in the script are load-bearing

- Rows are matched to labels $C_1..C_{25}$ by the key
  (`cycle_type_27`, `trace`) from `field_spectrum.json`. That this key
  separates the 25 *conjugacy* classes (and that the 51840 enumerated
  permutations with given key form one class of the stated size) is
  verified by the script's own size/uniqueness asserts, but the
  identification of those fibres with conjugacy classes, and the
  $C$-numbering with SD/Frame, is imported from earlier repo work
  (K3036 etc.). Fine — but say so. The script also uses the sorted
  $C$-labels as character-table column order without asserting equality
  with `w_e6_character_table.json["labels"]` (they do agree —
  computation here). Add the assert.
- Extension checks use `power_by_div[gcd(n,ord)]`: coprime powers are
  declared conjugate to $g$, $M_{12}$ is hard-coded identity, and
  $M_8,M_9,M_{10}$ are compositions. Correct on the domain
  $1\le n\le\mathrm{ord}$ (stored power maps for 2,3,4,5,6; $M_9$ used
  only for order-9 elements where $g^{18}=g^9$, etc. — computation here),
  and the coprime-power step is justified in $E_6$ by distinctness of
  reflection charpolys (K3054: $g^n$, $\gcd(n,\mathrm{ord})=1$, has the
  same $\chi_C$) — but none of this justification is in the script.
  Cleaner: compute $\mathrm{class}(g^n)$ from an explicit representative
  permutation for every (class,$n$), no gcd shortcut. As written, the
  132-check validates formula + power-map consistency jointly, not each
  independently.

### 4.4 Independence of the checks

- Fixed counts: `sixer_fixed_counts.py` / `tritangent_fixed_counts.py`
  share `e6.py` (lines, meet matrix, $h$) and the very definitions
  `sixers()` / `tritangent_planes()` imported by the zeta script.
  Agreement therefore checks the new mask-action code
  (`perm_mask`/`orbit_type`) against the older setwise-fixing code —
  a real regression test — but a common-mode error in the *definitions*
  (e.g. wrong meet convention) would pass both. Mitigations already
  present: counts 72/45 asserted; $\sum_g\#\mathrm{fix}=51840$ in the
  older scripts. Missing: a definition-level check in odd
  characteristic (§4.5, §5.2).
- Character decomposition: given an orthonormal table and class-function
  inputs, integrality + reconstruction is largely forced; the real
  content is (a) constancy of $\pi_{72},\pi_{45}$ on classes (genuinely
  enumerated: one cycle type per (27-type, trace) fibre, sizes match)
  and (b) non-negativity/integrality of multiplicities. The
  decomposition inherits any error in the repo character table; K3036's
  table should be diffed once against GAP `U4(2).2` / Frame (degrees
  already match §2.1, row *names* not yet).
- Extension point counts are a combinatorial theorem given cycle type +
  power classes (§1.1); they are not independent geometric evidence for
  odd $q$ — the repo log already flags direct odd-$q$ counting as open.

### 4.5 Characteristic and the number 360

No hypothesis like $q\nmid360$ is needed or correct for the finite-scheme
formulas: cycle lengths divide $\mathrm{ord}(g)\mid12$ (orders occurring
are $1,2,3,4,5,6,8,9,10,12$; $\mathrm{lcm}=360$ is the surface-zeta
cyclotomic lcm from the previous round, incidental here).
Characteristic enters only through (i) geometry: "27 lines / 45
tritangents / Pic $=W(E_6)$-lattice" over $\bar{\mathbf F}_q$ should be
quoted in divisor-class language in characteristic 2–3 (plane-section
and Eckardt language degenerates; e.g. tritangent lines concurring) —
the underlying counts are characteristic-free in the literature
**[V**: e.g. Mustapha's lectures assume arbitrary characteristic for
the 27-lines theorem: https://websites.umich.edu/~mmustata/lecture2_rationality.pdf**]**;
(ii) existence of classes (§4.2), which is where $q=2,3,5$ actually bite.
The script itself is characteristic-free group theory; its geometric
reading for a given $X/\mathbf F_q$ inherits (i)–(ii).

### 4.6 Minor script robustness

Stored JSONs are reloaded inside the per-class loop (perf only);
the size-mismatch branch records but does not `continue` (final
`assert all(checks)` catches it, since `no_mismatch_in_cycle_types`
would be false); `orbit_type` does not assert the action is bijective
(a KeyError from `six_index` would surface most errors anyway).
None affects the output.

---

## 5. Follow-up ideas (ranked)

Feasibility/novelty scored /5. Items 1 and 4 already have preliminary
numbers from §3 (computation here), so they are cheap to finish.

1. **Double-six scheme (36) as a fourth finite scheme; combine and count.**
   Feasibility 5, novelty 3. Add $\mathcal D_X$ (36 double sixes) to the
   repo table: $\pi_{36}=1+\chi_{15'}+\chi_{20}$, 24 cycle types, sole
   collision $[C_5,C_{18}]$ (computation here; matches ATLAS index-36
   **[V-search]**, §2.1). Since $\pi_{45}$ separates $C_5/C_{18}$ and
   $\pi_{36}$ separates $C_{18}/C_{19}$, the pair $(36,45)$ alone
   separates all 25 — a second "pair separates" example with a smaller
   scheme, and the $36\leftrightarrow\pm$root-pair case of §3.5.
   Then do arithmetic statistics: using Das/repo class polynomials
   $P_C(q)$, compute distributions/moments of
   $\#\mathcal D(\mathbf F_q)$, $\#\mathcal S(\mathbf F_q)$,
   $\#\mathcal T(\mathbf F_q)$ over surfaces (weighted by forms) for
   $q=2,3,4,5,7$, including correlations with line counts. Pure
   character theory + existing polynomials; no new enumeration.

2. **Direct odd-characteristic geometric verification.** Feasibility 4,
   novelty 4. Close the repo's known gap (direct counts so far only in
   characteristic 2): take explicit smooth cubics over
   $\mathbf F_3,\mathbf F_5,\mathbf F_7$ (e.g. via blow-up of
   $\mathbf P^2$ in 6 rational points, or random forms + a line-finder),
   compute lines/sixers/tritangents *geometrically over
   $\bar{\mathbf F}_q$* (Grassmannian equations, resp. divisor classes
   in the blow-up model — independent of `e6.py` coordinates), and check
   Galois orbit types against the predicted $Z_{S,C}$. Include a
   characteristic-2/3 surface explicitly to test the
   plane-section vs divisor-sum definition of tritangents (§1.2, §4.5).

3. **Roots across Weyl types: is sixer/root separation $E_6$-special?**
   Feasibility 4, novelty 5. Make the sixers$\cong$roots identification
   constructive (Schläfli graph isomorphism, §2.2) and prove/quote
   cycle-type equality in general; then test root-action cycle-type
   separation for $W(D_5)$ (16 lines on degree-4 del Pezzo) and
   $W(E_7),W(E_8)$, where reflection charpolys collide (Carter Lemma 27).
   Either outcome is informative: separation surviving charpoly
   collisions would point to a finer invariant (root-subsystem data in
   fixed subspaces, §3.5); failure would delimit the $E_6$ phenomenon.

4. **Incidence/flag schemes.** Feasibility 5, novelty 2–3. Finite schemes
   for intersecting pairs (135), skew pairs (216) — preliminary:
   $\pi_{135},\pi_{216}$ in §3.2, 23 distinct cycle types each with
   collisions $[C_9,C_{11}],[C_{10},C_{12}]$ (computation here);
   line⊂plane flags (135), plane–sixer incidences. Cheap extensions of
   the same enumeration; mainly useful as a separation-power census
   across all natural $W(E_6)$-sets (27, 36, 45, 72, 135, 216, roots 72),
   and for product identities among the zetas (e.g. pullback relations
   §3.3 give divisibility relations between the corresponding zeta
   functions — worth stating precisely).

---

## References (short)

- Wan, *Lectures on zeta functions over finite fields*, arXiv:0711.3651. **[V]**
- Poonen, *Sieve methods for varieties over finite fields and arithmetic
  schemes*, https://math.mit.edu/~poonen/papers/sieve.pdf. **[V]**
- Frame, *Ann. Mat. Pura Appl.* 32 (1951), groups of 27 lines/28 bitangents. **[V via Carter/Chevie citations]**
- Carter, *Conjugacy classes in the Weyl group*, Compositio Math. 25 (1972). **[V]** https://www.numdam.org/item/CM_1972__25_1_1_0/
- Conway–Parker–Wilson–Norton, *ATLAS of Finite Groups*, OUP 1985 ($U_4(2).2$, pp. 26–27). **[V-search excerpt]**
- GAP CTblLib `U4(2).2` / `U4(2)` info pages. **[V, fetched]** https://www.math.rwth-aachen.de/homes/Thomas.Breuer/ctbllib/ctbltoc/data/U4(2).2.html
- ATLAS online, U4(2). https://brauer.maths.qmul.ac.uk/Atlas/clas/U42/ **[V, fetched]**
- Chevie.jl `Chars` documentation (Frame labels, $\phi_{d,b}$). **[V, fetched]** https://jmichel7.github.io/Chevie.jl/stable/chars/
- Brouwer, Schläfli graph page. **[V, fetched]** https://aeb.win.tue.nl/graphs/Schlaefli.html
- Manivel, arXiv:math/0507118. **[V-search excerpt]**
- *Cubic surfaces with a Galois invariant pair of Steiner trihedra*, arXiv:1006.1474. **[V-search excerpt]**
- Swinnerton-Dyer, *Math. Proc. Cambridge Philos. Soc.* 63 (1967) 55–71, DOI 10.1017/S0305004100040895. **[V]**
- Banwait–Fite–Loughran, arXiv:1606.00300 (corrected SD/Manin table). **[V-search excerpt]**
- Das, arXiv:2002.11183 (class polynomials, Table 1). **[V-search excerpt]**
- Classification/existence exceptions, arXiv:1811.06785v2 Thm 1.1. **[V-search excerpt]**
- Mustapha, cubic hypersurfaces lectures (arbitrary characteristic). **[V-search excerpt]** https://websites.umich.edu/~mmustata/lecture2_rationality.pdf

*End of review. No repo files were modified; all scratch work was under
`C:\Users\yuubi\zeta_round2\`.*
