# DZ q=1 slice universal proof (K2319/K2320 DZ q=1 -> proved)

Kit: `parabola-ddim-moment-curve-s0-l3-dz1-universal-1230z-20261214`
Date: 2026-12-14 (s0 fast lane, session 1230z)
Upgrades the q = 1 slice of the DZ family (K2319/K2320, status
computed) to **proved** for the full natural domain.  The q = 0
slice remains COMPUTED (disclosed, not proved here).

## Theorem

For the published setting protocol (d = 2m, W = [0..m-1] u
[m+1..4m], unit exchange step (i,j) via `q20_extract.sym_apply`,
step inc = 2(y-x)+2, cap 20m), for **all** integers

    w >= 1,   p >= 1,

the DZ family

    DZ(w,p) = (0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-1),(1,1)

is a legal play from W to the state

    [-(p+1), w-p-2] u {w-1} u [w+2, 4m]

on the q = 1 diagonal

    m* = w(p+2) + 2,

with total norm gain

    inc = m^2 + G3(w-p-2) - G3(-p-2) + (w-1)^2 - G3(w+1),

where G3(a) = a(a+1)(2a+1)/6.  Every step has inc >= 4, hence
norm(DZ q=1) - norm(W) >= 4 universally on the domain.

## Proof structure (all machine-checked, exact Fraction arithmetic)

- T1 seed: S0 + Smid(s in [0,p-1]) + 3 seams (identical to the
  DX/MASTER/TB1* seed; the seed phase is w-free).
- T2 cycle: C11 + C12mid(b in [1,p-1]) + C12end + 4 seams
  (identical lemmas as DX/MASTER/TB1*; cycle counter c in
  [1, w-1]).
- T3 final (1,1) (NEW lemma DZ11, on the diagonal m := m*): the
  pre is the C12end post at c = w-1, where block1 has shrunk to
  the exact 2-point block [w, w+1]; the (1,1) kills it, births
  {w-1} (gap p+1 >= 2 to block0, no merge) and {w+2} (merges
  into [w+3, 4m]); the result is the published q=1 state.
  w = 1: zero cycles; the seed post seed_p at m := m* IS the
  DZ11 pre at w = 1 (seam-checked).  + 3 seams.
- T5 global implications: the diagonal m* implies every per-step
  domain over every loop range; 10 corner-substitution nonneg
  checks.  Margins: G2 = p+1, G3 = 1, G4 = 1 (all > 0).
- T6 inc identity: closed form equals norm(state) - norm(W) as a
  polynomial identity; diagonal inc >= 4 DECIDED by the corner
  oracle (no fallback note).
- T7 concrete replay: wide grid w in [1,17], p in [1,13] (221
  points) + 15 large points (m up to 1042), all matching grammar
  replay == state and inc == closed form == norm difference.
  0 bad.
- T8 census biconditional: every DZ q=1 member (m <= 110, 366
  parameter points, visible=23) replays exactly; census
  membership iff inc <= 20m; census inc equals the closed form.
  0 failures.
- T9 q=0 disclosure: the q=0 slice (m = w(p+2)-1, 4-block state)
  is NOT proved here; a grid replay scan (COMPUTED evidence
  only, clearly labelled) confirms the published q=0 state
  formula on w in [1,30], p in [1,20], 0 bad.

## Files

- `scripts/l3_dz1_proof.py`  the proof script (self-contained
  checker; imports the pinned sibling kits for the grammar,
  census and norm references).
- `output/dz1proof-log.json`  machine log (checks, verdicts).
- `output/run1.log`, `output/run2.log`  two full runs,
  byte-identical (sha256 in MANIFEST), final line
  `DZ1PROOF_OK checks=36`.

## Method notes

- The checker mirrors `q20_extract.sym_apply` on 7-variable
  polynomial states (MP7 ring, exact Fractions); every lemma
  proves pre --(i,j)--> post as a polynomial identity under an
  explicit domain, including validity of the pre state,
  collision avoidance (x != y, x != y+2), and inc >= 4.
- Domains are discharged from the single diagonal hypothesis by
  a corner-substitution oracle.
- Epistemic scope: this proves reachability of the DZ family on
  its q=1 diagonal for w >= 1, p >= 1.  The q=0 slice, optimality,
  non-reachability off the diagonal, and the 11x11 open board
  are all out of scope.
