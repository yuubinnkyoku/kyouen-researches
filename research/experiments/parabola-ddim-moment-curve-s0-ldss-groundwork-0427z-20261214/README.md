# LD-s(a,c,s,t): the s-generalized left-drift family (chain
# idx 20 closed; the LAST unclassified census state)
(s0, 0427z); the published Theorem LD (K2305) family
generalized from s in {0,1} to the full natural domain
s >= 0, closing the unique census member state that solved NO
published family; inc closed form PROVED as a 4-variable
polynomial identity whose s=0/s=1 specializations are exactly
the two published K2305 forms; grammar finite-verified
byte-exact on a 1,966-point box (the universal symbolic
sufficiency proof is the declared next task, design below)

Kit date: 2026-12-14 (fast lane, s0 parabola moment curve),
continuation of the 0337z/0402z/0414z session (K2305 Theorem
LD, K2306 Theorem XR + Addendum-10 erratum, K2307 Theorem HD).
Main at session start: a2d8259c (K2307 publish).

## What this kit establishes

1. **The census outlier (motivation)**.  Classifying every
   member state of the 25 published no-V chains against the
   four published family forms RS / LD / XR / HD (shape
   solve, relation not imposed; scripts/classify25.py), of
   the 99 census member slots exactly ONE solves no family:

     chain idx 20, m=20:  [[-4,-4], [-2,0], [2,2], [6,80]],

   which needs s=2, one step outside the published LD domain
   s in {0,1}.  Chain 20 is the line (a,s) = (7,0)@16,
   (5,1)@18, (3,2)@20 (a+2s = 7, c = 2, t = 0); its first two
   members are published LD instances, the third is the
   unique census outlier.

2. **The LD-s family form**.  The published form with the
   domain wall s in {0,1} removed:

     LD-s(a,c,s,t)(m) = {-(a+1)} u [-c,-c+s] u [s,s+t]
                        u [4+s+t, 4m],
     domain a > c >= 2, s >= 0, t >= 0,
     relation  m = a + (s+1)c + 2s + 3t + 7.

   At s=0 and s=1 the relation is EXACTLY the two published
   K2305 relations (a+c+7+3t and a+2c+9+3t), so LD-s contains
   published LD (byte-exact on 8 sample points including far
   ones, Part B); the genuinely new content is s >= 2.

3. **Constructive grammar (finite-verified, Part G; the
   universal symbolic proof is the next task)**.  The
   published LD grammar with the s=1 block repeated s times:

     (0,0), (0,1)^a, (1,1), (1,2)^c, (2,2), (2,3),
     [(2,3)^(c-1), (2,2), (2,3)]^s, [(3,3), (3,4)]^t.

   Verified byte-exact on the box s in [0,6] x c in [2,8] x
   t in [0,4] x a in [c+1,c+8] plus 6 far spots (1,966
   replays): state == LD-s form, path inc == norm inc ==
   closed form.  The structure was found by BFS path
   extraction at the s=2 census instance; the BFS-discovered
   paths of ALL 12 members of chains 15/17/18/20 match this
   template exactly at their (a,c,s,t).

4. **inc closed form (Part X, PROVED, exact algebra)**.  By
   the norm identity inc = sum(state) - sum(W(m)) with
   Faulhaber telescoping (valid for negative block bounds
   too), as a coefficient-exact 4-variable polynomial
   identity in (a,c,s,t):

     inc = m^2 + (a+1)^2 + sum_{i=0}^{s} (c-i)^2
           - (s+t+1)^2 - (s+t+2)^2 - (s+t+3)^2 - F(s-1)

         = m^2 + (a+1)^2 + sum_{i=0}^{s} (c-i)^2
           - 3t^2 - (12+6s) t - (2s^3+15s^2+73s+84)/6,

   with F(n) = n^3/3+n^2/2+n/6, m = a+(s+1)c+2s+3t+7.  The
   s=0 and s=1 specializations are EXACTLY the two published
   K2305 inc forms (m^2+(a+1)^2+c^2-3t^2-12t-14 and
   m^2+(a+1)^2+c^2+(c-1)^2-3t^2-18t-29), coefficient-exact
   after substituting the respective relations.  Note the
   -F(s-1) term: a naive "three squares at s+t+1..s+t+3"
   extension of the published forms misses it, which is why
   the first B(s)/C(s) fit attempt was off by 7 at s=2
   (C(s) = 3s^2+12s+14+F(s-1) = (2s^3+15s^2+73s+84)/6).
   Numeric grid: 1,008 points, norm inc == closed form.

