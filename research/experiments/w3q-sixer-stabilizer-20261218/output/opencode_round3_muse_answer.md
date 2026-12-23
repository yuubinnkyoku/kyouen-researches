# Arithmetic statistics and root-cycle separation — theory, literature, critique

Model: **muse-ember-1.1-free** (via opencode). Date: 2026-12-24.

Scope/flags. Repo read-only; this file is the only deliverable (scratch
recomputations in the same output directory). **[verified]** = checked
against a local file/computation in this round or a web-indexed source
named below. **[unverified]** = from memory/citing papers, original not
inspected. Local inputs: `config_point_statistics.py`,
`output/config_point_statistics.json`, `output/field_spectrum.json`,
`output/w_e6_character_table.json`, `weyl_root_separation.py`,
`output/weyl_root_separation.json`, K3054/K3061–K3066.

**Headline corrections to the brief as posed.**

1. (A) The four exact means are not mysterious and (so far as found) not
   stated as a named theorem in the literature; they are a one-step
   character-orthogonality corollary of Das's $P_C(q)$ table plus the
   $W(E_6)$ permutation-character decompositions. The mechanism is
   completely explicit (§A2): Das's coefficients $a_j(C)$ are, up to sign,
   irreducible characters, and only the constituents shared with
   $\pi_S$ survive. Second moments/covariances are the same machine.
2. (A) $E[tX]$ is a cross-moment; the covariance is $E[tX]-E[X]$ because
   $E[t]=1$ for all $q$ (also an orthogonality corollary, §A2). All
   variances/covariances check out numerically; the only real
   interpretive risk is weighting: these are stack/mass (form) averages,
   and the uniform average over $\mathbf F_q$-isomorphism classes is
   very different at $q=2$ (§A3).
3. (B) The script's "root cycle type" is **not** the cycle type on signed
   roots: `canon` identifies $\pm\alpha$ inside a supposedly permuting
   map, so `orb_type` is fed a non-permutation. Provably, its output is
   the root-**line** cycle type under the injective recoding
   $L\mapsto(L+1,1^{L-1})$ (§B3), so every distinct-count and refinement
   statement in the table is correct *for root lines* — but the brief's
   comparison with $E_6$ sixers (72 **signed** roots) is apples-to-oranges.
   Recomputed properly, the signed-root cycle type refines the reflection
   charpoly in **all** tested groups and separates $A_4,A_5,D_5$ (and
   $E_6$), while still failing to separate in $B_4,B_5,B_6,D_4,D_6,F_4,G_2$.
   The correct conclusion is therefore subtler than "coarser/cross-cut"
   (§B3, Table 2).

---

## A. Arithmetic statistics of configuration points

Setup (restated): $X_S=\#S(\mathbf F_q)=\pi_S(\mathrm{Cl}(g))$ for
$S\in\{27\text{ lines},36\text{ double sixes},45\text{ tritangent planes},
72\text{ sixers}\}$, and with Das's class polynomials
$P_C(q)=q^4+a_Cq^3+b_Cq^2+c_Cq+d_C$,
$$E[X_S]=\frac{\sum_C |C|\,P_C(q)\,\pi_S(C)}{51840\,q^4},\qquad
\sum_C|C|P_C(q)=51840q^4.$$
Write $a_0=1,a_1=a_C,a_2=b_C,a_3=c_C,a_4=d_C$ as class functions. Then the
coefficient of $q^{-j}$ in any moment is the Haar inner product
$\langle a_j\cdot(\text{weight}),1\rangle_{W(E_6)}$; the $j=0$ coefficient
is the $q\to\infty$/$|W|$-weighted limit. This single observation drives
everything below.

### A1. Literature status of the exact means

*(To be reconciled with the parallel literature search; interim
statement below is from sources already verified in this project,
K3061, and will be updated.)*

