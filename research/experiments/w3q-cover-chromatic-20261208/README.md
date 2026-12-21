# Covering W(3,q) by partial ovoids: the chromatic number of the collinearity graph

Studies the **covering** side of `W(3,q)`, dual to the packing side already in the
corpus (`K1518`'s ladder `K(s)`, and `K1824`'s exact partial-ovoid number `μ(q)`).

`χ(q)` = the minimum number of partial ovoids partitioning the point set of
`W(3,q)` = the chromatic number of the collinearity graph.  Since a partial ovoid
has at most `q²+1` points and the point set has `(q+1)(q²+1)`,

> `χ(q) = q+1` iff the points split into `q+1` disjoint ovoids, i.e. iff `W(3,q)`
> has a *fan* (Haemers–Tonchev 1996, Prop. 3.1) / a Hoffman colouring.

Results (prime `q`):

| q | v | α = μ(q) | clique bound | packing bound | fan bound | χ | status |
|---|---|---|---|---|---|---|---|
| 2 | 15 | 5 | 3 | 3 | 4 | **4** | exact |
| 3 | 40 | 7 | 4 | 6 | 5 | **6** | exact |
| 5 | 156 | 18 | 6 | 9 | 7 | **[9,11]** | open |

`W(3,2)` has exactly 6 ovoids and every two of them meet in exactly one point, so
no ovoid partition exists; its collinearity graph is the Kneser graph `K(6,2)` (an
explicit isomorphism is constructed and checked in the output), so Lovász's theorem
gives `χ = 4` independently of any search.

## Files

- `cover.py` — self-contained model of `W(3,q)`: points are the 1-dimensional
  subspaces of `F_q^4`, two points are collinear iff `B(x,y) = 0` for
  `B = x0y1 − x1y0 + x2y3 − x3y2`.  Lines are rebuilt independently of the form
  (all isotropic 2-spaces through a pair), and colourings are verified against the
  bilinear form rather than the bitmask graph.
- `colour.py` — DSATUR, TabuCol (Hertz–de Werra, deterministic), and an exact
  branch and bound.  The only pruning rules are sound ones: a capacity-aware
  packing bound, the class-size floor `min_class`, and `used >= best`.
- `test_cover.py` — compares the exact solver with a plainly correct exhaustive
  reference on 300 random graphs, passing the true `α` in so the capacity bound is
  exercised.  0 mismatches.
- `run_all.py` — deterministic driver; writes `output/cover.json`.
- `output/cover.json` — the table, the witness colour classes, the line histogram
  of one class per `q`, the `q=2` ovoid census, and the `K(6,2)` isomorphism.

## Reproduce

```sh
python test_cover.py     # 300 random graphs, 0 mismatches
python run_all.py        # ~2 minutes; q=5 exact search is capped at 2e6 nodes
```

`output/cover.json` is deterministic (no clock, no stdlib randomness, sorted keys):

```
4435 bytes, sha256 56f3dcf00a6bfdcab61324162c77c88106836c2575abee2b15f590568fb1298d
```

(two runs are byte identical; LF only, no CRLF)

## What is not claimed

- `χ(5)` is not decided: the exact search hit its node cap (recorded as
  `exhausted=false`) and TabuCol found no 9- or 10-colouring.  A failed heuristic
  is not evidence of infeasibility.
- `q=7` is not computed.
- `q` must be prime: the model works in `F_q` coordinatewise, so `q = 4, 8, 9` are
  out of reach.
- `α = μ(q)` is an input from `K1824`, not recomputed here, so the `q=5` lower
  bound 9 depends on `K1824`'s exactness.
- The non-existence of a fan for all `q` is a literature theorem (Payne–Thas 2009
  Thm 3.4.1(i) for even `q`; Ball–Govaerts–Storme 2006 Cor. 1 for prime `q`), cited
  through Kiermaier 2022 p. 10; it is not reproved here.
