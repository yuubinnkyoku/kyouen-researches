# The cap complex as a G-module (round 63)

Rounds 50-62 asked *which* sets are caps and what *shape* they trace out.
Round 62 produced two complexes per board and a list of Betti numbers — integers,
which forget the symmetry. This round keeps the group.

For a board with collineation group `G` and point set `V`:

    Delta := { C subset V : C is a cap }        the cap complex
    M     := the subcomplex the maximum caps generate

Both are `G`-complexes, so `H_i` carries a `G`-module structure. That structure
is not visible in any count, and it is computable on boards where the rank
computations of round 62 were already at their limit.

| board | group | order | classes | `psi_D(1)` | norm | `psi_M(1)` | norm |
|:--|:--|--:|--:|--:|--:|--:|--:|
| doily | `S_6 = Sp(4,2)` | 720 | 11 | 10 | 1 | -10 | 1 |
| GQ(2,4) | `PGammaU(4,2)` on 27 lines | 51,840 | 25 | 26 | 2 | -190 | 4 |
| W(3,3) | `PSp(4,3)` | 25,920 | 20 | -87 | 8 | 3 | 9 |
| H(3,4) | `PGammaU(4,2)` on 45 points | 51,840 | 25 | 364 | 10 | -1,796 | 84 |

`psi_D`, `psi_M` are the characters of `H_{>=1}(Delta)` and `H_{>=1}(M)`; the
norm is `<psi,psi>`. Positive norms, integer values at every class, and
`psi(1) = sum_i (-1)^i beta_i` against round 62's homology are the gates.

## Theorem 1 — the signed trace formula

For `g` in `G` and a `g`-invariant cap `C`, let `orb(C)` be the number of
`<g>`-orbits inside `C`. Then

    psi(g) := sum_{i>=1} (-1)^i tr(g | H_i) = - sum_{C invariant} (-1)^orb(C),

the empty cap included.

*Proof.* A simplicial map sends the oriented face `[v_0...v_j]` to
`[g v_0 ... g v_j]`, and re-sorting multiplies by `sgn(g|C)`, which is
`(-1)^(|C| - orb(C))` because a permutation of `|C|` points with `orb(C)` cycles
has that sign. So the diagonal entry of `g` on the fixed face `C` is that sign,
and the chain-level sum is

    sum_C (-1)^{|C|-1} (-1)^{|C|-orb(C)} = sum_C (-1)^{orb(C)+1} = -sum_C (-1)^orb(C).

The Hopf trace formula `sum_j (-1)^j tr(g|C_j) = sum_i (-1)^i tr(g|H_i)` and the
triviality of `H_0` then give the stated `psi` (the empty cap supplies the
`-1` that removes `H_0`). QED.

The practical content: `g`-invariant caps are exactly the caps that are unions
of `<g>`-orbits, so the right-hand side is an independent-set count on the
quotient of `V` by `<g>`, with one factor `-1` per chosen orbit. No boundary
matrix, no stabiliser summation, no character table.

**The trap this round documents.** Counting invariant faces *without* the
orientation sign gives `sum_C (-1)^{|C|-1}`, which is the trace of a matrix that
does not commute with the boundary — a class function, but not the character of
any virtual module. It agrees with `psi` at the identity, so an Euler-
characteristic check cannot see it. Both the first implementation in this round
and an independent oracle fell into it, and both were caught by the same gate:
the multiplicity of the trivial character `(1/|G|) sum_g psi(g)` stopped being an
integer. On the doily's `M` the two agree at *every* class, which is why the
error survived a full pass; on `Delta` they differ from the first non-identity
class onwards. `test_capchar.TestDoilyModules` pins both facts down.

## Theorem 2 — promotion

If `H_i(Delta) = 0` for every `i >= 1` except `i = d`, then `psi` is not merely
a virtual character but the character of `H_d(Delta)`:

    tr(g | H_d) = (-1)^d psi(g)    for all g.

Same statement with `psi_M`. This is what turns a computation into an
identification: on a board whose homology is concentrated, the invariant-cap
count *is* the module. It applies to `Delta` and `M` of the doily, and to `M` of
GQ(2,4) and H(3,4) (round 62: one nonzero degree each).

## Theorem 3 — triviality criterion

Suppose every nonzero `beta_i` of `M` equals 1 and `psi_M` is constant on `G`.
Then `G` acts trivially on `H_*(M)`.

*Proof.* Each `H_i` is one-dimensional, so its character is a linear character
`lambda_i`. `psi_M = sum_i lambda_i` (all signs are `+` in even degree; in odd
degree the sign is absorbed into `psi_M`, which is what the data gives). At any
`g`, `sum_i lambda_i(g)` is a sum of `|{i}|` numbers of modulus 1 and equals that
number, so every `lambda_i(g) = 1`. QED.

This applies to W(3,3): `psi_M` is the constant 3 and `beta_2 = beta_4 = beta_6
= 1`. So **`PSp(4,3)` acts trivially on all three homology classes of the
maximum-cap complex** — the opposite of what happens on `Delta`, whose character
takes six distinct values.

## Theorem 4 — nerve duality with coefficients

Round 62's Theorem A is proved by the nerve lemma, which is natural in `G`:
the cover `{sigma_O : O in MAX}` is `G`-stable and its nonempty intersections
are simplices, hence `G`-contractible. So `M` and the nerve `N` are
`G`-homotopy equivalent and

    tr(g | H_i(M)) = tr(g | H_i(N))    for all g, i.

