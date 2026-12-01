# W(3,7): K(1) via a fibre-DP branch and bound — status

**Status: NOT closed.** The fibre-DP B&B was implemented and validated only at
q = 3; at q = 5 it failed to reproduce the known value, so the q = 7 run below is
**not** a certificate of anything except the reported lower bounds and node
counts. Exact value of `alpha(H)` (and hence `K(1) = 1 + alpha(H)`) remains open.

```
alpha(H) in [32, 42]  (32: re-verified witness below; 42: Tallini q^2-q+1 for K(1))
K(1)     in [33, 43]
```

## 1. Structure, re-verified independently (two ways)

`verify_board.py` rebuilds W(3,7) from coordinates
(`B(x,y) = x0y1 - x1y0 + x2y3 - x3y2`, isotropic 1-spaces as canonical
representatives, lines = totally isotropic 2-spaces):

| check | result |
|---|---|
| points / lines | 400 / 400 |
| points per line / lines per point | 8 / 8 (3200 incidences) |
| line list vs `w37_board.txt` | **identical as a set of 400 point-sets** |
| chart `x1 != 0` | **343** points, parametrised `(t,u2,u3) <-> (t,1,u2,u3)` |
| fibres `{(t,u) : t in F_7}` | 49, each of size 7 |
| fibres independent | true |
| adjacency between two fibres | **perfect matching** (`s = t + w(u,v)`, `w = u2v3 - u3v2`) |
| pencils (lines through 0 in `F_7^2`) | 8 = q+1, `w = 0` inside, `w != 0` across |

`fibre_dp.c` prints the same checks from the fibre formula alone (degree 48 at
q=7, 24 at q=5, 8 at q=3), so the model and the board agree.

## 2. The solver (`fibre_dp.c`)

Independent set = family `T_u subset F_7` over the 49 fibres with
`(T_u + w(u,v)) cap T_v = empty` for `u != v`; since the shift is a bijection
this forces `|T_u| + |T_v| <= 7` for every pair, and inside a pencil (w = 0) the
`T_u` are pairwise disjoint, so a pencil contributes at most `|available values|`.

DFS over fibres (fibre 0 first, then pencil by pencil), state = the forbidden
value mask of every unprocessed fibre, branching over all subsets of the
available values in decreasing size. Pruning:
* (F) fibre-0 capacity `|F_7 \ forbid[0]|`;
* (P) per-pencil bound `|values not globally forbidden in that pencil|`;
* the `|T_u| + |T_v| <= 7` cap, applied as `|T_next| <= 7 - max chosen |T|`.
* symmetry break: `H` is vertex transitive (Heisenberg group), so some maximum
  independent set contains the identity, i.e. value `0` lies in fibre `(0,0)`.

## 3. Runs (honest)

| q | points | known alpha | solver result | nodes | exhausted? | time |
|---|---|---|---|---|---|---|
| 3 | 27 | 6 (K(1)=7) | **6** | 797 | **yes -> exact** | <0.1 s |
| 5 | 125 | 17 (K1477) | **16** | 30,000,000 | no (cap) | 7.0 s |
| 7 | 343 | in [32,42] | **20** | 200,000,000 | no (cap) | several min |

So the validation demanded by the task (q = 5 -> 17) **failed**: the plain
fibre DP with the pencil bound is far too weak. Root pencil bound at q = 7 is
`7 + 8*7 = 63`, and the pair-of-pencils refinement (`b < 1` forces `a <= 3`,
so a two-pencil block is far below 12) was *not* finished inside the budget --
that is the missing strength. Nothing here contradicts the known
`alpha(H) >= 32`; it only fails to find it.

## 4. Witness `alpha(H) >= 32`, verified twice in this directory

`witness_q7_32.txt`: 32 chart points `(t,u2,u3)`, taken from the parent run's
33-point partial ovoid (point `p0 = (1,0,0,0)` removed).

1. **from coordinates** (fresh `F_7^4` rebuild): all 32 vectors `(t,1,u2,u3)`
   are isotropic, distinct, and `B(x,y) != 0` on all `C(32,2) = 496` pairs
   -> 0 orthogonal pairs.
2. **from the board file only**: my independently rebuilt 400-line list is
   identical to `research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt`,
   and every one of the 400 lines contains at most one witness point
   (histogram `{0:144, 1:256}`), see `witness_q7_32_boardcheck.json`.

Hence `alpha(H) >= 32`, `K(1) >= 33`. The upper bound 42 is Tallini's
`q^2 - q + 1` (not reproved here).

## 5. What would close it

The missing ingredient is a *pair/triple-of-pencils exact bound used dynamically
at every node*: two pencils with all values available satisfy `|A|+|B| <= 9`-ish
(the counting argument `|U_mu| + |A| <= 7` plus `|T_lam| + |B| <= 7` only gives
12), and dropping that to its true value turns the root bound 63 into roughly
`7 + 4*8`, which is the range of the truth. A budget of a few hours, not 35
minutes, is needed.

## 6. Files

| file | content |
|---|---|
| `fibre_model.py` | model builder, structure verification, Python reference DFS |
| `fibre_dp.c` | the C fibre-DP branch and bound (source of the node counts) |
| `verify_board.py` | independent `F_7^4` board rebuild + witness verifier (two ways) |
| `witness_q7_32.txt` | the 32-point witness in chart coordinates |
| `witness_q7_32_boardcheck.json` | board-file cross-check of that witness |
| `witness_q5.txt`, `witness_q7_raw.txt` | solver outputs (16 and 20 points) |

No git commit, no PDF/HTML; `.exe` and `__pycache__` removed.
