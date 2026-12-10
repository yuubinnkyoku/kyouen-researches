# Round 77 — exact integral homology of the links of `M(W(3,3))`

Round 76 closed the links of `M(W(3,3))` in dimensions 0 to 4 and left the
dimension-5 one open: Smale's argument needs the integral homology, the integral
computation behind it was a Smith normal form of a 936 × 1728 boundary matrix,
and the fallback was a scan of the 25 primes up to 97.

That was a limit of the method, not of the object. This round replaces the scan
by a computation that is exact at every prime, and the vertex link is a
homology 5-sphere integrally. Nothing below depends on a prime bound.

## The method

Two facts. First, round 66's Morse compression: an acyclic matching with `c_p`
critical cells in dimension `p` contracts the complex to a CW complex with `c_p`
cells, and the compressed differential — a sum over signed V-paths — reproduces
the homology over every coefficient ring. On the vertex link that is 4 950 faces
down to 2 096 pairs plus 758 critical cells, and the largest differential is a
343 × 182 integer matrix.

Second, the invariant factors of a compressed differential give the integral
homology outright. For a chain complex of free abelian groups,

    H_p = Z^{beta_p} + sum over the invariant factors d > 1 of D_{p+1} of Z/d,
    beta_p = c_p - rank D_p - rank D_{p+1}.

The torsion of `H_p` comes from the *next* differential only, since
`H_p = ker D_p / im D_{p+1}` and that quotient's torsion is the torsion of
`coker D_{p+1}`. No prime appears in the statement, so none can be missed.

## Controls

`RP²` is the control that matters: an `F_p` rank cannot see the difference
between `Z` and `Z/2`, so a machinery that never reports torsion would pass every
"torsion-free" claim. It reports `H₁ = Z/2`, and the wedge with a circle reports
the mixed group `Z + Z/2`.

| complex | f-vector | critical | `H_*` |
|:--|:--|:--|:--|
| `C₄` | `(4,4)` | `(1,1)` | `Z`, `Z` |
| `C₅` | `(5,5)` | `(1,1)` | `Z`, `Z` |
| tetrahedron boundary | `(4,6,4)` | `(2,1,1)` | `Z`, 0, `Z` |
| octahedron | `(6,12,8)` | `(2,1,1)` | `Z`, 0, `Z` |
| 16-cell | `(8,24,32,16)` | `(1,4,4,1)` | `Z`, 0, 0, `Z` |
| torus | `(7,21,13)` | `(1,2,0)` | `Z`, `Z²` |
| `RP²` | `(6,15,10)` | `(1,1,1)` | `Z`, `Z/2` |
| `RP² ∨ S¹` | `(8,18,10)` | `(1,2,1)` | `Z`, `Z + Z/2` |

Every one matches the hand-known answer. The controls that need repair are the
ones where the greedy matching produces closed V-paths: `∂Δ³` loses one pair and
the 16-cell loses four.

## All 37 084 links, not nine representatives

Every nonempty link is built and put through the pipeline on its own. That is not
a convenience: an f-vector does not determine homology, and round 71 has an
explicit pair of complexes with the same f-vector that are not isomorphic, so a
statement carried by nine representatives would not be a statement about the
37 084 links. Grouping by f-vector is used only to *display* the result.

Multiplicities are recomputed here from an independent pass over the 39 964 faces
of `M`; they sum to 37 084, the number of nonempty links, and the per-dimension
columns reproduce `f(M) = (40, 540, 3240, 9360, 13824, 10080, 2880)`.

Type labels are `dim/vertices` — `5/27` is the vertex link. Round 76 wrote the
same object as `1/27` with a reversed first coordinate; the artifact key is
`dim/vertices`.

| type | dim | mult | faces | critical | `H_*` |
|:--|--:|--:|--:|:--|:--|
| `0/2` | 0 | 10 080 | 2 | `(2)` | `S⁰` |
| `1/4` | 1 | 8 640 | 8 | `(1,1)` | `Z`, `Z` |
| `1/5` | 1 | 5 184 | 10 | `(1,1)` | `Z`, `Z` |
| `2/6` | 2 | 2 880 | 26 | `(2,1,1)` | `Z`, 0, `Z` |
| `2/8` | 2 | 6 480 | 38 | `(2,1,1)` | `Z`, 0, `Z` |
| `3/8` | 3 | 360 | 80 | `(2,4,3,1)` | `Z`, 0, 0, `Z` |
| `3/12` | 3 | 2 880 | 156 | `(3,5,4,2)` | `Z`, 0, 0, `Z` |
| `4/18` | 4 | 540 | 770 | `(3,17,38,23,1)` | `Z`, 0, 0, 0, `Z` |
| `5/27` | 5 | 40 | 4 950 | `(2,29,182,343,195,7)` | `Z`, 0, 0, 0, 0, `Z` |

> **Each of the 37 084 nonempty links of `M(W(3,3))`, individually, has the
> integral homology of a sphere of its dimension, with no torsion in any degree.**

The five join-prime types are exactly the ones that needed this. The four join
types are joins of spheres and were already settled by round 76; they are run
here anyway. Counts per type are the number of links *certified*, not the number
of links assumed to be isomorphic.

## What this closes