For the doily `N` is `K_6` on the six ovoids (they pairwise meet in one point,
triple intersections are empty), and the gate checks the equality on all 11
classes and, in the test suite, on all 720 elements.

## The doily: the trapping twists by the sign character

Both sides are 10-dimensional and irreducible:

    H_1(M)     = chi^(4,1,1)
    H_2(Delta) = chi^(3,1,1,1) = chi^(4,1,1) (x) sign

so the degree shift that round 62 measured (`tau = 3`, `H_2(Delta)` against
`H_1(M)`) also *twists the module by the sign character*. The two characters
are orthogonal (`<psi_D, psi_M> = 0`), and the relative module is their direct
sum: `0 -> H_2(Delta) -> H_2(Delta,M) -> H_1(M) -> 0` with `H_2(Delta,M) = Z^20`
of round 62.

Four independent routes agree on `H_1(M)`:

1. the signed trace formula on `M`'s 171 faces (Theorem 1);
2. the nerve `K_6` and Theorem 4 — the six ovoids form the *natural* 6-set of
   `S_6` (a transposition fixes 4 ovoids), and `H_1(K_6)` with the orientation
   signs has character `chi^(4,1,1)`;
3. exact rational linear algebra on the chain complexes (`verify_trace.py`:
   `tr(g|H_j) = tr(g|ker d_j) - tr(g|im d_{j+1})`), which gives 10, 2, 1, -2, 1,
   0 on six sample elements for `H_1(M)` **and** 10, -2, 1, -2, 1, 0 for
   `H_2(Delta)` — both sides, and neither uses a character table;
4. hand computation on the transposition: fixed vertices 4, fixed edges 5
   (six fixed with both endpoints fixed, one swapped with sign `-1`), so
   `tr = 1 - (4-5) = 2`.

Route 3 is also the sharpest illustration of the trap: with unsigned faces it
produces a non-integer trace (`122/15`), which is impossible for a permutation
action — the tell-tale of a non-chain map.

The six ovoids form the *natural* 6-set of `S_6`, and this is worth recording
because `S_6` has exactly two transitive actions on 6 points. Build both: the
natural one, and the exotic one on the six one-factorizations of `K_6`. Their
**unsigned** fixed-edge counts agree, so the unsigned character cannot tell them
apart (an independent oracle confirmed this). Their **signed** `H_1(K_6)`
characters do not agree:

| 6-set | `H_1(K_6)` | value at a transposition |
|:--|:--|--:|
| natural | `chi^(4,1,1)` | 2 |
| exotic | `chi^(3,1,1,1)` = `chi^(4,1,1) (x) sign` | -2 |

The doily's nerve gives 2, so the ovoids are the natural 6-set — decided by the
orientation sign, the very ingredient whose omission was the trap above. The two
6-sets produce exactly the two sign-twin characters, and `H_2(Delta)` carries the
twin that `H_1(M)` does not.

## The other boards

- **GQ(2,4)**: `H_4(Delta)` is 26-dimensional with norm 2 (a sum of exactly two
  distinct irreducibles), `H_3(M)` is 190-dimensional with norm 4, and they are
  orthogonal. No invariant classes on either side.
- **W(3,3)**: `H_*(M)` trivial (Theorem 3); `psi_D` has norm 8 and takes six
  distinct values, so `Delta`'s homology is where the action lives.
- **H(3,4)**: `M`'s single degree carries a 1,796-dimensional module of norm 84;
  `Delta`'s virtual character has norm 10 and the two overlap
  (`<psi_D, psi_M> = -19`), so no clean orthogonality there.

## Gates

Every one of them fails loudly rather than silently:

- every generator preserves the collinearity graph, and the generators' closure
  is the whole stored element list (so all elements are collineations without
  testing 51,840 of them);
- the identity row of `psi` equals `sum_i (-1)^i beta_i` with round 62's Betti
  numbers, which are themselves re-read from round 62's artifact in the tests;
- `M`'s f-vector at the identity equals round 62's, recomputed here;
- `<fixed k-faces, 1>` equals the number of `G`-orbits on `k`-caps, computed
  directly by BFS (a Burnside check on the counting machine);
- every character sum in the artifact is an integer, and `|psi(g)| <= sum_i beta_i`;
- `psi` is constant on each conjugacy class (two further members per class);
- the doily's nerve character equals `M`'s on all 11 classes, and
  `H_2(Delta) = H_1(M) (x) sign` as class functions.

## Reproducing

    python run.py            # output/characters.json, sha256 6227f022...
    python -m unittest -v test_capchar      # 25 tests, ~6 s
    python verify_trace.py   # exact linear algebra on H_1(M) and H_2(Delta)

Boards and cap enumeration are imported from rounds 56-62, not copied.

## Limits

`W(3,4)` is out: `|PSp(4,4)| = 979,200` (`|PGammaSp(4,4)| = 1,958,400`) and 2.49M faces. No character table is available
offline for `PGammaU(4,2)` or `PSp(4,3)`, so those boards carry norms and
orthogonality relations rather than irreducible decompositions — the norms are
exact, the decompositions are not claimed. `psi` is a *virtual* character on the
boards whose homology lives in several degrees, so equality of `psi`s is weaker
than isomorphism of modules there; the promotion lemma is what closes that gap,
and it applies only where round 62 found a single degree.