- The inputs are classical/published: the 25 Frobenius classes and the
  $W(E_6)$ character table (Frame 1951; Swinnerton–Dyer 1967; Manin,
  *Cubic Forms*), the class-count polynomials $P_C(q)$ (Bergvall–Gounelas,
  then Das, arXiv:2002.11183, Table 1 — local `field_spectrum.json`
  matches Das's Table 1 on all 25 rows, `paper_crosscheck.all_match`).
- **Not found** (negative claim, **[unverified]** as a negative): an
  explicit published statement "the average number of $\mathbf F_q$-lines
  over all smooth cubic surfaces is exactly $1$ for every $q$" (nor the
  $1-q^{-1}$ / $1-q^{-1}+q^{-4}$ companions, nor the second moments).
  Published arithmetic-statistics work (Bergvall–Gounelas; Das; BFL on
  traces) computes distributions/moments of $t$ and point counts, from
  which the present means follow by exactly the orthogonality argument
  in §A2 — but the clean closed forms themselves appear to be an
  unrecorded corollary rather than a quoted theorem. Do **not** claim
  the means are "new theorems in the literature sense" without this
  qualification; do claim the closed forms + second moments as a
  (previously unwritten) immediate corollary of Das + Frame data.
  *(Parallel search may upgrade/downgrade this paragraph.)*

### A2. Elementary derivation: which characters pair with $P_C$

**[verified locally]** Using `field_spectrum.json` (Das $a_j$) and
`w_e6_character_table.json` (rows indexed 0-based below; degrees
$1,1,6,6,10,15,15,15,15,20,20,20,24,24,30,30,60,60,60,64,64,80,81,81,90$),
exact rational inner products give:

| class function | irreducible decomposition |
|---|---|
| $a_1$ | $-\chi^{(8)}_{15}$ (row 8, the 15 occurring in $\pi_{36}$) |
| $a_2$ | $+\chi^{(23)}_{81}$ |
| $a_3$ | $-(\chi^{(6)}_{15}+\chi^{(21)}_{80}+\chi^{(24)}_{90})$ |
| $a_4$ | $+\chi^{(4)}_{10}+\chi^{(14)}_{30}+\chi^{(15)}_{30}+\chi^{(21)}_{80}$ |
| $t=1+\chi_6$ | row 1 (trivial) $+$ row 3 (reflection 6; $\chi(C)=t(C)-1$) |

| permutation character | decomposition (dims sum to $\lvert S\rvert$) |
|---|---|
| $\pi_{27}$ | $1 + 6^{(3)} + 20^{(11)}$ |
| $\pi_{36}$ | $1 + 15^{(8)} + 20^{(11)}$ |
| $\pi_{45}$ | $1 + 20^{(11)} + 24^{(13)}$ |
| $\pi_{72}$ | $1 + 6^{(3)} + 15^{(8)} + 20^{(11)} + 30^{(15)}$ |

(All characters here are real-valued, so $\langle a_j\pi_S,1\rangle$ is
$\sum_\chi (\text{mult of }\chi\text{ in }a_j\text{-type})\times
(\text{mult of }\chi\text{ in }\pi_S)$ up to the displayed signs — the
usual Burnside/Chebotarev statement that Haar averages over $W(E_6)$
count orbits, here applied coefficient-wise in $1/q$.)

Reading off shared constituents gives **every** closed form at once:

- $q^{-1}$: only $\chi^{(8)}_{15}$ ($=$ $-a_1$) occurs, in $\pi_{36}$ and
  $\pi_{72}$ ⇒ coefficient $-1$ for double sixes and sixers, $0$ for
  lines/tritangents. Hence $1-q^{-1}$ and $1-q^{-1}+\cdots$.
