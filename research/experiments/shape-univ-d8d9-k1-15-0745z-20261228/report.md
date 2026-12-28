# K3629 — D8/D9 shape universality kappa=1..15 (V26 S8 / V27 S9), 0745z lane, 2026-12-28

## What this kit is

Completes the D5..D9 shape-universality program: parametric shape laws S8
(D8) and S9 (D9) reproduce the pinned engine (sha256 865b2f71..., git-blob
563e361f) exactly at DEFk-D8 = H(s-k, X, s-k-8) and DEFk-D9 =
H(s-k, X, s-k-9) for **kappa=1..15** (envelope s<=30 per kappa), with only
the parity layer alternating (P = par(s) for kappa odd, parp(s) for kappa
even). Follows K3627 (S7, kappa=2..12) and K3628 (S5/S6/S7, kappa=1..15).

## Method: merged-skeleton extraction from the kappa=3/kappa=4 law pair

The published DEF3-D8 and DEF4-D8 (resp. DEF3-D9 / DEF4-D9) laws were
diffed branch by branch. Every value that reads parp(s) at kappa=4 and
par(s) at kappa=3 is a P(s) slot; every value that reads the same constant
at both is kappa-independent. Regions never in-domain for either parent
law (small-s boundary families, in-domain only at kappa=1..2) were
resolved by direct engine probes (probe_d8_k12.js, probe_d9_k12.js,
outputs in output/), not by guessing.

## V26: S8 (D8), kappa=1..15, 410,561 families, bad=0

Skeleton (def(r) = r%2 for r<4, P(s) for r>=4): ones -> def(r); m1: m=2 ->
1, else def(r); p2: j<=3 -> P(s), j>=4: r=0 -> 0, r=3 -> 1, else P(s);
p3: r=2 -> 0, r=3 -> 1, else P(s); mu5: def(r); mu4: r=1,3 -> 1, r=2 -> 0,
else P(s); mu3n1: r=0 -> 1, r=1 -> P, r=2 -> 0, r=3 -> 1, r>=4 -> P;
mu3R (R = non-3 parts): r=0: R=[4] -> 1 else P, r=1 -> P, r=2 -> 0,
r=3 -> 1, r>=4 -> P; mu2: r=0: j=1: mn=3 -> P, else 1, j>=2:
sumR=2|R|+3 (tight) -> P, else 0; r=1: j=1 -> 0, j>=2: R=[3] -> 0, else
P; r=2 -> P, r=3 -> 1, r>=4 -> P.

Two single-family exceptions, both at s=9 (in-domain only at kappa=1):
- p3, X=[3,3,3]: engine 1 (not P(9)=0).
- mu2 j=1 R=[4,3], X=[4,3,2]: engine 1 (not P(9)=0).

Per-kappa totals (s=k+8..30): kap=1: 28,562; kap=2..15: 28,532 / 28,490 /
28,434 / 28,357 / 28,256 / 28,121 / 27,945 / 27,714 / 27,417 / 27,032 /
26,542 / 25,915 / 25,123 / 24,121. All bad=0 (output/shape_d8_*.txt).

## V27: S9 (D9), kappa=1..15, 404,865 families, bad=0

Skeleton: ones -> 1; m1: m=2 -> 1, m=3 -> 0, r=1,3 -> 0, else 1 (r-driven,
NOT the m=4..8 split of the DEF3-D9 text, which was domain-artifact);
p2: j=2 -> 0, r=2: j>=5 -> 0 (kappa-indep), j=4 -> P(s), r=1,3 -> P(s),
r=0,>=4 -> 1; p3: r=3 -> 0 else 1; mu5: r=1,3 -> 0 else 1; mu4: r=0:
all-4s -> 0 (kappa-indep), else P(s), r=1 -> P(s), r=3 -> 0, else 1;
mu3n1 (R = non-3 parts): r=0: R=[4,4] -> 0 (constant; kappa=2-witnessed
where P(11)=2), R contains 4 -> P(s), else 0; r=3 -> 0, else 1; mu3R:
r=0: X=[4,3,3] -> 0 (exception, s=10, kappa=1 only), R=[5] or [4,4] ->
P(s), else 1; r=3 -> 0, else 1; mu2 (R = non-2 parts): r=0: j=1:
mn=3: R=[5,3] -> P(s) (exception, s=10, kappa=1 only), else 1; mn=4:
R=[4,4] -> 0 (exception, s=10, kappa=1 only), else P(s); mn>=5 -> 0
(kappa-indep); j>=2 -> 1; r=1: j=1 -> 1, j>=2: R=[4] or [3,3] -> 1, else
P(s); r=2,3 -> P(s); r>=4 -> 1.

