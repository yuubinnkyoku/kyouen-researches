# TB1* family universal proof (K2320 TB1* -> proved)

Kit: `parabola-ddim-moment-curve-s0-l3-tb1s-universal-1130z-20261214`
Date: 2026-12-14 (s0 fast lane, session 1130z)
Upgrades the TB1* slice of K2320 (`research/knowledge/items/K2320-master-family.md`,
status computed) to **proved** for the full natural domain.

## Theorem

For the published setting protocol (d = 2m, W = [0..m-1] u [m+1..4m],
unit exchange step (i,j) via `q20_extract.sym_apply`, step inc =
2(y-x)+2, cap 20m), for **all** integers

    w >= 2,   p >= 1,

the TB1* family

    TB1*(w,p) = (0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-2)

is a legal play from W to the state

    [-(p+1), w-p-3] u [w, 4m-1] u {4m+1}

on the diagonal

    m* = pw + 2w - p - 3,

with total norm gain

    inc = m^2 + G3(w-p-3) - G3(-p-2) + G3(4m-1) - G3(w-1)
          + (4m+1)^2 - G3(4m),

where G3(a) = a(a+1)(2a+1)/6.  Every step has inc >= 4, hence
norm(TB1*) - norm(W) >= 4 universally on the domain.

## Proof structure (all machine-checked, exact Fraction arithmetic)

- T1 seed: S0 + Smid(s in [0,p-1]) + 3 seams (identical to the
  DX/MASTER seed; the seed phase is w-free).
- T2 cycle: C11 + C12mid(b in [1,p-1]) + C12end + 4 seams (identical
  lemmas as DX/MASTER; cycle counter c in [1, w-3]).
- T3 final cycle (c = w-2, NEW lemmas on the diagonal m := m*):
  TFC11 (the (1,1) step), TFmid (the (1,2) steps b in [1,p-2]),
  TFvanish (b = p-1: the block [w-1, w+p-2-b] collapses to the point
  [w-1,w-1] and dies), TFlast (b = p: the point merges into the left
  block, producing the terminal state), TF11p1 (the p = 1 slice:
  TFC11 directly into TFlast) + 7 seams.  The terminal state IS
  tb1s_state on the diagonal.
- T4 w = 2 degenerate slice (m := p+1, NEW lemmas): S0deg (the p = 1
  seed, constants), Smidlast (the (0,1) step at s = p-2: block
  [1, m-p] dies), Slast (the (0,1) step at s = p-1: terminal state).
  The standard Smid chain covers s in [0, p-3] at m = p+1; the
  domain m >= s+4 is tight at the corner s = p-3.  + 6 seams.
- T5 global implications: the diagonal m* implies every per-step
  domain over every loop range; 11 corner-substitution nonneg checks.
  Margins: G2 = 2p, G3 = p+1, G4 = w, G1 = 1+p'+3w'+p'w',
  G0 = 3+2p'+3w'+p'w' (all strictly positive on the orthant).
- T6 inc identity: closed form equals norm(state) - norm(W) as a
  polynomial identity; diagonal inc >= 4 DECIDED by the corner
  oracle (unlike MASTER, no fallback note needed).
- T7 concrete replay: wide grid w in [2,17], p in [1,13] (208
  points) + 15 large points (m up to 994), all matching grammar
  replay == state and inc == closed form == norm difference.  0 bad.
- T8 census biconditional: every TB1* member (m <= 110, 376
  parameter points, visible=12) replays exactly; census membership
  iff inc <= 20m; census inc equals the closed form.  0 failures.
- T9 K2319 erratum cross-check: the erroneous diagonal
  m_K2319 = 3(w+p+1)-10 satisfies the polynomial identity
  m_K2319 - m* = -(p-1)(w-4) in Z[p,w]; the agreement locus is
  exactly {p=1} u {w=4} (grid-verified, 56 points); the published
  TB1 fits (4,1),(4,2),(5,1),(6,1) all lie on the locus.

## Files

- `scripts/l3_tb1s_proof.py`  the proof script (self-contained
  checker; imports the pinned sibling kits for the grammar, census
  and norm references).
- `output/tb1sproof-log.json`  machine log (checks, verdicts).
- `output/run1.log`, `output/run2.log`  two full runs, byte-identical
  (sha256 in MANIFEST), final line `TB1SPROOF_OK checks=61`.

## Method notes

- The checker mirrors `q20_extract.sym_apply` on 7-variable polynomial
  states (MP7 ring, exact Fractions); every lemma proves
  pre --(i,j)--> post as a polynomial identity under an explicit
  domain (m >= bound + monotone plan), including validity of the pre
  state, collision avoidance (x != y, x != y+2), and inc >= 4.
- Domains are discharged from the single diagonal hypothesis by a
  corner-substitution oracle (shift each variable to its loop-range
  lower bound; nonnegativity of all coefficients certifies the
  implication).
- Epistemic scope: this proves reachability of the TB1* family on
  its diagonal for w >= 2, p >= 1.  It does not claim optimality,
  non-reachability off the diagonal, or anything about the 11x11 open
  board.
