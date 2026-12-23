# Cubic-surface zeta functions — theory, literature, critique

Model: muse-ember-1.1-free, via opencode CLI

Scope and flags. I had web access for this brief and used arXiv/publisher-indexed
pages and full-text excerpts (checked 2026-12-23). Items marked **[verified]**
were checked against such a page or indexed full text; **[unverified]** means
I did not inspect the original (often paywalled) source and the statement rests
on citing papers or memory. Local computations were read-only re-derivations
from `output/w_e6_character_table.json`, `output/class_power_map.json`, and
`output/field_spectrum.json` (Newton identities; details in §3). Local class
labels `C1,…,C25` are the Swinnerton–Dyer numbering `c1,…,c25` used by
Rybakov–Trepalin and Trepalin (checked class-by-class against the eigenvalue
table in §3).

## 1. Zeta formula and functional equation

Let $X/\mathbf F_q$ be smooth cubic, $\bar X=X\otimes\bar{\mathbf F}_q$,
$\ell\ne \operatorname{char}\mathbf F_q$. Write $g$ for the action of a
generator of $\operatorname{Gal}(\bar{\mathbf F}_q/\mathbf F_q)$ on
$\operatorname{Pic}(\bar X)$ (arithmetic vs geometric Frobenius replaces $g$
by $g^{-1}$; this does not affect its conjugacy class here, §4).
Over $\bar{\mathbf F}_q$, $X$ is the blow-up of $\mathbf P^2$ in six points in
general position, so $\rho(\bar X)=7=b_2$, $b_1=b_3=0$, and the cycle map gives
$\operatorname{Pic}(\bar X)\otimes\mathbf Q_\ell \xrightarrow{\;\sim\;}
H^2_{\mathrm{\acute et}}(\bar X,\mathbf Q_\ell(1))$.

**Lefschetz trace formula.** With $N_n=\#X(\mathbf F_{q^n})$,
$$
N_n=\sum_i(-1)^i\operatorname{Tr}\big(F^n\mid H^i(\bar X,\mathbf Q_\ell)\big)
=1+q^{2n}+q^n\,t_n,\qquad
t_n=\operatorname{Tr}\big(g^n\mid\operatorname{Pic}(\bar X)\otimes\mathbf Q\big),
$$
since $F$ acts as $1$ on $H^0$, as $q^2$ on $H^4$, and as $q\,g$ on $H^2$
(the factor $q$ is the Tate twist in $H^2(1)\cong\operatorname{Pic}\otimes\mathbf Q_\ell$).
Hence, using $\exp\big(\sum_n \operatorname{Tr}(B^n)T^n/n\big)=\det(1-TB)^{-1}$,
$$
Z_X(T)=\exp\Big(\sum_{n\ge1}N_nT^n/n\Big)
=\frac{1}{(1-T)(1-q^2T)\,P(T)},\qquad
P(T):=\det\big(1-qTg\mid\operatorname{Pic}(\bar X)\big).
$$

**Decomposition at $K$.** $K^2=3\ne0$ and $gK=K$ (the canonical class is defined
over $\mathbf F_q$), so over $\mathbf Q$,
$\operatorname{Pic}=\mathbf Q K\;\oplus\;E_6$, $E_6=K^\perp$ (negative-definite
$E_6$ root lattice), and $g=1\oplus g|_{E_6}$ with $g|_{E_6}$ in the reflection
representation of $W(E_6)$. Therefore, with
$L_C(u)=(1-u)\det(1-ug|_{E_6})$ for $C=\mathrm{class}(g)$,
$$
\boxed{\;P(T)=L_C(qT),\qquad
Z_X(T)=\frac{1}{(1-T)(1-q^2T)L_C(qT)}\;}
$$
and $\#X(\mathbf F_q)=q^2+1+q\,t(C)$, $t(C)=1+\chi_6(C)$,
$\chi_6$ = reflection character. This is the formula in Manin IV.5 and in
Rybakov–Trepalin eq. (1.1) **[verified]**.