- $q^{-2}$: $a_2=\chi_{81}$ occurs in no $\pi_S$ ⇒ $0$ everywhere.
- $q^{-3}$: $a_3$ constituents $15^{(6)},80,90$ occur in no $\pi_S$ ⇒ $0$.
- $q^{-4}$: only $\chi^{(15)}_{30}$ is shared, and only by $\pi_{72}$
  ⇒ $+1$ for sixers alone. Hence $E[\#\text{sixers}]=1-q^{-1}+q^{-4}$.

So the "simple means" are not eight independent miracles: they are the
incidence pattern of five irreducible characters across four permutation
characters. The same table yields $E[t]=1$ for all $q$
($\langle a_j t,1\rangle=\delta_{j0}$: no $a_j$-constituent is $1$,
$\chi_6^{(3)}$, or its dual $\chi_6^{(2)}$ except $a_0$), whence
$\mathrm{Cov}(t,X_S)=E[tX_S]-E[t]E[X_S]=E[tX_S]-E[X_S]$ legitimately.
Haar ($j=0$) values are pure orbit counts: $E[X]=\langle\pi_S,1\rangle=1$
(transitivity); $E[X^2]=\langle\pi_S^2,1\rangle=$ #orbits on $S\times S$
$=3,3,3,5$ (lines: equal/intersecting/skew); $E[tX]=\langle t\pi_S,1\rangle
=1+\mathrm{mult}_{\chi_6}(\pi_S)$ $=2,1,1,2$ for lines/DS/tri/sixers.
*(Orderings: brief lists Haar $E[X^2]=(3,3,5,3)$ in lines/DS/sixers/tri
order; in lines/DS/tri/sixers order it is $(3,3,3,5)$.)*

Caveat on circularity: this derivation is elementary **given Das's
table**. That $a_j$ are $\pm$ irreducible characters is a property of
Das's counting theorem (its proof is the deep input); the means add no
new input beyond orthogonality. Present them as corollaries of Das +
Frame/GAP character data, not as independent confirmations of Das.

### A3. Critique

- **Covariance terminology.** $E[tX]$ alone is not a covariance; the
  brief's parenthetical is correct because $E[t]=1$ exactly (§A2).
  State it that way. Values:
  $\mathrm{Cov}(t,X)=1-q^{-3}+q^{-4}$ (lines, $>0$);
  $2q^{-4}$ (DS, $>0$ but tiny);
  $-q^{-3}+2q^{-4}=q^{-4}(2-q)$ (tri: exactly $0$ at $q=2$, negative for
  $q>2$ — a sign worth remarking, not an error);
  $1-q^{-1}+q^{-2}-q^{-3}+2q^{-4}$ (sixers, $>0$).
  Correlations are moderate: $\mathrm{Var}(t)\to1$ and Haar variances
  $(2,2,2,4)$, so Haar correlations $\approx 1/\sqrt2,0,0,1/2$. No
  overclaim risk beyond calling $E[tX]$ itself "covariance".
- **Positivity/variance.** **[verified]** Direct evaluation at
  $q=2,3,4,5$: variances lines $27/16,47/27,\dots$; DS $11/16,\dots$;
  tri $25/16,\dots$; sixers $479/256,13904/6561,\dots$ — all $>0$, and
  positivity for prime powers $q$ is automatic for genuine variances
  under Das's nonnegative weights ($P_C(q)\ge0$ is a count). The
  $q^{-8}$ term in the sixer variance is just $(1-q^{-1}+q^{-4})^2$
  bookkeeping. No issue.
- **Form-weighted = mass-weighted: correct, but say "stack" explicitly.**
  $E$ averages with weights $|C|P_C(q)$, i.e. over $\mathbf F_q$-models
  counted as $|\mathrm{PGL}_4(\mathbf F_q)|/|\mathrm{Aut}|$ — the PA
  groupoid/stack measure $\sum_{[S]}|\mathrm{PGL}_4|/|\mathrm{Aut}(S)|$
  per iso class (up to the common $51840q^4$ normalisation). It is
  **not** the uniform average over isomorphism classes. Quantitatively
  at $q=2$ **[verified from `f2_isomorphism_classes.json`, 36 orbits]**:
  uniform-over-iso-class means are lines $16/9$, DS $13/9$, tri $9/4$,
  sixers $11/6$, versus form-weighted $1,1/2,1,9/16$. Any sentence like
  "the average cubic surface has 1 line" without "mass/form-weighted"
  is false under the uniform reading. K3065's caveat is right and
  should be promoted to the headline definition.
- **Characteristic $3$ (and definition of sixers).** The polynomial
  identities hold at $q=3$ as rational functions of Das's formula, and
  Das's theorem is stated over every finite field (local K2910/K3060
  notes **[unverified here from the original]**). But the geometric
  reading $\pi_S(C)v$ in characteristic $3$ — flatness/étaleness of the
  line/tritangent/sixer schemes and the $W(E_6)$ fixed-point dictionary
  — is an extra scheme-theoretic check the script does not do
  (it imports $\pi_S$ from characteristic-independent cycle types).
  Flag, don't silently extend, the char-$3$ geometric interpretation.
