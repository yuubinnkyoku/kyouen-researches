# Round 90 — the localisation filter: where the torsion of this project comes from

Five rounds built thirty-two twisted homology vectors. Rounds 85 and 86 found torsion and could
not say where it came from; round 89 counted ninety-four of them and recorded that every torsion
prime divides the order of the group acting, "an observation over 32 rows, not a theorem, and it
has no mechanism in this round". This round supplies the mechanism for that one statement, and
it also contains a claim that was published in draft and then withdrawn. Both are below.

## Lemma 1, which is the theorem

> Let `H` be a finite group and `p` a prime not dividing `|H|`. The map `1 ↦ (1/|H|) Σ g` splits
> the augmentation `Z_(p)[H] → Z_(p)`, so `Z_(p)` is a direct summand of `Z_(p)[H]`, so it is
> projective, so both `(-)^H` and `(-)_H` are exact on `Z_(p)[H]`-modules. For any complex `C` of
> `Z[H]`-modules,
> ```
> H_*(C_H) (x) Z_(p)  =  (H_*(C) (x) Z_(p))_H
> H_*(C^H) (x) Z_(p)  =  (H_*(C) (x) Z_(p))^H
> ```

So a prime coprime to `|H|` cannot be *created* by the twist. It can be destroyed — the right-hand
side is a quotient of the `p`-primary part — and an earlier draft of this file said "neither
created nor destroyed", which is false: `Z/7` under a `Z/3` acting by `×2` has trivial
coinvariants.

> **Census (computed here).** All eight untwisted cap complexes have free homology.

With a torsion-free `C` the right-hand side is free, so the `p`-torsion vanishes for `p` coprime
to `|H|`. Hence:

> **Theorem.** Every torsion prime of `H_*(C_H)` and `H_*(C^H)`, for every one of the eight cap
> complexes and every subgroup of the acting group, divides `|H|`. On a row whose group order is a
> `q`-power the torsion is `q`-primary, and the prime search on these four boards is closed: a
> subgroup of a group of order `2^a 3^b 5^c` has order dividing `2^a 3^b 5^c`, so no subgroup can
> ever produce a prime outside `{2,3,5}`.

That is round 89's observation, promoted from a count over 94 vectors to a statement about every
subgroup and every prime.

## Lemma 2, which is only true for cyclic modules

> For a *cyclic* `p`-power module `Z/p^e`, a `q`-group (`q != p`) acts through `Aut(Z/p^e)`, of
> order `p^(e-1)(p-1)`, so `q` not dividing `p-1` forces the action to be trivial.

**The word cyclic is not removable, and an earlier draft of this file stated the lemma without
it, which is false.** `GL_2(F_2)` has order 6, so `q = 3` acts nontrivially on `(Z/2)^2` while
`3` does not divide `p - 1 = 1`; the order-3 element fixes only the zero vector.
`lemma2_noncyclic_counterexample` builds it and a test pins it.

Lemma 2 is also *redundant* for the theorem: Lemma 1 alone gives "only `q` on a `q`-power row",
because a `q`-power order is not divisible by any other prime. So Lemma 2 is recorded as a remark
about why a surviving class survives, and it is tested only where it is true.

Two further facts about it, both measured:

- For cyclic modules a nontrivial action of a `q`-group with `q != p` makes `a - 1` a unit modulo
  `p^e`, so it kills the invariants *and* the coinvariants. Nothing survives a nontrivial cyclic
  action. `Z/9` under `x ↦ 8x` is the smallest case.
- The converse fails for a different reason: `q | p-1` permits a nontrivial action but does not
  force one, and in a non-cyclic module a nontrivial action need not kill. `Z/5 ⊕ Z/5` under
  `diag(-1,1)` has an order-2 action and its coinvariants are `Z/5`.

## The census, done a second way

Round 84's argument is a Morse collapse: two independent schedules cancel 50,856 cells of
`Delta(H(3,4))` and reach a complex whose differential is identically zero, and a complex with a
zero differential has `H_p = Z^(c_p)` and nothing else. This round does not use that machinery at
all. It builds the untwisted complex as the trivial-subgroup orbit record and computes
`dim H_k(;F_p)` by sparse elimination over `F_p`, on every face.

