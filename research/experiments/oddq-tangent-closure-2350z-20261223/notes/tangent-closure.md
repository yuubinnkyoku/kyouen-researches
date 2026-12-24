# Tangent t-value closure: K3109 is a corollary of K3052 + K3071 (2350z, 2026-12-23)

## 0. Summary

K3109 (the tangent t-value conjecture), published as **conjectured** by the
2215z session (research/claims/2026-12-23-2215z-oddq-bridge.md), is in fact a
**direct corollary of results that were already proved at publication time**:
K3052 Theorem B and K3071 Lem 2.2 / Thm 2.3 / Cor 2.4 / Thm 4.1. The 2215z
session verified K3109 numerically (q <= 31) and left it open with a "proof
attack" as the top resume priority; the closure was missed because the
connection was read backwards (t_P as a function of the tangent pair) instead
of forwards (tangency as a function of t). This note records:

1. the full derivation chain closing K3109 as a theorem (Section 2),
2. an independent re-derivation of the underlying tangency identity in the
   GF(q) trace form (identity (D), Section 3), a route independent of the
   K-valued D_c route of K3051 (2.3) / K3071 Lem 2.2,
3. the completion of the conditional alternative proof route of K3099
   Lemma TWIN (Section 4), which now yields a **second, independent proof**
   of K3099 Lemma TWIN,
4. an independent numeric verification of the whole chain at identity level,
   over **all** non-spread line orbits (not only M-pair rep lines) and all
   classes, q in {3,5,7,11,13,17,19,23,29,31} (Section 5; script
   `scripts/verify_disc_identity.py`).

No new K-number is introduced; K3109 changes status conjectured -> proved.

## 1. Setup and notation (recap)

Norm model W(3,q), q odd prime, sigma the Coxeter torus; classes
i in Z/(q+1) index the quadrics Z_{c_i}, c_i = g2^{i+h}, h = (q+1)/2,
zeta = g2^{q-1}, zeta^h = -1, so c_i^{q-1} = -zeta^i. Quadric pairs are the
class pairs P = {i, d-i}, d = Klog(tau^2) mod (q+1) (odd, so the pairing has
no fixed point and there are h = (q+1)/2 pairs). Non-spread (isotropic,
non-spread) lines come in 2(q+1) sigma-orbits grouped into M-pairs; M-pairs
are asymmetric (h of them) or twin ((q-1)/2 of them) [K3052 Thm B].

For a non-spread line L with normalized basis (u, v2) (m(u,v2) = tau*tau_K,
K3051 (2.4)):

- **line t-value** t(L) = Tr_{K/GF(q)}(n n^q - 4 Nu Nv^q)/2, with
  n = u^{q^2} v2 + u v2^{q^2}, Nu = u^{q^2+1}, Nv = v2^{q^2+1};
  independent of the normalized basis, sigma- and M-invariant [K3071 §1].
- **pair t-value** t_P = -(m^2/2)(s_P + mu/s_P) = Tr(m^2 zeta^{i(P)})/2
  [K3071 §2; closed form and pair invariance via K3099 Lemma MU,
  mu = zeta^d = conj(m^2)/m^2]. **t_P is injective on pairs** (K3071
  s + mu/s injectivity; alternative proof: K3099 R4).
- eps_P = chi_q(2) s_P^{(q+1)/2} in {+-1} [K3071 §2].

profile_L(i) = |L cap Z_{c_i}| in {0,1,2}.

## 2. The closure chain

**Lemma 2.2 (K3071, proved).** For any non-spread line L and any class i,
with P the pair of i: D_{c(P)}(L) = 0 iff t(L) = t_P. Since
profile_L(i) + profile_L(d-i) = 2 (T1), class i is tangent to L iff the
partner class d-i is; hence the pair P is tangent to L (both its classes)
iff t(L) = t_P.

**Theorem 2.3 (K3071, proved).** profile_L(i) - 1 = eps_P chi_q(t(L) - t_P);
in particular profile_L(i) = 1 iff t(L) = t_P.

**Corollary 2.4 (K3071, proved).** The asymmetric M-pair tangent at P is
the unique M-pair with t = t_P.

**Theorem 4.1 (K3071, proved).** t induces a bijection
{non-spread M-pairs} <-> GF(q), restricting to bijections
{asymmetric M-pairs} <-> {t_P : P pairs} and
{twin M-pairs} <-> GF(q) \ {t_P}.

**Theorem B (K3052, proved).** Every asymmetric M-pair is tangent to
exactly one quadric pair; twin M-pairs are tangent to none. (So for each
asymmetric rep line j the tangent class pair tau_j exists and is unique.)

**Theorem (K3109, now proved).** Let j be an asymmetric M-pair rep line and
tau_j its tangent class pair. Then:

