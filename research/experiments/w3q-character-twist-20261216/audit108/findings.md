# audit108 — round 108 character twist

Scripts:
- a1_characters.py — independent |Hom(H,±1)| = |A[2]| for A = H/H' (normal closure
  of commutators of generators, then |{h : h² ∈ H'}|/|H'|), plus multiplicativity and
  distinct-kernel checks on the tables `twist.characters` returns.
- a1c_sylow.py — same test restricted to the Sylow p-subgroups used by the sweep.
- a2_brute.py — eps_blocks vs the definitions: signed permutation matrices, invariant
  lattice (each generator fixed + Q-rank + SNF of the generator matrix), coinvariant
  SNF, and the transfer sum Σ_h eps(h)sgn(h,σ)hσ.
- a3_homology.py — degree-by-degree Smith invariants of H_*(C^H_eps) and
  H_*(C_{H,eps}) computed from those matrices, vs D.diamond.
- mutate.py — runs the shipped suite with gates (1),(2),(4),(5),(6),(7) deleted and
  row["q_sizes"] replaced by 1s.

Results (see *.out):
- characters: 16/16 rows agree with |A[2]| (boards 2,2,1,2; Sylow2 8,8,8,8; Sylow3
  1,1,1,1; Sylow5 1,1,1,1). 0 mismatches.
- eps_blocks: 3 cases × all small characters, chain groups Z^live ⊕ (Z/2)^dead and
  Z^rank all match, H_* matches degree by degree, transfer formula matches.
- tests: 20/20 pass (52 s); they also pass with the gates gutted.

## Resolution (added after the audit, by the round's author)

The 20-test suite above was the pre-fix state.  After the audit the suite was rewritten
to 26 tests and the gates now bite:

- gates (1), (2), (3), (6) each have a test that fails when the gate is suppressed.
  Re-running the same mutation class (filtering `gates_eps`' failures down to gate (3)
  alone, at the end of the function) now breaks three tests:
  `test_corrupted_invariant_columns_break_the_gauge`,
  `test_nonzero_c_block_is_caught`, `test_p_torsion_in_q_is_caught`.
- `test_q_orders_are_stabiliser_orders` was replaced by one that rescans the whole
  group for each live orbit and compares with `q_sizes` entry by entry.
- `test_first_character_is_trivial` (tautological, since `characters` sorts by kernel
  size) was replaced by a closure test: the set of kernels is closed under symmetric
  difference, which is the statement that the characters form a group.
- `test_every_table_is_multiplicative` is now exact over (generators x whole group)
  rather than a 52-element sample.
- The `skipTest` on the doily Sylow-2 row was removed; that row is in budget, so a
  skip would hide a regression.
- `row_for` now records a gate that raises as `gate_error` instead of aborting the
  sweep -- gate (4) fires on a free summand in Q and gate (7) then multiplies by
  `None`.
- Gate (5) is documented as structural (a `Z/2 -> Z` block cannot carry odd torsion),
  so it is not claimed as tested.
