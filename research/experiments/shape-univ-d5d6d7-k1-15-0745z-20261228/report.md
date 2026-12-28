# K3628 — D5/D6/D7 shape universality kappa=1..15 (V24 S5 / V25 S6 / V23-ext S7), 0745z lane, 2026-12-28

## What this kit is

Extension of the K3627 V23 result (S7 D7 shape universality, kappa=2..12,
s<=24) in three directions, all against the pinned engine
(sha256 865b2f71..., git-blob 563e361f):

1. **V24: S5 (D5) shape universality, kappa=1..15, envelope s<=30 per
   kappa.** Exact: no exceptions at any kappa tested, including kappa=1.
2. **V25: S6 (D6) shape universality, kappa=2..15, envelope s<=30 per
   kappa**, plus a complete characterization of the kappa=1 boundary:
   exactly ONE exception family in s=7..30.
3. **V23 extension: S7 (D7) kappa=2..15, envelope s<=30 per kappa**
   (K3627 had kappa=2..12, s<=24), plus the kappa=1 boundary: exactly ONE
   exception family in s=8..30, which lies outside the published DEF1-D7
   law's domain (s>=11); S7 holds at kappa=1 for s=9,10.

## The shapes

S5 (D5, DEFk-D5 = H(s-k, X, s-k-5)): ones -> 1; m1: r=1 -> 0, m=3 -> P(s),
else 1; p2: r=0 -> 0 (kappa-independent), r=1 -> P(s), j=2 -> P(s), j>=3 ->
1; mu>=3 unified: r=1 -> 0 else 1; mu2: r<=1 -> P(s), r>=2 -> 1.

S6 (D6, DEFk-D6 = H(s-k, X, s-k-6)): ones -> P(s); m1: m=2 -> 0, m>=3:
r=0 -> 0, r=1 -> 1, r=2 -> 0, r>=3 -> P(s); p2: r=2 -> 0
(kappa-independent), else P(s); p3: r=1 -> 1, r=2 -> 0, else P(s);
mu4/mu5: r=0 -> 0, r=1 -> 1, r=2 -> 0, r>=3 -> P(s); mu3: r=1 -> 1,
r=2 -> 0, else P(s); mu2: r=1 -> P(s), r=2 -> 0, r>=3 -> P(s), r=0:
j=1 -> 1, R=[3] -> 1, else P(s).

S7 (D7): as published in K3627 (see kit def5d7-equiv-d7shape-v23-...,
shape_d7.js; identical code copied here with an SMAX env extension).

Parity layer for all three: P = par(s) if kappa odd, parp(s) if kappa even.

## Results (all vs pinned engine, in-process census per kappa)

### V24 S5 (output/shape_d5_k2_12_s30.txt, shape_d5_k13_15_s30.txt, probe_k1.txt)

- kappa=1: s=6..30, 28,610 fams, bad=0 (probe_k1).
- kappa=2..12: s=k+5..30, 311,594 fams, bad=0.
- kappa=13..15: s=k+5..30, 80,991 fams, bad=0.
- **Total 421,195 fams, bad=0.** No exceptions anywhere in the envelope.

### V25 S6 (output/shape_d6_k2_12_s30.txt, shape_d6_k13_15_s30.txt, probe_k1.txt)

- kappa=1: s=7..30, 28,599 fams, bad=1 — the single exception family
  (s=8, X=[2,2,2,1,1], engine v=2, shape 0).
- kappa=2..12: s=k+6..30, 310,412 fams, bad=0.
- kappa=13..15: s=k+6..30, 79,489 fams, bad=0.
- **Total 418,500 fams, 1 characterized exception (kappa=1 only).**

### V23-ext S7 (output/shape_d7_k2_15_s30.txt, probe_k1.txt)

- kappa=1: s=8..30, 28,584 fams, bad=1 — the single exception family
  (s=8, X=[3,3,2], engine v=0, shape par(8)=2). The published DEF1-D7 law
  (def1-d7-law-0200z kit) has domain s>=11 and is NOT contradicted; S7
  additionally holds at s=9,10 for kappa=1 (domain-extension observation).
- kappa=2..15: s=k+7..30, 386,440 fams, bad=0.
- **Total 415,024 fams, 1 characterized exception (kappa=1 only).**

## New full-class laws first published here (all as kappa-instances)

- D5: **DEF1-D5, DEF3-D5, DEF5-D5, DEF6-D5, DEF7-D5, DEF8-D5, DEF9-D5,
  DEF10-D5, DEF11-D5, DEF12-D5, DEF13-D5, DEF14-D5, DEF15-D5** (13 laws).
  Re-derives DEF2-D5 (K3612) and DEF4-D5 (K3625).
