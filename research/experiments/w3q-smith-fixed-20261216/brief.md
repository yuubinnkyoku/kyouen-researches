# Audit brief — round 115, the geometric fixed set of a cap complex

You are auditing a research round in a corpus about the geometry and topology of symplectic
and Hermitian generalised quadrangles (GQs). Be adversarial: find what is wrong, already
known, or overstated. Do not be agreeable. If a step of a proof is false, say which step
and give a two-line counterexample.

Work in this directory. `fixedpoint.py` is the engine, `run.py` the driver,
`output/fixed.json` the measured artifact (the two large boards may still be running when
you start; the small ones are complete).

## Setting

| board    | points | alpha (max cap) | chi(Delta) | group                  |
|----------|--------|-----------------|------------|------------------------|
| doily    | 15     | 5               | 11         | S_6 = Sp(4,2)          |
| GQ(2,4)  | 27     | 6               | 27         | PGammaU(4,2) on 27     |
| W(3,3)   | 40     | 7               | -86        | PSp(4,3)               |
| H(3,4)   | 45     | 9               | 365        | PGammaU(4,2) on 45     |

`alpha` is the maximum cap size and `chi(Delta)` is the published Euler characteristic of
the cap complex (K1900). Two points are *collinear* when they lie on a GQ line; a **cap** is
a set with no two collinear points. `Delta` is the simplicial complex of all caps, hence the
clique complex of the graph whose edges join non-collinear pairs — a flag complex. The
corpus has measured its homology, its maximum-cap subcomplex `M`, and the *invariant chain
complex* `C^G` in earlier rounds.

## What this round claims

### 1. The fixed set is again a cap complex

Let `G` act simplicially on `Delta`. A point of `|Delta|` in the interior of a simplex
`sigma` is fixed by `G` iff it is the barycentre of a set of `G`-orbits of vertices of
`sigma`; the fixed points inside `|sigma|` are therefore the simplex on the orbits of
`sigma`, of dimension `#orbits(sigma) - 1`. Two invariant simplices with the same orbit set
give the same point set, and `sigma cap tau` is invariant with orbit set the intersection, so
the cells glue **simplicially**. Conclusion:

    |Delta|^G  =  { S set of point orbits : union S is a cap }

so the fixed set is the cap complex of the orbit space — again a flag complex. In particular
its vertices are the orbits that are *themselves* caps, and `dim |Delta|^G <= alpha - 1`.

Consequences the round leans on:

* the fixed set is **not** the cap complex of the fixed points: an orbit of size > 1 can be a
  cap, so `|Delta|^G` can be nonempty for a fixed-point-free action and can be empty when
  there are fixed points;
* every full collineation group here is transitive, so all four have **empty** fixed set;
* measured: on `W(3,3)` the Sylow 2 has an empty fixed complex, and on `GQ(2,4)` an order-3
  class with 6 cap-orbits exists alongside another order-3 class with none.

### 2. `psi(g)` is the Euler characteristic of the fixed set

The corpus's `psi(g) = -F(g)` where `F(g)` sums `(-1)^#orbits` over the invariant caps
(`capchar.signed_orbit_sum`, used in rounds 81–83 to compute characters). Since invariant
caps are exactly the cells of `|Delta|^g` with dimension `#orbits - 1`:

    psi(g) = chi(|Delta|^g) - 1        (the extra 1 is the empty face)

so the object the corpus has been calling a Hopf-trace-like sum is a topological Euler
characteristic. Measured on every element row: `psi + 1 = chi`.

### 3. Lefschetz gives a mod-p congruence

For `g` of `p`-power order, the eigenvalues of `g` on `H_k(Delta;Q)` are `p`-power roots of
unity and the trace is a rational integer, so `tr(g|H_k) == rank H_k (mod p)` — because
`tr - rank` is a sum of `(zeta - 1)`, each divisible by `(1 - zeta)`, and
`(1 - zeta) cap Z = (p)`. The Hopf trace formula for a simplicial map says

    L(g) = sum over invariant caps sigma of (-1)^(|sigma|-1) sgn(g|sigma)

