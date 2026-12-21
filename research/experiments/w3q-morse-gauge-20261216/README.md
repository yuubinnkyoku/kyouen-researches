# w3q-morse-gauge-20261216 — round 113

Rounds 106–108 built a five-complex diamond around the coinvariant complex of a board
with a subgroup `H` acting, and pushed it until the matrices got too wide.  The obvious
next move is Morse theory: find an `H`-invariant matching, cancel pairs of cells, and read
`H_*(Q)` off the survivors.  This round asks whether that move is available, answers no on
the rows that matter, and measures how far the non-equivariant version gets instead.

## 1. The lemma

`X` a finite simplicial complex, `H` finite acting simplicially, `C` its simplicial chains
on the `H`-invariant basis.  A **matching** is a set of pairs `(σ, τ)` with `σ` a
codimension-one face of `τ`, each cell in at most one pair.  It is `H`-invariant when the
set of pairs is.

**Lemma.** If `(σ, τ)` is a matched pair, then `Stab(σ) = Stab(τ)` — as subgroups, not
merely with equal order — and `gσ ↦ gτ` is a well defined bijection `Hσ → Hτ`.  Hence
`|Hσ| = |Hτ|`.

*Proof.* Take `(σ, τ)` matched and `h ∈ Stab(σ)`. Then `(hσ, hτ) = (σ, hτ)` is a matched
pair, and `σ` has exactly one partner, so `hτ = τ`. Symmetrically `hτ = τ` gives
`hσ = σ`. So `Stab(σ) = Stab(τ)`, the map `gσ ↦ gτ` is well defined, and it is a
bijection because its inverse is `gτ ↦ gσ`. ∎

Acyclicity is not used.  The pointwise refinement is also free: if `h` fixes `σ`
pointwise it fixes every face of `σ`, and since it preserves `τ` it fixes the one vertex of
`τ` outside `σ`.

**Consequence.** An `H`-invariant matching cancels whole orbit pairs, and only pairs whose
stabilisers *coincide*.  A cell in an orbit of size `m` can only be cancelled against a
cell in an orbit of size `m`; in particular the summand orders `|Stab_O|` that make up
`Q_k = ⊕_{live O} Z/|Stab_O|` change only by deleting equal pairs.

The lemma is elementary and not new.  In substance it is in Donau, *Equivariant Algebraic
Morse Theory* (arXiv:1803.09098), Remark 3.2 and Lemma 3.3, which prove `a ≺ gb ⟹ gb = b`
and that `∂: span(Gb) → span(G∂b)` is an isomorphism; Freij's equivariant discrete Morse
theory (Discrete Math. 309 (2009) 3821–3829) implies it for `G`-CW complexes.  What is new
here is only the measurement below.

## 2. The gauge corollary, in the direction that holds

`K2467`'s gauge identity, re-measured by round 106 on 291,440 positions, is

```
|O| * A[W][O] == |W| * dH[W][O]
```

so `dH[W][O] = (|O|/|W|) * A[W][O]`.  Three consequences, and one that does **not** hold:

1. If `|O| = |W|` the factor is 1 and `dH[W][O] = A[W][O]` entry for entry.  Measured on
   every row small enough to build `dH` from the orbit sums: `equal_block_mismatches = 0`.
2. If `A[W][O] ∈ {±1}` and `|O| ≠ |W|`, then `dH[W][O] ∉ {±1}`.  An equivariant
   cancellation is a unit pivot on both sides, so by the lemma it can only happen on an
   equal-size block — and there the two matrices agree anyway.
3. The converse **fails**: `dH` can be a unit where `A` is not.  With `|O| = 1`,
   `|W| = 2`, `A[W][O] = 2` we get `dH = 1`.  The census finds this on 9 of 32 rows, so
   "the unit positions of `A` and `dH` coincide" is false and is not claimed.

What survives is one-directional: **an `A`-unit at unequal orbit sizes cannot be used
equivariantly**, because its invariant partner is not a unit.

## 3. The census

