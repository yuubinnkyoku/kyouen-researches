# w37-3ovoid-plane-20261205

Two things: a **new invariant of m-ovoids** (the plane-moment census), and a
**new exact formulation** (the point–plane lifting) whose strength is measured
against the plain line formulation on the same code and the same symmetry
break.  Knowledge item: `K1670`.

## 1. The lever: the point–plane system

For every point `p` let `k_p = |S ∩ p^⊥|`, the number of `S`-points in the
plane `p^⊥` given by the symplectic polarity.  Counting the `q+1` isotropic
lines through `p` (each meets `S` in `m` points, and `p` itself is counted
`q+1` times) gives

```
    k_p = (q+1)m - q·x_p ,      i.e.   sum_{x in p^⊥} x_x + q·x_p = (q+1)m .
```

This is *implied* by the line system, so it changes no feasible set — but it is
a row with 57 non-zeros carrying the polarity.  K1663 proves a decision
procedure cannot be transpose-symmetric, and this row is the first formulation
in the project that is built from the polarity rather than from the lines
alone.  Implemented in `dfs_plane.py` (propagation) and `milp_plane.py` (LP).

## 2. The invariant: the collinear-triple census

Counting `(plane, triple)` incidences two ways gives, for every `m`-ovoid of
`W(3,q)`,

```
    sum_p C(k_p,3) = C(|S|,3) + q · c_3 ,
```

because a collinear triple lies in `q+1` planes and a non-collinear triple in
exactly one.  Hence

```
    c_3(q,m) = [ sum_p C(k_p,3) - C(m(q^2+1),3) ] / q
```

depends only on `(q,m)`: **the number of collinear triples of an m-ovoid is an
invariant of `(q,m)`, not of the object.**  Equivalently, for the 2450
non-isotropic lines, `sum_M C(|S∩M|,3) = c_3(q,m) - 400`.

`census_table.py` tabulates it from `q=3` to `q=13`, checks it is a
non-negative integer everywhere (it is), and `verify.py` measures `c_3`
independently by testing every triple of `S` for collinearity with 3×3 minors
(no line enumeration at all).  Measured:

| object | predicted `c_3` | measured | checks a–e |
|---|---|---|---|
| W(3,3), m=2, 20 pts | 60 | 60 | all pass |
| W(3,5), m=3, 78 pts | 1976 | 1976 | all pass |
| W(3,7), m=2, 100 pts | 2100 | 2100 | all pass |
| W(3,7), m=4, 200 pts | 19800 | 19800 | all pass |

Four independent objects, four exact hits; the pair `(3,2)`/`(7,2)` and
`(5,3)`/`(7,4)` also confirm the complement symmetry `c_3(m) = c_3(q+1-m)`.
The value the unresolved case would need is **`c_3(7,3) = 8100`** (isotropic
lines contribute 400, so `7700` over the 2450 non-isotropic lines), which is
integral and positive, so the census does not exclude it — it is a necessary
condition and a fingerprint, not a decision.

## 3. Measured strength of the plane rows

Same code, same HiGHS, same lossless break `x[0] = 1` (PSp(4,q) is
point-transitive), `mip_gap = 0`:

| instance | line rows only | + plane rows | nodes (line/plane) |
|---|---|---|---|
| (7,2) SAT | 68.0 s | **52.4 s** | 3400 / 3400 |
| (7,4) SAT | 1.48 s | **1.39 s** | 1 / 1 |
| (5,3) SAT | — | 0.17 s (earlier lane: 1.9 s) | — |
| (3,3) UNSAT | — | 0.11 s | — |

So the plane rows are a real but **modest** speed-up (≈25% at `m=2`, nothing at
`m=4`), and in particular the node counts are identical: the lifting does not
change the search tree, only the cost per node.  This is a negative result and
it is recorded as one.

Adding the redundant pole-pair rows (`|S∩M| + |S∩M^⊥| = 2m`, 1225 rows) made
`(7,2)` **slower** (`160 s`, 1843 nodes) — the rows are dense and there are
more of them than the plane rows.  K1656 saw this redundancy cut the SAT
conflict count by three orders of magnitude; for an LP-based MIP it does the
opposite.

Two useful side numbers:

* the lossless break `x[0]=1` is what makes `(7,2)` easy: line-only HiGHS with
  it takes 68 s, while the earlier census lane without a break reported
  `(7,2)` as a time limit.  The "HiGHS cannot even find the known 2-ovoid"
  reading was about the search, not about the encoding.
* `lines.py` re-derives all 2850 lines of PG(3,7) from RREF bases in 4.4 s and
  asserts the 400 isotropic lines coincide with `wplane.py`'s set, that every
  non-isotropic line's perpendicular is a non-isotropic line, and that the
  polarity is a fixed-point-free involution on the 2450 + 1225 pairs.

## 4. What this did not do

`Q9.1` (`W(3,7)`, `m=3`) is **still open**.  Measured this round:

```
  MILP, 400 line rows + 400 plane rows:  901.6 s, time limit,
      primal_status = None, no dual bound (no feasible point found)
  DFS with plane rows: 20,001 nodes / 63.4 s (316 nodes/s), deepest 187 of 400
```

The plane rows do not move that wall.  What they do change is the cost per
node, and that is all — the node counts at `(7,2)` and `(7,4)` are identical
with and without them.  See `K1670`.

## Re-running

```sh
python lines.py --q 7                       # 2850 lines, polarity pairing
python census_table.py                      # c_3(q,m) table
python milp_plane.py --q 7 --m 3 --time 900 --out output/q7_m3_milp_plane.json
python dfs_plane.py --q 5 --m 3 --out output/q5_m3_dfs.json
python verify.py --json output/q7_m4_milp_plane.json
```
