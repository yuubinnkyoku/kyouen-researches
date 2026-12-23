# The bridge identity: t^2 - N(m^2) = 4 D^2 (A^2 + BC)

Proof note for K3111 (2215z fastlane). Everything below is elementary algebra
in the odd-q norm model; no finite computation is used in the proof.
Numerical checks are listed at the end.

## Setup

Odd prime q. Ambient field F = GF(q^4); K = GF(q^2) is the fixed field of
x -> x^{q^2}; the Frobenius of K/GF(q) is written x' = x^q. Fix:

- g2 = a generator of K*,
- tau in K^- (i.e. tau^{q^2} = -tau), as in the model (`build`),
- tau_K = g2^{(q+1)/2}, kappa = tau_K^2, m^2 = tau^2 * kappa (in K),
- D = g2 - g2' (in K, nonzero).

Points of W(3,q) are the 1-dim GF(q)-subspaces of F (F is 4-dimensional
over GF(q)); the symplectic form is B(x,y) = Tr_{K/GF(q)}((x^{q^2} y - x y^{q^2})/tau).
Lines are totally isotropic 2-subspaces. For a spanning pair {u, v} of a line
set m(u,v) := u^{q^2} v - u v^{q^2} (in K). The line is a *spread* line iff
m(u,v) = 0 (iff the line is a 1-dim K-subspace uK); otherwise it is
non-spread and m(u,v) != 0.

**Normalization.** For a non-spread line l = <u, v> put
s = m(u,v) / (tau * tau_K) and v2 = v / s. Then

  m(u, v2) = m(u,v) / s = tau * tau_K.                     (N)

**Norm form.** For r in GF(q):

  N(r u + v2) = (r u + v2)(r u + v2)^{q^2} = Nu r^2 + n r + Nv,

with Nu = u^{q^2+1}, n = u^{q^2} v2 + u v2^{q^2}, Nv = v2 v2^{q^2}, all in K
(fixed by the q^2-Frobenius).

**Line t-value (deck invariant, as in K3077).**

  t(l) := Tr_K(n n' - 4 Nu Nv') / 2.

Since n, Nu, Nv in K satisfy x'' = x, the trace expands to

  t = n n' - 2 (Nu Nv' + Nu' Nv)  in GF(q).                (T)

**Deck coefficients (K3077).** Write x in K as x = x1 + x2 g2 with x1, x2 in
GF(q); then x - x' = x2 D. Define the GF(q)-minors

  A := Nu2 Nv1 - Nu1 Nv2,   B := n2 Nv1 - n1 Nv2,   C := n2 Nu1 - n1 Nu2.

Equivalently, each anti-invariant 2x2 minor factors through D:

  Nu Nv' - Nu' Nv = D A,   n Nv' - n' Nv = D B,   n Nu' - n' Nu = D C.  (M)

These are the deck coefficients of K3077: the Grassmann relation
B Nu = A n + C Nv (in components; immediate from the 3-vectors-in-2-space
identity det(y,z)x - det(x,z)y + det(x,y)z = 0 with x = Nu, y = n, z = Nv)
matches deck relation D1 of K3077, and the numeric probe reproduces the
K3077 deck tables.

## Lemma DISC (discriminant of the norm form)

  n^2 - 4 Nu Nv = m^2.

Proof. n^2 - 4 Nu Nv = (u^{q^2} v2 + u v2^{q^2})^2 - 4 (u u^{q^2})(v2 v2^{q^2})
= (u^{q^2} v2 - u v2^{q^2})^2 = m(u,v2)^2 = (tau tau_K)^2 = m^2. ∎

## Theorem (bridge identity)

For every non-spread line l with normalized basis (u, v2):

  t(l)^2 - N(m^2) = 4 D^2 (A^2 + BC)   in GF(q),

where N(m^2) = m^2 (m^2)' in GF(q).

