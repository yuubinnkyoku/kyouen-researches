# K3627 — DEF5-D7 two-lane extraction equivalence + V23 cross-kappa D7 shape universality (0745z lane, 2026-12-28)

## What this kit is

Two results, one commit:

1. **DEF5-D7 two-lane independent extraction equivalence.** This lane (0745z)
   extracted the DEF5-D7 law (H(s-5, X, s-12), s>=12) independently of the
   0835z lane, and the 0835z lane published it first as K3626 (commit
   5625ced8). This kit verifies the two independent extractions agree
   exactly, three-way against the pinned engine.

2. **V23 cross-kappa D7 shape universality (this lane's original result).**
   A single parametric shape law S7(s, X; P) reproduces the engine exactly at
   the D7 point for **every** deficit kappa=2..12 tested, with only the
   parity layer P alternating (par for kappa odd, parp for kappa even).

## Result 1: DEF5-D7 equivalence (three-way)

- `equiv_def5d7.js`: s=12..30 in-process, 28,434 families,
  mineVsCanon=0, mineVsEngine=0, canonVsEngine=0.
- `equiv_chunk.js`: far range s=31..34, 27 chunks x 1500 families = 40,500
  families (fresh node per chunk), all three-way zero.
- Total: 68,934 families, three-way zero throughout. Envelope s<=34.
- Engine pin: engine.js sha256
  865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d
  (git-blob 563e361f), byte-exact from the published K3625 kit.
- Canon: canon_claims_def5d7.js, byte-exact from the published K3626 kit.
- The two lanes' claim functions differ only in code expression; the value
  functions are identical on every family tested.

## Result 2: V23 cross-kappa D7 shape universality

Parametric shape S7(s, X; P) at the D7 point DEFk-D7 = H(s-k, X, s-k-7):

- ones -> 0
- m1: m=3 -> 1 (kappa-independent singularity); r=0 -> 1, r=1 -> 0,
  r=2 -> 1, r>=3 -> P(s)
- p2: j=2 -> 1; r<=2 -> 1, r>=3 -> P(s)
- p3: r=0 -> 0, r=2 -> 1, else P(s)
- mu4/mu5 unified: r=0 -> 1, r=1 -> 0, r=2 -> 1, r>=3 -> P(s)
- mu3 (n1/R unified, no R=[4] exception at D7): r=2 -> 1, else P(s)
- mu2: r=1,2 -> 1, r>=3 -> P(s); r=0: j=1: mn(R)=3 -> P(s),
  mn(R)>=4 -> 0; j>=2: R=[4] or R=[3,3] (tight set, kappa-invariant, s even
  on these families) -> P(s), else 1
- Parity layer: P = par(s) if kappa odd, parp(s) if kappa even.

`shape_d7.js` output (in-domain census s=k+7..24 per kappa):

```
V23 shape DEF2-D7 (P=parp): s=9..24 fams=7271 bad=0
V23 shape DEF3-D7 (P=par): s=10..24 fams=7241 bad=0
V23 shape DEF4-D7 (P=parp): s=11..24 fams=7199 bad=0
V23 shape DEF5-D7 (P=par): s=12..24 fams=7143 bad=0
V23 shape DEF6-D7 (P=parp): s=13..24 fams=7066 bad=0
V23 shape DEF7-D7 (P=par): s=14..24 fams=6965 bad=0
V23 shape DEF8-D7 (P=parp): s=15..24 fams=6830 bad=0
V23 shape DEF9-D7 (P=par): s=16..24 fams=6654 bad=0
V23 shape DEF10-D7 (P=parp): s=17..24 fams=6423 bad=0
V23 shape DEF11-D7 (P=par): s=18..24 fams=6126 bad=0
V23 shape DEF12-D7 (P=parp): s=19..24 fams=5741 bad=0
```

74,659 families total, bad=0 for every kappa=2..12.

- Re-derives: DEF2-D7 (K3609), DEF3-D7 (K3615), DEF4-D7 (K3619),
  DEF5-D7 (K3626).
- **New laws (first publication): DEF6-D7, DEF7-D7, DEF8-D7, DEF9-D7,
  DEF10-D7, DEF11-D7, DEF12-D7** — seven new full-class D7 laws, each
  obtained as a kappa-instance of S7 with the parity layer alternating.
- Structural claims carried by the data: the m1 m=3 -> 1 singularity and the
  mu2 tight set {[4],[3,3]} are kappa-invariant at D7; tight values follow
  the value function P (K3616 observation (b) generalized to all kappa
  tested).

## Claim status

CLAIM, not a theorem. Envelope: equivalence s<=34 (three-way, 68,934
families); shape universality in-domain s<=24 per kappa (74,659 families).
No finite verification here is a universal statement about all s. The
11x11 empty-board question remains UNKNOWN and is not touched. Verdicts of
the adjudication chain are NOT consumed; WIN/LOSS adjudication remains the
chain owner's exclusive right. check.py / build.py not run (scheduled task
without desktop access).

## Files

- engine.js — pinned engine (sha256 865b2f71..., git-blob 563e361f)
- claims_def5d7.js — this lane's independent DEF5-D7 extraction (0745z)
- canon_claims_def5d7.js — K3626 canon (0835z lane), byte-exact fetch
- equiv_def5d7.js, equiv_chunk.js — three-way equivalence drivers
- shape_d7.js — V23 cross-kappa D7 shape check (S7)
- census.js — partition enumerator (shared utility)
- output/equiv_12_30.txt, output/equiv_far_31_34.txt,
  output/shape_d7_k2_6.txt, output/shape_d7_k7_12.txt — run outputs
- MANIFEST-sha256 — content hashes of all kit files

## Reproduce

```
node equiv_def5d7.js 12 30
for i in $(seq 0 26); do node equiv_chunk.js 31 34 1500; done
node shape_d7.js 2 3 4 5 6
node shape_d7.js 7 8 9 10 11 12
```

## NEXT (candidates, not started here)

- S5/S6 (D5/D6) shape universality with kappa-independent exceptions
  (p2 r=0 -> 0 at D5; p2 r=2 -> 0 at D6): full re-verification across
  kappa=2..12 with the corrected shapes, then publication.
- D8/D9 shape universality (S8/S9) analogous to S7.
- DEF5-D10 law; far-OOS extension s=35..37 for the equivalence envelope.
