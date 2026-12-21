# w37-even-q-census-20261205

Two-sided m-ovoid census at **even** q. The knowledge is K1688; this directory
is the primary source.

Every earlier census in this repo used the odd-q builder, so even q had never
been touched. That matters because for even q, `W(3,q)` is isomorphic to
`Q(4,q)`, and K1663 then *predicts* that the point side and the line side agree
for every m. A prediction worth testing.

## q=4: sides agree, and every m exists

```
m=0..5: point optimal / line optimal, all under 0.02 s
sides_agree            = True
conjecture_consistent  = False
```

All 12 witnesses (both sides, m=0..5) are re-verified in `verify_q4.py` against a
freshly built `W(3,4)` — the point side must meet all 85 isotropic lines in
exactly m points, the line side must have exactly m chosen lines through all 85
points. 12/12 pass. Sizes are 17, 34, 51, 68, 85 for m = 1..5, i.e. `m(q^2+1)`.

## The standing conjecture fails here, and the reason is elementary

The corpus's consistent conjecture (K1519, same wording in K1515) is that an
m-ovoid exists only if `m` is even, or `m = (q+1)/2`, or q is even and `m = 1`.
At q=4, `(q+1)/2 = 2.5` is not an integer, so the conjecture forbids `m=3`. A
51-point 3-ovoid exists and is verified, so the conjecture as written is false.

Why it was never going to hold at even q: `q+1 = 5` is odd there, so the
complement map `m -> q+1-m` flips parity. Imposing "even m only" therefore
forces every m to exist.

```
m=1 exists (the conjecture itself allows it for even q) -> complement gives m=4
m=2 exists (even)                                      -> complement gives m=3
m=0 <-> m=5
```

So that clause is not a restriction at even q; it has to be read as an odd-q
statement. Q9.1's own conjecture is unaffected, since q=7 is odd — but "the
conjecture says no (7,3)" is weaker evidence than it looked.

## Spread packing is sufficient, not characteristic

`W(3,4)`'s spreads were enumerated completely (3614 nodes, under the 400000 cap,
`exhausted = true`): **120 spreads, all of size 17, and zero disjoint pairs**, so
`rho(W(3,4)) = 1`. Yet every m from 0 to 5 exists.

This refutes a characterisation claim in K1687. The union lemma gives a
sufficient construction, not a characterisation, and `rho` does not determine
the spectrum. Note also that Ball-Storme-Govaerts explains `rho=1` for prime q,
but `rho=1` holds at q=4 too, so primeness is not the only reason.

## q=8: running, no conclusion

`geom_even.py` asserts the q=8 design (585 points, 585 lines, 9 per line, 9 lines
per point, every line totally isotropic). The census is running; only m=0 and m=1
were confirmed when K1688 was written. `output/census_q8.log` has the progress.

## Files

| file | role |
|---|---|
| `geom_even.py` | generic `F_p[x]/(f)` field with axiom self-tests, then `W(3,q)` for any prime-power q |
| `census_even.py` | both sides, MILP, every solution re-checked as `A z = m*1` |
| `verify_q4.py` | independent re-verification of all 12 q=4 witnesses, plus the spread enumeration |

## Re-running

Plain `python` is needed; the locked `uv` environment has no numpy.

```sh
python research/experiments/w37-even-q-census-20261205/geom_even.py
python research/experiments/w37-even-q-census-20261205/census_even.py 4
python research/experiments/w37-even-q-census-20261205/verify_q4.py
python research/experiments/w37-even-q-census-20261205/census_even.py 8   # ~30 min
```
