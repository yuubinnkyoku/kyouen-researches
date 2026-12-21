# w37-twoovoid-orbit-verify-20261205

**Status: incomplete.** This lane was started to check, by a second method, the
claim that the stored 2-ovoid of `W(3,7)` has orbit size 69,148,800 under
`PSp(4,7)` (equivalently, stabiliser order 2). It was killed part-way by a
full disk, before it reached the claim. **The orbit size remains unverified.**

## What did complete

- `s00_selftest.py` -> `output/s00_selftest.json`: the lane's own permutation
  group code (Schreier-Sims and friends) reproduces the orders of known groups,
  `S5` (120), `S8` (40320), `AGL(1,7)` (42), `GL(3,2)` on 7 points (168), and
  passes 40 random cross-checks. So the machinery is trustworthy as far as it
  goes; it is the *application* to the 2-ovoid that never ran.
- `s03_groups.py` -> `output/s03_groups.log`: elementary counting gives
  `|Sp(4,7)| = 276,595,200` and `|PSp(4,7)| = 138,297,600`, matching the formula
  `q^4 (q^2-1)(q^4-1)`. Generator checks completed at 2.6 s.

## What did not

Nothing after the generator checks. No stabiliser order, no orbit size, no
conjugacy check against the other stored 2-ovoids.

## Where the unverified number comes from

`../w37-twoovoid-class-20261205/` contains a compiled C breadth-first orbit
enumeration whose log `output/bfs_stored_orbit.log` closes at depth 12 with
`total = 69,148,800`, from a seed that `output/step1_control.json` verifies to be
a genuine 2-ovoid (100 points, exactly 2 on every one of the 400 isotropic
lines). That is a finite computation, recorded as such. It is **not** an
independent verification, and `69,148,800 = |PSp|/2` only follows once the
enumeration is trusted.

## Re-running

Plain `python` is needed; the locked `uv` environment has no numpy.

```sh
python research/experiments/w37-twoovoid-orbit-verify-20261205/s00_selftest.py
python research/experiments/w37-twoovoid-orbit-verify-20261205/s03_groups.py
```

The next step for whoever resumes this: compute the set stabiliser order of the
100-point set directly (orbit-stabiliser over an ordered base), rather than
enumerating 69 million sets.
