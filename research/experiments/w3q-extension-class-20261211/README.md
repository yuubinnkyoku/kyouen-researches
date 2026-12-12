# Round 98 — the extension class is a linear map

Round 93 wrote down the short exact sequence

    0 -> coker delta_(k+1) -> H_k(C_H) -> ker delta_k -> 0,

round 94 proved that both ends are elementary 2-groups and that the class therefore lives in
`Ext^1` of the 2-primary parts, and round 97 recorded that nobody had computed the class.
This round computes it, identifies it, and uses it to decide splitting without solving for
sections.

## The class

Both ends are `F_2`-vector spaces, and for elementary 2-groups `K, C`

    Ext^1_Z(K, C) = Hom_Z(K, C) = Hom_(F_2)(K, C),

so the extension is classified by a **linear map**. Take `x` of order 2 in `ker delta_k`, a
cycle `z` representing it, and `x'` with `A_(k+1) x' = 2z`. Then

    kappa(x) = [ B_(k+1) x' ]  in  coker delta_(k+1).

`(z, y)` is a cycle of `C_H` when `E_k y = B_k z`, and

    2 (z, y) = d_(k+1)(x', 0) - (0, B_(k+1) x'),

so `kappa(x)` is the obstruction to halving `[(z, y)]`. A short exact sequence of `F_2`-vector
spaces splits, so `kappa = 0` means the middle is elementary, and a split middle gives
`kappa = 0`:

    tor_2 H_k(C_H) is elementary   <=>   kappa_k = 0          (hypothesis: ker delta_k elementary)

The hypothesis is checked, not assumed: a generator of `ker delta_k` of order divisible by 4
makes order 4 present for a reason `kappa` cannot see, and those degrees are reported as
`beyond` rather than decided.

## What it replaces

Round 94 decided splitting by solving for sections in the *large* complex; two rows went over
its budget and the programme's largest 2-part, `H(3,4)/delta/Sylow2` degree 4, was out of
reach that way. `kappa` needs one Smith form of `A_(k+1)` — a few hundred wide at worst — and
mod-2 linear algebra in the dead coordinates.

## Files

| file | role |
|---|---|
| `klass.py` | the class, its proof, and the `F_2` linear algebra it rests on |
| `test_klass.py` | controls, including two synthetic cones with hand-computed types |
| `run.py` | 16 rows, 108 degrees; the splitting gate against round 97's exact types |
| `ambiguity.py` | the audit of round 97's mod-2 claim: which types order and `F_2` dimension cannot separate |
| `regress96.py` | the audit of round 96's generator orientation: did any published number move? |

## Controls

The two load-bearing controls are synthetic cones whose homology is computed by hand **and**
by round 89's modulus engine, which knows nothing about `kappa`:

| control | `L` | `B_2` | `H_1(C_H)` | `kappa` |
|---|---|---|---|---|
| non-split | `Z --0--> Z --2--> Z` | 1 | `Z/4` | 1 |
| split | same | 0 | `(Z/2)^2` | 0 |

Both have `|H_1| = 4`, so the order cannot tell them apart and the class can. A third control
refuses the case where `H_1(L) = Z/4`, and three more check the `F_2` kernel, quotient and
coordinate routines against hand answers.

## Results

See `output/extension.json` and `run.log`. The splitting gate compares `kappa_k = 0` with
round 97's stored exact type being elementary; the excess check confirms that every nonzero
`kappa` sits in a degree whose 2-part has a factor at least 4.
