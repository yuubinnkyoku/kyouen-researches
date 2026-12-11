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

## Addendum: the adversarial audit, and what it overturned

An independent reviewer found twelve defects in the first commit (`d69969230`). All
twelve were real. Four of them changed what the round says.

**The interpretation was wrong.** I had written that the two halves agree in rank and
that the dead orbits explain the rest. They do not. `doily/M` under Sylow 3 is
*dead-free*, so `D = 0` and `C_H = L` identically — and yet `H_*(C_H)` is torsion-free
while `H_*(C^H)` carries a `Z/3`. `W(3,3)/M` under Sylow 3 is likewise dead-free with
`7 × Z/3` against `Z/9 ⊕ 7 × Z/3`. So the invariant and coinvariant complexes have
genuinely different integral torsion and the dead orbits are **not** the explanation.
What the dead orbits explain is the `Z/2` summands, the mod-2 split, and the failure of
universal coefficients. The items and the README are rewritten around this.

**A quoted vector was the wrong column.** I had written `dim_F2 H_*(L) = [1,0,1,0,1,0,1]`
for `W(3,3)/M` under Sylow 2. That is the *rank* vector; the mod-2 vector is
`[1,0,9,11,4,0,1]`. Comparing a rank vector against an `F_2` vector is a category error,
and the honest comparison is 26 against 22, not 4 against 22.

**A `True` literal was being gated on.** `run.py` wrote `"rank_symmetry": True`, and
`verify.py` summed that literal. `verify.py` therefore could not have detected a rank
mismatch. Round 84 was audited for exactly this pattern and it happened again. Now the
flag is computed from the two stored Betti vectors, `verify.py` recomputes the comparison
from the artifact, and it also checks the flag against the data it claims to describe.

**Two claims were half theorem, half measurement, and were labelled as if wholly
measured.** `rank H_*(C_H) = rank H_*(L)` is a theorem from `D ⊗ Q = 0`; only
`rank H_*(L) = rank H_*(C^H)` is measured. Written separately now.

The smaller findings, also fixed:

- The block matrix was printed as `[[A, B], [C, E]]` while the prose assigned
  `B_k: L_k → D_{k-1}`. With those directions the display must be `[[A, C], [B, E]]` —
  and the transposed display is exactly what produces the wrong third identity that I
  recorded as an error an hour earlier.
- The `D` illustration cited `W(3,3)/M` under Sylow 2, where `E ≡ 0` and `H_*(D) = D` is
  trivial. Four rows are like that; the honest count is `E ≠ 0` on 12 of 32.
- "3 relations 32/32" was true of far fewer substantive rows: `B` and `E` are empty on
  the 16 dead-free rows, and `E ≡ 0` on 4 more, so the third identity has content on at
  most 10 rows. The payload now carries `dead_block_entries` and
  `live_to_dead_entries` and the claim is stated with those counts.
- The "exactly one dead row agrees" sentence named the wrong metric and the wrong row.
  Under `betti_f2_combined` versus the invariant vector — the metric the field actually
  uses — the row is `doily/M/G`, not `H(3,4)/Δ/G`.
- No test exercised the `B_{k-1} A_k` term: `B` was zero in every fixture, so deleting
  that half of `relations` would have kept the suite green. There is now a fixture where
  only that term fires.
- Four test assertions could not fail (a value compared against the comprehension that
  defines it, an unconditional counter, two identical expressions, and an assertion
  implied by the preceding line). Replaced with explicit expected values.
- The `C = 0` gate can only fire on a bug in `sign_of`/`boundary`: for a dead
  representative with odd `h ∈ Stab(s)`, the pair `τ, hτ` cancels by `d(hs) = h_*d(s)`.
  So 32/32 is a consistency check on the implementation, not an independent test of
  proposition A, whose content is the `Z/2 → Z` torsion argument. Stated.

Re-pinned digest `d0d81181b944b74529b72528127d8dbccbf65b3d28a893fc324cc45ce92362ed`
(33 controls green; the payload changed, the numbers did not).