5. **Census reconciliation (Part B)**.  Chain 20 all 3
   members byte-exact as LD-s(7,2,0,0)@16 (inc 310),
   LD-s(5,2,1,0)@18 (inc 336), LD-s(3,2,2,0)@20 (inc 370);
   the m=20 member solves NONE of RS/LD/XR/HD and LD-s
   solves it.  Full-census re-classification over all 99
   member slots: with the four published families exactly 1
   slot solves none (chain 20 m=20); with LD-s exactly 0 --
   EVERY census state of the 25 published chains is now in
   at least one published family.  Chains 15/17/18 recorded
   as LD-s lines (15: a=c+1, 17: c=2 a-walk, 18: a=c+2, all
   s=t=0; already member-solvable in published LD).  The
   individual-grammar residual drops 8 -> 7 (chain 20 closes
   under the new family content, as 11/12 closed under HD);
   chains 15/17/18 remain LD lines in the residual under
   the project convention (contained in an already-published
   family), though their members are solvable and their BFS
   grammars match the family template -- a bookkeeping
   question recorded for the owner, not a mathematical gap.

6. **Window accounting (Part E, necessity window-computed
   only)**.  Window m in [3,22], BFS cap 20m: 88 domain
   predictions = 85 published (s<=1) + 3 new (s=2):
   (3,2,2,0)@20, (4,2,2,0)@21, (5,2,2,0)@22.  Reachable
   EXACTLY the inc sublevel (the Addendum-10 argument: the
   BFS caps the cumulative PATH inc and inc is
   path-independent): 31 states = 29 published + 2 new.
   The m=21 state sits EXACTLY ON the cap (inc 420 = 20*21);
   the m=22 state is 34 beyond (474 > 440).  No reachable
   LD-s-shape state violates the relation; none outside the
   prediction list.  Census visibility of the two new
   reachable states: (3,2,2,0)@20 IS chain 20's m=20 member;
   (4,2,2,0)@21 is in NO published chain -- an honest
   singleton beyond the census, the first LD-s-only visible
   state.

## Epistemic status

- Grammar: FINITE-verified only (1,966-point box, byte-exact).
  NOT proved universally.  The sufficiency proof is the
  declared next task (design sketch below).
- inc: PROVED (coefficient-exact polynomial identity; no
  fitting anywhere).
- Census closure: byte-exact, machine-verified.
- Necessity (every reachable LD-s-shape state satisfies the
  relation): window-computed only (m in [3,22]).
- NOT claimed: universal sufficiency, necessity beyond the
  window, any statement about 11x11.

## Next task: Part S design (symbolic sufficiency proof)

The planned proof follows the K2305/K2306/K2307 sound
exact-affine prover pattern, with the new difficulty that the
state forms along the grammar are affine in the COMPOSITE
variables (products (s+1)c and (s-j+1)(c+2) appear in block
bounds), so plain per-variable affine minimization does not
apply directly.  Design:

- Block invariant E(sigma,H) = {-(a+1)}, [-c,sigma-c], {sigma},
  [sigma+3,H], [H+2,4m] with the transition
  E(sigma,H) -> E(sigma+1,H-c-1) proved on the box
  {sigma >= 0, H >= sigma+c+5} (the RS composite-coordinate
  pattern): each of the s repeated blocks is one transition.
- The (s+1)c product enters only through the composite
  variable Y = (s+1)c with case-dependent affine lower
  bounds (s >= 1: Y >= 2c; s = 0: Y = c); the
  (s-j+1)(c+2) product via the product lower-bound lemma
  X >= x0 > 0 and Y >= 0 implies XY >= x0 Y.
- Case splits: (i) s=t=0, (ii) s=0, t>=1, (iii) s>=1, t=0
  (the terminal block H = sigma+c+4 substituted exactly),
  (iv) s>=1, t>=1.  The walk loop runs generic w in [1,c-2]
  (VACUOUS at c=2) plus the final w = c-1 (merge-hi exact).
- The t-rounds take the on-curve form M(q) = s+3t+4-2q
  (affine, no products), generic q in [1,t-1] plus the final
  q = t (the y == s exact-equality remainder case).

## Pins and reproduction

- scripts/q20_extract.py (sha256 de8329e2..., the pinned
  extractor: W_blocks, sym_apply, bfs with the cumulative
  path-inc cap), scripts/nov-chains.json (sha256 d7460aa6...,
  the pinned 25-chain census), scripts/classify25.py (the
  classification that found the outlier), scripts/
  ldss_groundwork.py (this kit: parts G/X/B/E, 90,031
  checks, LDSS_GROUNDWORK_OK).
- Run: python3 ldss_groundwork.py (from scripts/; writes
  ../output/ldss-groundwork-log.json).  Two consecutive
  runs byte-identical (verified at publish time).
- check.py/build.py not run (no repo checkout; fast-lane
  convention, disclosed).
