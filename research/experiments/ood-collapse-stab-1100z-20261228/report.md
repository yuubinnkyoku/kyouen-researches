# K3634 kit report: out-of-domain collapse (1100z fast lane, 2026-12-28)

## Selection

K3633's NEXT item 1 (R > s(X) boundary structure). K3632/K3633
established TSI as an in-domain theorem with a sharp boundary at
R = s(X) (first counterexample s=1, X=[1], R=2, z=2); the structure
beyond the boundary was open.

## Discovery path (conjecture -> refutation -> theorem)

1. Naive conjecture OD1 "H(s+d, X, z) = s mod 2 for all d >= 2"
   refuted by the sweep (991 violations at s <= 12; first
   counterexample X=[3], z=3, d=2: value 2).
2. Stable-value probe: sigma(X, z) = H at the trivial-stable R
   equals s(X) mod 2 with 0 violations and is z-independent -> the
   collapse target is parity.
3. Threshold census: d* <= n+z with 0 violations; sharpness
   examples ([k]: d* = min(z, k); [k,1]: d* = z+1) pinned the
   candidate bound max(1, n+z-1).
4. Proof found (PROOF.md Section 2): the bound is exactly tight
   against the child bounds - A-children keep (n, z), B-children
   map (n, z) -> (n-1, z+1), C maps (n, z) -> (n, z-1), and all
   three preserve n + z - 1 at deficit equality, so the stable-layer
   recursion closes with S = {u(X)} and mex = p(X).

## Results

- Theorem STAB (proven): H(s+d, X, z) = s(X) mod 2 for all
  d >= max(1, n(X)+z-1); sharp (787 equality cases at s <= 16).
- Theorem TSI-W (proven): TSI holds for all R >= s + max(1, n+z-1)
  (z >= 2): the K3632 "TSI fails for R > s" phenomenon is confined
  to the explicit finite window s+1 <= R <= s+max(1,n+z-1)-1.
- Theorem G (proven): the R -> infinity limit is the stock-free
  Grundy value G(X) = s(X) mod 2 (z-independent); G computed
  directly also equals s mod 2.
- BND-OD (verified claim): full-plane boundedness H <= 2; reduced
  exactly to two empirically clean lemmas (L-CU, L-NSA), with the
  C-stable case of L-CU proven (Lemma CB, slot-matching argument).
- Deviation calculus: at out-of-domain states, v in {p, u, 2}
  (values 0/1/2 only, 864 twos in ~60k states at s <= 12);
  deviation <=> child-U or C-U; X is T(2) iff some child is
  stable; all deviation C-chains lock to u. The d=1 roots of all
  deviations are the in-domain top-line values (f_s, h_{s-1}),
  tying the boundary structure to K3633 NEXT item 3.
- Robustness: STAB survives C-constant 1^->2^ and B-slot mutations
  (values change, collapse does not) - the collapse is a
  token/parity phenomenon.

## Verification

5 layers (details in PROOF.md Section 7): Python audit s <= 16
(171,615 STAB checks BAD=0; 135,173 TSI-beyond-window checks BAD=0);
lemma audit (8,285 deviation states, 0 violations); pinned-JS
crosscheck (29,268 states, checksum match); 5 tamper mutations all
value-detected; conjecture-refutation record preserved.

## NEXT (information value order)

1. Prove L-CU (C=2 case) + L-NSA -> BND-OD becomes a theorem; the
   Section 5 reduction is complete, so this is the single remaining
   gap (rooted in the in-domain top line f_s / h_{s-1}).
2. Exact d*(X, z) law (single-token and all-ones laws known; d*(z)
   non-monotone in general).
3. In-domain top-line (f_s, h_{s-1}) laws - now doubly motivated
   (K3633 NEXT 3 + d=1 deviation roots).
4. Export to the 11x11 lane: STAB gives a parity oracle for
   budget-overshoot states; check whether any long-lane search
   states sit at R > s(X).

11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive
right; check.py / build.py not run (scheduled task).
