# DZ q=0 slice universal proof (K2319/K2320 DZ q=0 -> proved; the LAST computed schema of residue-67 closes)

Kit: `parabola-ddim-moment-curve-s0-l3-dz0-universal-1330z-20261214`
Date: 2026-12-14 (s0 fast lane, session 1330z)
Upgrades the q = 0 slice of the DZ family (K2319/K2320, status
computed) to **proved** for the full natural domain.  Together
with K2327 (q = 1, same session) this closes the LAST computed
schema of the residue-67 accounting: every grammar witness of
the 67 is now PROVED.

## Theorem

For the published setting protocol (d = 2m, W = [0..m-1] u
[m+1..4m], unit exchange step (i,j) via `q20_extract.sym_apply`,
step inc = 2(y-x)+2, cap 20m), for **all** integers

    w >= 1,   p >= 1,

the DZ family

    DZ(w,p) = (0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-1),(1,1)

is a legal play from W to the state

    [-(p+1), w-p-2] u {w} u [w+2, 4m-2] u [4m, 4m+1]

on the q = 0 diagonal

    m* = w(p+2) - 1,

with total norm gain

    inc = G3(w-p-2) - G3(-p-2) + w^2 - G3(w+1) + 16m + m^2,

where G3(a) = a(a+1)(2a+1)/6.  Every step has inc >= 4, hence
norm(DZ q=0) - norm(W) >= 4 universally on the domain.

## Proof structure (all machine-checked, exact Fraction arithmetic)

- T1a seed (w >= 2): S0 + Smid(s in [0,p-1]) + 3 seams (the
  standard seed, identical to DX/MASTER/TB1*).
- T1b w = 1 degenerate seed slice (m := p+1): S0deg + Smidlast
  + Slast + 6 seams -- the SAME slice lemmas as the TB1* w=2
  case (K2326); the standard Smid chain covers s in [0, p-3]
  with the domain m >= s+4 tight at s = p-3.
- T2 cycles c in [1, w-2]: C11 + C12mid(b in [1,p-1]) + C12end
  + 4 seams (standard lemmas).  On the q=0 diagonal the C12mid
  domain at the worst corner (c,b) = (w-2, p-1) is TIGHT
  (margin 0); C12end at c = w-2 has margin p.
- T3 tail (c = w-1 + the final (1,1), NEW diagonal lemmas):
  - C11V (p = 1): the standard C11 at c = w-1 is short of its
    domain by 1; the variant's post block2 dies, {w-2} stays
    separate, {w+1} merges into [w+2, 4m].  4m* at p=1 is the
    p-free constant 12w-4.
  - C12midV (p >= 2): the last C12mid (b = p-1) is short by 1;
    its post block2 dies, giving the UNIFIED tail form
    [-(p+1), w-p-3] | {w-p-1} | [w+1, 4m].
  - C12endV: the C12end at c = w-1 is short by 2 and its PRE
    block2 is dead; the variant pre IS the unified tail form
    (reached from C11V post at p = 1 and from C12midV post at
    p >= 2 -- the two p-cases CONVERGE); the (1,2) merges
    {w-p-2} into block0 and births {4m+1}:
    [-(p+1), w-p-2] | [w+1, 4m-1] | {4m+1}.
  - DZq0F (the final (1,1), all w >= 1): block1 trims to
    [w+2, 4m-2], {w} stays separate (gap p+1 >= 2), {4m}
    merges with {4m+1} into [4m, 4m+1]: the published q=0
    state.  w = 1: the seed slice post Slast (m := p+1) IS the
    DZq0F pre (seam-checked).  + 8 seams.
- T5 global implications: 12 corner-substitution nonneg checks;
  margins G2 = 2p, G3 = 0 (tight), G4 = p, G11 = p-2,
  G12 = p-b-2 (tight at b = p-2).
- T6 inc identity: closed form equals norm(state) - norm(W) as
  a polynomial identity; diagonal inc >= 4 DECIDED by the
  corner oracle (no fallback note).
- T7 concrete replay: wide grid w in [1,17], p in [1,13] (221
  points) + 15 large points (m up to 1039), all matching grammar
  replay == state and inc == closed form == norm difference.
  0 bad.
- T8 census biconditional: every DZ q=0 member (m <= 110, 376
  parameter points, visible=2) replays exactly; census
  membership iff inc <= 20m.  0 failures.
- T9 q=1 tie-in: grid replay confirms the q=1 states (q=1 is
  PROVED in K2327; tie-in only).

## Files

- `scripts/l3_dz0_proof.py`  the proof script (self-contained
  checker; imports the pinned sibling kits for the grammar,
  census and norm references).
- `output/dz0proof-log.json`  machine log (checks, verdicts).
- `output/run1.log`, `output/run2.log`  two full runs,
  byte-identical (sha256 in MANIFEST), final line
  `DZ0PROOF_OK checks=59`.

## Method notes

- The checker mirrors `q20_extract.sym_apply` on 7-variable
  polynomial states (MP7 ring, exact Fractions); every lemma
  proves pre --(i,j)--> post as a polynomial identity under an
  explicit domain, including validity of the pre state,
  collision avoidance (x != y, x != y+2), and inc >= 4.
- Domains are discharged from the single diagonal hypothesis by
  a corner-substitution oracle.
- Epistemic scope: this proves reachability of the DZ family on
  its q=0 diagonal for w >= 1, p >= 1.  Optimality,
  non-reachability off the diagonal, and the 11x11 open board
  are all out of scope.
