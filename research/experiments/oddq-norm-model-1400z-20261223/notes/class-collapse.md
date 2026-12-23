# Class-collapse of the line-side census at m=(q+1)/2 (addendum 2 to K3052)

Same model and notation as notes/oddq-norm-model.md and
notes/line-orbit-structure.md (session 1400z). All statements below are
proved for every odd prime q unless marked "verified" (machine check at
q in {3,5,7,11,13,17}, scripts/class_collapse.py,
outputs/class_collapse.log).

## 10. Spread columns are parity indicators

**Lemma 10.1 (CC1).** Let w != 0 and let L = wK be the spread line.
Its q+1 points are <wk>, k in K*/GF(q)*, and

    N_{E/K}(wk) = N_{E/K}(w) * k^2,

so label(<wk>) = u_0 + 2 dlog_{g2}(k) mod 2(q+1) with u_0 =
dlog N_{E/K}(w). As k runs over K*/GF(q)* (representatives g2^r,
r in Z_{q+1}, since GF(q)* = <g2^{q+1}>), the labels are
u_0 + 2r, r in Z_{q+1}: each point orbit of label parity u_0 mod 2
contains exactly one point of L. Hence the spread column has entry 1
in every point orbit of one label parity and 0 elsewhere; the two
spread sigma-orbits realize the two parities. [proved; verified]

## 11. Twin members have identical columns; member-freedom

**Lemma 11.1 (CC2).** If j is a twin orbit (col(j) = swap(col(j)),
Cor 6.5) then col(Mj) = swap(col(j)) = col(j): the two orbits of a
twin M-pair have IDENTICAL columns. [proved from Cor 6.5 + twin
definition; verified]

**Corollary 11.2 (member-freedom).** If T is a line-side m-cover
containing the twin member a but not Ma, then (T - {a}) + {Ma} is
again an m-cover: the census sums are unchanged by Lemma 11.1. So the
"member" factor of the Conjecture C signature is free. [proved]

## 12. Class-collapse of the census equations

**Lemma 12.1 (CC0, equal class contributions).** For every non-spread
line orbit j with partner jj = Mj and every quadric class i (point
orbits u, u' of labels i, i+q+1):

    nmat[u][j] + nmat[u][jj] = col_j(u) + col_j(u') = profile_i(j)
    nmat[u'][j] + nmat[u'][jj] = profile_i(j),

using col(Mj) = swap(col(j)). If moreover j is a twin then
nmat[u][j] = nmat[u'][j] = profile_i(j)/2. [proved; verified]

**Theorem 12.2 (class-collapse).** Let T be an M-structured line-side
cover at m = (q+1)/2, i.e.

    T = {s} + {one member of a twin pair t} + F + FA

with s a spread orbit, F a set of full twin M-pairs, FA a set of full
asymmetric M-pairs. Then the 2(q+1) per-orbit census equations of T
are pairwise equal within each quadric class, and T is an m-cover iff
the q+1 class equations hold:

    m = [par(i) = par(s)] + h_i + 2*F_i + sum_{a in FA} profile_i(a)
        for all i in Z_{q+1},

where par(i) = parity of the class (= parity of its two labels, equal
since q+1 is even), h_i = [i in supp2(t)] (2-support of the halved
twin), F_i = #{t' in F : i in supp2(t')}. In particular:

1. the census system for M-structured covers is EQUIVALENT to the
   class system (q+1 equations instead of 2(q+1)); [proved]
2. the class system depends only on (par(s), t): the forced rest
   (F, FA) of a solution is constrained by a system indexed by the
   spread parity and the halved twin alone; [proved]
3. budget: |T| = 2m gives |F| + |FA| = m - 1 = (q-1)/2. [proved]

*Proof.* Contributions to the two orbit equations of class i:
spread s: 1 to each orbit of parity par(s) (Lemma 10.1), and the two
orbits of a class have equal parity; halved twin member: profile_i/2
to each (Lemma 12.1 twin case); full M-pair {j, Mj}: profile_i(j) to
each (Lemma 12.1). Summing gives the class equation; conversely each
orbit equation of class i equals the class equation, so the systems
are equivalent. The budget is |T| = 1 + 1 + 2|F| + 2|FA| = 2m. ∎

**Corollary 12.3 (reduction of Conjecture C).** Conjecture C (K3052)
holds iff for every (parity p, twin t) the class system of Theorem 12.2
has exactly one solution (F, FA) (and at least one). Existence and
uniqueness of the forced rest per (par(s), t) are verified at
q in {3,5,7,11,13,17} by complete census enumeration: the map
(par(s), t) -> (F, FA) is well defined on all
2 * (q-1)/2 = q-1 realized signatures, and together with the free
member choice (Cor 11.2) this re-derives the census count
2 * (q-1)/2 * 2 = 2(q-1). [verified]

## 13. What is proved vs verified

- Proved for all odd q: Lemmas 10.1, 11.1, 12.1; Corollaries 11.2,
  12.3 (as a reduction); Theorem 12.2.
- Verified at q in {3,5,7,11,13,17} (scripts/class_collapse.py):
  CC1 (spread columns), CC2 (identical twin columns), CC0 (equal
  class contributions), the decomposition of every census solution at
  m=(q+1)/2 into (spread, halved twin, F, FA), the class equations,
  the budget identity, and the uniqueness of the forced rest per
  (par(s), t) signature.
- Open: existence/uniqueness of the class system for odd q >= 19
  (equivalently Conjecture C there); a closed form for the map
  (par(s), t) -> (F, FA) (tables at q <= 13 are tabulated by the
  script's table=True mode; no pattern is yet conjectured).
