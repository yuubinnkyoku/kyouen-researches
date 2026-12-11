# Round 87 — the mirror of the fixed complex, and the trap on the way

Rounds 85 and 86 built `C^H = Hom_{ZH}(Z, C)`, the complex of `H`-invariant chains,
and found torsion in it — including in degree 0, where a simplicial complex can
never have any. Round 87 was meant to build the other half of the pair,
`C_H = C ⊗_{ZH} Z`. It does, and it also finds that the object one writes down
first is not that half at all.

## What `C_H` is, and why dead orbits are `Z/2`

`C` carries the *signed* action `g∘s = sign(g,s)·g s`, the only action for which
`d` is equivariant. An orbit is **dead** when some element of its stabiliser acts
on its cells by an odd permutation. Then

    C^H_k = Z^(#live orbits),   C_H,k = Z^(#live orbits) ⊕ (Z/2)^(#dead orbits).

A dead orbit satisfies `s ≡ −s`, so it is not a free generator: it is a `Z/2`.
This is statement A, and it is forced by the tensor relation `sign(h,s)[hs] = [s]`,
not chosen.

**Rank symmetry (statement B).** For `|H|` invertible in the coefficient field the
averaging map `x⊗1 ↦ (1/|H|)Σ h.x` is an isomorphism `(C_k)_H → C_k^H`. Hence

    rank H_k(C_H) = rank H_k(C^H)   for every k,

so the two halves agree rationally and every difference between them is torsion.
The `Z/2`s are exactly what makes the ranks match; a construction that forgets
them breaks this identity.

## The trap

The first thing one writes down is the *geometric* quotient `C/H`: one generator
per orbit, the faces of a representative added with coefficient `+1`. It looks
harmless, and it is wrong twice over. `geometric_quotient` builds it.

* It is **not a complex** on 23 of the 32 rows. The cost of picking a different
  representative is a sign, and `d²` reaches 36,564 on `H(3,4)/Δ` under its Sylow
  5-subgroup.
* Where it *is* a complex — 9 rows — it **violates rank symmetry** on 5 of them.
  The doily with its whole group is the cleanest: `b_2(C/H) = 1` against
  `b_2(C^G) = 0`.

The gate `all live ⇒ complex` is recorded but is *vacuous here*: no row has every
orbit live, so it is not evidence. The artifact says so in
`all_live_implies_complex_tested_on: 0`.

## The degree-0 defect, answered

Round 86 left the question of why `H_0(C^H)` can have torsion when the fixed set's
`H_0` never can. `d_1^H` is not the incidence matrix of a graph: it is a *weighted*
one. Every column meets at most two vertex orbits (checked on all 24 rows,
`widest_column_max = 2`), and the entry is the signed count of orbit edges through
the reference vertex, so magnitudes reach 32 (`H(3,4)`, Sylow 2). A column can
therefore be `(8,1)` or `(27,9)`, and the cokernel can have torsion.

`run.py` rebuilds `d_1^H` from scratch — stabiliser test for liveness, full-group
fixpoint for the coefficients, reference-cell reading for the entries — and its
cokernel torsion reproduces round 86's pinned `H_0` torsion on all 24 Sylow rows:

| board | side | subgroup | `H_0(C^H)` torsion |
|---|---|---|---|
| doily | Δ, M | Sylow 2 | `Z/2, Z/4` |
| doily | Δ, M | Sylow 3 | `Z/3` |
| `GQ(2,4)` | Δ, M | Sylow 2 | `Z/2, Z/8` |
| `W(3,3)` | Δ, M | Sylow 2 | `Z/2` |
| `W(3,3)` | Δ, M | Sylow 3 | `Z/3, Z/9` |
| `H(3,4)` | Δ, M | Sylow 2 | `Z/4, Z/8` |
| `H(3,4)` | Δ, M | Sylow 3 | `(Z/3)²` |

## What is *not* done

The homology of `C_H` itself. The live part of the coinvariant differential needs
the sign function `coeff(s)` on *target* orbits, and the version implemented here
fails `d² = 0` (e.g. `d² = 4` on `doily/Δ/Sylow3`), so the `Z/2` bookkeeping for
the homology is unfinished. It is recorded as open rather than published, and the
partial build is kept only where it is exercised: `coinvariant_complex` is not on
any path in `run.py`.

## Files

`quotient.py` — orbits, liveness (stabiliser test and full-group fixpoint), the two
halves, the geometric quotient, exact Smith normal form, `F_2` rank, homology
bookkeeping. No import from rounds 84–86 except the board cell model.
`run.py` — the 32 rows, the gates, the artifact.
`output/quotient.json` — digest `098a9a7283a8cd2065469d97e9c00d20b1e50368e4acc206c3590809e87a0dc4`,
timing-free by construction.
`test_quotient.py` — 20 controls, including the doily Sylow 3 row.

Run: `uv run --locked python run.py` (about 100 s), `uv run --locked python -m unittest test_quotient`.