Per-kappa totals (s=k+9..30): kap=1: 28,532; kap=2..15: 28,490 / 28,434 /
28,357 / 28,256 / 28,121 / 27,945 / 27,714 / 27,417 / 27,032 / 26,542 /
25,915 / 25,123 / 24,121 / 22,866. All bad=0 (output/shape_d9_*.txt).

## New full-class laws first published here

- **D8: DEF6-D8, DEF7-D8, ..., DEF15-D8 (10 laws).** Re-derives DEF1-D8
  (def1-d8-law kit), DEF2-D8, DEF3-D8, DEF4-D8, DEF5-D8 (published kits),
  with the envelope extended to s<=30 and the in-domain lower bound
  s>=k+8 including boundary families the per-kappa extractions may have
  excluded.
- **D9: DEF6-D9, ..., DEF15-D9 (10 laws).** Re-derives DEF1-D9, DEF2-D9,
  DEF3-D9, DEF4-D9, DEF5-D9 similarly.

No prior publication of DEF6..15-D8/D9 was found in the experiments kit
names or the last 400 commit messages (checked 2026-12-28).

## Structural observations (CLAIM, data-carried)

1. The kappa=1 boundary exceptions concentrate at s = kappa+D (D8: s=9,
   two families; D9: s=10, four families incl. the p2 j=4 r=2 slot),
   matching the K3628 pattern (S6/S7 single exceptions at s=8 for D6/D7).
2. The DEF3-D9 text's "m=4..8 -> 1" m1 rule is a domain artifact of the
   kappa=3 extraction; the true rule is r-driven (r=1,3 -> 0), witnessed
   at kappa=2 (X=[8,1,1,1] -> 0).
3. The mu4 all-4s r=0 -> 0 and mu3n1 R=[4,4] -> 0 constants are
   kappa-independent but only VISIBLE where P(s) != 0 on those rows
   (odd kappa for the first, even kappa for the second).
4. Parity-layer alternation par/parp by kappa parity confirmed across 30
   more law instances (kappa=1..15 x D8/D9).

## Verification layers

- Pinned engine byte-exact from the published K3627/K3628 kits.
- Full census kappa=1..15, s<=30 per kappa: 815,426 families total,
  bad=0 (after the listed exceptions are part of the shape).
- Boundary probes at kappa=1,2,3 with ALL ambiguous families listed
  (probe_d8_k12.js / probe_d9_k12.js, outputs saved).
- Independent Python raw-recursion xcheck (xcheck_shape_d8.py /
  xcheck_shape_d9.py): S8 kap=3,4 and S9 kap=3,4, s<=20, all bad=0.
- Non-vacuity: each shape re-derives five published laws (DEF1..5-D8/D9)
  over their extraction ranges.

## Claim status

CLAIM, not a theorem. Envelope kappa=1..15, s<=30 per kappa. No statement
here is universal over all s or all kappa. 11x11 empty board UNKNOWN,
untouched. Verdicts NOT consumed; WIN/LOSS adjudication is the chain
owner's exclusive right. check.py / build.py not run (scheduled task
without desktop access).

## Files

- engine.js, census.js — pinned engine + shared utility
- shape_d8.js, shape_d9.js — V26/V27 shape checks (SMAX env, default 24)
- probe_d8_k12.js, probe_d9_k12.js — kappa=1/2(/3) boundary probes
- xcheck_shape_d8.py, xcheck_shape_d9.py — independent Python xchecks
- report.md, MANIFEST-sha256, output/ (8 output files)

## Reproduce

```
SMAX=30 node --max-old-space-size=4000 shape_d8.js 1 2 3 4 5 6
SMAX=30 node --max-old-space-size=4000 shape_d8.js 7 8 9 10 11 12 13 14 15
SMAX=30 node --max-old-space-size=4000 shape_d9.js 1 2 3 4 5 6 7 8
SMAX=30 node --max-old-space-size=4000 shape_d9.js 9 10 11 12 13 14 15
node probe_d8_k12.js; node probe_d9_k12.js
python3 xcheck_shape_d8.py 3 20; python3 xcheck_shape_d9.py 4 20
```

## NEXT (candidates, not started here)

- S10 (D10): DEF1..5-D10 laws are published (def1/def2/def3-d10 kits,
  def2d4-law); the same merged-skeleton method should close D10 and
  complete the D5..D10 program.
- D-level shape comparison: S5..S9 skeletons differ systematically
  (default layer, r-layer pattern); a cross-D meta-table may expose the
  recursion's D-structure.
- Proof attempts: the p2 r-exceptions and the parity layer from the
  engine recursion (move C is the only z-move; induction on s).