| board / side | faces | `b` | `dim H_*(;F_p)` at `p = 2,3,5,7` |
|:--|--:|:--|:--|
| doily / Δ | 191 | `[1,0,10,0,0]` | `[1,0,10,0,0]` at all four |
| doily / M | 171 | `[1,10,0,0,0]` | `[1,10,0,0,0]` at all four |
| GQ(2,4) / Δ | 2,763 | `[1,0,0,0,26,0]` | `[1,0,0,0,26,0]` at all four |
| GQ(2,4) / M | 2,547 | `[1,0,0,190,0,0]` | `[1,0,0,190,0,0]` at all four |
| W(3,3) / Δ | 40,054 | `[1,0,0,89,1,0,1]` | `[1,0,0,89,1,0,1]` at all four |
| W(3,3) / M | 39,964 | `[1,0,1,0,1,0,1]` | `[1,0,1,0,1,0,1]` at all four |
| H(3,4) / Δ | 102,125 | `[1,0,0,0,387,24,1,0,0]` | `[1,0,0,0,387,24,1,0,0]` at all four |
| H(3,4) / M | 71,885 | `[1,0,0,1796,0,0,0,0,0]` | `[1,0,0,1796,0,0,0,0,0]` at all four |

Eight of eight, and the Euler characteristics agree. The universal coefficient formula is
`dim H_k(;F_p) = rank_k + t_k + t_(k-1)`, so a `p`-summand raises the count in *two* degrees and
equality of the whole vector rules out `p`-torsion in every degree at once — which is why the
comparison is of the vector and not of one degree. The doily is also computed exactly, by the full
integer Smith form, and comes out free in both sides: `[1,10,0,0,0]` and `[1,0,10,0,0]`.

`verify.py` re-runs a piece of this rather than reading it back: it rebuilds the doily and
`GQ(2,4)` complexes and recomputes their mod-`p` Betti numbers from scratch on every invocation.
The four larger boards are only stored. The `GQ(2,4)` *exact* Smith form was in an earlier
configuration of this driver and passed on both sides, but it costs 156 s of pure-Python
elimination on a machine this round shares with two other lanes, and a starved re-run took more
than ten minutes without finishing; it is not in the shipped configuration.

## The ledger, and what a forbidden slot means

32 rows times 4 primes is 128 slots. A slot is **forbidden** when the prime does not divide the
order of the group acting — Lemma 1 predicts it empty — and **allowed** otherwise.

| | forbidden | allowed |
|:--|--:|--:|
| slots | 80 | 48 |
| with a known vector, coinvariant side | 74 | 46 |
| with a known vector, invariant side | 80 | 48 |
| carrying torsion | **0** | 26 and 28 |

The 154 forbidden slots with a known vector are all empty. That gate has an unusual status worth
stating plainly: it cannot fail if Lemma 1, round 84's census and round 89's exact engine are all
correct, so passing it is not evidence for the theorem. It is an *audit* — three bodies of work
produced by different code in three different rounds, and a single nonempty forbidden slot would
have localised an error in one of them. Nothing did.

The 74 rather than 80 is the two rows round 89 recorded as skipped: `H(3,4)/Delta/Sylow2` and
`H(3,4)/M/Sylow2`, above its cell budget. Their forbidden primes are 3, 5 and 7, so six slots have
no vector to inspect. Those six are unknown, not clean.

The allowed slots are the other kind of statement, and the honest reading is that the arithmetic
permits more than the geometry uses: only 26 of 46 and 28 of 48 carry torsion.

## A claim that was withdrawn

An earlier draft of this round read the data through the hyperhomology spectral sequence

```
E^2_(p,q) = H_p(H ; H_q(C))   ==>   H_(p+q)(C_H)
```