**Functional equation (exact sign).** Let eigenvalues of $g$ on
$\operatorname{Pic}$ be $\lambda_1,\dots,\lambda_7$ (one is $1$; the rest are
the $E_6$ eigenvalues), all roots of unity. They are closed under inversion
(real matrix, modulus $1$: inverse = complex conjugate, multiplicities match).
Put $\varepsilon=\det(g)=\det(g|_{E_6})\in\{\pm1\}$. Then
$$
P\!\left(\tfrac{1}{q^2T}\right)
=\prod_j\Big(1-\frac{\lambda_j}{qT}\Big)
=(qT)^{-7}(-\varepsilon)\prod_j\big(1-qT\lambda_j^{-1}\big)
=-\varepsilon\,(qT)^{-7}P(T),
$$
i.e.
$$
\boxed{\;P(T)=-\varepsilon\,(qT)^7\,P\!\left(\tfrac{1}{q^2T}\right)
=\big(-q^7\det g\big)T^7P\!\left(\tfrac{1}{q^2T}\right),\qquad
L_C(u)=-\varepsilon\,u^7L_C(1/u).\;}
$$
The sign in the brief's guess is correct. For the full zeta function the same
computation on the factors $(1-T)$, $(1-q^2T)$ gives
$$
\boxed{\;Z_X\!\left(\tfrac{1}{q^2T}\right)=-\varepsilon\,q^{9}T^{9}Z_X(T)\;}
\qquad\Longleftrightarrow\qquad
Z_X(T)=-\varepsilon\,q^{-9}T^{-9}Z_X\!\left(\tfrac{1}{q^2T}\right).
$$
(Power $9=(0\cdot b_0+2b_2+4b_4)/2$; sign $(-1)^{\sum b_i}=-1$ times
$\varepsilon^{-1}=\varepsilon$.) I verified both identities numerically for all
25 profiles of §3 ($q=5$, $T=0.37$). Here $\varepsilon=(-1)^{m_2}$, where
$m_2$ is the multiplicity of $\Phi_2$ in the $E_6$ characteristic polynomial
(each $\Phi_n$, $n>2$, block has eigenvalue product $1$), and equals the sign
character value: $+1$ on $C_1,\dots,C_{15}$, $-1$ on $C_{16},\dots,C_{25}$
in the local numbering.

**Roots of unity ⇔ Frobenius eigenvalues.** $L_C$'s roots are $1$ and
$\lambda_j^{-1}$ ($E_6$ part); Frobenius eigenvalues on $H^2$ are $q\lambda_j$.
So "all roots of $L_C$ are roots of unity" is *exactly* "Frobenius acts on
$H^2$ as $q$ times a finite-order operator". It holds for cubic surfaces
because the Galois action on $\operatorname{Pic}(\bar X)$ factors through the
finite group $W(E_6)$ (all lines, hence all of $\operatorname{Pic}$, are
defined over a finite extension). This is standard and is the reflection
representation having finite order elements.

**Terminology — be careful.** The *geometric* Picard number
$\bar\rho=\operatorname{rank}\operatorname{Pic}(\bar X)=7=b_2$ is maximal for
*every* smooth cubic surface over an algebraically closed field; it is not a
special property of the $\mathbf F_q$-form. The quantity that varies is
$\rho(X)=\operatorname{rank}\operatorname{Pic}(\bar X)^{g}
=1+\dim E_6^{\,g}=1+m_1$ ($m_1$ = eigenvalue-$1$ multiplicity on $E_6$),
ranging over $1,\dots,7$; $\rho(X)=7$ iff $C=C_1$ (split, all 27 lines over
$\mathbf F_q$). Calling $X$ "supersingular" without qualification invites
confusion with the Shioda/Artin notion for K3-type surfaces
($\rho=b_2$ for the surface *over the given field*, all crystalline slopes
equal), whose analogue here would be $\rho(X)=7$, i.e. only $C_1$. I found no
evidence of a standard "supersingular cubic surface" usage meaning
"$\bar\rho=b_2$" **[unverified as a negative claim]**. Defensible wording:
*"geometrically rational, $\bar\rho=b_2$ (automatic), all of $H^2$ algebraic;
Frobenius acts on $\mathrm{NS}(\bar X)\otimes\mathbf Q$ through the finite
quotient $W(E_6)$, hence its $H^2$-eigenvalues are $q$ times roots of unity."*
After base change of degree $\operatorname{ord}(g)$, the surface becomes split
($\rho=7$ over the extension).