- **Second moments in the literature.** Same status as the means:
  not found as published closed forms **[unverified negative]**; they
  are $\langle a_j\pi_S^2,1\rangle$ corollaries. The Haar values are
  classical orbit counts (Frame). Priority/novelty claim should be
  "first explicit closed forms (as far as we know)", not "new theory".

---

## B. Root cycle type vs reflection characteristic polynomial

### B1. Literature status

*(Interim, to be reconciled with the parallel search.)* Carter's
"Conjugacy classes in the Weyl group" (1972) classifies classes by
admissible (Carter) diagrams and proves the reflection characteristic
polynomial is determined by the diagram (Thm B) — but the diagram does
not always determine the class (Lemma 27 counterexamples: two $A_7$
classes in $W(E_8)$, three $A_3$ classes in $W(D_4)$; these same-diagram
classes share a charpoly). This is already recorded in-project (K3061,
via Niblo–Plymen–Wright 2023 for $E_6$ and secondary sources for
Lemma 27) **[verified as reported]**. Consequence: charpoly collisions
in non-$E_6$ groups are *expected*, and $E_6$'s separation is a
type-specific finite fact, not general Weyl theory. No literature
result was found (interim **[unverified negative]**) asserting that
root cycle type (signed or lines) separates classes in general — and
§B3 shows it does not. The genuinely new/local contribution here is
the signed-vs-line distinction and the classical-type tables,
including the observation that signed rootct refines charpoly in every
tested case.

### B2. Structural explanation

Let $g\in W$, $\Phi$ the root system.
- **Signed roots.** $\Phi$ (e.g. $72$ roots for $E_6$) is a $W$-set;
  its cycle type encodes $\#\{\alpha: g^k\alpha=\alpha\}$ for all $k$
  (fixed roots of all powers). A root $\alpha$ is fixed by $g^k$ iff it
  lies in the $1$-eigenspace of $g^k$, i.e. in the sum of eigenspaces of
  $g$ with eigenvalue$^k=1$. Root counts therefore read "how many roots
  lie in each sum of eigenspaces", summed over root lengths/orbits —
  strictly less information than the individual eigenvalues **with
  eigenvectors**, but (empirically/classically) enough to recover the
  eigenvalue multiset: in all tested groups, signed rootct determines
  charpoly (refines it). There is no general theorem quoted here that
  this holds for all $W$; Springer theory (fixed-point subspaces,
  regular elements) controls $\dim V^g$ (the $\Phi_1$-multiplicity) and
  centraliser/root-subsystem lattice, not the full signed cycle type.
  Treat "signed rootct $\Rightarrow$ charpoly" as an observed
  classical+$E_6$ pattern/conjecture, not a lemma.
- **Root lines** ($\Phi/\{\pm1\}$): quotient action forgets the sign
  acquired after a line-cycle closes ($g^L\alpha=\pm\alpha$). Exactly
  the lost sign data are what signed roots retain. Lines are strictly
  coarser, and can cross-cut charpoly (§B3).
- **$D_4$ read-off [verified locally].** The two charpoly triple
  collisions are $(x^2-1)^2$ (eigenvalues $1,1,-1,-1$): classes
  $\mathrm{diag}(1,1,-1,-1)$ (size 6) and the two split $D_4$-classes of
  signed type $((2,+),(2,+))$ (sizes $6+6$); and $x^4-1$
  (eigenvalues $1,-1,i,-i$): signed types $((2,-),(1,+),(1,-))$ and the
  two split positive $4$-cycles (sizes $24+24+24$). The latter triple
  is the reported "three $A_3$-diagram classes" of Carter Lemma 27:
  same diagram ⇒ same charpoly. Signed rootct has *exactly* the same
  partition here (9 types), so fixed-root counts of all powers do
  **not** distinguish the three $A_3$ classes from each other — the
  collision is invisible even to signed roots. Line rootct merges
  further (5 types, collisions $[5,3,2,2]$).

### B3. Script critique and corrected table