Proof. Put a = n, b = Nu, c = Nv (all in K). By Lemma DISC, m^2 = a^2 - 4 bc.
By (T), t = a a' - 2 (b c' + b' c). Expand:

  t^2 = (a a')^2 - 4 a a' (b c' + b' c) + 4 (b c' + b' c)^2

  N(m^2) = (a^2 - 4bc)(a'^2 - 4 b' c')
         = (a a')^2 - 4 a^2 b' c' - 4 b c a'^2 + 16 b c b' c'

  t^2 - N(m^2) = 4 [ b^2 c'^2 + b'^2 c^2 + a^2 b' c' + a'^2 b c
                     - a a' b c' - a a' b' c - 2 b c b' c' ]      (E)

using x'' = x on K throughout. On the other hand,

  (b c' - b' c)^2 + (a b' - a' b)(a c' - a' c)
  = b^2 c'^2 - 2 b c b' c' + b'^2 c^2
  + a^2 b' c' - a a' b' c - a a' b c' + a'^2 b c,

which is exactly the bracket (E). Hence

  t^2 - N(m^2) = 4 [ (b c' - b' c)^2 + (a b' - a' b)(a c' - a' c) ].

By the factorizations (M), b c' - b' c = D A, a b' - a' b = D C,
a c' - a' c = D B, so

  t^2 - N(m^2) = 4 [ D^2 A^2 + (D C)(D B) ] = 4 D^2 (A^2 + BC). ∎

## Lemma CHI-D

D' = g2' - g2 = -D != 0, so D^{q-1} = -1 and

  chi_q(D^2) = (D^2)^{(q-1)/2} = D^{q-1} = -1.

Also chi_q(4) = 1. ∎

## Corollary (square-class fusion)

For every non-spread line l:

  chi_q( t(l)^2 - N(m^2) ) = - chi_q( A^2 + BC ).

Combined with K3077 Theorem SZ (for the rep line of a non-spread M-pair:
twin <=> chi_q(A^2 + BC) = -1), this gives the line-level dichotomy

  twin <=> chi_q( t(l)^2 - N(m^2) ) = +1,

which is the line-level form of K3099 Lemma TWIN and closes the watch item
of K3099 (the exact square-class relation between the deck discriminant
A^2 + BC and the quadratic-character discriminant t^2 - N(m^2)):
t^2 - N(m^2) = 4 D^2 (A^2 + BC), with 4 D^2 a fixed nonsquare.

Remark (conditional route). If additionally the tangent t-value conjecture
holds (K3109: for an asymmetric M-pair rep line j, the tangent class pair
tau_j satisfies t_P(tau_j) = t_j), then K3099's pair-level Lemma TWIN
follows from K3077 Theorem SZ + the bridge: for an asymmetric class pair
P = tau_j, t_P = t_j and chi_q(t_j^2 - N(m^2)) = -chi_q(A^2+BC) = -1
(as the rep line of an asymmetric M-pair has chi_q(A^2+BC) = +1 by Thm SZ),
while twin pairs take the chi = +1 values. K3099 keeps its own independent
proof; this is a cross-check route, not a dependency.

## Numerical verification (not part of the proof)

- `delta_probe.py`: bridge identity on all M-pair rep lines, all
  q in {5,7,11,13,17,19,23,29,31}: bridge_all = True; chi_q(D^2) = -1 for
  all q; per-pair chi pattern (twin => chi_q(t^2 - N(m^2)) = +1) matches
  K3077 Thm SZ / K3099 exactly; t is pair-invariant inside each M-pair
  (t(line a) = t(line b)).
- `bridge_all_lines.py`: the identity on ALL non-spread rep lines (not only
  M-pair rep lines), q in {5,7,11,13,17}: holds on every one
  (10/10, 14/14, 22/22, 26/26, 34/34); exactly 2 spread rep lines per q are
  skipped (m = 0).
- Grassmann/deck consistency: B Nu = A n + C Nv verified in the probe.