## 2. Literature findings

**Swinnerton–Dyer (1967).** H. P. F. Swinnerton-Dyer, "The zeta function of a
cubic surface over a finite field", *Mathematical Proceedings of the Cambridge
Philosophical Society* **63** (1967), **55–71** (not 55–64),
DOI `10.1017/S0305004100040895` **[verified: Cambridge/Crossref-indexed pages]**.
The abstract states the aim of an explicit formula for
$Z_X$ for an arbitrary non-singular cubic surface over a finite field. I did
not inspect the original PDF **[unverified from the original]**; from citing
papers: Manin and Swinnerton–Dyer "classified possible actions of Frobenius on
$\operatorname{Pic}(\bar X)$ preserving the intersection form" but "did not
figure out if a given action comes from an actual cubic surface" over a
*prescribed* $\mathbf F_q$ (Rybakov–Trepalin, §1) **[verified]**. So the 1967
paper (with Manin's book) gives the a-priori list of 25 eigenvalue types /
Frobenius actions; *realizability over a given finite field* is a later,
separate problem (below). The clean 25-row table in modern form is the
Swinnerton–Dyer/Manin/Carter table as reproduced and corrected by later
authors (Rybakov–Trepalin Appendix A states its table is based on
[SD67], [Man74], [Car72]) **[verified]**.

**Manin, *Cubic Forms*.** Yu. I. Manin, *Cubic forms: algebra, geometry,
arithmetic*, North-Holland Mathematical Library 4 (1974; 2nd ed. Elsevier
1986). IV.5 gives the zeta formula above; IV.9 lists the minimal cubic
surfaces (five zeta types, below); the expanded Swinnerton–Dyer table is in
Manin §31 of the 1986 edition, per Loughran–Trepalin **[verified via citing
papers; book not inspected]**. Both Manin's and Swinnerton-Dyer's tables
needed corrections: Banwait–Fité–Loughran advertise "a corrected version of
Manin's and Swinnerton-Dyer's tables" and Loughran–Trepalin note "Manin's
table contains some mistakes; a corrected version can be found in [BFL16]"
**[verified]**. (Which entries — **[unverified]** without the book; strike
any K-item claim naming specific wrong entries until checked in BFL Table 7.1.)

**The count: 25 a priori, 5 minimal, realizability over given $q$ restricted.**
- There are 25 conjugacy classes in $W(E_6)$, hence at most 25 normalized
  polynomials $L_C$; §3 shows they are pairwise distinct, so 25 a-priori zeta
  functions (for fixed $q$). **25, not fewer** — but see realizability.
- Exactly **5** correspond to *minimal* $\mathbf F_q$-surfaces (Manin IV.9;
  Rybakov–Trepalin Prop. 2.8): $c_{10},c_{11},c_{12},c_{13},c_{14}$, precisely
  the classes with $\rho(\bar X)^\Gamma=1$ in Trepalin's table **[verified]**.
  E.g. $P_{14}(t)=(1-qt)(1+q^3t^3+q^6t^6)$ in their normalization $P(t)=L(qT)$.
- Realizability over a *given* $\mathbf F_q$ was completed by
  Loughran–Trepalin (below): all classes occur except
  $C_1$ over $\mathbf F_2,\mathbf F_3,\mathbf F_5$;
  $C_2,C_3$ over $\mathbf F_2,\mathbf F_3$;
  $C_4,C_5,C_9,C_{10}$ over $\mathbf F_2$ **[verified: arXiv HTML Thm 1.1]**.
  This matches the local `field_spectrum.json` ($P_C(q)>0$ criterion; present
  counts 18, 22, 25, 24 at $q=2,3,4,5$).

**Key modern sources [verified].**
- B. Banwait, F. Fité, D. Loughran, "Del Pezzo surfaces over finite fields and
  their Frobenius traces", *Math. Proc. Cambridge Philos. Soc.* **167** (2019)
  35–60, DOI `10.1017/S0305004118000166`, arXiv:1606.00300.
  Answers Serre's trace question: $a(X)\in\{-2,-1,0,1,2,3,4,5,7\}$; $-2,5$
  occur for all $q$ (Swinnerton-Dyer), $7$ iff $q\ne2,3,5$; corrected tables.
- S. Rybakov, A. Trepalin, "Minimal cubic surfaces over finite fields",
  arXiv:1611.02475 (journal DOI `10.1070/SM8880` per arXiv record).
  Formula (1.1), 25 cyclic-subgroup classes, 5 minimal types, Appendix
  eigenvalue table (SD/Manin/Carter).
- A. Trepalin, "Del Pezzo surfaces over finite fields", *Finite Fields Appl.*
  **68** (2020) 101741, DOI `10.1016/j.ffa.2020.101741`, arXiv:1803.07421.
  "Type" (conjugacy class of Galois image $\Gamma$) determines $Z_X$;
  Table 3 lists all 25 classes with Carter graph, order, and $E_6$
  eigenvalues (used for the cross-check in §3).
- D. Loughran, A. Trepalin, "Inverse Galois problem for del Pezzo surfaces
  over finite fields", *Math. Res. Lett.* **27**(3) (2020) 845–853,
  DOI `10.4310/MRL.2020.v27.n3.a11`, arXiv:1811.06785. Complete solution for
  degrees 2 and 3; exceptions above.
- R. Das, "Arithmetic statistics on cubic surfaces", *Res. Math. Sci.* **7**
  (2020), DOI `10.1007/s40687-020-00220-9`, arXiv:2002.11183. Counts of
  surfaces per $W(E_6)$ class (after Bergvall–Gounelas), Table 1 polynomials
  $P_C(q)$ as in the local `field_spectrum.json`, and a reproduced $W(E_6)$
  character table (Table 7).

## 3. Cross-checks against known $W(E_6)$ data

**Local re-derivation (this brief, read-only).** In
`w_e6_character_table.json` the reflection character is the degree-6 row with
$\chi(C)=\mathrm{trace}(C)-1$ for all $C$ — the **fourth** row (index 3), *not*
the third row: the third row is its sign twist (row2 $=$ row1 $\times$ sign row
in 1-based terms; verified entrywise). This identification is forced by $C_{16}$:
a reflection has $E_6$-trace $4$ (eigenvalues $1^5,-1$), matching
$t(C_{16})-1=5-1$, whereas the sign twist gives $-4$. Using power traces
$p_k=\chi_6(\mathrm{class}(g^k))$, $k=1,\dots,6$, from `class_power_map.json`,
Newton's identities give the characteristic polynomial
$\chi_C(x)=\det(x-g|_{E_6})$; I factored each over $\mathbf Z$ into cyclotomic
polynomials (trial division by $\Phi_n$, $n\le36$; remainder $1$ in all cases).
Power traces agree with `field_spectrum.json` (`trace` of $\mathrm{class}(g^k)$),
$\det(g|_{E_6})$ ($=$ product of eigenvalues $=e_6$) agrees with the sign row,
and $\operatorname{lcm}\{n:m_n>0\}=\operatorname{ord}(g)$ for all 25.
Result (**25 pairwise distinct profiles**; $\varepsilon=\det g$):

| $C$ | ord | $\varepsilon$ | $\chi_C=\prod\Phi_n^{m_n}$ on $E_6$ | $C$ | ord | $\varepsilon$ | $\chi_C$ |
|---|---|---|---|---|---|---|---|
| C1 | 1 | + | $\Phi_1^6$ | C14 | 9 | + | $\Phi_9$ |
| C2 | 2 | + | $\Phi_1^4\Phi_2^2$ | C15 | 5 | + | $\Phi_1^2\Phi_5$ |
| C3 | 2 | + | $\Phi_1^2\Phi_2^4$ | C16 | 2 | − | $\Phi_1^5\Phi_2$ |
| C4 | 4 | + | $\Phi_1^2\Phi_4^2$ | C17 | 2 | − | $\Phi_1^3\Phi_2^3$ |
| C5 | 4 | + | $\Phi_1^2\Phi_2^2\Phi_4$ | C18 | 4 | − | $\Phi_1^3\Phi_2\Phi_4$ |
| C6 | 3 | + | $\Phi_1^4\Phi_3$ | C19 | 4 | − | $\Phi_1\Phi_2^3\Phi_4$ |
| C7 | 6 | + | $\Phi_1^2\Phi_2^2\Phi_6$ | C20 | 8 | − | $\Phi_1\Phi_2\Phi_8$ |
| C8 | 6 | + | $\Phi_1^2\Phi_2^2\Phi_3$ | C21 | 6 | − | $\Phi_1^3\Phi_2\Phi_3$ |
| C9 | 3 | + | $\Phi_1^2\Phi_3^2$ | C22 | 6 | − | $\Phi_1\Phi_2\Phi_3^2$ |
| C10 | 6 | + | $\Phi_2^2\Phi_3\Phi_6$ | C23 | 6 | − | $\Phi_1\Phi_2\Phi_3\Phi_6$ |
| C11 | 3 | + | $\Phi_3^3$ | C24 | 12 | − | $\Phi_1\Phi_2\Phi_4\Phi_6$ |
| C12 | 6 | + | $\Phi_3\Phi_6^2$ | C25 | 10 | − | $\Phi_1\Phi_2\Phi_5$ |
| C13 | 12 | + | $\Phi_3\Phi_{12}$ | | | | |

(There is no $\Phi_7$ or $\Phi_{11}$ block: element orders in $W(E_6)$ are
$1,2,3,4,5,6,8,9,10,12$; $\operatorname{lcm}=360$.) On $\operatorname{Pic}$ add
one $\Phi_1$ (the $K$ direction). In $u$-variable,
$L_C(u)=(1-u)^{m_1+1}\prod_{n>1}\Phi_n(u)^{m_n}$ (for $n>1$, $\Phi_n$ is
palindromic and $\prod_{\zeta}(1-\zeta u)=\Phi_n(u)$).

**Literature match.** Every row above matches the eigenvalue multiset for
$c_i$ in Trepalin's Table 3 (based on SD67/Man74/Carter72) **[verified]**.
Independently, Niblo–Plymen–Wright, "Centralisers, complex reflection groups
and actions in the Weyl group $E_6$", *J. Homotopy Relat. Struct.* **18**
(2023) 219–264, DOI `10.1007/s40062-023-00326-1`, arXiv:2205.08230, list
representatives in the standard 6-dimensional representation and state their
eigenvalues are distinct, "confirming … the conjugacy classes are characterised
by their eigenvalues" **[verified]**. So "the 25 classes of $W(E_6)$ are
separated by the reflection-representation characteristic polynomial" is a
known finite fact for $E_6$, with three independent routes: SD/Manin table,
Trepalin Table 3, Niblo–Plymen–Wright. Character-table cross-checks also exist
in Frame (1951, classes and representations of the 27-line group, cited in
Das) **[verified via Das]**, Zhang–Wang–Cheng–Yang, arXiv:0804.1983
(GAP-computed centralizer character tables incl. $W(E_6)$; row ordering
differs) **[verified: arXiv record]**, and Das Table 7 **[verified]**. I did
not run GAP/CTblLib or inspect the ATLAS book page: any claim like
`CharacterTable("W(E6)")` in GAP is **[unverified]** here.

**Not a general Weyl-group theorem.** Carter (1972, *Compositio* **25**(1),
1–59) proved the characteristic polynomial is determined by the admissible
(Carter) diagram (Theorem B) **[verified via Numdam]**; but a Carter diagram
need not determine a unique conjugacy class in general (Carter Lemma 27;
secondary discussion in arXiv:1005.2769/1010.5684 reports e.g. two classes of
type $A_7$ in $W(E_8)$, three of type $A_3$ in $W(D_4)$) **[verified as
reported]**. Same diagram $\Rightarrow$ same characteristic polynomial, so in
those groups distinct classes can share a reflection characteristic polynomial.
Separation in $E_6$ is therefore a type-specific finite verification, not a
soft consequence of general Weyl theory. Do not quote it as a general theorem.

## 4. Critique of preliminary claims / correctness caveats

1. **Reflection row trap (real risk, avoided in the brief's examples).** The
   two degree-6 irreducibles differ exactly by the sign twist on
   $C_{16},\dots,C_{25}$. The wrong row gives e.g. $C_{16}$: $\Phi_1\Phi_2^5$,
   trace $-4$, i.e. $t=-3$ — contradicted by point counts ($t(C_{16})=5$).
   Note $\det$ is the same for both rows (even dimension), so the functional
   equation sign does **not** detect the mistake; trace/point-count anchoring
   does. Any K item should state how the reflection row was identified
   ($\chi(C)=t(C)-1$; value $4$ at the unique size-36 reflection class).

2. **"Frobenius lies in $W(E_6)$" — no hidden sign-twist coset.** Frobenius
   must preserve the intersection form, the *integral* lattice
   $\operatorname{Pic}(\bar X)\cong I_{1,6}$, and $K$ (defined over
   $\mathbf F_q$). The stabilizer of $K$ in $O(\operatorname{Pic})$ is
   isomorphic to $W(E_6)$ (Manin IV.1.1, quoted in Trepalin/Loughran–Trepalin)
   **[verified]**. Sketch of why the apparent extra diagram automorphism/sign
   twist is excluded: $\operatorname{Pic}$ is an index-3 overlattice of
   $\mathbf Z K\oplus E_6(-1)$; the $E_6$ diagram involution $\tau$ (and
   $-I_{E_6}=\tau w_0$) acts as $-1$ on $E_6^*/E_6\cong\mathbf Z/3$, while an
   extension fixing $K$ must preserve the glue code, forcing trivial action
   on the discriminant; $W(E_6)$ is exactly the discriminant-trivial part of
   $O(E_6)$. Concretely $-I_{E_6}\oplus\mathrm{id}_K$ sends an exceptional
   class $e_i\mapsto -e_i-\tfrac23K\notin\operatorname{Pic}$. Empirically a
   global sign twist is also excluded by traces: it would give
   $t=1-\chi_6(C)$, e.g. $-5$ at $C_1$ and $-3$ at $C_{16}$, outside the known
   range $\{-2,-1,0,1,2,3,4,5,7\}$ (BFL). If only "preserve the form over
   $\mathbf Q$" were assumed, $O(1,6)$ is much larger — the integrality +
   $K$-fixing hypotheses are essential and should be stated.

3. **What distinctness does and does not give.** For *fixed* $q$, given the
   formula of §1 and $g\in W(E_6)$, distinct $L_C$ $\Rightarrow$ $Z_X$
   determines $\mathrm{class}(g)$ in $W(E_6)$ (hence also $\Gamma=\langle g\rangle$
   up to conjugacy: here unit powers preserve each $\Phi_n$-block, so element
   class $\leftrightarrow$ cyclic-subgroup class). It does **not** determine:
   (a) the $\mathbf F_q$-isomorphism class — twists share the class; at $q=2$
   the 36 forms fall into 18 Frobenius classes with multiplicities
   $1^7 2^8 3^1 4^1 6^1$ (local `tower_summary.json`, degree 1), so up to
   6 non-isomorphic forms share one zeta function, and automorphism groups
   can differ inside a group; (b) the field of definition beyond the fixed
   $q$ — after base change to $\mathbf F_{q^d}$ the class becomes
   $\mathrm{class}(g^d)$, and the power map is many-to-one, so extended-field
   zeta loses information; (c) existence — distinct abstract classes need not
   occur over a given small $q$ (exceptions in §2). Also note the marking
   $\operatorname{Pic}\cong I_{1,6}$ is a choice; changing it conjugates $g$
   by $W(E_6)$ itself, so the *class* is well-defined.

4. **Tower data $q=2^d$, extras $d=72,90,120,180,360$: consistency, not 69
   independent experiments.** (i) The tower is characteristic 2 only; odd-$q$
   formula support comes from literature, not these point counts.
   (ii) Large-field counts are formula-generated: e.g.
   `f1024_base_change_geometry.py` states "formula only, no direct
   enumeration" (contrast the $q=64$ script, which enumerates
   $\mathbf P^3(\mathbf F_{64})$ directly), and `gcd_missing_types_census.py`
   builds the five extra fields from $q^2+1+q\,t_{\mathrm{target}}$ with
   $t$ from composed power maps. Matching zeta predictions there tests
   internal consistency (power-map composition, gcd periodicity), not the
   zeta formula independently. At $d=360$ every class is $C_1$ (360 is a
   multiple of every element order) — a tautology once power maps are accepted.
   (iii) "$\mathrm{class}(g^d)$ depends only on $\gcd(d,360)$" is correct here
   (eigenvalue blocks $\Phi_m$ ($m\mid\mathrm{ord}\,g$) map to blocks of level
   $m/\gcd(d,m)$, and $\gcd(d,m)=\gcd(\gcd(d,360),m)$ since $m\mid360$; plus
   §3 separation),
   but in the project it is an input principle (K3003) used to *generate* the
   extra fields; the finite-group proof should be cited, not the generated
   fields themselves. (iv) The character table/power map were reconstructed
   from trace data in-project; orthogonality/Frobenius–Schur checks are strong
   internal consistency but the anchor to geometry/literature (27-line cycle
   types, small-$q$ direct counts, Das Table 1 comparison) should be named
   explicitly in any K item.

5. **Most defensible K-item wording (suggested).**
   > *Theorem (standard; Manin IV.5, SD67).* For a smooth cubic surface
   > $X/\mathbf F_q$ (any characteristic) with Frobenius class
   > $C\in\{C_1,\dots,C_{25}\}$ in $W(E_6)$,
   > $Z_X(T)=\big[(1-T)(1-q^2T)L_C(qT)\big]^{-1}$ with $L_C$ as in the table
   > (§3), and $P(T)=L_C(qT)$ satisfies
   > $P(T)=-\det(g)(qT)^7P(1/q^2T)$.*
   >
   > *Finite computation (verified against literature tables).* The 25
   > polynomials $L_C$ are pairwise distinct (eigenvalues in Trepalin Table 3 /
   > Niblo–Plymen–Wright; independently re-derived in this project from the
   > reflection row $\chi_6=t-1$ and the class power map). Hence, for fixed
   > $q$, $Z_X$ determines the Frobenius $W(E_6)$-class $C$ — but not the
   > $\mathbf F_q$-isomorphism class or $\operatorname{Aut}(X)$.*
   >
   > *Theorem (Loughran–Trepalin).* Class $C$ occurs over $\mathbf F_q$ except
   > for the listed small-$q$ exceptions ($C_1$: $q=2,3,5$; $C_2,C_3$: $q=2,3$;
   > $C_4,C_5,C_9,C_{10}$: $q=2$).*
   >
   > *Verification (project data).* Direct point counts at small
   > $\mathbf F_{2^d}$ agree with $q^2+1+q\,t_d$; the $d\le64$ tower and the
   > five synthetic gcd fields are internal-consistency checks of power maps,
   > not independent large-field enumerations.*

   Do not claim: novelty of distinctness/25-fold classification; "zeta
   determines the surface"; "all 25 classes occur over every $\mathbf F_q$";
   or "supersingular" without a definition.

## 5. Follow-up ideas (ranked by feasibility × novelty)

1. **Base-change collision table for zeta functions** *(feasibility: very high;
   novelty: low–medium).* From the 24 gcd-types $\gcd(d,360)$ and the composed
   power maps, compute for each $d$: the partition of the 25 classes by
   $\mathrm{class}(g^d)$ (equivalently by $L$ after base change), collision
   pairs, and the minimal $d$ separating each pair of classes and each pair of
   the 36 $\mathbf F_2$-forms (data already in the tower files). Deliverable:
   a small table + the statement "zeta over $\mathbf F_{q^d}$ determines $C$
   iff $\gcd(d,360)$ is in {…}". Pure finite-group bookkeeping; mostly
   packaging, but it cleanly quantifies information loss under base change
   and replaces the synthetic extra fields with a theorem statement.

2. **Moments of Frobenius traces over all forms** *(feasibility: high;
   novelty: medium).* Using $P_C(q)$ counts (Das/Bergvall–Gounelas; local
   `field_spectrum.json`), compute exact averages over
   $\mathbf F_q$-forms (counting and mass $1/|\mathrm{Aut}|$ weightings) of
   $t_d$, $t_{d_1}t_{d_2}$, and coefficients of $L_C$, as polynomials in $q$;
   compare with Haar moments over $W(E_6)$ (character orthogonality predicts
   e.g. $\langle t\rangle =1$, $\langle t^2\rangle=2$ for the uniform class
   average). Check against Das/Bergvall–Gounelas first to avoid duplicating
   published arithmetic statistics. Feasible entirely from existing JSON.

3. **Zeta functions of associated finite schemes: sixers, tritangents, line
   pairs** *(feasibility: medium; novelty: medium–high).* The $W(E_6)$-sets of
   72 sixers / 45 tritangent planes decompose into irreducibles (local
   character table suffices for fixed-point counts; cycle types need the
   permutation action, cf. local `sixers_fixed` data). Compute the zeta
   function of the sixer scheme ($\prod$ over Frobenius orbits
   $(1-q^{\mathrm{len}}T)^{-1}$) and of $\mathrm{Conf}_2$ of points/lines for
   the 36 $\mathbf F_2$-forms, and test against direct counts in the tower.
   This is the project-specific direction (sixer stabilizers); novelty claim
   needs a check against Das's marking distributions.

4. **Collision census in other Weyl groups** *(feasibility: medium–low without
   GAP in-repo; novelty: high).* Compute reflection characteristic polynomials
   for $W(D_5)$ (degree-4 del Pezzo), $W(E_7)$, $W(E_8)$ from Carter diagrams /
   published tables and count collisions (classes sharing a characteristic
   polynomial). This tests how exceptional the $E_6$ separation is and
   connects to §3's Carter Lemma 27 counterexamples. Needs an external table
   source or a pure-Python Carter-diagram implementation.

5. **Product formulas over all forms of given $q$** *(feasibility: high;
   novelty: low).* $\prod_C L_C(u)^{N_C(q)}$ with $N_C(q)=|C|P_C(q)\cdot
   |\mathrm{PGL}_4(\mathbf F_q)|/51840$ counting *forms* (not iso classes);
   at $q=2$ compare the cyclotomic exponents with the 36-iso-class product
   weighted by $1/|\mathrm{Aut}|$ (local mass data). Likely collapses to a
   character-orthogonality identity; useful as a sanity check, unlikely to be
   deep. (Modular-form analogies for $L_C$ itself: the $L_C$ are Artin-type
   factors for the cyclic group $\langle g\rangle$ — decomposing
   $\mathrm{refl}|_{\langle g\rangle}$ into character orbits is exactly the
   $\Phi_n^{m_n}$ table; I do not see a defensible modular-forms statement
   from current data, and would not pursue it without a new family, e.g. a
   pencil of cubic surfaces over $\mathbf F_q(t)$.)

(End of file - total 411 lines)