**The `canon` defect [verified].** In `weyl_root_separation.py`,
`action_signed`/`action_perm` map each root $v$ to
`idx[canon(gv)]`, identifying $\pm\alpha$. The resulting map on signed
roots is 2-to-1 onto line representatives, not a permutation (tested:
$B_2$, sign flip of $e_1$ gives `act=[5,6,7,4,4,7,6,5]`). `orb_type`
then traverses a functional graph. Because each signed pair's negative
member sorts before its representative, traversal of each line-cycle
of length $L$ starts at a negative root and outputs the block
$(L+1,1^{L-1})$. This recoding $L\mapsto(L+1,1^{L-1})$ is injective
(parts $>1$ recover $L$), so: equality of script outputs $\iff$
equality of line cycle types, and all distinct counts/refinement flags
in the JSON are exactly the **line** versions. The bug is therefore
semantic, not numerical — but K3066's text is inconsistent about it
("$\pm v$ identified" vs "roots including $\pm$"), and the $E_6$
comparison (sixers $\cong$ 72 signed roots) must use signed cycle
types. Fix: either enumerate line representatives only, or drop
`canon` for signed roots. State which invariant is meant every time.

**Otherwise the computation is sound [verified].** Union-find over
conjugation by Coxeter generators (adjacent transpositions + sign flip
in $B_n$ / double sign flip in $D_n$) correctly partitions into
conjugacy classes (generators generate $W$; stepwise edges reach every
conjugate); orders, class numbers, root counts all match known values
($B_4$ 384/20, $B_5$ 3840/36, $B_6$ 46080/65, $D_4$ 192/13, $D_5$
1920/18, $D_6$ 23040/37, $A_4$ 120/7, $A_5$ 720/11), class sizes sum to
$|W|$. Charpoly via Faddeev–LeVerrier (Newton identities, exact
divisibility asserted) on signed permutation matrices, and permutation
matrix divided by $(x-1)$ for $A_{n-1}$, is correct (synthetic division
checked). Root encodings for $A,B,D$ are standard-correct.

**Corrected comparison [verified by independent recomputation in
scratch, same class reps].** "signed" = cycle type on $\Phi$;
"lines" = cycle type on $\Phi/\pm$ (brief/script numbers).

| group | classes | charpoly | signed rootct | signed refines cp? | line rootct |
|---|---:|---:|---:|---|---:|
| $A_4$ | 7 | 7 | 7 | equal partitions | 7 |
| $A_5$ | 11 | 11 | 11 | equal | 9 |
| $B_4$ | 20 | 14 | 17 | yes (strict) | 12 |
| $B_5$ | 36 | 24 | 32 | yes (strict) | 18 |
| $B_6$ | 65 | 40 | 56 | yes (strict) | 35 |
| $D_4$ | 13 | 9 | 9 | equal | 5 |
| $D_5$ | 18 | 16 | 18 | yes (strict) | 14 |
| $D_6$ | 37 | 28 | 32 | yes (strict) | 13 |
| $F_4$* | 25 | 17 | 18 | yes (strict) | 12 |
| $G_2$† | 6 | 5 | 5 | equal | 5 |
| $E_6$ | 25 | 25 | 25 | equal (both separate) | — (sixers are signed) |

\* $F_4$ computed in this round by exact rational BFS ($|W(F_4)|=1152$,
48 roots; generators: $B_4$ signed permutations + reflection in
$(\tfrac12,\tfrac12,\tfrac12,\tfrac12)$): 25 classes, 17 charpolys
(collision sizes $2^8 1^9$), 18 signed rootcts ($2^7 1^{11}$), 12 line
types. † $G_2$ by the elementary dihedral check: 4 rotation classes
separated by both invariants; the two reflection classes collide in
both (charpoly $(x-1)(x+1)$; signed type $2^5 1^2$ on 12 roots).

Consequences:
- The brief's claims "in $B_4/B_5/B_6/D_5/D_6$ rootct and charpoly
  cross-cut" and "$A_5$: rootct coarser" are true **for lines** and
  false for signed roots (there signed refines charpoly; $A_5,D_5$
  signed rootct separates completely).
- "Root cycle type is not a generally finer invariant" needs
  splitting: *signed* rootct is finer-or-equal than charpoly in every
  tested case but still does not separate in $B_4$–$B_6,D_4,D_6,F_4,G_2$
  (e.g. $B_4$ signed collisions: three pairs, each a
  "swap-vs-sign-flip" ambiguity on a positive 2-cycle vs
  $(1,+)(1,-)$ block with identical eigenvalues $1,-1$ — **[verified]**
  pairs listed in scratch output). *Line* rootct is generally coarser
  and cross-cuts. $E_7/E_8$ untested (orders $2.9\times10^6$ /
  $7\times10^8$; use Carter representatives/GAP character tables, not
  enumeration) — the conclusion "only $A_4,E_6$ separate" is already
  false for signed roots ($A_5,D_5$ also separate) and $E_7/E_8$ could
  in principle separate or not; do not quote exclusivity.
