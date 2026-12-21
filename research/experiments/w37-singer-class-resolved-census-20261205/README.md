# All five classes of order-25 elements of Sp(4,7), and their Singer-invariant census

## Why five classes

An element of order 25 has every eigenvalue of order exactly 25, so the exponents lie
in `(Z/25)^*`, a group of order 20. The eigenvalue set is the cyclotomic coset
`{a, 7a, 49a, 343a} = {a, 7a, -a, -7a} mod 25`, and `ord_25(7) = 4`, so cosets have
size 4 and there are `20/4 = 5`. Since `x^25 - 1` factors over GF(7) as `(x-1)` times
quartics, the characteristic polynomial of such an element is a single irreducible
quartic, and the coset is a complete invariant of its `GL(4,7)`-class. All five cosets
are closed under negation, so each carries a `g`-invariant non-degenerate alternating
form and is realisable inside `Sp(4,7)`.

The coset `{5,10,15,20}` is **not** one of them: its elements have order 5 and cannot
be eigenvalues of an element of order 25.

## Result

The census is the same in every class:

    point side  m = 0..8 :  1, 0, 4, 0, 6, 0, 4, 0, 1
    line  side  m = 0..8 :  1, 1, 0, 0, 12, 0, 0, 1, 1

So a Singer-invariant census is an invariant of `W(3,7)`, not an accident of the
element chosen. In particular a `g`-invariant spread exists in every class, and
K1697's line-side zeros cannot be reproduced by any order-25 element. The point-side
values do reproduce K1697 exactly (4 two-ovoids, 6 four-ovoids, none at `m = 1, 3`).

Each class: 16 orbits of 25 on points and on lines, a 2-dimensional space of invariant
forms (so the non-degenerate one is unique up to scalar), and row/column sums 8 in the
orbit-count matrix. Complement symmetry `count(m) = count(8-m)` holds throughout.

## Self-check worth keeping

`is_irreducible_quartic` is validated by counting: there are exactly
`(7^4 - 7^2)/4 = 588` monic irreducible quartics over GF(7). Getting 609 instead is the
signature of admitting `(x^2 + c1 x + c0)^2`, since there are `(7^2-7)/2 = 21`
irreducible quadratics.

## Reproduce

```sh
python class_census.py
```
