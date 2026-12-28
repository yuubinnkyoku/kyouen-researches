# K3628 — D5/D6/D7 shape universality kappa=1..15 (V24 S5, V25 S6, V23-ext S7)

**Lane:** 0745z fast lane, 2026-12-28. **Kit:** `research/experiments/shape-univ-d5d6d7-k1-15-0745z-20261228/`. **Log:** `research/log/2026-12-28-shape-univ-d5d6d7.md`.

## Result

Three parametric shape laws reproduce the pinned engine exactly at the D5,
D6, D7 points DEFk-Dd = H(s-k, X, s-k-d) for **kappa=1..15** (envelope
s<=30 per kappa), with only the parity layer alternating (P = par(s) for
kappa odd, parp(s) for kappa even):

- **S5 (D5, V24): exact for every kappa=1..15.** 421,195 families, bad=0.
  No exceptions at any kappa, including kappa=1.
- **S6 (D6, V25): kappa=2..15 exact** (389,901 families, bad=0);
  **kappa=1 has exactly ONE exception family** in s=7..30:
  (s=8, X=[2,2,2,1,1], engine 2 vs shape 0).
- **S7 (D7, V23 extended): kappa=2..15 exact at s<=30** (386,440
  families, bad=0; K3627 had kappa=2..12 at s<=24); **kappa=1 has exactly
  ONE exception family** in s=8..30: (s=8, X=[3,3,2], engine 0 vs shape
  par(8)=2), which lies outside the published DEF1-D7 law's domain
  (s>=11) — S7 additionally holds at kappa=1 for s=9,10.

Shape definitions: see the kit (shape_d5.js / shape_d6.js / shape_d7.js)
and K3627 for S7. S5 and S6 carry one kappa-independent p2 exception each
(S5: r=0 -> 0; S6: r=2 -> 0).

## New full-class laws first published here

- **D5 (13 laws):** DEF1-D5, DEF3-D5, DEF5-D5..DEF15-D5. Re-derives
  DEF2-D5 (K3612), DEF4-D5 (K3625).
- **D6 (12 laws):** DEF1-D6 (with the single kappa=1 exception family),
  DEF5-D6..DEF15-D6. Re-derives DEF2-D6, DEF3-D6, DEF4-D6.
- **D7 (3 laws):** DEF13-D7, DEF14-D7, DEF15-D7. DEF6..12-D7 were K3627;
  re-derives DEF2-D7 (K3609), DEF3-D7 (K3615), DEF4-D7 (K3619), DEF5-D7
  (K3626).

No prior publication of these laws was found in the experiments kit names
or the last 400 commit messages (checked 2026-12-28).

## Structural observations (CLAIM, data-carried)

1. The p2 exceptions are kappa-independent for kappa>=2 but only
   WITNESSED at odd kappa: at even kappa the exception rows have even s
   where parp(s)=0 coincides with the exception value (tamper mut1 at
   kappa=4 detects nothing; at kappa=3 it detects 9 (S5) / 8 (S6) bad
   rows).
2. The kappa=1 boundary is sharp: S5 exact; S6 and S7 each fail on
   exactly one family in s<=30, both at s=8.
3. Parity alternation par/parp by kappa parity confirmed across 45 law
   instances (kappa=1..15 x D5/D6/D7) in this envelope.

## Verification layers

Pinned engine (sha256 865b2f71..., git-blob 563e361f); 9-branch tamper
suite for S5/S6 at kappa=3/4 (all mutations detected, with the
mut1/even-kappa parp-coincidence explained); independent Python
raw-recursion xcheck (8 runs: S5 kap=3,4,5, S6 kap=3,4,5, S7 kap=3,4,
s<=20, all bad=0); kappa=1 boundary probe listing ALL bads (not just the
first).

## Claim status

CLAIM, not a theorem. Envelope kappa=1..15, s<=30 per kappa. No universal
statement over all s or all kappa. 11x11 empty board UNKNOWN, untouched.
Verdicts NOT consumed; WIN/LOSS adjudication is the chain owner's
exclusive right. check.py / build.py not run (scheduled task without
desktop access).

## NEXT

S8/S9 (D8/D9) shape universality with the same method (DEF1..5-D8/D9 laws
already published as extraction kits); kappa=16..20 thin-range
confirmation; far-OOS s=31..34 chunked extension; a proof of the
par/parp alternation or the p2 exceptions from the engine recursion.