and claimed that a torsion class in a degree with `b_k = 0` had to come from group homology in
positive homological degree — 58 records, 39 of them "forced", 19 with a unique bidegree — and
attributed round 86's open `Z/5` to `H_1(Z/5;Z)` and the `Z/3` of `W(3,3)/Delta/G` to `H_2(G;Z)`.
**That is wrong and it is withdrawn.**

The sequence converges to the hyperhomology `C (x)^L_{ZH} Z`, and the comparison map to the strict
quotient `C_H = C (x)_{ZH} Z` is an isomorphism only when `C` is degreewise *projective* over
`Z[H]`. These chain modules are permutation modules on cells, projective only when every
stabiliser is trivial, so the hypothesis fails on every board with a nontrivial action. Degreewise
freeness over `Z` is not enough.

The smallest counterexample, pinned in the test suite: `H = Z/2` and `C = [Z[H] --(1-g)-->
Z[H]]`. Both chain modules are free over `Z`, `H_*(C) = Z ⊕ Z` is free, and the strict
`C_H = [Z --0--> Z]` has `H_1 = Z`. The alleged `E^2` page carries `Z/2` at `(1,0)` and `(1,1)`,
and no differential can remove the `(1,0)` one, because `E^2_(0,1) = Z` is torsion-free. So the
page cannot converge to that.

What survives is arithmetic and not provenance: of the 58 coinvariant degrees that carry torsion,
covering 167 cyclic summands, 39 sit in a degree where the untwisted complex has no homology.
That is a measured fact about this grid and a target for a mechanism. It is not an attribution, and
the two "sources" above are not established; the `Z/3` claim would also have required `H_2(G;Z)`,
which this round never computes.

## The invariant side, and what degree 0 proves

`C^H = Hom_{ZH}(Z, C)` is not a derived object. `C` is degreewise free, which makes it acyclic for
`· (x)_{ZH} Z` but not for `Hom_{ZH}(Z, ·)`, and the sequence that does exist for `Hom` runs to
`RHom_{ZH}(Z, C)`, which is a different complex from `C^H`. An earlier draft said "there is no
spectral sequence converging to `H_*(C^H)`", which is too strong; the correct statement is that
this construction does not give one.

The data says so without being asked. `H_0(C_H) = H_0(C)_H = Z` by right exactness, so the
coinvariant side is free in degree 0 on all 30 computed rows — a structural check on round 89's
block model, and it holds. `H_0(C^H)` is under no such constraint, and it carries torsion on
**14 rows**: all eight `Sylow2` rows, six of the eight `Sylow3` rows, no `Sylow5` row, and no
full-group row.

| row | `H_0(C^H)` |
|:--|:--|
| `GQ(2,4)/M/Sylow2`, `GQ(2,4)/Delta/Sylow2` | `Z (+) Z/2 (+) Z/8` |
| `W(3,3)/M/Sylow2`, `W(3,3)/Delta/Sylow2` | `Z (+) Z/2` |
| `doily/M/Sylow2`, `doily/Delta/Sylow2` | `Z (+) Z/2 (+) Z/4` |
| `H(3,4)/M/Sylow2`, `H(3,4)/Delta/Sylow2` | `Z (+) Z/4 (+) Z/8` |
| `doily/M/Sylow3`, `doily/Delta/Sylow3` | `Z (+) Z/3` |
| `W(3,3)/M/Sylow3`, `W(3,3)/Delta/Sylow3` | `Z (+) Z/3 (+) Z/9` |
| `H(3,4)/M/Sylow3`, `H(3,4)/Delta/Sylow3` | `Z (+) (Z/3)^2` |

`H_0` of a hyperhomology group is a coinvariant group of a module, so it is a quotient of something
free; a torsion `H_0` on the strict invariant side is evidence that this functor is not the derived
one. The count is 14, not the six an earlier draft of the driver's own docstring guessed.

## What this closes, and what it does not test

Closed:

- Round 89's ninety-four-vector observation is a theorem about every subgroup, not a count.
- The round-85 question "which board gives which torsion prime" has an answer that is not about
  boards: the boards give no primes at all, every prime comes from a group order.
- The prime search on these four boards is exhausted. `7` is in the census as the control: no
  group order is divisible by it and no vector carries it.

