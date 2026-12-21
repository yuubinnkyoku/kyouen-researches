# Round 89 — the integral homology of the coinvariant complex, at last

Round 88 ended with an explicit gap: `H_*(C_H)` was never computed integrally, because
`C_H` is not degreewise free and the universal coefficient recurrence does not apply to
it, so the deduction "the odd-primary parts of `H_*(C_H)` and `H_*(L)` agree" could not be
tested. This round closes the gap. The deduction is correct, and it is now a measurement
on 30 of the 32 rows.

## What was tried first, and why it does not work

The obvious route is a free resolution of a complex: replace each `C_H,k` by its two-term
free resolution `0 → Z^(d_k) → Z^(n_k) → C_H,k → 0` and take the total complex. Its
homology would equal `H_*(C_H)` by the classical hyperhomology spectral sequence, and the
total complex is free, so the existing Smith-form machinery would apply unchanged.

It does not work as stated, and the reason is worth recording. The horizontal lifts
`P_q(C_p) → P_q(C_{p-1})` are only determined modulo `2`, so the total complex satisfies
`d² = 0` only modulo the dead relations: `d_(p-1) d_p` lands in `2 Z^(dead)`, not in zero.
A genuine bicomplex needs a Cartan–Eilenberg resolution with three resolution degrees, and
the `q = 1` row must be chosen so that its own square vanishes. That is more machinery than
the computation needs, and it was abandoned rather than patched.

The route that works is the modulus. `C_H,k = Z^(n_k) / K_k` with `K_k = 0^(l_k) ⊕ 2Z^(d_k)`,
free on *all* the orbits. Then `H_k = A / (K_k + im d_(k+1))` with `A` the kernel of the live block
intersected with the congruence `{f : B_k f ≡ 0 mod 2}` on the dead block, and `A`'s basis falls out of the Smith form `U B_k V = S`
without any extra work: `V e_i` when `S_ii` is even, `2 V e_i` when it is odd.

## Three mistakes of my own, and the fixtures that now hold them

1. **The modulus was `diag(1,...,1,2,...,2)`.** That quotients out the live summands and
   leaves `(Z/2)^(d_k)`, which makes every differential ill defined. It is `0` in the live
   slots. Found by hand while writing the module docstring, before any run.
2. **A cycle was taken to need only even dead coordinates.** It also needs the live
   coordinates to vanish. With only the evenness, `Z --3--> Z` acquires a spurious
   `H_2 = Z`. This was found by a unit test that disagreed with a hand computation, and
   `test_chain_map_gate_fires` now pins it with both halves of the fixture.
3. **The sparse mod-2 rank kept even entries of the live block.** An even coefficient is
   zero over `F_2`. The gate caught it on the doily under Sylow 5 as a disagreement with
   round 88's independent build, which is exactly the cross-round check the gate exists
   for.

One of the three was caught by a comparison against data from an earlier round, not by
reasoning: the sparse mod-2 rank disagreed with round 88's build on the doily under Sylow
5. The modulus and the missing coordinate condition were caught by a docstring and a unit
test. That mix is the argument for keeping the cross-round comparisons as gates rather
than as decoration.

## The result

20 rows computed exactly, 10 by the dead-free identity `C_H = L`, 2 skipped above the cell
budget. Free ranks agree with `H_*(L)` on 30/30, odd-primary parts on 30/30, mod-2 Betti
numbers with round 88 on 32/32, and the trivial subgroup reproduces round 84 on the full
doily complex on both sides.

`H_*(C_H)` turns out to be a genuinely third object. On 11 of the 30 known rows it differs
from both `H_*(L)` and `H_*(C^H)`. `W(3,3)/Δ/G` is the one-line version: `Z^3 ⊕ Z/12`,
`Z^3 ⊕ Z/6`, `Z^3 ⊕ Z/3`, so the odd class survives and the 2-part runs `Z/4`, `Z/2`, `0`.

## A correction to round 88

Round 88's README described `W(3,3)/M` under Sylow 3 as dead-free "with `7 × Z/3` on the
coinvariant side against `Z/9 ⊕ 7 × Z/3` on the invariant side". Both sides carry
`Z/9 ⊕ 7 × Z/3`; only the degrees differ. That sentence should have used `doily/M/Sylow3`,
which does show the phenomenon (torsion-free `L`, `Z/3` on the invariant side). The
correction is recorded in this round's knowledge item and in round 88's README rather than
silently.

## Renumbering

This round's items were provisionally K2120 and K2121 and are now K2122 and K2123. The
other lane had landed its own K2120 in `7e0e5741a`, which is an ancestor of the commit this
round was built on, so the collision was mine: I did not check the number space before
committing. The method item is K2122 and the computation item is K2123.

## Process note

Six `run.py` processes were left alive across the abandoned attempts, one holding 2 GB,
because `pkill -f run.py` does not match on Windows and the first background launch lost
its `cd` to `&`. Several ran concurrently and starved each other, which is the exact hazard
the standing instructions warn about. The fix was to list the command lines with
`Get-CimInstance Win32_Process` and kill by PID, then launch exactly one run under
`tools.process.start`. The driver now takes 140 s, of which the two largest Sylow-2 rows of
`H(3,4)` would take longer than that on their own, hence the cell budget.

## Handoff

- `H(3,4)/Δ/Sylow2` (1033 cells) and `H(3,4)/M/Sylow2` (725) are the only gaps. They need a
  faster exact Smith form, not new mathematics.
- The 2-primary *exponents* of `H_*(C_H)` rest on one engine. A second exact algorithm, for
  instance a mod-`4` model with modulus `4` on the live slot and `2` on the dead one, would
  test them and is the obvious next step.
- Every torsion prime in the grid divides the order of the acting group, on 90 vectors.
  That has no mechanism yet.
- The localisation statement still has no content here: the Sylow rows make it applicable
  and the torsion is monochromatic anyway.
- `W(3,4)`, `H(3,9)` and `q ≥ 8` remain untouched.
