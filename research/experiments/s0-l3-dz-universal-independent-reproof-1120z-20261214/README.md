# Independent reproof: DZ universal, both q slices (verification of K2327 + K2328)

Kit: `s0-l3-dz-universal-independent-reproof-1120z-20261214`
Date: 2026-12-14 (s0 fast lane, session 1120z)
Role: **INDEPENDENT VERIFICATION** of the two published DZ
universal proofs, K2327 (q=1, kit
`parabola-ddim-moment-curve-s0-l3-dz1-universal-1230z-20261214`)
and K2328 (q=0, kit
`parabola-ddim-moment-curve-s0-l3-dz0-universal-1330z-20261214`).
No new mathematical claim is made beyond the same propositions
(already PROVED on main).

Provenance: this kit was developed as an original DZ universal
proof in a parallel fast-lane run and was complete (all checks
passing) when the K2328 publication landed on main; per the
parallel-run protocol the duplicate theorem publication was
withheld and the completed artifact is published instead as an
independent reproof.  It is a from-scratch implementation: a
4-variable polynomial ring (m, r, d, s) with a different variable
map and a different tail decomposition from the published MP7
proofs.

## Propositions verified (identical statements)

For the published setting protocol (d = 2m, W = [0..m-1] u
[m+1..4m], unit exchange step (i,j) via `q20_extract.sym_apply`,
step inc = 2(y-x)+2, cap 20m), for all integers w >= 1, p >= 1,
q in {0,1}, the DZ family

    DZ(w,p) = (0,0),(0,1)^p,[(1,1),(1,2)^p]^(w-1),(1,1)

is a legal play from W, exactly on the q-diagonal, with every
step inc >= 4:

    q = 1:  m* = w(p+2)+2,  3-block state
            [-(p+1), w-p-2] u {w-1} u [w+2, 4m]
    q = 0:  m* = w(p+2)-1,   4-block state
            [-(p+1), w-p-2] u {w} u [w+2, 4m-2] u [4m, 4m+1]

Total norm gains agree with the published closed forms as exact
polynomial identities (T10):

    q = 1:  inc = m^2 + G3(w-p-2) - G3(-p-2) + (w-1)^2 - G3(w+1)
    q = 0:  inc = G3(w-p-2) - G3(-p-2) + w^2 - G3(w+1) + 16m + m^2

The grammar is q-free; q selects only the diagonal.

## Reproof structure (all machine-checked, exact Fractions)

- T1 seed: S0, S0deg (m=2 constants), Smid + 3 seams
  (incl. Seed(p) == B_1).  Same forms as DX/MASTER/TB1*.
- T2 cycle at r >= 1: C11, C12mid, C12end + 4 seams.
- T3 q=1 tail: DZfin (diagonal m := d(r+2)+2; B_w's block1 is
  the exact 2-point block [w, w+1]; the (1,1) kills it, {w-1}
  born, {w+2} merges right; no death lemma) + 3 seams incl.
  the w=1 zero-cycle seed seam.
- T4 q=0 tail (w >= 2): the last cycle c = w-1 sits on the
  diagonal relation m = c(p+2)+p+1 -- the SAME relation as the
  TB1* final cycle (K2326) -- so the SAME lemmas apply:
  C11 + C12mid(s in [1,p-2], tight) + TB1middeath (s = p-1,
  r >= 2) + TB1fin, then the NEW DZ0fin (the trailing (1,1)).
  p = 1 slice: C11d (m = 3d+2) straight into TB1fin.
  (The published DZ0 kit instead uses a converging-tail route
  C11V/C12midV/C12endV; both routes land on the same forms.)
- T5 w=1 q=0 slice (m = p+1): Smid s in [0,p-3] tight +
  S2death + S2fin (the TB1* w=2 slice lemmas) + DZ0fin at
  d = 0 + 5 seams incl. the p=1 and p=2 constant slices.
- T6 domain implications: 23 corner-substitution nonneg checks
  (q=1: 6, q=0 w>=2: 11, w=1: 6).
- T7 inc identities: closed form == norm(state) - norm(W) for
  q=1, q=0, and the q=0 w=1 slice; plus the slice identity
  (q=0 form at w := 1 == the w=1 form at m := p+1).
- T10 agreement with the PUBLISHED closed forms (K2327, K2328)
  as polynomial identities on the diagonals.
- T8 concrete replay: 599 points (w in [1,20], p in [1,15],
  m* <= 300, both q, plus 10 large points m up to 522); every
  intermediate valid; final == l3_master.dz_m/dz_state (the
  published forms, fetched from main); cumulative inc ==
  closed form == norm difference.  0 bad.
- T9 census biconditional: 742 DZ members with m* <= 110
  (both q): state in census(20m) iff inc <= 20m; census inc ==
  closed form.  0 failures.  Member counts agree EXACTLY with
  the published kits: 366 q=1 (visible 23) + 376 q=0
  (visible 2).

## Result: REPROOF PASS (65 checks, 0 failures)

Final line of both run logs: `DZREPROOF_OK checks=65`.

## Files

- `scripts/l3_dz_proof.py`  the reproof script (self-contained
  checker; imports the pinned sibling kits 0930z (proof
  machinery `pair_push_family`, census `l3_cover`, grammar
  `q20_extract`) and 1000z (`l3_master` published dz forms)
  for cross-checking).
- `output/dzproof-log.json`  machine log (65 checks).
- `output/run1.log`, `output/run2.log`  two full runs,
  byte-identical (sha256 in MANIFEST).

## Method notes

- The checker mirrors `q20_extract.sym_apply` on 4-variable
  polynomial states (MP ring, exact Fractions); every lemma
  proves pre --(i,j)--> post as a polynomial identity under an
  explicit domain (validity of pre and post, collision
  avoidance x != y, x != y+2, and inc >= 4, all decided by the
  corner-substitution oracle, no fallback).
- Independence from the published proofs: different ring (4
  variables vs MP7), different variable map, different tail
  decomposition (TB1* lemma reuse via the shared last-cycle
  diagonal relation vs the C11V/C12midV/C12endV converging
  tail).  The terminal states are additionally compared
  programmatically against l3_master's published dz forms.
- Epistemic scope: this reproof confirms the K2327/K2328
  propositions (reachability of the DZ family on its two
  diagonals for w >= 1, p >= 1).  It makes no claim about
  optimality, non-reachability off the diagonals, or the 11x11
  open board (UNKNOWN, untouched).  Verdicts: not consumed.
- check.py/build.py not run (no repo checkout, fast-lane
  convention, disclosed); user's computer unreachable
  (scheduled task).