(i) t_P(tau_j) = t_j;
(ii) tau_j is the unique pair with t_P = t_j;
(iii) {t_P : P} = {t_j : asymmetric rep lines j} (as sets);
(iv) twin rep lines take exactly the chi_q(t^2 - N(m^2)) = +1 values,
    i.e. the twin t-value set is exactly GF(q) \ {t_P}.

*Proof.* (i) Both classes of tau_j are tangent to j (Thm B), so by Lem 2.2
applied to L = j and either class of tau_j: t(j) = t_P(tau_j); t(j) = t_j by
definition. (ii) t_P is injective on pairs (R4), so at most one pair has
t_P = t_j; tau_j is one by (i). (iii) t is M-invariant, so t_j is the
t-value of the M-pair of j; by Thm 4.1 the asymmetric M-pairs map
bijectively onto {t_P}. (Alternatively, (i)+(ii) already exhibit
j -> tau_j as a bijection from the h asymmetric rep lines to the h pairs,
matching t-values.) (iv) By Thm 4.1 the twin M-pairs carry exactly
GF(q) \ {t_P}; by K3111 a non-spread line is twin iff
chi_q(t^2 - N(m^2)) = +1 (line-level dichotomy; twin/asym is constant on
M-pairs). Hence the twin value set GF(q) \ {t_P} coincides with the
chi = +1 side. QED.

**Corollary (tau bijectivity; independent re-proof of the 2210z theorem).**
j -> tau_j is a bijection between the (q+1)/2 asymmetric rep lines and the
(q+1)/2 quadric pairs: by (i)-(ii), tau_j is the unique pair with
t_P = t_j; t is injective on M-pairs (Thm 4.1) and t_P is injective (R4).

**Remark.** Item (iv) also follows from (iii) plus K3099 Lemma TWIN
(directly proved there: {t_P} = chi = -1 side), but the route through
Thm 4.1 + K3111 above is the one that feeds Section 4.

## 3. Independent re-derivation of the tangency identity (trace form)

The 2215z kit (delta_probe.py) verified K3109 numerically through the
K-valued discriminant D_c of K3051 (2.3). Here we re-derive the tangency
criterion through a different door: the GF(q) trace-form discriminant of
the intersection quadratic. This is the route implemented by
`scripts/verify_disc_identity.py`, and it is *not* used anywhere in the
proof of Section 2 (which only quotes K3052/K3071); it serves as an
independent cross-check of the quoted statements at identity level.

For a non-spread line l with normalized basis (u, v2), write
A = Nu, B = n, C = Nv (all in K). For class i with c = c_i, the intersection
l cap Z_c is the projective zero set of the binary quadratic

    q_i(r,s) = Tr_{K/GF(q)}((A r^2 + B r s + C s^2)/c)   on P^1(GF(q)),

whose discriminant is

    disc_i(l) = Tr(B/c)^2 - 4 Tr(A/c) Tr(C/c)   in GF(q).

**Lemma (D).** disc_i(l) * N(c) = 2 (t(l) - t_P(i)) in GF(q), where
N = N_{K/GF(q)}, and t_P(i) = Tr(m^2 zeta^i)/2 is pair-invariant
(zeta^d = conj(m^2)/m^2, K3099 Lemma MU).

*Proof.* Two elementary trace identities in K (pure expansions of
Tr(x) = x + x^q):

    Tr(x)^2 = Tr(x^2) + 2 N(x),
    Tr(y) Tr(z) = Tr(yz) + Tr(y z^q).

Multiplying disc_i by the GF(q)-scalar N(c) and applying them with
x = B/c, y = A/c, z = C/c:

    disc_i * N(c)
      = Tr(B^2 c^{q-1}) + 2 N(B) - 4 Tr(A C c^{q-1}) - 4 Tr(A C^q)
      = [2 N(B) - 4 Tr(A C^q)] + Tr(c^{q-1} (B^2 - 4 A C))
      = 2 t(l) + Tr(c^{q-1} (B^2 - 4 A C)),

using Tr(B^{1+q}) = 2 N(B) (B^{1+q} in GF(q)) and the definition of t.
Now c^{q-1} = -zeta^i (Section 1) and B^2 - 4AC = n^2 - 4 Nu Nv = m^2
(Lemma DISC of K3111, the one-line antisymmetric-determinant observation:
n^2 - 4 Nu Nv = (u^{q^2} v2 - u v2^{q^2})^2 = m(u,v2)^2 = m^2). Hence

    disc_i * N(c) = 2 t(l) - Tr(zeta^i m^2) = 2 (t(l) - t_P(i)).  QED

**Corollary (tangency, trace form).** Since N(c) != 0: class i is tangent
to l iff disc_i(l) = 0 iff t(l) = t_P(i). This is K3071 Lem 2.2 in the
trace normalization (equivalent to K3051 (2.3) phi_t(s_P) = 2(t - t_P) s_P
via the change of normalization between the K-valued D_c and the GF(q)
trace-form discriminant). Not a new theorem: an independent re-derivation.

