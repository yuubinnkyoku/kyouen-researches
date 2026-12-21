# Literature notes: BLP 2009, the 2-ovoid partition, and i-tight sets

Collected 2026-12-04 by a literature subagent (web search).  Sources were read from the
authors' own PDF (Bamberg's page) because Springer is paywalled; theorem numbers are the
preprint's.  Treat quotes as verified from the preprints, not from the typeset versions.

## 1. The i-tight definition is a perp-parameter, not a line-parameter

**Definition, Bamberg-Law-Penttila 2009, section 2 (verbatim):**
"A set of points T of a generalised quadrangle of order (s, t) is an i-tight set if for
every point P in T, there are s + i points of T collinear with P, and for every point P
not in T, there are i points of T collinear with P."  Followed by: "the size of an i-tight
set ... is i(s + 1)".

**Theorem 4.3 (verbatim):** "Let S be a generalised quadrangle, let O be an m-ovoid of S
and let T be an i-tight set of S. Then O and T intersect in mi points."

Consistency in W(3,7) (s = t = q = 7): a line is 1-tight; the whole point set is
(q^2 + 1) = 50-tight, with |Omega| = 50 * 8 = 400 and |x^perp cap Omega| = 57 = q + i.
Hence for T = Omega the identity reads |S cap Omega| = 3 * 50 = 150, i.e. the size of S.

So the "24 vs 150" discrepancy that prompted this check came from reading i as the number
of points per line (8) instead of the perp-parameter (50).  The repo's statement is
correct; only its citation was imprecise (the primary source is Combinatorica 29 (2009),
not JCTA 114 (2007), which restates it: "it was shown that an m-ovoid and an i-tight set
of a common generalised quadrangle intersect in mi points", UWA repository record).

## 2. The partition into 2-ovoids is published for all odd q

**Corollary 5.2 (verbatim):** "For q odd, there is a partition of W(3, q) into 2-ovoids
and hence for all even m, there exist m-ovoids of W(3, q)."

Proof mechanism: a cyclic G <= PGL(4,q) of order q^2+1 has "q + 1 orbits on PG(3, q) which
are all elliptic quadrics"; rho-sigma permutes them, and "the orbit partition of G induces
a partition of W(3, q) into 2-ovoids".

**Theorem 5.1 (verbatim):** "let O be an ovoid of PG(3, q), let rho be the associated
polarity of O, and let sigma be a null polarity ... Then O^{rho sigma} is an ovoid of
PG(3, q) disjoint from O, and O union O^{rho sigma} is a 2-ovoid of W(3, q)."

So a 2-ovoid is two disjoint elliptic quadrics linked by rho-sigma, *not* a regulus or
pencil.  For q=7 this gives 8 quadrics of 50 points, paired into 4 disjoint 2-ovoids of
100 points each.  BLP leave the partition unnamed; the q-even analogue is an "ovoidal
fibration/packing of PG(3,q)".

**Consequence for the repo:** K1516/K1518/K1520 present the q=7 four-part partition as an
explicit construction.  It is a rediscovery of BLP Cor 5.2.

## 3. Status of 3-ovoids, 2020-2026

BLP's abstract (verified): "we construct m-ovoids of W(3, q), q odd, for all even m; we
construct (q+1)/2-ovoids of W(3, q) for q odd".  For q=7 that gives m = 2,4,6 and never
m = 3.  Also stated in BLP: "there are no ovoids of W(3, q), q odd" (Thas 1972).

Nothing found that resolves 3-ovoids of W(3,7), or odd m in W(3,q) for odd q > 5:

- De Beule-Mannaert-Smaldore, EJC 2024, DOI 10.1016/j.ejc.2024.103943 - full text checked
  (arXiv:2305.06285): the string "W(3" does not occur; higher rank only, so it does not
  apply to W(3,q).
- Bamberg-Bishnoi-Ihringer-Ravi, arXiv:2406.03043 / EJC 2026, DOI 10.1016/j.ejc.2026.104457
  - partial m-ovoids and bounds, no W(3,7) decision.
- Feng-Wang-Xiang, JCTA 2020, DOI 10.1016/j.jcta.2020.105279 (higher-rank symplectic);
  "The m-ovoids of W(5,2)", FF&A 2022, DOI 10.1016/j.ffa.2022.102098; "On m-ovoids of
  Q^+(7,q) with q odd", FF&A 2024, DOI 10.1016/j.ffa.2024.102387 (arXiv:2307.03542).

**Caveat:** "still open in 2026" is inference from absence of evidence.  The label
"Question 9.1" itself is unverified: the preprint copy available is truncated before the
open-problems section and Springer is paywalled.