and `sgn(g|sigma) = (-1)^(|sigma| - #orbits)`, so the two signs cancel:

    L(g) = sum over invariant caps of (-1)^(#orbits - 1) = chi(|Delta|^g),

which is verified here by a brute-force signed sum over every cap, independent of the
orbit construction. Therefore, for `|g|` a power of `p`,

    chi(|Delta|^g)  ==  chi(Delta)  (mod p).

This is the round's gate: the left side is a complex of at most a few hundred faces, the
right side needs the whole cap complex (up to 102,125 faces). It pins `chi(Delta)` modulo 2,
3 and 5 on every row and is the first check of the published Euler characteristics that does
not rerun the boundary matrices.

## Measured (excerpt; full artifact in `output/fixed.json`)

```
== doily
   p=2 order=2 fixed=7  chi=-1 caps=11 class=15
   p=2 order=2 fixed=3  chi=3  caps=3  class=15
   p=2 order=2 fixed=3  chi=-1 caps=7  class=45
   p=3 order=3 fixed=3  chi=2  caps=7  class=40
   p=3 order=3 fixed=0  chi=2  caps=2  class=40
   p=5 order=5 fixed=0  chi=1  caps=1  class=144
   sylow p=2 |P|=16 fixed=1 caps=1 ; sylow p=3 |P|=9 fixed=0 caps=2
== GQ(2,4)
   p=2 order=2 fixed=15 chi=-13 caps=21 class=36
   p=2 order=2 fixed=7  chi=7  caps=15 class=270
   p=3 order=3 fixed=9  chi=9  caps=15 class=240
   p=3 order=3 fixed=0  chi=0  caps=6  class=480
   p=5 order=5 fixed=2  chi=2  caps=5  class=5184
   sylow p=2 |P|=128 fixed=1 caps=1 ; sylow p=3 |P|=81 fixed=0 caps=0
```

Note the "char prime" pattern: on every board the element class with the most fixed points
has order equal to the characteristic (2, 2, 3, 2 respectively), and the Sylow subgroups of
larger order have at most two fixed points and a fixed complex of at most one vertex.

An `H(3,4)` involution with 15 fixed points has fixed complex f-vector
`(15, 60, 80, 30, 6)` — the doily's cap complex — and the induced non-collinearity graph is
`(15, 8, 4, 4)`, isomorphic to the doily's.

## Questions, in order of importance

1. **Is the cell structure of claim 1 right?** Any invariant simplex `sigma` contributes a
   cell of dimension `#orbits(sigma) - 1`, and two invariant simplices with the same orbit
   set contribute the same cell. Is the resulting complex exactly `|Delta|^G` (not merely
   homotopy equivalent)? Check the gluing. If you think it is wrong, give a small complex
   and a group where the two differ.
2. **Is `sgn(g|sigma) = (-1)^(|sigma| - #orbits)` the right sign**, and is the cancellation
   in claim 3 correct? `(-1)^(|sigma|-1) * (-1)^(|sigma| - #orbits) = (-1)^(#orbits-1)`.
3. **Is the trace congruence over `Z[zeta]` correct** — in particular `(1-zeta) cap Z = (p)`
   for `zeta` a primitive `p^k`-th root of unity, and does the argument need `p` odd or
   `Delta` finite? Note the localisation is at `(p)`; a root of unity of order `p^k` satisfies
   `zeta == 1 mod (1-zeta)`.
4. **What is already known?** Specifically:
   * the fixed point set of a `p`-group acting on a flag/clique complex (the "orbit complex"
     or "fixed point complex" of the discrete Morse theory literature, e.g. Forman,
     Jonsson, Kozlov) — is claim 1 stated somewhere?
   * fixed point structures of elements of `PGammaU(4,2)` on `H(3,4)`: is the 15-point
     fixed class a **Baer subquadrangle** `H(3,2)` (the doily), as the f-vector suggests?
     A Baer subquadrangle of `H(3,q^2)` should be classical — give the reference.
   * the Lefschetz congruence `chi(X^g) == chi(X) mod p` for `p`-group elements: classical,
     and where stated in this exact form?
   * the corpus's `psi` identity: is `psi = chi(fixed set) - 1` used anywhere?
5. **What is the weakest point of the round as a research contribution?** If claims 1 and 3
   are both classical, what is left that is new, and is it enough? Be blunt.
6. **Any error in the numbers?** `fixed.json` holds the rows; the small boards' rows were
   also hand-checked against the published `chi(Delta)` (identity rows reproduce
   11 / 27 / -86 / 365 exactly).

## What would change the round's conclusions

A counterexample to claim 1 on a small flag complex, a wrong sign in claim 3, or a
reference showing claim 1 is stated verbatim in the literature.