Not tested, and stated as such:

- The equality form of Lemma 1 has no content on this grid. The right-hand side is free because
  the base is torsion-free, so the equality degenerates to the vanishing already counted. Making
  it bite needs a base complex with torsion at a prime the acting group's index does not have, and
  this grid has neither: the only available tower is `1 ≤ H`, whose base is torsion-free, and the
  Sylow subgroups are not normal, so there is no `H ◁ K` chain either.
- Lemma 2's controls are arithmetic, not chain complexes. The block model of rounds 88 and 89
  represents only `Z` and `Z/2` summands, so it cannot express a `Z/3`-torsion base; the step from
  "the arithmetic forbids" to "the homology obeys" is Lemma 1, proved in the text, not tested by a
  fixture.
- Exponents. `q^e` dividing `|H|` is checked on 46 vectors and follows from `H_p(H;Z)` being
  annihilated by `|H|`, but no sharper bound is claimed and none is visible: the largest exponent
  seen is `9` against `|Sylow3| = 81`.
- Boards `W(3,4)`, `H(3,9)` and `q >= 8` remain untouched, as in rounds 88 and 89.
- "All torsion is group ring" is true in the sense that the untwisted complexes are torsion-free,
  so the twist is the only available producer. It does not say which group-homology class produces
  a given summand; that question is now open again after the withdrawal above, and 39 of the 58
  torsion degrees are the place to attack it.

## Files

- `filter.py` — the two lemmas' arithmetic, the mod-`p` Betti machinery (`fp_rank_sparse`,
  `betti_fp_sparse`, `torsion_free_verdict`), the reading of a homology vector into `p`-primary
  exponents, the cyclic Lemma 2 control, its non-cyclic counterexample, the alive witness, and the
  slot ledger.
- `run.py` — the census, the ledger, the row gates, the closure gate, the degree-0 gate, the
  bidegree observation with its retraction recorded in the artifact, and the Lemma 2 controls.
- `verify.py` — recomputes every aggregate from the stored rows including the digest, re-runs the
  Lemma 2 controls, and re-runs the mod-`p` census on the two small boards from scratch.
- `test_filter.py` — 30 controls: the sparse rank against a separately written dense elimination on
  400 fixed-seed trials; hand complexes whose homology is known (a cycle, a `2`-fold wrap, a `3`-fold
  wrap, a torus made of two loops on one vertex); the universal coefficient asymmetry that makes a
  `Z/3` invisible mod 2 and visible mod 3; two refusals, for a record with dead orbits and for a
  nonempty `B` block; `Z/4` distinguished from `Z/2 (+) Z/2`; the cyclic Lemma 2 sweep; the
  non-cyclic counterexample and the alive witness; the withdrawn spectral-sequence claim as a
  regression fixture; the ledger; and a comparison against round 89's independent mod-2 route.
- `output/filter.json` — the artifact, digest
  `4e2e59a7a13a50d58bb591a958210fb265e499e2b47e3e573a7d542950362d7e`, timing-free and reproduced on
  two independent runs (70.5 s and 68.7 s). It carries `bidegree_retraction` with status
  `withdrawn`, so the withdrawal travels with the data.

## Honest limits

- The census is at `p = 2, 3, 5, 7` on seven of the eight complexes and exact on the doily only.
  It cannot see torsion at a prime above 7 on the seven. On the twisted side the primes are bounded
  by the group orders, which the filter supplies, so the gap is in the *untwisted* census.
- The proof that `Z_(p)` is projective over `Z_(p)[H]` is three lines and is not machine-checked.
  It is also standard, and the audit of this round independently confirmed it needs no
  boundedness, finite-generation or freeness hypothesis.
- Two claims in this round were wrong in draft and were found by the round's own audit: the
  spectral-sequence attribution (withdrawn) and Lemma 2 as stated without "cyclic" (corrected).
  The audit also found a wrong table row, a mislabelled count, a tautological control, a dead-code
  path and a docstring that disagreed with its own output. All are fixed above.
