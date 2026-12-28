# K3627 — DEF5-D7 two-lane extraction equivalence + V23 cross-kappa D7 shape universality

**Lane:** 0745z fast lane, 2026-12-28. **Kit:** `research/experiments/def5d7-equiv-d7shape-v23-0745z-20261228/`. **Log:** `research/log/2026-12-28-def5d7-equiv-shape.md`.

## Result 1: DEF5-D7 two-lane independent extraction equivalence

This lane extracted the DEF5-D7 law (H(s-5, X, s-12), s>=12) independently;
the parallel 0835z lane published the same law first as K3626 (5625ced8).
Three-way verification (this lane's claims vs K3626 canon vs pinned engine,
sha256 865b2f71..., git-blob 563e361f):

- s=12..30 in-process: 28,434 families, mineVsCanon=0, mineVsEngine=0,
  canonVsEngine=0.
- far range s=31..34: 27 chunks x 1500 families (fresh node per chunk),
  40,500 families, all zero.
- Total 68,934 families three-way zero, envelope s<=34. The two lanes'
  claim functions differ only in code expression; values identical
  everywhere tested.

This closes the extraction-equivalence step for DEF5-D7 the same way K3624
did for DEF5-D8.

## Result 2: V23 cross-kappa D7 shape universality (this lane's original result)

A single parametric shape law S7(s, X; P) reproduces the pinned engine
exactly at the D7 point DEFk-D7 = H(s-k, X, s-k-7) for **every kappa=2..12
tested**, with only the parity layer alternating: P = par(s) for kappa odd,
parp(s) for kappa even.

Shape S7 (see kit shape_d7.js for the exact implementation):
ones -> 0; m1: m=3 -> 1 singularity + r=0/1/2 -> 1/0/1 + r>=3 -> P(s);
p2: j=2 -> 1 + r<=2 -> 1 + r>=3 -> P(s); p3: r=0 -> 0 / r=2 -> 1 / else
P(s); mu4/mu5 unified r=0/1/2 -> 1/0/1 + r>=3 -> P(s); mu3 r=2 -> 1 / else
P(s); mu2 r=1,2 -> 1 + r>=3 -> P(s) + r=0: j=1 mn=3 -> P(s), mn>=4 -> 0,
j>=2 tight {[4],[3,3]} -> P(s), else 1.

In-domain census (s=k+7..24 per kappa): 74,659 families total, bad=0 for
every kappa=2..12 (per-kappa: 7271, 7241, 7199, 7143, 7066, 6965, 6830,
6654, 6423, 6126, 5741).

- Re-derives DEF2-D7 (K3609), DEF3-D7 (K3615), DEF4-D7 (K3619), DEF5-D7
  (K3626).
- **New full-class laws first published here: DEF6-D7, DEF7-D7, DEF8-D7,
  DEF9-D7, DEF10-D7, DEF11-D7, DEF12-D7** (seven laws), each a
  kappa-instance of S7 with alternating parity layer.
- Structural observations (data-carried): m1 m=3 -> 1 singularity and the
  mu2 tight set {[4],[3,3]} are kappa-invariant at D7; tight values follow
  the value function P (K3616 observation (b) generalized across kappa).

## Claim status

CLAIM, not a theorem. Envelopes: equivalence s<=34 (68,934 families,
three-way zero); shape universality in-domain s<=24 per kappa (74,659
families, bad=0). No statement here is universal over all s. 11x11
empty-board UNKNOWN, untouched. Adjudication-chain verdicts NOT consumed;
WIN/LOSS adjudication is the chain owner's exclusive right. check.py /
build.py not run (scheduled task, no desktop access).

## Relation to the kappa-pattern program

V23 supersedes the per-kappa extraction workflow at D7 for kappa<=12: any
future DEFk-D7 law for k in 2..12 is a kappa-instance of S7, so the
extraction step reduces to confirming the parity layer. The natural next
targets are S5/S6 (D5/D6, with their kappa-independent p2 exceptions), then
S8/S9, and DEF5-D10.
