# The coverage law of the 27 lines of a cubic surface

For a smooth cubic surface in `PG(3,q)` with all 27 lines rational over
`F_q`, let `m_P` be the number of those lines through a point `P` of the
surface and let `e = #{P : m_P = 3}` be its Eckardt number.  This
experiment measures the whole multiplicity profile `m` and shows that it,
and with it the question whether the lines cover the surface, is forced by
`(q, e)` alone.

The identity:

```
uncovered = #X - (27(q+1) - 135 + e) = (q-10)^2 + 9 - e
```

so the 27 lines cover the surface exactly when `e = (q-10)^2 + 9`, that is
`q = 10 +- sqrt(e-9)`.  `K2525` recorded the two factorisations
`(q-4)(q-16)` and `(q-7)(q-13)` as an unexplained arithmetic fact; they are
this identity with `e = 45 = 9 + 6^2` and `e = 18 = 9 + 3^2`.

## What was measured

| surface | q | char | lines | #X | covered | uncovered | e | profile |
|---|---|---|---|---|---|---|---|---|
| fermat | 7 | 7 | 27 | 99 | 99 | 0 | 18 | 2:81, 3:18 |
| fermat | 13 | 13 | 27 | 261 | 261 | 0 | 18 | 1:162, 2:81, 3:18 |
| fermat | 4 | 2 | 27 | 45 | 45 | 0 | 45 | 3:45 |
| fermat | 16 | 2 | 27 | 369 | 369 | 0 | 45 | 1:324, 3:45 |
| fermat | 19 | 19 | 27 | 495 | 423 | 72 | 18 | 0:72, 1:324, 2:81, 3:18 |
| clebsch | 7 | 7 | 15 | 85 | 85 | 0 | 10 | 1:60, 2:15, 3:10 |
| clebsch | 11 | 11 | 27 | 199 | 199 | 0 | 10 | 1:84, 2:105, 3:10 |
| clebsch | 13 | 13 | 15 | 235 | 175 | 60 | 10 | 0:60, 1:150, 2:15, 3:10 |
| fermat | 64 | 2 | 27 | 4545 | 1665 | 2880 | 45 | 0:2880, 1:1620, 3:45 |

`profile` lists `m_P = k : #{P}`.  Every row is the result of enumerating
`PG(3,q)` and intersecting, except the `q = 64` row, which uses the closed
form for the Fermat lines and takes `#X` from Lefschetz; the gates say which
is which.

## Why it is forced

Three moments of the profile are fixed without any knowledge of the surface:
`sum_P m_P = 27(q+1)`, `sum_P C(m_P,2) = 135` (the meeting pairs) and
`sum_P C(m_P,3) = e`.  A smooth cubic surface has `m_P <= 3`, so the profile
is triangularly determined:

```
m_2 = 135 - 3e,   m_1 = 27(q-9) + 3e,   m_0 = (q-10)^2 + 9 - e
```

With `#X = q^2+7q+1` for such a surface this gives the coverage law.

There is also a lower bound on `e`, from the ten lines that meet a fixed
line `L`: writing `a_L` for the Eckardt points of `L` and `b_L` for the
points of `L` on exactly one other line, `2 a_L + b_L = 10` and
`a_L + b_L <= q+1`, hence `a_L >= 9-q` and `e >= 9(9-q)`.  So every such
surface satisfies

```
9(9-q) <= e <= min(45, (q-10)^2 + 9).
```

Values: q=2: [63, 45], q=3: [54, 45], q=4: [45, 45], q=5: [36, 34], q=6: [27, 25], q=7: [18, 18], q=8: [9, 13], q=9: [0, 10], q=10: [0, 9].

At `q = 4` the interval is the single point `[45, 45]` and at `q = 7` it is
`[18, 18]`: the Eckardt numbers of `K2522` are forced, not observed.  At
`q = 5` and `q = 6` the interval is empty, so no smooth cubic surface with
all 27 lines rational exists over those fields.

## The prediction that was made before it was checked

`e = 10` requires `q = 9` or `q = 11`.  The Clebsch cubic
`sum x_i^3 = (sum x_i)^3` is the classical cubic surface with ten Eckardt
points, so the law predicts that its 27 lines cover it over `F_11` and miss
exactly `(q-10)^2+9-10 = 8` points over `F_7` and `F_13`.  Over `F_11` the
measurement gives 27 lines, `e = 10`, and coverage of all 199 points.  Over
`F_7` and `F_13`, however, only 15 of the 27 lines are rational, so the
hypothesis fails and the law is silent -- and the `8` does not appear.

This matters for the wording of `K2525`: "the 27 lines cover the surface
only at q = 4, 16, 7, 13" is a statement about the Fermat pencil.  The
covering pairs are `(q, e)` pairs, and `q = 11` belongs to them for a
different surface.

## Gates and tests

124 gates, 0 failed; 15 unit tests.  The artifact is byte-reproducible
(`output/model.json`, timing kept apart in `output/timing.json`).  The
gates check, per surface: that the union of the line point sets equals its
inclusion-exclusion count, that the first moment is `27(q+1)`, that the
covered and uncovered counts match their closed forms, that the whole
profile is the one `(q, e)` forces, that `e` respects the combinatorial
bound and the sandwich, and that coverage happens exactly when `e` equals
`(q-10)^2 + 9`.

Two defects found by these gates are now regression tests: the diagonal
cubic was first built as `2 sum x_i^3 - (sum x_i)^3` (the `(sum x_i)^3`
contribution to the diagonal term was never subtracted), which made it look
singular; and the multiplicity histogram used to drop `m = 0`, which made
`m_0` unmeasurable exactly where coverage fails.

## Mutation test

The gates were checked for vacuity by applying 8 mutations to the
modules in a throwaway copy; 8 were killed:

- `law.py` (killed): the meeting-pair count, which fixes m_2 and the coverage count
- `law.py` (killed): the line count, which fixes the first moment
- `law.py` (killed): the sign of e in the uncovered count
- `law.py` (killed): the constant 9, i.e. where the covering fields sit
- `law.py` (killed): the lower bound on the Eckardt number
- `cubic.py` (killed): counting points of X on no line (the defect this round hit)
- `pg3.py` (killed): one pivot pattern of the line enumeration
- `cubic.py` (killed): the sign of the Clebsch cross term

## What is not established here

- The attainable set of Eckardt numbers
  (`[0, 1, 2, 3, 4, 6, 9, 10, 18]`) is a literature input, used only in the prediction table.
- The law says nothing when fewer than 27 lines are rational; the `F_7` and
  `F_13` Clebsch rows are recorded for exactly that reason.
- Whether `q = 9` or `q = 10` can be covered is a prediction: it needs a
  surface with `e = 10` or `e = 9` there, and none is computed here.
