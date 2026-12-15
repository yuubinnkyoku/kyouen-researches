# w3q-character-twist-20261216

Round 108.  Rounds 88 and 104--107 built five complexes around a finite group `H`
acting on the cap complex `C`:

```
D  =  ker t        the dead orbits            orders 2
L  =  C_H / D      = im t                     orders 0
C_H                coinvariants               orders 0 and 2, block [[A,0],[B,E]]
C^H                invariants                 orders 0, differential d^H
Q  =  C^H / im t   the obstruction complex    orders |Stab_O|
```

Every one of them used the **trivial** coefficient system.  This round replaces it by an
arbitrary homomorphism `eps : H -> {+-1}` and asks which of the published statements are
statements about the board and which are statements about the trivial character.  The
answer is uncomfortable: the complex `Q`, the differential `d^H` and the invariant
homology are all genuinely `eps`-dependent, and the `Z/6` of `H(3,4)/M/G` -- the number
rounds 105 and 107 built the `Z/9` story around -- **is not there at all for the sign
character**.  What survives is the orbit-summand theorem, which is why it is the only
thing stated as proved below.

## The theorem: one character governs both sides

`H` acts on the `k`-chains, which are free on the `k`-simplices, in the oriented
convention `h . sigma = sgn(h, sigma) h sigma`, where `sgn(h, sigma)` is the sign of the
permutation `h` induces on the vertices of `sigma`.  This is the convention in which the
simplicial differential is `H`-equivariant, and it is the one rounds 88--107 already use
(a stabiliser element of odd sign kills the invariant chain).  For an orbit `O` take
`sigma` in `O`, `S = Stab_H(sigma)`, and `sgn_O : S -> {+-1}`, `s |-> sgn(s, sigma)`.
That is a character, because `S` permutes the vertex set of `sigma`.  Then `Z.O` is the
induced module:

```
Z.O  =  Ind_S^H Z_{sgn_O}  =  Z H (x)_{ZS} Z_{sgn_O}
Phi(h (x) 1) = h . sigma
```

well defined because `Phi(hs (x) 1) = hs . sigma = sgn_O(s) h . sigma`, and an
isomorphism on the two natural bases.  Frobenius reciprocity (induction from a
finite-index subgroup is both left and right adjoint to restriction) then gives, for
`psi_O = eps|_S * sgn_O`,

```
(Z.O)^H_eps    =  Hom_{ZS}(Z_eps, Z_{sgn_O})  =  Z     if psi_O = 1
                                              =  0     otherwise
(Z.O)_{H,eps}  =  Z_{sgn_O} (x)_{ZS} Z_eps    =  Z     if psi_O = 1
                                              =  Z/2   otherwise
```

and nothing else: for invariants a map is determined by `m = f(1)` subject to
`eps(s) m = sgn_O(s) m`, which kills `m` outright when the characters differ; for
coinvariants the single relation is `(sgn_O(s) - eps(s)) xi = 0` with coefficient `0` or
`+-2`, so the group is `Z/I` with `I` inside `2Z`, hence `Z` or `Z/2`.  A second relation
cannot produce `Z/4`, and cannot force `xi = 0`, because `2` alone is already allowed.

So a **single** character `psi_O` decides both sides, the two sides differ only by `Z`
against `Z/2`, and `eps = 1` is round 88.  Two consequences are worth separating:

* The `eps`-averaging map `t_eps(x (x) 1) = sum_h eps(h) (h . x)` is a well defined chain
  map into `C^H_eps`, and on an orbit it is `Z --x|S|--> Z` when `psi_O = 1` and
  `Z/2 --0--> 0` when not.  Hence `Q_eps = C^H_eps / im t_eps` is `(+)_O Z/|Stab_O|`
  over the `psi`-live orbits, and `im t_eps` is the diagonal lattice.
* `t_eps` is an isomorphism **iff every simplex stabiliser is trivial**, i.e. iff the
  action is free.  Liveness alone is not enough: a live orbit with `|S| > 1` scales by
  `|S|`.  The first draft of this round's brief said "iff `eps|_S = sgn_O` for every
  orbit", which is liveness only, and both `opencode` models refuted it with the same
  witness (`C_2` acting trivially on one vertex: `t([v]) = 2v`).  The corrected statement
  is what appears above, and the mistake is recorded rather than quietly fixed.

Nothing here is `eps = 1`-specific, so the `|H|`-divisibility of K2114 and the
localisation of K2420 do not move: `Q_eps` has summand orders `|Stab_O|`, hence

```
p does not divide |H|   =>   Q_eps (x) Z_(p) = 0   =>   H_*(C^H_eps)(p) = H_*(C_H,eps)(p)
```

for **every** character, by the same chain-level argument as round 107.  That is the one
part of the picture the twist leaves alone, and it is a statement about `|H|`, not about
the board.

## What moves, and how far