- **Cleanest phrasing of the $E_6$ specialty:** "Among Weyl groups,
  $E_6$ is special in that the unsigned finite data happen to line up:
  the 25 classes have distinct reflection charpolys *and* distinct
  signed-root (=$72$-sixer) cycle types. In classical types and $F_4$
  charpoly collisions are generic (Carter diagrams), signed rootct is
  a strict refinement of charpoly yet still collides, and line rootct
  is coarser still. The sixer-zeta separation in $E_6$ is the signed
  coincidence, not a general root phenomenon."

---

## Follow-ups (ranked)

1. **Repair + bifurcate K3066** *(feasibility: trivial; value: high).*
   Fix `weyl_root_separation.py` to compute signed and line cycle
   types separately; replace the table/conclusion with Table 2 above;
   record $F_4$ (18/25 signed) and $G_2$ (5/6). This changes the
   headline ("cross-cut") to the signed-refinement statement.
2. **Prove or refute "signed rootct $\Rightarrow$ charpoly" for all
   Weyl groups** *(feasibility: medium; novelty: medium–high).*
   Classical types: combinatorics of signed cycle types vs roots
   $\pm e_i,\pm e_i\pm e_j$ (and $A_n$). Exceptional: Carter-diagram
   representatives for $E_7$ (60 classes) / $E_8$ (112) via GAP/CTblLib
   or NPW-style tables; check whether the Lemma-27 same-diagram pairs
   (e.g. two $A_7$ classes in $E_8$) share signed rootct. A counterexample
   would be as valuable as a proof.
3. **Arithmetic use of signed fixed-root counts** *(feasibility: high
   in $E_6$; novelty: medium).* For cubic surfaces, $\#\{\text{roots
   fixed by Frobenius}\}=\pi_{72}(C)$ is the sixer count — its moments
   are §A. Joint moments $E[\pi_{72}\cdot t^k]$, $E[\pi_{72}(C)\pi_{72}(C^d)]$
   under base change, and the signed-vs-line sixer dictionary in
   characteristic 3, are concrete next computations from existing
   character/power-map data.
4. **Uniform-over-iso-classes statistics** *(feasibility: medium;
   novelty: low–medium).* §A averages are stack-weighted. Computing
   the uniform-over-$\mathbf F_q$-iso-class analogues requires
   $|\mathrm{Aut}|$ distributions per class (twist counts) — available
   at $q=2$ (36 classes, §A3 numbers) but not in closed form in $q$.
   Worth one remark in K3065 quantifying the $q=2$ gap; a general
   formula would need Das + centraliser/twist input and is likely messy.

## References (flags as in text)

- Das, *Arithmetic statistics on cubic surfaces*, Res. Math. Sci. 7
  (2020), arXiv:2002.11183 — $P_C(q)$, Table 1 **[verified via local
  cross-check, K3061]**.
- Bergvall–Gounelas, counting cubic surfaces over finite fields
  (predecessor to Das) **[unverified details]**.
- Swinnerton–Dyer (1967), *Math. Proc. Cambridge* 63, 55–71;
  Manin, *Cubic Forms* (1974/1986), IV.5/IV.9 — 25 types, zeta formula
  **[verified via citing papers, K3061]**.
- Banwait–Fité–Loughran (2019), arXiv:1606.00300 — traces, corrected
  tables **[verified via K3061]**.
- Carter (1972), *Compositio* 25, 1–59 — admissible diagrams, Thm B,
  Lemma 27 **[verified as reported in K3061/secondary sources]**.
- Niblo–Plymen–Wright (2023), *J. Homotopy Relat. Struct.* 18,
  219–264, arXiv:2205.08230 — $E_6$ eigenvalues separate classes
  **[verified via K3061]**.
- Frame (1951) — 27-line group characters (classical transitivity/
  orbit counts) **[unverified from original]**.
- Springer (1974) — regular elements/fixed subspaces (background for
  §B2) **[unverified from original]**.
