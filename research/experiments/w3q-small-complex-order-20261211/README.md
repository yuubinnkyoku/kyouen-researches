# Round 96 — the order formula is exact in exponents, not in factor counts

Round 95 read the connecting map off the differential and concluded that the order of
`H_k(C_H)` is not a lattice question. The conclusion is right; the formula it printed is
not, and this round pins down where it fails and why.

## The theorem

`C_H,k = Z^live_k (+) (Z/2)^dead_k`, the differential is `[[A_k, 0], [B_k, E_k]]` with the
`(dead -> live)` block zero, so `D_k = 0 (+) (Z/2)^dead_k` is a subcomplex, `L_k = Z^live_k`
is free, `0 -> D -> C_H -> L -> 0` is exact, and `delta_k = H_k(B_k)`.

Let `T_k` be the torsion subgroup of `H_k(L)`, and

    Omega_k = v_2 |T_k|              (the exponent *sum*, not the number of factors)
    r_k     = dim delta_k(T_k)       (delta on the torsion summand, not on all of H_k(L))
    c_k     = dim H_k(D;F_2) - rank delta_(k+1).

Then

    v_2 |tor H_k(C_H)| = Omega_k - r_k + c_k.

Proof. `H_(k-1)(D)` is an F_2-vector space, so `2 delta_k(x) = delta_k(2x) = 0`; hence
`2 H_k(L) <= ker delta_k`. Write `T_k/2T_k` for the exponent-2 quotient, of dimension `t_k`.
The kernel meets the torsion in the preimage of `ker(delta-bar)` under `T_k -> T_k/2T_k`,
so

    |ker delta_k n T_k| = |2 T_k| * 2^(t_k - r_k) = 2^(Omega_k - t_k) * 2^(t_k - r_k)
                        = 2^(Omega_k - r_k).

The snake gives `0 -> coker delta_(k+1) -> H_k(C_H) -> ker delta_k -> 0`, and `coker
delta_(k+1)` is a quotient of the elementary group `H_k(D)`, so the orders multiply:
`v_2 = (Omega_k - r_k) + c_k`. QED

## Where round 95's version went wrong

Round 95 wrote `(t_k - rank delta_k) + c_k`. Both terms are the wrong object, and the two
errors are independent:

1. `t_k` is the *number* of even invariant factors, which is `dim T_k/2T_k`, not
   `v_2 |T_k|`. They agree only when every 2-primary factor is exactly `Z/2`. The gap
   `e_k = Omega_k - t_k` is the exponent excess, and it is nonzero exactly when an
   invariant factor is 4 or more — the same non-elementary hypothesis round 94 needed
   for the type question.
2. `rank delta_k` is the dimension of the image of `delta_k` on all of `H_k(L)`, which
   includes the free summand `Z^(beta_k)`. The formula needs the image on `T_k` alone.
   Since `delta` kills `2 H_k(L)`, the free summand contributes `dim delta(F_2^(beta_k))`
   to `rank delta_k` and nothing to `r_k`.

Round 95 noticed the second defect (its `free_hit` field is exactly `rank - t` there) and
clamped the first one away with `max(0, ...)`. The clamp is the reason its sample looked
like a bound rather than a formula.

## The degrees that differ

Fourteen of the 108 stored degrees differ from round 95's expression. Ten of them are the
clamp (`t_k = 0`, `rank delta_k = 1`, round 95 gives `-1`, truth `0`). Three have an
exponent excess of 1:

| board / side / subgroup | degree | `t` | `Omega` | `rank delta` | `hit` | `c` | round 95 | exact |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| `W(3,3)/delta/G` | 2 | 1 | 2 | 1 | 1 | 0 | 0 | **1** |
| `W(3,3)/delta/Sylow2` | 2 | 9 | 10 | 9 | 9 | 0 | 0 | **1** |
| `H(3,4)/delta/Sylow2` | 3 | 8 | 9 | 8 | 8 | 0 | 0 | **1** |

and one is a free summand that the clamp does not cover, because the count there was
positive:

| board / side / subgroup | degree | `t` | `Omega` | `rank delta` | `hit` | `c` | round 95 | exact |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| `H(3,4)/M/Sylow2` | 3 | 8 | 8 | 8 | 5 | 1 | 1 | **4** |

That last one is off by 3: `beta_3 > 0` for that row, and three dimensions of the image of
`delta_3` come from the free summand. So the failure is not exotic — it is in the same
`H(3,4)` family as the `2^17`.

## Verification

- **Formula, 90 of 90 exact degrees.** `Omega - hit + coker` equals the 2-valuation of
  round 89's exact torsion (`repair.json`, `actual_torsion`) on every degree that has one.
- **18 of 18 predicted degrees.** The two `H(3,4)` Sylow-2 rows have no exact torsion; the
  formula reproduces round 93's `predicted_order` on all eighteen of their degrees,
  including `4 - 0 + 13 = 17` in degree 4 of `H(3,4)/delta/Sylow2`.
- **76 of 76 rebuilt degrees.** `orders.py` recomputes `Omega_k`, `r_k`, `c_k` and
  `rank delta_k` from the blocks on the twelve rows small enough to diagonalise here; every
  value agrees with the fields round 93 stored (`live_torsion`, `hit`, `coker_dimension`,
  `delta_rank`). This is what shows the stored fields mean what the formula needs.
- **8 controls** (`test_orders.py`), including a `Z/12`, a `Z/4` where only the new formula
  is right, and a complex whose cokernel term is 1.
- **90 of 90 lower bounds:** `2^(c_k)` divides the exact torsion.

Nothing here diagonalises `C_H`. The matrices are `A_*` of `L`, at most 282 wide, and the
rest is mod-2 rank.

## What the audit of round 95 found

The round-95 claims were re-examined adversarially; five findings are recorded in the log.
The three that touch published items:

- The vanishing block is the **top-right** `(dead -> live)` entry of `[[A,0],[B,E]]`, not
  the bottom-left one. K2138 said "bottom-left", which read literally asserts `B_k = 0` and
  destroys its own theorem. The argument and the data were always about the top-right.
- The twelve failing degrees were described as "all with `rank delta_k > t_k`". Two of them
  have `rank delta_k = t_k` and `beta_k = 0`, and their failure is the exponent excess, not
  the free summand. The description pointed the diagnosis at the wrong cause.
- "The split between free and torsion needs the lattice coordinate change this round
  avoided" is false: round 93 already stored `hit`, `live_torsion` and `kernel_order`, i.e.
  exactly the split, and `v_2(kernel_order) + coker_dimension` already equalled the exact
  answer on 90 of 90. Round 95's 78 of 90 is a regression introduced by replacing orders
  with counts.

## Limits

The **type** of `H_k(C_H)` is untouched: round 94's obstruction stands, and the order is
all this gives. The eighteen degrees of the two `H(3,4)` Sylow-2 rows still have no direct
Smith computation, so `2^17` keeps one computation plus this second derivation of the same
order. The 4 rows with more than 60 live generators were not rebuilt here; their `Omega`
and `hit` are round 93's stored values.
