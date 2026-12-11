# Round 88 — the block structure of the coinvariant complex

Round 87 ended with an open failure: `C_H = C ⊗_{ZH} Z` was built, but its differential
would not square to zero (`d² = 36,564` on `H(3,4)/Δ` under Sylow 5), so nothing about
`H_*(C_H)` was claimed. This round identifies the cause, and the cause turns out to be
two separate things, only one of which was a mistake.

## What was actually wrong

I had assumed a sign-convention problem on target orbits. It was not. Round 87 summed
each column over the whole source orbit, which replaces `d([s])` by
`|orbit|·d([s])`. Scaling a column is harmless for `d² = 0` only when the corresponding
row is scaled by the same factor in every degree — a change of basis. Round 87 scaled
columns alone, so the product picked up the intermediate orbit sizes. Reading each
column at the orbit's representative removes the factor and `d² = 0` holds.

The diagnostic was a hand computation on `doily/Δ/Sylow2`: the live complex `L` fails
`d² = 0` with a single nonzero entry, `A_1 A_2 = 128`, which is exactly
`Σ_k |O_k| · (true entry)`. That number should have been impossible — `C_H` is a
quotient of a complex by an equivariant sub-thing, so `d_H² = 0` unconditionally — and
chasing why it was not impossible found the scaling.

## The structure that the failure was hiding

I had the block bookkeeping backwards at first. `C = 0` is the *dead → live* block, so
`D` — not `L` — is the subcomplex, and `L` is the quotient. Both are needed and neither
is optional:

    d_k = [[ A_k , B_k ],        C_k : D_k -> L_{k-1} is zero
           [  0  , E_k ]]        because a hom Z/2 -> Z is zero.

Two things followed that I had not seen in round 87, and one of them is the round's
sharpest result: the *torsion* of the two halves differs. `W(3,3)/Δ` with its whole
group has `Z/3` on the fixed side (round 85's headline) and `Z/12` on the mirror side.
The `Z/4` is invisible to every character of the fixed complex.

A third consequence: `C_H` is not a complex of free groups, so the universal coefficient
formula does not apply to it. I tried to use it to *derive* the 2-torsion of `H_*(C_H)`
and got negative dimensions on 12 of the 32 rows, down to −36. On `doily/Δ/G` the
recurrence forces `t_3 = −1`, which is impossible, so the recurrence is simply not valid
there. Kept as a recorded value, not as a gate. On the two genuinely free complexes `L`
and `C^H` it holds on all 32 rows each, which is a real check.

## Errors of mine in this round

1. I claimed a quotient of a free group must be free and briefly suspected round 86 of
   being broken. Quotients of free abelian groups need not be free; round 86 was right.
   (This one is round 87's, restated here because it steered the opening.)
2. `combined_f2` emitted columns in orbit order while the rows were live-first, so
   composing `d_1` with `d_2` mixed index spaces and `d²` came out at 22 on
   `doily/Δ/Sylow2`. Fixed, and there is now a regression test that rebuilds the
   orbit-order variant and asserts it fails.
3. `relations` first asserted `A_{k-1}B_k + B_{k-1}E_k = 0`. Wrong: `B_k` maps
   `L_k → D_{k-1}`, so the correct identity is `E_{k-1}B_k + B_{k-1}A_k = 0`. The
   driver's mod-2 gate caught it — the two disagreed, and the gate was right.
4. `orbits` scanned every group element per cell, which is hopeless for `H(3,4)`; the
   first run sat on `GQ(2,4)/Δ/G` for minutes. Rewritten to use a generating set, with
   liveness by coefficient propagation (exact: a conflict proves an odd stabiliser
   element, and a conflict-free cover forces every stabiliser sign to be `+1`).
5. Three tests asserted things about `B.parity(record["A"])`, which is a dict keyed by
   degree, not a list. And my first corruption fixtures indexed rows that do not exist.
   Replaced with a four-level synthetic record, because `E² = 0` has no degree where it
   can fail on a three-level complex — there is no dead orbit in degree 0.

## Gates and their outcomes

32 rows, 664 dead orbits. Dead → live zero on 32/32. Rank symmetry on 32/32. The three
relations on 32/32. Odd-order rows with a dead orbit: 0 of 16. Whole-group witness on
the 26 rows with `|H| ≤ 4096`: 0 disagreements. Universal coefficients on `L` and on
`C^H`: 32/32 each. Mod-2 halves agree on 17 rows, including all 16 dead-free ones.

The `dead-free ⇒ mod-2 agreement` implication is a theorem (average by `|H|`, odd
there), and it is 16/16. Its converse holds on 1 of the 16 remaining rows, so it stays
an observation.

## Open

- The integral homology of `C_H` itself. Ranks come from `L` by theorem and mod-2 Betti
  numbers from `C_H ⊗ F_2` directly; the integral torsion of `C_H` was never computed.
- Which board produces which torsion prime. `Z/12` vs `Z/3` on `W(3,3)/Δ` is one
  instance, not a rule.
- The connecting map `H_*(D) → H_{*-1}(L)` was not computed, only the matrices that
  define it.
- `W(3,4)`, `H(3,9)`, `q ≥ 8`, and the outstanding round 76 audit findings.