**Corollary (profile character formula, trace form).** The classical count
of a binary quadratic over P^1(GF(q)) gives

    profile_l(i) = 2 [chi_q(disc_i) = +1] + [disc_i = 0],

and by (D), chi_q(disc_i) = chi_q(2) chi_q(N(c_i)) chi_q(t - t_P(i)) when
t != t_P. With the norm compatibility chi_q(N(x)) = chi_K(x) and
chi_K(c_i) = chi_K(g2)^{i+h} = (-1)^{i+h} = s_P^{(q+1)/2} (g2 a generator
of K*, s_P = c^{q-1} = zeta^{i+h}), this is exactly K3071 Thm 2.3 with
eps_P = chi_q(2) s_P^{(q+1)/2}. Again a re-derivation, not a new theorem.

## 4. Lemma TWIN of K3099: second independent proof

K3099 Lemma TWIN (proved there directly, via the norm-torus trace fibers
and the classical Jacobi sum) states: twin M-pairs carry exactly the
chi_q(t^2 - N(m^2)) = +1 values and the h asymmetric values t_P are
exactly the chi = -1 side.

With K3109 now proved, the conditional route flagged in the 2215z claim is
complete and gives an independent second proof:

    K3077 Thm SZ   (pair level: twin M-pair iff chi_q(A^2 + BC) = -1)
    K3111          (every non-spread line: chi_q(t^2 - N(m^2))
                     = -chi_q(A^2 + BC))
    K3109 (iv)     (twin t-values = GF(q) \ {t_P}, i.e. the chi = +1 side,
                   via K3071 Thm 4.1 + K3111)
    =>  twin M-pair iff chi_q(t^2 - N(m^2)) = +1, and
        {t_P} = {t : chi_q(t^2 - N(m^2)) = -1}   (Lemma TWIN).

The two proofs are independent: K3099 argues through the norm-1 torus and
trace fibers (Lemma MU), the route above through the deck-side 2x2 minors
(K3077) and the bridge identity (K3111). Note the route also needs the
counting consistency (h values on each side, |GF(q)| = 2h+1 with t^2 = N
having the two roots +-sqrt(N(m^2)) excluded as N(m^2) is a nonsquare,
K3099 (ii)); both sides have h elements, matching Thm 4.1.

## 5. Numeric verification (independent implementation)

`scripts/verify_disc_identity.py` checks the chain over **all** non-spread
line orbits (both orbits of every M-pair, not only rep lines) and all
q+1 classes, for q in {3,5,7,11,13,17,19,23,29,31}:

- **D**: identity (D) at exact equality level (not only zero/nonzero),
  for every orbit x every class.
- **T1**: the tangent class set of every line orbit equals
  {i : t_P(i) = t(l)} and equals {i : profile(i) = 1}.
- **T2**: profile[i] = 2[chi(disc_i) = +1] + [disc_i = 0] for every orbit
  x every class (exact version of the character formula).
- **T3**: twin rep lines have no tangent class; every asymmetric line's
  tangent set is exactly a pair {i, d-i} with t_P(i) = t(l).
- **T4**: t(l) is independent of the normalized basis choice.
- **setEq**: {t_P} = {t : asymmetric line orbits} (Thm 4.1 set level).
- **disj**: twin t-values are disjoint from {t_P} and distinct.
- t_P pair invariance and the t_P convention cross-check against the
  2215z delta_probe conventions (t_P(i) = (q - s_m)/2 form, uc = i+h)
  are asserted internally.

Coverage extends the K3071 kit's t_span.py V3 (rep lines, q <= 23) to all
line orbits and q <= 31, at identity level. Results: **ALL PASS** for all
ten primes; runtimes q=23: ~29s, q=29: ~40s, q=31: ~55s
(outputs/disc_identity_main.json for q <= 19, outputs/disc_identity.json
for q = 23,29,31, outputs/disc_2331.log).

Side observation (q = 5, direct profile inspection): spread lines have
profile 2 on exactly one parity class family (labels i and i+q+1 share
parity since q+1 is even) and are tangent to nothing, consistent with the
spread orbits being M-fixed and outside the t-bijection (m = 0).

## 6. Status

- K3109: conjectured -> **proved** (corollary of K3052 Thm B + K3071
  Lem 2.2 / Thm 2.3 / Cor 2.4 / Thm 4.1; the 2215z publication missed the
  closure). Numeric evidence of the 2215z kit (rep lines, q <= 31) and of
  the present kit (all orbits, identity level, q <= 31) both stand as
  verification, not as proof.
- K3099 Lemma TWIN: now has two independent proofs (K3099 direct;
  K3077 SZ + K3111 + K3109 route).
- The 2210z tau-bijectivity theorem: independent re-proof recorded
  (Section 2, Corollary).
- No new K-numbers are introduced.
