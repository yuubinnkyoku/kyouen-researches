# Round 65 — discrete Morse certificates: homotopy type, not just homology

Round 62 computed `H_*(Delta)` and `H_*(M)` for four boards and found the cap
complex has homology in one degree on two of them and in three degrees on the
other two. Homology is a weaker invariant than homotopy type: `Z^10` in degree
two is consistent with `S^2 v ... v S^2`, with a wedge of ten 2-spheres and a
homology sphere, and with many other spaces. This round replaces the homology
statement by a *certificate*: a finite matching on the faces which, when
acyclic and perfect, proves the homotopy type outright.

No linear algebra is used anywhere in the certificate.

## The theorem

A **matching** on a finite simplicial complex `K` is a set of pairs
`(sigma, tau)` with `sigma` a facet of `tau` (codimension one), each face
appearing in at most one pair. A **V-path** is

    sigma_1 < tau_1 > sigma_2 < tau_2 > ...

with every `(sigma_i, tau_i)` in the matching. The matching is **acyclic** if
every closed V-path is trivial. A face in no pair is **critical**.

> **Theorem.** Let `K` have an acyclic matching with `c_i` critical cells in
> dimension `i`. Then `K` is homotopy equivalent to a CW complex `X` with `c_i`
> cells in dimension `i`, whose cellular chain complex is the Morse complex.
>
> **Corollary.** If moreover `c_i = beta_i(K)` for every `i`, every Morse
> differential vanishes. If in addition the critical cells occupy at most one
> positive degree `d`, then `K ~= v_{c_d} S^d` (together with `c_0` points).

The corollary is what makes a perfect matching a proof rather than an
estimate: with `c_i = beta_i` the Morse complex has `beta_i` generators and
`beta_i`-dimensional homology in each degree, so `d_i = 0` for all `i`.

**Zero differential alone is not enough**, and the gap is real. Take `S^2` and
attach a 4-cell by the Hopf map: the cellular chain complex has zero
differential and Betti numbers `(1, 0, 1, 0, 1)`, but `pi_3(S^2) = Z`, so the
result is not `S^2 v S^4`. What saves the argument here is the stronger
hypothesis: with cells only in dimensions `0` and `d`, every `d`-cell attaches
to the discrete 0-skeleton, so the attaching map is constant for `d >= 2` and
gives a graph for `d = 1`. Both doily rows satisfy it, with critical cells in
degrees `{0, 2}` and `{0, 1}`. `wedge_condition` in `morse.py` implements the
test and the artifact records it per row.

The matching is a small, locally checkable object. `verify_certificate` in
`morse.py` re-derives everything from the face list: validity, acyclicity,
critical counts, and the Euler identity. The two doily certificates are stored
in full in the artifact, as hex pairs.

## How the matchings are built

1. **Default facet.** For a coface `tau`, pair it with `tau` minus its largest
   vertex. This depends on the vertex labelling and is not automatically
   acyclic.
2. **Repair.** While the V-path digraph has a directed cycle, delete a pair on
   it. Deleting can only increase the critical counts, never turn a
   non-matching into a matching, so the result is always a valid acyclic
   matching — and the count of deleted pairs is recorded.
3. **Augmentation.** Add pairs among the uncovered faces, re-checking
   acyclicity after each insertion, within a budget scaled to the complex size.

Steps 2 and 3 are a search, not an optimal algorithm. A non-perfect result is
therefore a statement about this search, not about the complex: a better
matching may exist.

## Results

`c_i` is the critical vector of the best certificate found, `beta_i` is round
62's Betti vector (quoted as a gate, not recomputed here).

| board | complex | f-vector | `c` | `beta` | perfect |
|---|---|---|---|---|---|
| doily | `Delta` | 15, 60, 80, 30, 6 | **1, 0, 10, 0, 0** | 1, 0, 10, 0, 0 | **yes** |
| doily | `M` | 15, 60, 60, 30, 6 | **1, 10, 0, 0, 0** | 1, 10, 0, 0, 0 | **yes** |
| GQ(2,4) | `Delta` | 27, 216, 720, 1080, 648, 72 | 1, 2, 12, 12, 28, 0 | 1, 0, 0, 0, 26, 0 | no |
| GQ(2,4) | `M` | 27, 216, 720, 1080, 432, 72 | 1, 1, 7, 196, 0, 0 | 1, 0, 0, 190, 0, 0 | no |
| W(3,3) | `Delta` | 40, 540, 3240, 9450, 13824, 10080, 2880 | 1, 0, 43, 297, 405, 354, 116 | 1, 0, 0, 89, 1, 0, 1 | no |
| W(3,3) | `M` | 40, 540, 3240, 9360, 13824, 10080, 2880 | 1, 0, 48, 205, 396, 359, 123 | 1, 0, 1, 0, 1, 0, 1 | no |
| H(3,4) | `Delta` | 45, 720, 5280, 19080, 34200, 29280, 11520, 1800, 200 | 1, 31, 422, 2334, 5310, 4144, 1141, 0, 0 | 1, 0, 0, 0, 387, 24, 1, 0, 0 | no |
| H(3,4) | `M` | 45, 720, 5280, 18000, 22320, 16320, 7200, 1800, 200 | 1, 31, 474, 3281, 1527, 582, 97, 0, 0 | 1, 0, 0, 1796, 0, 0, 0, 0, 0 | no |

Every row satisfies the Morse inequalities `c_i >= beta_i` and the Euler
identity `sum (-1)^i c_i = sum (-1)^i f_i`; those are the gates a broken
matching cannot pass, and they are asserted in `morse.py`, in `run.py`, and in
the tests.

## The doily, proved

**`Delta`.** The perfect certificate has 90 pairs and critical vector
`(1, 0, 10, 0, 0)`, so `Delta ~= v_10 S^2`. Round 62 knew only that
`H_2(Delta) = Z^10`; the twenty trapped 3-caps raise the homology one degree
above `M`, and this says the space is exactly a wedge of ten 2-spheres.

**`M`.** The perfect certificate has 80 pairs and critical vector
`(1, 10, 0, 0, 0)`, so `M ~= v_10 S^1`. Round 62 proved the same statement by
a different route: the nerve lemma gives `M ~= N`, and on the doily `N` is the
complete graph `K_6`, whose homotopy type is `v_10 S^1`. The nerve never
enters the matching, so the two computations are independent, and they agree.

Neither certificate needs the other board's data, the group action, or a
character table.

## What is not proved

* The five non-perfect rows are **upper bounds** from this search. `GQ(2,4)/M`
  is closest: `196` critical 3-cells against `beta_3 = 190`, with eight
  surplus critical cells in dimensions 1 and 2. Reaching a perfect matching
  there would need Morse cancellation (computing the Morse differential and
  cancelling `+-1` pairs), which is not implemented.
* `W(3,4)` is out of budget, as in round 62: its complex has 2,487,797 faces
  in the five smallest layers alone.
* Nothing here is a statement about caps as sets; this round only sharpens the
  topological invariant of what round 62 built.

## Reproduce

```sh
cd research/experiments/cap-complex-morse-20261210
python -m unittest test_morse          # 19 tests
python run.py --write                  # writes output/morse.json
```

The artifact is canonical JSON; two runs are byte-identical at
`accecb003ed90b4a0c6ca8d6f809be822427b4c24a3809c510b3912a2dbb292a`.

Inputs: the board builders and the round-60/62 spectra are loaded from
`cap-complex-homology-20261209`, and their `EXPECTED_*` constants are asserted
as gates here, so a change upstream fails loudly instead of silently changing
the complexes.