`output/census.json`, 32 rows = 4 boards × 2 sides × (`G`, `Sylow2`, `Sylow3`, `Sylow5`).
`units` counts positions of `A` equal to `±1`; `equal` counts those that also sit on
`|O| = |W|`; `match` is a maximum matching of the `equal` positions within one degree;
`steps` is how many Schur steps §4 removed.

| board | side | `H` | orbits | units | equal | match | steps |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `doily` | `M` | `Sylow5` | 35 | 73 | 73 | 21 | 14 |
| `doily` | `M` | `Sylow2` | 9 | 11 | 3 | 2 | 4 |
| `GQ(2,4)` | `delta` | `Sylow5` | 559 | 2039 | 2031 | 338 | 276 |
| `GQ(2,4)` | `delta` | `Sylow2` | 13 | 11 | 3 | 2 | 4 |
| `W(3,3)` | `M` | `G` | 8 | 2 | 1 | 1 | 2 |
| `W(3,3)` | `M` | `Sylow2` | 626 | 2896 | 2825 | 388 | 300 |
| `W(3,3)` | `M` | `Sylow5` | 7996 | 39532 | 39528 | 5228 | 3993 |
| `H(3,4)` | `M` | `G` | 5 | 1 | **0** | 0 | 1 |
| `H(3,4)` | `M` | `Sylow2` | 560 | 2058 | 1873 | 353 | 266 |
| `H(3,4)` | `M` | `Sylow5` | 14377 | 73020 | 73020 | 9913 | – |
| `H(3,4)` | `delta` | `G` | 7 | 1 | **0** | 0 | 1 |
| `H(3,4)` | `delta` | `Sylow5` | 20429 | 107347 | 107343 | 13585 | – |

Totals: 58,600 orbits, 289,723 units, 288,282 equal-size units, `d2_bad = 0`.

The two readings that matter.

**The obstruction bites hardest exactly where the torsion lives.**  On `H(3,4)/M/G` and
`H(3,4)/delta/G` there is one unit position and **none** of them is an equal-size pair, so
by the lemma *no `H`-invariant acyclic matching can cancel a single pair* on those rows.
Those are the rows where `K2468` derived `H_5(Q) = Z/9`, `H_4(Q) = Z/6` and the zero
inclusion `H_4(im t) → H_4(C^H)`.  The two `W(3,3)/G` rows allow at most one pair out of
four available halves.  So equivariant Morse compression is not merely slow there, it is
empty.

**It barely bites on the Sylow rows.**  `equal/units` is 99.6–100% for `Sylow5` and 91–98%
for the large `Sylow2` rows.  The obstruction is stratified by the group, not absolute:
`muse-ember-1.1-free` is right that a free action compresses in the ordinary way, and the
census shows the Sylow5 rows are close to that regime.  On those the binding constraint is
the orbit count, not the lemma.

## 4. What is available instead: the one-pair Schur step

For a complex of free `Z`-modules, take `τ ∈ C_k` and `σ ∈ C_{k-1}` with
`ε = ⟨σ, dτ⟩ = ±1`.  Put

```
d'x = π_{≠σ}(dx - ε^{-1}⟨σ, dx⟩ dτ)      for x ∈ C_k, x ≠ τ
d'y = dy with the τ-coordinate deleted    for y ∈ C_{k+1}
delete the σ-column of d_{k-1}, leave the other differentials alone
```

and drop `σ, τ`.  This is a basis change followed by deleting a contractible pair, so
`H_*` is unchanged.  It is *not* an equivariant matching: it corresponds to a matched pair
of cells only when `|O_σ| = |O_τ|` (§1).

Validity is measured, not assumed:

- 746 random complexes (`d^2 = 0` by construction, entries in `{±1, ±2}`, two and three
  matrices): 0 disagreements between `H_*` before and after.
- four synthetic known answers: the 3-cycle keeps `H_1 = Z`, the filled triangle collapses
  to a point in three steps, `Z --3--> Z` keeps `Z/3` and cancels nothing, the degenerate
  two-vertex case is handled.
- **17 real rows** compared against the full Smith normal form: 0 disagreements
  (`collapse_verified = 17`, `collapse_disagrees = 0`).  Across the 29 rows small enough to
  run, 7,653 steps delete 15,306 cells.