- D6: **DEF1-D6 (with the single kappa=1 exception family), DEF5-D6,
  DEF6-D6, DEF7-D6, DEF8-D6, DEF9-D6, DEF10-D6, DEF11-D6, DEF12-D6,
  DEF13-D6, DEF14-D6, DEF15-D6** (12 laws). Re-derives DEF2-D6, DEF3-D6,
  DEF4-D6.
- D7: **DEF13-D7, DEF14-D7, DEF15-D7** (3 laws; DEF6..12-D7 were K3627).
  Re-derives DEF2-D7 (K3609), DEF3-D7 (K3615), DEF4-D7 (K3619), DEF5-D7
  (K3626), DEF6..12-D7 (K3627).

No prior publication of these laws was found in the experiments directory
kit names or the last 400 commit messages (checked 2026-12-28 ~09:2xZ).

## Structural observations (data-carried, CLAIM)

1. The p2 exceptions (S5: r=0 -> 0; S6: r=2 -> 0) are kappa-independent
   for kappa>=2 but are only WITNESSED at odd kappa: at even kappa the
   exception rows have even s, where parp(s)=0 coincides with the
   exception value. Tamper mut1 (exception removed, -> P(s)): kappa=3
   detects (S5 bad=9, S6 bad=8), kappa=4 detects nothing (bad=0) — the
   coincidence is exact, not an artifact.
2. The kappa=1 boundary is sharp: S5 exact; S6 and S7 each fail on
   exactly ONE family in s<=30, both at s=8 (S6: X=[2,2,2,1,1] p2 r=2
   j=3; S7: X=[3,3,2] mu2 j=1 R=[3,3] tight). The S7 exception is outside
   the published DEF1-D7 domain (s>=11).
3. Parity-layer alternation par/parp by kappa parity holds for
   kappa=1..15 at all three D levels (45 law instances total across
   D5/D6/D7 in this envelope).

## Verification layers

- Engine: pinned engine.js, sha256
  865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d,
  git-blob 563e361f (byte-exact from the published K3625/K3627 kits).
- Tamper (tamper_shape.js, output/tamper_shape.txt): 9 mutations across
  S5/S6 at kappa=3 (odd) and kappa=4 (even); all detected except mut1 at
  even kappa, whose invisibility is the parp-coincidence of observation 1
  (it IS detected at odd kappa).
- Python xcheck (xcheck_shape.py, xcheck_shape_s7.py,
  output/xcheck_shape.txt): independent raw-recursion re-implementation,
  8 runs (S5 kap=3,4,5; S6 kap=3,4,5; S7 kap=3,4; s<=20 each), all bad=0.

## Claim status

CLAIM, not a theorem. Envelope: kappa=1..15, s<=30 per kappa (in-domain
s>=kappa+D). No statement here is universal over all s or all kappa. The
11x11 empty-board question remains UNKNOWN and is untouched.
Adjudication-chain verdicts are NOT consumed; WIN/LOSS adjudication
remains the chain owner's exclusive right. check.py / build.py not run
(scheduled task without desktop access).

## Files

- engine.js, census.js — pinned engine + shared partition utility
- shape_d5.js, shape_d6.js, shape_d7.js — V24/V25/V23 shape checks
  (SMAX env var extends the census upper bound; default 24)
- probe_k1.js — kappa=1 boundary characterization (lists ALL bads)
- tamper_shape.js — 9-branch mutation tests for S5/S6
- xcheck_shape.py, xcheck_shape_s7.py — independent Python xchecks
- report.md, MANIFEST-sha256, output/ (10 output files)

## Reproduce

```
node shape_d5.js                 # kappa 2..12, s<=24
SMAX=30 node --max-old-space-size=4000 shape_d5.js        # kappa 2..12, s<=30
SMAX=30 node --max-old-space-size=4000 shape_d5.js 13 14 15
node shape_d6.js                 # analogous for S6
SMAX=30 node --max-old-space-size=4000 shape_d7.js 2 3 4 5 6 7 8 9 10 11 12 13 14 15
node probe_k1.js 5 30; node probe_k1.js 6 30; node probe_k1.js 7 30
node tamper_shape.js 5 1 3; ... (mutations 1..5 for S5, 1..4 for S6, kap 3/4)
python3 xcheck_shape.py 5 3 20; ... ; python3 xcheck_shape_s7.py 3 20
```

## NEXT (candidates, not started here)

- S8/S9 (D8/D9) shape universality: the DEF1..5-D8/D9 laws exist
  (def1/def2/def3/def4/def5 kits); a parametric S8/S9 with the same
  method would cover the remaining published D levels.
- kappa=16..20 thin-range confirmation (in-domain family count shrinks
  as kappa grows at fixed SMAX).
- Far-OOS (s=31..34) chunked extension of the S5/S6/S7 envelopes.
- Prove the par/parp alternation or the p2 exceptions from the engine
  recursion (currently CLAIM only).