52 rows are computed exactly: 18 with the trivial character (which reproduce round 107's
published rows digit for digit, the main regression gate) and 34 with a nontrivial one.
Zero gate failures, and the torsion-Euler product `prod |H_k(Q)|^{(-1)^k}` matches
`prod |Q_k|^{(-1)^k}` on all 52 -- a bookkeeping check, since that identity holds for any
bounded complex of finite abelian groups and its right-hand side is computed from the same
`|H|/|orbit|` (see the limits below).  The character group is computed, not sampled: a
character to `{+-1}` is an `F_2`-valued homomorphism, one breadth-first pass records the
exponent parity of every element, every Cayley edge yields a relation, and the characters
are the sign vectors orthogonal to their span.  The counts are a small piece of group
theory on their own:

| board | group | `|H|` | `#Hom(H,{+-1})` | kernel index |
|---|---|---|---|---|
| doily | `S_6 = Sp(4,2)` | 720 | 2 | 2 (`A_6`) |
| `GQ(2,4)` | `PΓU(4,2)` on 27 lines | 51840 | 2 | 2 |
| `W(3,3)` | `PSp(4,3)` | 25920 | **1** | -- |
| `H(3,4)` | `PΓU(4,2)` on 45 points | 51840 | 2 | 2 |

`PSp(4,3)` is simple, so its only sign character is the trivial one, and the twist is
vacuous on that board; the two `PΓU(4,2)` rows and the doily have exactly one nontrivial
character each.  The Sylow 2-subgroups have eight characters each, which is what makes
them the interesting rows below.

`C_H` and `Q` differ between characters in **10 of 10** rows that have more than one
character, and `C^H` in 6 of 10.  The sharpest case is the flagship board, `H(3,4)`
against the whole group `G`:

```
H(3,4)/M/G        eps = 1                          eps = sign
  H_0(C^H)        Z                                0
  H_4(C^H)        Z/6                              0
  H_2(C^H)        0                                Z/3
  H_5(C^H)        0                                Z/3
  H_4(L)          Z/9                              0
  H_7(L)          0                                Z/9
  H_*(Q)          Z/1152 (deg 0), Z/6 (4), Z/9 (5) Z/3 (2,3,5,6), Z/9 (8)

H(3,4)/delta/G    eps = 1                          eps = sign
  H_0(C^H)        Z                                0
  H_4(C^H)        Z/30                             0
  H_2(C^H)        0                                Z/3
  H_6(C^H)        0                                Z
  H_*(Q)          Z/1152, Z/30 (4), Z/18 (5)       Z/3 (2,3), Z/12 (6), Z/9 (8)
```

Three readings, in increasing order of discomfort.

1. **The `Z/9` is not destroyed, it moves.**  On the coinvariant side the `Z/9` sits in
   degree 4 for the trivial character and in degree 7 for the sign character.  Round 107's
   exact sequence `0 -> H_5(Q) = Z/9 -> H_4(im t) = Z/9 -> H_4(C^H) = Z/6 -> ...` is a
   correct description of the trivial slice and of nothing else.
2. **`Z/6` and `Z/30` are trivial-character artefacts of degree 4.**  The `3` in `Z/6`
   comes from `|Stab_O| = 18 = 2*3^2`; the sign character makes those orbits `psi`-dead
   (their orientation characters are nontrivial) and the `18`-summands leave `Q`
   altogether.  A statement like "the invariant homology of the `H(3,4)` cap complex has
   `Z/6` in degree 4" is therefore not a statement about the cap complex.
3. **The free part is not character-independent either.**  `H(3,4)/delta/G` gains a `Z`
   in degree 6 under the twist, and the doily's `H_0(C^H) = Z` disappears for the sign
   character.  Betti numbers are not a property of the pair (complex, group) without a
   character.

The `Z/8` and `Z/128` that appear in `GQ(2,4)`'s Sylow-2 rows are worth a line: non
elementary torsion at `2^3` and `2^7` was outside the range K2142 recorded, and it is
produced here by `Q_eps` on rows where `Q_1` has only `Z/2`, `Z/4` and `Z/16`.  The set of
orders that appear in `H_*(Q)` over all 52 rows is
`{2,3,4,5,6,8,9,12,16,18,30,48,72,128,648,1152,1920}`, at primes `2, 3, 5` only -- exactly
the primes dividing every `|H|` in the table, as the theorem requires.

## The subgroup lattice is not affordable

Before taking the character axis, this round measured the obvious alternative: the diamond
is a construction on a pair, so every subgroup `K <= H` has its own diamond, and the
family `K |-> (C_K, C^K, Q_K)` is a lattice of them.  Exact Smith forms put the middle of
that lattice out of reach.  The cost is the number of `K`-orbits in the widest degree,
`~ #faces / |K|`:

```
board    faces (delta)                    widest orbits at |K| = 1 / 2 / 4   whole group
doily    (not printed)                    --                                 1-2
GQ(2,4)  27,216,720,1080,648,72           645 / 384 / 216                    1-2
W(3,3)   40,540,3240,9450,13824,10080,2880  6912 / 4752 / 2768               2-3
H(3,4)   45,720,5280,19080,34200,29280,...  17237 / 11604 / 6844            2-7
```