Two failure modes were found while building it, both my own and both now pinned by tests:
tracking the surviving label in the wrong degree, and forgetting to drop the cancelled
cell's row from the matrix above.  The first produced a spurious `H_1 = Z` on a filled
triangle; the second leaves a stale reference.  A third claim — that the step is *not*
homology preserving, with a torsion counterexample — was wrong: I had hand-computed a
quotient instead of the Schur-correction, and `muse-ember-1.1-free` recomputed both
readings and rejected my version.  No counterexample to the step exists in this round's
data.

## 5. What is not claimed

- **No orbit Morse inequality.** `m_k ≥ b_k` is false when `m_k` counts critical *orbits*:
  `H` acting freely and transitively on `|H|` isolated vertices gives `m_0 = 1` but
  `b_0 = |H|`.  The correct forms weight by `[H:S]`,
  `b_k ≤ Σ_(S) m_{k,(S)}[H:S]`, or pass to `dim H_k(X^K;Q)` and the Burnside-ring Euler
  characteristic (Brown, *Invent. Math.* 27 (1974)).  The `critical_lower_bound` field is
  only a combinatorial cap on how many pairs any matching could use,
  `orbits − 2·min(Σ_deg match, ⌊orbits/2⌋)`, and the `min` is needed because one orbit can
  be used in two different degree pairs; without it the bound goes negative, which is how
  the error was caught.
- **No equality of unit sets.** See §2.3, 9 rows.
- **No claim about `Q`'s torsion being unreachable in general.** Equal-pair cancellation
  does remove equal summands; what fails is cancelling *across* stabiliser strata.
- The round does not compute any row that was previously out of budget.  The `Sylow5` rows
  are too wide for both the collapse and the exact SNF in the time used here.

## 6. Mutation coverage, and the bug it caught in itself

`mutate.py` applies one textual break at a time and requires the named test to fail.
Ten mutants: nine are caught, one is recorded as **equivalent** rather than deleted.

The equivalent one: replacing `size_below == size_o` by `>=` changes nothing, because no
unit position of `A` has a strictly larger lower-degree orbit size. Checked on 8 rows
covering all four boards and both sides: `greater = 0` in every one. A mutant that cannot
fail is a statement about the data, so it is kept with that reason attached.

Two rounds of survivors were real and both were mine.

- The first three survivors were **unobservable by construction**: the tests read the
  stored artifact, so a mutation in the driver could not change anything they looked at.
  Fixed by moving the comparison into `engine.equal_block_mismatch` and testing it
  directly, and by adding a two-row, no-limit identity test.
- The next two survivors were the **same-width** mutants, `==` to `!=` and `==` to `>=`.
  They survived because the file size did not change, so `__pycache__` served the previous
  bytecode: the mutant never ran. Exactly the two same-width mutants survived, which is
  what gave it away. `mutate.py` now clears `__pycache__` and runs with `-B`.

That is the second time in this round that a plausible-looking excuse for a survivor was
wrong. Both times the data settled it.

## 7. Files

| path | role |
| --- | --- |
| `engine.py` | orbit sizes, unit scan, iterative matching, `d2` gate, Schur step |
| `run.py` | the 32-row census, canonical `output/census.json` |
| `test_morse.py` | synthetic, random, real-row and artifact tests |
| `mutate.py` | one textual break per behaviour, requires the named test to fail |
| `output/census.json` | the artifact, `sha256 c18f15382eb874c50f24f2ef9561…`, byte identical on a second run of the final driver |
| `output/oc-deepseek.txt`, `output/oc-muse.txt` | opencode audits |

The artifact was regenerated from the final code and compared byte for byte with the
first build: identical.  It carries no timings, no floats and sorted keys, which is what
makes that possible.

The audits: `deepseek-v4.1-flash-free` and `muse-ember-1.1-free` were given the lemma, the
gauge corollary, the Schur step and the orbit-Morse question.  `muse` returned the
corrections adopted above (C2 overreach, C3 one-directionality with the `A = 2` example,
C4 rejection of my counterexample, C5 attribution to Donau, C6 the false orbit inequality).
