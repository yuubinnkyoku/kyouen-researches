# MASTER family universal proof (K2320 -> proved)

Kit: `parabola-ddim-moment-curve-s0-l3-master-universal-1040z-20261214`
Date: 2026-12-14 (s0 fast lane, session 1040z)
Upgrades K2320 (`research/knowledge/items/K2320-master-family.md`, status
computed) to **proved**, and supersedes the "symbolic proof is the posed
next task" note of the 1000z kit.

## Theorem

For the published setting protocol (d = 2m, W = [0..m-1] u [m+1..4m],
unit exchange step (i,j) via `q20_extract.sym_apply`, step inc =
2(y-x)+2, cap 20m), for **all** integers

    E >= 4,   p >= E-2,   w >= 1,   pi >= 0,

the MASTER family

    F(p,w,E,pi) = (0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-1),
                  (1,1),(1,2)^(E-3),[(2,2),(2,3)^(E-3)]^pi

is a legal play from W to the state

    [-(p+1), w-p-2] u [w-E+2, t] u [t+E, 4m],   t = pi+w-E+2

on the diagonal

    m* = w(p+2) + (E-1)(pi+1),

with total norm gain

    inc = m^2 + G3(w-p-2) - G3(-p-2) + G3(t) - G3(w-E+1) - G3(t+E-1),

where G3(a) = a(a+1)(2a+1)/6.  Every step has inc >= 4, hence
norm(MASTER) - norm(W) >= 4 universally on the domain.

## Proof structure (all machine-checked, exact Fraction arithmetic)

- T1 seed: S0 + Smid(s in [0,p-1]) + 3 seams (E-free; same as K2318 DX).
- T2 cycle: C11 + C12mid(b in [1,p-1]) + C12end + 4 seams (same lemmas
  as DX; cycle counter c lives in slot 5).
- T3 final phase: C11 at c=w + C12mid run b in [1,E-3] (b <= E-3 <= p-1,
  so the b=p merge step C12end is never reached) + MF12zero (pi=0, on
  the diagonal m*(pi=0)) + 5 seams.
- T4 pair phase (new 7-variable lemmas, slots 0=m,1=p,2=w,3=E,4=pi,
  5=rho,6=b): MP22, MP23mid(b in [1,E-4]), MP23end (rho < pi),
  MP23last (rho = pi, on the diagonal; the singleton block [t+1,t+1]
  vanishes) + 6 seams.
- T5 global implications: the diagonal m* implies every per-step domain
  over every loop range; 14 corner-substitution nonneg checks
  (G1-G8: seed, cycle, final, pair domains + monotonicity).
- T6 inc identity: closed form equals the per-step sum on the diagonal
  (polynomial identity); E=4 slice equals the published DX inc form
  (K2318); diagonal inc >= 4 via corner oracle.
- T7 concrete replay: wide grid E in [4,14], p in [E-2,E+8],
  w in [1,8], pi in [0,8] (8712 points) + 14 large points
  (m up to 15999), all matching grammar replay == state and
  inc == closed form == norm difference.  0 bad.
- T8 census biconditional: every census member (m <= 110, 23220
  parameter points, visible=79) with a MASTER witness replays exactly;
  the census inc equals the closed form.  0 failures.
- T9 DX identity: at E=4 the grammar, diagonal and state coincide with
  the published DX family (K2318) on 252 points.

## Files

- `scripts/l3_master_proof.py`  the proof script (self-contained
  checker; imports the pinned sibling kits for the grammar, census and
  DX reference forms).
- `output/masterproof-log.json`  machine log (checks, verdicts).
- `output/run1.log`, `output/run2.log`  two full runs, byte-identical
  (sha256 878e4b9e...), final line `MASTERPROOF_OK checks=57`.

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
- Epistemic scope: this proves reachability of the MASTER family on
  its diagonal for the stated domain.  It does not claim optimality,
  non-reachability off the diagonal, or anything about the 11x11 open
  board.
