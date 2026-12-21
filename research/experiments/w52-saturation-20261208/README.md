# The smallest saturated partial ovoid does not depend on the rank

Rounds 50-52 asked how **large** a saturated (maximal) partial ovoid of `W(3,q)`
can be: `mu(q)`, which K1824 settled at `q = 2, 3, 5` and left open at `q = 7`.
Round 53 (K1831) asked how **small** it can be and found `q+1`, attained by the
point sets of non-degenerate 2-spaces.

This experiment asks whether that law survives a change of **rank**. The
natural guess, reading rank 2 as "the extremal is a non-degenerate `(n-1)`-space",
predicts a non-degenerate 2-space at rank 3 as well -- but alternating forms are
degenerate on every odd-dimensional subspace, so `W(5,q)` has no non-degenerate
3-space at all and the guess has to be restated. The answer turns out to be the
*same object* in every rank.

## Results

**Theorem (proved, every `n >= 2` and every prime power `q`).**
The smallest maximal partial ovoid of `W(2n-1,q)` has exactly `q+1` points.

The counting floor and an explicit construction meet:

| step | statement |
|---|---|
| floor | `v <= c + c·k` gives `v/(k+1) = q + (q-1)/(q^(2n-1)-1)`, strictly between `q` and `q+1`, so `c >= q+1` |
| attain | a non-degenerate 2-space has `q+1` pairwise non-orthogonal points and every outside point is orthogonal to exactly one of its points (or to all of them, when it lies in the perp) |

The number of minimal maximal caps is `N(n,q) = q^(2n-2)(q^(2n)-1)/(q^2-1)`,
which is `q^2(q^2+1)` at rank 2 (K1831's value) and `q^4(q^4+q^2+1)` at rank 3.

**Computed census.** `W(5,2)` has exactly 2640 maximal caps, in three strata:

| size | count | span | identity |
|---:|---:|---|---|
| 3 | 336 | non-degenerate 2-space | the 2-space itself |
| 5 | 2016 | non-degenerate 4-space | one of the 6 ovoids of its `W(3,2)` |
| 7 | 288 | the whole space | maximum cap (`alpha = 7`, K1608) |

Sizes 2, 4, 6 do not occur: every maximal cap of `W(5,2)` has odd size. The
strata are pinned by group-theoretic counts computed independently of the
search: 651 two-spaces minus 315 isotropic lines is 336, and 2016 = 6 · 336 where
6 is K1827's count of maximum caps of the doily. That `W(5,2)` has exactly 336
non-degenerate 4-spaces (equally, non-degenerate 2-spaces) is forced by the
polarity `l -> l^perp`.

`W(5,3)` gives the bottom stratum only: 7371 caps of size `4 = q+1`, matching
`N(3,3) = 7371`, exhaustive in 635,192 nodes.

## What is proof and what is computation

- `i = q+1` in both directions: **proof** (see above).
- every 3-space of a symplectic space is degenerate: **proof** (parity), plus a
  machine check that 0 of the 1395 three-spaces of `W(5,2)` are non-degenerate.
- the census `{3: 336, 5: 2016, 7: 288}`: **exhaustive computation**.
- that the minimal caps are *exactly* the non-degenerate 2-spaces: proof at
  rank 2 (K1831), computed at rank 3 for `q = 2, 3`. Not computed for `q >= 4`.
- odd sizes only: **observation**, no proof; `W(5,q)` for `q >= 3` unchecked.

## Reproduce

```sh
python run_all.py                       # writes output/w52_saturation.json
python -m unittest test_sat5            # 11 calibration tests, ~50 s
```

`run_all.py` is deterministic: two runs agree byte for byte.
`test_sat5.py` cross-checks the search engine against brute force on 40 random
graphs (0 mismatches) and 25 random graphs for the decision variant, reproduces
K1608's ten incidence numbers for `W(5,2)`, and re-derives K1831's
`q^2(q^2+1)` = 20 / 90 / 650 at rank 2 **with this directory's code**.

## Pinned hashes (LF, as stored)

| file | sha256 (first 16) |
|---|---|
| `geom5.py` | `3c36df83d80fa532` |
| `sat.py` | `db2cbb1824eacfbd` |
| `classify5.py` | `63b6a119baa8a658` |
| `run_all.py` | `8ffbe066e1c158ea` |
| `test_sat5.py` | `c593a3d8fe7203ac` |
| `output/w52_saturation.json` | `80dd77c343fce5ce13411ad2b3fbcf1cf906bb203d85f96be05629e5aa07977b` |

## Notes

- `sat.py` is round 53's engine with the rank-2-only helpers (`two_spaces`,
  `minimal_stratum`) removed and one wart fixed: with `fix0=False` the total
  count is now returned instead of `None`.
- A truncated search is never reported as a count. During the rank-2 cross-check
  at `q = 5`, a 4M-node budget stopped mid-run and produced 52 minimal caps
  where the true value is 650; `exhausted` is what gates every number here.
- `is_degenerate` is decided by the Gram matrix `B|span` being singular. An
  earlier `rref` left zero rows below the last pivot and reported rank 3 for
  rank-2 matrices, which made some 3-spaces look non-degenerate; that bug would
  have silently voided the parity argument.
