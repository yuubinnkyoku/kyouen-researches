# TB2 family universal symbolic proof (s0 cross-walk, L3, 1130z, 2026-12-14)

Kit ID: `parabola-ddim-moment-curve-s0-l3-tb2-universal-1130z-20261214`

## What is proved

**TB2 (universal, oracle-complete).** For every B >= 1, the grammar

```
(0,0), (1,1)^(B-1), (1,2), (1,3),      m = 2B+2
```

drives the s0 cross-walk start W(m) = [0, m-1] | [m+1, 4m] to exactly the
published TB2 state

```
(-1, B) | (B+3, 4m-1) | {4m+2}
```

and the B = 0 slice (m = 2, grammar (0,0),(1,1),(1,3)) reaches
(-1, 0) | (3, 7) | {10} concretely. This upgrades TB2 from COMPUTED
(schema fit + replay, K2319/K2320) to PROVED.

**inc closed form (proved identity).** Cumulative inc over the full
grammar equals

```
m^2/2 + 15m + 4
```

verified both as a polynomial identity against the state norm and by
concrete replay on B = 0..60 (61 cases, 0 bad).

## Proof structure (l3_tb2.py)

1. **Seed** (0,0): W -> seedA = (-1,-1) | (1, m-2) | (m, 4m), dom m >= 4.
2. **Loop lemma** (1,1): the invariant
   `S(t) = (-1, t-1) | (t+1, m-t-2) | (m-t, 4m)`
   is preserved: block1 shrinks from both ends, {x-1} merges into
   block0, {y+1} merges into block2; gaps 2 and 2. Domain m >= 2t+5
   keeps pre and post block1 alive.
3. **(1,2) step** at t := m/2-2 (= B-1): singleton block1, block2 top
   trimmed, {x-1} merges, {4m+1} births:
   `(-1, m/2-2) | (m/2, m/2) | (m/2+2, 4m-1) | {4m+1}`.
4. **(1,3) step**: both singletons die, {m/2-1} merges into block0,
   {4m+2} births: `(-1, m/2-1) | (m/2+2, 4m-1) | {4m+2}` = tb2_state
   on the diagonal B = m/2-1 (seamed against the published
   tb2_state(m, B) for B in {1,2,3,4,5,10}).
5. **Domain implications**: the loop range t = 0..B-2 (m = 2B+2)
   meets m >= 2t+5 with slack 1 at the worst corner t = B-2.
6. **inc identity**: norm_state(final) - NORM_W == m^2/2 + 15m + 4.
7. **U5 tie-in**: concrete replay grid B = 0..60, state equality and
   cumulative inc vs the closed form, 61 + 61 cases, 0 bad.

MP variables: (m, r, d, s) = (m, -, -, t). Fractions enter only via
the diagonal substitution t = m/2-2 (B = m/2-1); all block bounds stay
integral on m even.

## Verification status

- `TB2_OK checks=16` (U1 lemmas 4, U2 seams 7, U3 inc identity 1,
  U4 domain 2, U5 grids 2).
- Two consecutive runs byte-identical (`output/tb2-run1.txt`,
  `output/tb2-run2.txt`, same sha256).
- Sibling kit dependencies (pinned, unchanged):
  `parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214`
  (pair_push_family.py, q20_extract.py) and
  `parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214`
  (l3_master.py: tb2_grammar, tb2_state, tb2_m).
- check.py / build.py not run this session (fast-lane convention).

## Files

- `scripts/l3_tb2.py` -- proof script (TB2_OK checks=16)
- `output/tb2-log.json` -- machine-readable summary
- `output/tb2-run1.txt`, `output/tb2-run2.txt` -- two runs, byte-identical
- `MANIFEST-sha256` -- sha256 of every file in the kit
