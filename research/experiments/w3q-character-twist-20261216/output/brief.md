Round 108 brief. Work entirely over the integers; no floats, no modular arithmetic
unless stated.

SETUP

Let H be a finite group acting simplicially on a finite simplicial complex with
vertex set X.  For a k-simplex sigma with vertex set V(sigma), and h in H with
h sigma = sigma, let sgn(h, sigma) be the sign of the permutation that h induces on
the ordered vertex list of sigma.  The *oriented* chain complex C has C_k free on the
k-simplices, and H acts by

    h . sigma = sgn(h, sigma) * h sigma .

(This is the convention in which the simplicial differential d is H-equivariant:
d(h.sigma) = h.(d sigma), because d(h sigma) = sgn(h,sigma) h (d sigma).)

For an orbit O of H on k-simplices, pick sigma in O and put S = Stab_H(sigma) and
sgn_O : S -> {+-1}, h |-> sgn(h, sigma).

For a homomorphism eps : H -> {+-1} let Z_eps be Z with h acting by eps(h), let

    C^H_eps = { x in C_k : h.x = eps(h) x for all h in H }   (the eps-isotypic part)

and let C_{H,eps} = C (x)_{ZH} Z_eps be the eps-twisted coinvariants.

CLAIM 1 (the orbit summands).  As Z H-modules, Z.O is isomorphic to the induced
module Ind_S^H Z_{sgn_O} = Z_{sgn_O} (x)_{ZS} ZH.  Consequently, by Frobenius
reciprocity,

    (Z.O)^H_eps  =  Hom_{ZS}(Z_eps, Z_{sgn_O})  =  Z   if eps|_S = sgn_O,
                                                =  0   otherwise
    (Z.O)_{H,eps} =  Z_{sgn_O} (x)_{ZS} Z_eps   =  Z   if eps|_S = sgn_O,
                                                =  Z/2 otherwise.

So with psi_O = eps restricted to S times sgn_O, the same character governs both
sides, and the two sides differ only by Z against Z/2.

QUESTIONS

1. Prove or refute Claim 1.  In particular:
   (a) Is Z.O really Ind_S^H Z_{sgn_O}, including the sign twist?  Write out the
       isomorphism explicitly on the natural bases.
   (b) Is Frobenius reciprocity applicable in the second line?  Induction from a
       finite-index subgroup is both left and right adjoint to restriction; say
       which adjunction you use for each line, and whether the index being finite
       matters.
   (c) Is Z_{sgn_O} (x)_{ZS} Z_eps really Z or Z/2 and nothing else?  The relation
       is (1 - eps(s) sgn_O(s)) x = 0 with 1 - eps(s) sgn_O(s) in {0, 2}; could a
       second relation ever cut it down to 0, or force something like Z/4?

2. Let t_eps : C_{H,eps} -> C^H_eps be the eps-averaging map
       t_eps(x (x) 1) = sum_{h in H} eps(h) (h . x).
   Prove or refute:
   (a) t_eps is well defined (respects the tensor relation) and is a chain map.
   (b) For a psi-live orbit, t_eps([sigma_O]) = |S| * x_O, where x_O is the
       eps-invariant chain of the orbit; for a psi-dead orbit t_eps([sigma_O]) = 0.
   (c) Hence Q_eps = C^H_eps / im t_eps is (+)_O Z/|Stab_O| over the psi-live
       orbits only, and im t_eps is the diagonal lattice diag(|Stab_O|).
   (d) Is t_eps an isomorphism if and only if eps|_S = sgn_O for every orbit?

3. The torsion-Euler product.  Suppose Q is a bounded complex of finite abelian
   groups.  Prove that prod_k |H_k(Q)|^{(-1)^k} = prod_k |Q_k|^{(-1)^k}, and say
   precisely where boundedness is used.

4. Counterexample hunting.  Try to build a small H, a small complex and a character
   eps such that eps = 1 and eps = the sign character give genuinely different
   homology, and check Claim 1 and question 2 on it by hand.  A useful tiny case:
   H = C_2 = {1, t} acting on two vertices a, b swapped by t and on one edge e
   between them, so t.e = -e and d e = b - a.  Hand computation gives

       C^H        = (0 -> Z)          H_0 = Z,   H_1 = 0
       C^H_sgn    = (Z --(-1)--> Z)   H_0 = 0,   H_1 = 0
       C_H        = (Z/2 --0--> Z)    H_0 = Z,   H_1 = Z/2
       C_{H,sgn}  = (Z --(-2)--> Z)   H_0 = Z/2, H_1 = 0

   Check these four by hand, and say whether they support or undermine Claim 1.

5. State, in one sentence each, which of the claims you regard as proved, which as
   merely checked, and which as still open.  Do not overstate: reproducibility of a
   number is not a proof.

Answer with your own reasoning.  If a claim is false, give the smallest witness you
can and say exactly which line fails.
