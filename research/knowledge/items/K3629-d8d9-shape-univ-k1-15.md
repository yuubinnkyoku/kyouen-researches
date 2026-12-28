# K3629 — D8/D9 shape universality kappa=1..15 (V26 S8, V27 S9)

**Lane:** 0745z fast lane, 2026-12-28. **Kit:** `research/experiments/shape-univ-d8d9-k1-15-0745z-20261228/`. **Log:** `research/log/2026-12-28-shape-univ-d8d9.md`.

## Result

Parametric shape laws S8 (D8) and S9 (D9) reproduce the pinned engine
(sha256 865b2f71..., git-blob 563e361f) exactly at DEFk-D8 = H(s-k, X,
s-k-8) and DEFk-D9 = H(s-k, X, s-k-9) for **kappa=1..15** (envelope s<=30
per kappa), with only the parity layer alternating (P = par(s) for kappa
odd, parp(s) for kappa even). This completes the D5..D9
shape-universality program begun in K3627/K3628.

- **S8 (V26): 410,561 families, bad=0.** Two single-family exceptions at
  s=9 (in-domain only at kappa=1): p3 X=[3,3,3] -> 1, mu2 j=1 R=[4,3]
  (X=[4,3,2]) -> 1.
- **S9 (V27): 404,865 families, bad=0.** Structural constants: m1 is
  r-driven (r=1,3 -> 0; the DEF3-D9 text's "m=4..8 -> 1" is a domain
  artifact), p2 r=2: j>=5 -> 0 kappa-independent, j=4 -> P(s); mu4 all-4s
  r=0 -> 0 kappa-independent; mu3n1 R=[4,4] -> 0 constant
  (kappa=2-witnessed); boundary exceptions at s=10 (kappa=1 only):
  X=[4,3,3] -> 0, X=[5,3,2] (mu2 j=1 R=[5,3]) -> P(s), X=[4,4,2]
  (mu2 j=1 R=[4,4]) -> 0.

Method: the published kappa=3/kappa=4 law pairs (DEF3/DEF4-D8, DEF3/DEF4-D9)
were diffed branch by branch; P(s) slots vs kappa-independent constants
separated; regions never in-domain for either parent resolved by direct
engine probes at kappa=1,2 (probes in the kit, outputs saved).

## New full-class laws first published here

- **D8: DEF6-D8 .. DEF15-D8 (10 laws).** Re-derives DEF1..5-D8.
- **D9: DEF6-D9 .. DEF15-D9 (10 laws).** Re-derives DEF1..5-D9.

No prior publication found in kit names or the last 400 commit messages.

## Structural observations (CLAIM)

1. kappa=1 boundary exceptions concentrate at s = kappa+D (D8: s=9, two
   families; D9: s=10, four slots), extending the K3628 pattern (S6/S7
   single exceptions at s=8).
2. Several kappa-independent constants (S9 mu4 all-4s r=0, mu3n1 R=[4,4])
   are only VISIBLE where P(s) differs from the constant on those rows.
3. Parity alternation confirmed across 30 more law instances
   (kappa=1..15 x D8/D9); with K3628, the full D5..D9 x kappa=1..15 grid
   (75 law instances) is now shape-covered.

## Verification layers

Pinned engine; full census kappa=1..15 s<=30 (815,426 families bad=0);
boundary probes listing ALL ambiguous families at kappa=1,2,3; independent
Python raw-recursion xcheck (S8 kap=3,4; S9 kap=3,4; s<=20, bad=0);
non-vacuity by re-deriving five published laws per shape.

## Claim status

CLAIM, not a theorem. Envelope kappa=1..15, s<=30 per kappa. 11x11 empty
board UNKNOWN, untouched. Verdicts NOT consumed; WIN/LOSS adjudication is
the chain owner's exclusive right. check.py / build.py not run (scheduled
task without desktop access).

## NEXT

S10 (D10) with the same merged-skeleton method (DEF1..5-D10 published);
cross-D meta-table of the S5..S9 skeletons; proof attempts for the parity
layer and p2 exceptions from the engine recursion.