The top of the lattice is cheap and the bottom is not, in exactly the wrong order: the
interesting subgroups (a Sylow, a point stabiliser of order 18) have `widest` in the
thousands.  So the lattice is recorded as a cost frontier, not explored, and the character
axis -- which is free, because it reuses the same orbit partition -- is the one taken.  The
42 skipped rows of the sweep are kept with their sizes for the same reason.

## Limits

* `H_*(Q)` is a finite computation, not a geometric derivation.  The twist explains *which*
  `Z/|Stab_O|` summands survive (the `psi`-live ones) and why the differential changes; it
  does not derive the entries of `d^H` from the cap geometry.  Round 107's open question
  about where the `3` in `d^H_5[0][1] = -3` comes from is still open, and the twist makes
  it sharper rather than easier: that entry is `|O| A[W][O] / |W|` for the character at
  hand, so the `3` is a ratio of orbit sizes times an incidence count, and both change with
  `eps`.
* The theorem is about complexes of *permutation* modules with the oriented action.  A
  general complex of free `Z H`-modules has no orbit decomposition and nothing here applies.
* The liveness criterion is gated against the whole group at each orbit representative
  (`gates_eps` step 3).  Which gates are actually driven is worth stating precisely,
  because the first version of this round's suite was vacuous for five of them and the
  auditor proved it by deleting them: gates (1) `im t_eps = L_eps`, (2) `C = 0`,
  (3) the liveness scan and (6) the `|H|`-prime localisation now have tests that fail
  when the gate is suppressed (verified by mutation: filtering `failures` down to gate
  (3) alone breaks three tests).  Gates (4) `Q` free part, (5) `D` odd torsion and
  (7) the torsion-Euler mismatch are *structural*: they cannot fire unless the model
  itself is wrong, and they are not claimed as tested.
* The torsion-Euler product is a tautology for any bounded complex of finite abelian
  groups, and gate (7) computes its right-hand side from `meta["q_orders"]`, i.e. from
  the same `|H|/|orbit|` that gate (3) independently re-derives.  So it is a
  bookkeeping consistency check between `q_orders` and `exact_homology`, not evidence
  for the orbit-summand theorem.  It is stated that way in the item.
* 42 of 94 rows are out of budget and are recorded as skipped with their size, and the
  skipped ones are systematically the large 2-group rows (`W(3,3)` and `H(3,4)`
  Sylow 2, orbit counts 192--333) where the twist would do the most work.  Every
  computed row is a small-orbit-count row, so the character-dependence findings are
  established where the complexes are small.  `W(3,4)`, `H(3,9)` and `q >= 5` are
  untouched, and the `PSp(4,3)` rows carry no twist at all.
* The free action criterion is a statement about `t_eps`; it says nothing about the
  homology being untwisted, and finding 3 above shows the homology does move even when the
  action has large stabilisers everywhere.

## The `opencode` check and the auditor

`output/brief.md` was sent to `opencode` with `muse-ember-1.1-free`
(`output/oc-muse.txt`) and `deepseek-v4.1-flash-free` (`output/oc-deepseek.txt`).  Both
proved the orbit-summand theorem, both wrote out the induced-module isomorphism including
the sign twist, both checked the four hand complexes of the `C_2` witness and got the same
groups, and **both independently refuted the "iff" of question 2(d)**, with the same
corrected criterion (all stabilisers trivial).  Deepseek added the explicit inverse of the
induction isomorphism and confirmed that the finite index is what lets induction serve as
the right adjoint.

An independent auditor then re-derived the character groups by a different route
(normal closure of the commutators, then `|Hom(H,{+-1})| = |{h : h^2 in H'}|/|H'|`):
16 of 16 rows agree with `characters()`, including all eight Sylow 2-characters on four
boards.  It also rebuilt `C^H_eps` and `C_{H,eps}` from the definitions -- the common
kernel of `M_k(h) - eps(h)`, and the coinvariants by Smith form of the relation lattice --
for `C_4` on a 4-cycle, `C_2` on a triangle and `V_4` on a tetrahedron, with every sign
character, and matched the code's chain groups and homology degree by degree.  Three of
the defects this round fixed came from these transcripts and the audit: the false 2(d),
the duplicate rows the sweep emitted when it restricted `G`'s characters to a subgroup,
and five vacuous gate tests.

## Files

| file | role |
|---|---|
| `twist.py` | characters, the `eps`-twisted bundles and blocks, the five complexes, the gates, the sweep |
| `test_twist.py` | 26 controls: the hand witness, character completeness and group closure, the round 107 regression, and one test per gate that can fire |
| `analyse.py` | the comparison the tables above quote |
| `output/twist.json` | 94 rows: types, `Q` orders, torsion-Euler pairs, failures, sizes of the skipped rows |
| `output/brief.md` | the self-contained brief sent to `opencode` |
| `output/oc-*.txt` | the two `opencode` transcripts |
| `audit108/` | the independent auditor's scripts and outputs: characters by the abelianisation route, `eps_blocks` vs the definitions on three small cases, and the mutation that exposed the vacuous gate tests |
| `run.log` | the sweep log, including the aggregate |