A simply connected CW complex with the homology of `S^n` is homotopy equivalent
to `S^n` (Hurewicz plus Whitehead). Round 76 ran edge-path Tietze elimination on
every link of dimension at least 2 and got `π₁ = 1` each time; round 77 does not
recompute `π₁`, it inherits it. Dimensions 0 and 1 do not go through `π₁` at all:
`0/2` is two points, and a connected 1-complex with `χ = 0` is a circle. So:

> Every link of `M(W(3,3))` is **homotopy equivalent** to a sphere of its
> dimension — dimension 0 and 1 by inspection, dimension at least 2 by exact
> homology plus `π₁ = 1` plus Whitehead.

That statement uses no classification theorem, no coefficient field other than
`Z`, and no prime bound. Passing from homotopy spheres to *topological* spheres
is then the dimension-by-dimension chain of round 76, with its last gap now
filled:

Two steps are needed and the first is easy to leave unwritten. **Spheres give a
manifold**: if every vertex link of a finite simplicial complex is a topological
sphere of dimension `dim − 1`, the open star of a vertex is an open cone on that
link, hence `R^dim`, and purity of the pseudomanifold makes it closed. So the
conclusion is an induction on dimension, run upwards:

- dimensions 0, 1, 2: elementary, and a closed surface with `χ = 2`;
- dimension 3: the link is a topological 3-manifold with `π₁ = 1` and `χ = 0`,
  so `≃ S³` by sphere-ness and `≅ S³` by Perelman's Poincaré theorem;
- dimension 4: a topological 4-manifold `≃ S⁴`, so `≅ S⁴` by Freedman;
- dimension 5: a topological 5-manifold `≃ S⁵`, so `≅ S⁵` by the topological
  Poincaré theorem in dimension 5;
- dimension 6: `M` itself, with all links spheres.

> **`M(W(3,3))` is a closed topological 6-manifold.**

Round 76 could say this only "provided `H₂` of `1/27` vanishes"; round 72 could
say only that `M` is a closed orientable pseudomanifold with `χ = 4`. Both
caveats are gone.

## Two traps, and one negative result

**The Euler trap.** The first version of the certificate asked for exactly *one*
critical cell, in the top dimension. The tetrahedron boundary — a 2-sphere —
refused, and it was right: `Σ (-1)^d c_d = χ`, `χ(S^d) = 1 + (-1)^d`, so a single
top cell can only certify a sphere when `d` is odd. The CW model needs its base
0-cell. The target vector is `(1, 0, ..., 0, 1)`, and once it is fixed the
counts are not a choice at all: `f_d = c_d + p_d + p_{d+1}` forces the number of
pairs at every level.

**The orientation trap.** Round 66's `low` maps a *lower face* to its paired
coface, not the reverse. With the reverse, the tetrahedron boundary compressed to
two points and reported `H_*` of a contractible space — a wrong answer that
looks like a clean one, and which the control caught.

**The negative result.** Before the compression route, the round tried to build a
perfect matching directly, and it does not work here. Quota matchings exist —
31 of 40 attempts build one on the vertex link — but *none* of them is
acyclic: 0 certificates in 40 attempts, and every built matching had a closed
V-path. A perfect discrete Morse function on this 5-sphere is not ruled out, only
not found; the round therefore does not claim one, and uses compression instead,
which needs no search. The search code and its quota are kept in `sphere.py`
because the quota identity `f_d = c_d + p_d + p_{d+1}` is what the compression
argument rests on, and because a failed search is a fact about the method.

## Limits

- The board itself is not included. `M(W(3,3))` has 39 964 faces, the greedy
  matching there is far from round 66's 1 132 critical cells, and
  `boundary_matrices` on the full board did not finish inside 280 s. The exact
  integral homology of `M` and `Δ` is still open at primes above 11; round 66's
  matching, not this round's greedy one, is the route.
- Homotopy equivalence is not homeomorphism. The topological statement uses the
  classification theorems named above; the homotopy statement uses none.
- The table's rows are f-vector classes, so a row's `critical`, `pairs` and
  `drops` are the ones of the *first* link in that class in the sorted order, not
  a canonical representative. Nothing in the theorem depends on the rows: every
  link was certified on its own.
- The artifact's `per_link_sha256` hashes one line per link, `face:verdict`, with
  the face written out — not its size. It therefore pins *which* link was
  certified and pins the 37 084 verdicts, but not the 37 084 individual
  matchings.
- The Smith normal form is textbook pivoting with gcd elimination, not a
  fraction-free algorithm; the largest block is 343 × 182 and the whole
  37 084-link run takes 280 s, so the cost is not a concern at this size, but it
  would not scale to the board.

## Reproduce

```
cd research/experiments/w33-link-spheres-20261211
uv run --locked python run.py            # 280 s, writes output/link-spheres.json
uv run --locked python -m unittest test_sphere -v   # 20 tests
```

The artifact is `output/link-spheres.json`, `sha256`
`b7221951ecfe8260c96bd3380ccbbb7c8b456a6951f63d271f2187cc827ad5e0`, and its
`per_link_sha256` — one `face:verdict` line per link — is
`6cc9b1ea30fcc5147372e5abd4f1c070255a0f6ab4ed37e21f84549031054f2d`. Both are pinned
in K2090, and `test_sphere.py` re-hashes the file, so a stale artifact fails the
tests rather than the reader.

Measured on the delivered code: 280 s total, of which the 40 vertex links are
about 216 s; the other 37 044 links take about 64 s together. Two consecutive
runs are byte-identical, and the artifact carries no timing precisely so that it
can be.
