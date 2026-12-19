# ktpi ray j·(22,7): termination at j=40 — shadow-window no-resumption

Session: 2026-12-19 ~1600Z (s11 high-speed lane). Follows K2672/K2673/K2674.

## Headline results

1. **The ktpi ray's failure set is exactly j ∈ [1, 40].**
   - j = 1..40: CERT-FAIL (prior kits, tie {k/2, k}).
   - j = 41..266: **all CERT-NOFAIL** — 90 certificates from prior sessions
     (j=41..48, 49..130) plus **136 new certificates j=131..266** from this kit
     (lean pipeline, `outputs/lean-131-266-slim.jsonl`). This covers the entire
     would-be "band 2" (j≈147..153) and "band 3" (j≈187..266) regions and the
     integer-dip worst cases j=226 (s≈1.000) and j=266 (s≈1.176 edge).

2. **The naive infinite-band law is REFUTED.** The first-order cluster law
   "failure ⟺ max(dist(s,ℤ), dist(2s,ℤ)) < √2/4" with s = ε/(2φ) predicts
   failure bands at j ≈ 147–153, 187–266, 299–306, 372–379, 412–492, …
   (centers j ≈ 226.2n). Exact computation refutes every one of them:
   certificates (j ≤ 266) and exact candidate windows (j ≤ 600) show NOFAIL
   everywhere beyond j=40.

3. **The mechanism: SHADOW WINDOWS.** At every dip of the TT-cluster value
   minTT, a 5-point mixed window exists whose xspan equals minTT to first
   order and beats it by a second-order cosine factor. At the integer dips
   s = n + s* (n ≥ 1, 0 < s* ≪ 1) the shadow window is

       rungs { k−4n, k/2−3n, 2n, k/2+n, k }   (top-side +x variants),

   with xspan = 2m·cos(4nφ)·sin(4s*φ) = minTT·cos(4nφ) < minTT  [PROVED:
   exact sum-to-product identity; minTT = 2m·sin(4s*φ) since the two
   smallest |x| are rungs k/2−n (offset s*·2φ) and k−2n (offset 2s*·2φ)].
   Exact integer verification: j=226 (n=1): Xw/minTT = 0.99999680 = cos(4φ)
   to 8 digits; j=452 (n=2): ratio = cos(8φ), again exact to 8 digits.
   Window consecutiveness holds for s* < 1/4 (grid non-intrusion conditions,
   see theory below).

4. **Why band 1 is unique.** At n = 0 the same formula degenerates: the five
   rungs collapse to {k, k/2, rung 0} — i.e. the TT cluster itself (tie
   {k/2, k}). The shadow window is *born* at n = 1; at n = 0 no 5-point
   window ties the cluster, and the cluster (value ≈ 4s·φ·m) undercuts the
   diagonal window (≈ √2·φ·m) iff s < √2/4·(1/2)·2 ≈ 0.1768 — i.e.
   j < 39.95. Exact edge j=40/41 matches (certificates).

5. **The s-law.** s_j = ε_j/(2φ_j), ε_j = 22j·arctan(1/(7j)) − π,
   φ_j = arctan(1/(7j)). Measured: s ≈ 0.00442875·j on j=41..600 (drifts
   from 0.0044257 by the O(j⁻²) term). The failure condition (first order)
   is n = 0 ∧ s < 0.1768. The integer dips recur at j ≈ 226.2n (s = n),
   but each is shadowed for n ≥ 1.

## Grid theory of the top-side offsets [first-order; identities exact]

With offsets measured in units of 2φ from the top axis, the top-side +x
offsets of rungs form grids:

- A (low rungs r=c): offsets {c}, c ≥ 1 — residue 0, all integers.
- B (rungs k−c): offsets |2s−c| — for c ≥ ⌈2s⌉ a full grid of residue
  −2s mod 1; below 2s a reflected finite tail of residue +2s mod 1
  (this tail exists only at c < 2s and is what supplies the cluster rungs
  at the dips).
- C (rungs k/2+c, c ≥ 0): offsets {s+c} — residue s, all integers ≥ s.
- D (rungs k/2−c, c ≥ 1): offsets |s−c| — full grid of residue −s above s,
  reflected tail of residue +s below s.

The two smallest |x| over all rungs are m·sin(2φ·d) with d the two smallest
of {dist(s,ℤ), dist(2s,ℤ)} (realized by D/B-tail rungs), so
minTT ≈ 4φ·max(dist(s,ℤ), dist(2s,ℤ))·m. The candidate W-windows are:
the TT cluster (value minTT), 5-consecutive same-side mixed windows over
the sorted offsets (spans = 4-gap sums of the residue circle), and the
diagonal windows (≈ √2·φ·m, from the four k/8-families folding onto the
diagonals, K2673). Failure requires the cluster to beat *all* of these.
The shadow windows are exactly the mixed windows whose 4-gap sum ties
2·max(dist(s,ℤ), dist(2s,ℤ)):

- s = n+s*, s* ∈ (0, 1/4): window {2n−2s*, 2n−s*, 2n, 2n+s*, 2n+2s*}
  (rungs {k−4n, k/2−3n, 2n, k/2+n, k}), span 4s* = cluster. Exists iff
  n ≥ 1 (at n=0 the point 2n+2s* would need B c = −1). Ratio cos(4nφ).
- s near n+1/3 and n+2/3: windows {1/3,1/3,2/3,2/3,1}-type (two rungs
  share each offset), span 2/3 = cluster; ratio cos(4φ/3)-type.
- s near n+1/2: window span ≈ 1/2 ≪ cluster ≈ 1 (factor-2 win).
- s* ∈ (0.18, 0.32) ∪ (0.36, 0.64) ∪ (0.68, 0.82) (hump regions): the
  cluster exceeds the diagonal window, which wins instead.

Sweep verification (j=41..600, exact integers): the minimum candidate
window beats minTT at **all 560 members**; the winner's D-value exceeds
its W-value at all members (no window is a D-winner); the tightest margins
are exactly at the integer dips (ratio 1 − 8n²φ², e.g. j=226: 3.2e-6).

## Files

- `scripts/ray_pipeline_lean.py` — memory-lean equivalent of the K2673
  ray_pipeline (rung-coordinate storage, two-half streaming of the power
  arrays; ~190MB at k=5852 vs ~700MB). Validated: 361-spot grid
  k=2..20×t=2..20 (nbad=0), 9 ktpi/fam spots to k=902 (nbad=0), and a
  full field-identity cross-check against the original pipeline at
  j=131 (k=2882), including window point labels (nbad=0).
- `scripts/ktpi_lean_scan.py` — resume-safe ktpi scan driver (j → k=22j,
  t=7j), one JSONL record per j with certificates.
- `scripts/ktpi_sweep.py` — exact candidate-window sweep: per j, computes
  exact |x_r|, |H_r| for the four axis families (r ≤ 16, |r−k/2| ≤ 16,
  r ≥ k−32) and four diagonal families (±3) via seeded local recurrences
  (binary-exponentiation seeds + O(size) steps), then the exact top-side
  circular 5-window minimum, exact diagonal window minima, exact minTT,
  and exact D-values of all winner windows. ~1s at j=600.
- `scripts/slim_jsonl.py` — replaces exact-integer string fields with
  sha256+digit-count (raw values are deterministically reproducible).
- `outputs/lean-131-266-slim.jsonl` — 136 certificates j=131..266, all
  CERT-NOFAIL. Fields as in ray_pipeline decide(); big ints slimmed.
- `outputs/sweep-41-600-slim.jsonl` — 562 exact sweep records j=41..600
  (plus the 3 test spots), all NOFAIL-predicted.
- `outputs/band1-control-slim.jsonl` — positive control: sweep on j=1..40
  (band 1), 40/40 FAIL-cand (no candidate beats minTT; shadow ratio 1.0
  — the cluster itself is the best window, as predicted by the n=0
  degeneration).
- `outputs/spot-147-226-slim.jsonl` — the two decisive spots with full
  diagnostics (slimmed values): j=147 (2/3-dip shadow, ratio
  0.99999486 = cos(2φ+ε)) and j=226 (integer-dip shadow, ratio
  0.99999680 = cos(4φ)), both CERT-NOFAIL with D-winner = TT cluster.
- `outputs/det-slim.jsonl` — determinism re-runs (j=41,147,226,452),
  byte-identical on all non-time fields.
- `outputs/validation-summary.txt` — validation commands and results.

## Epistemic status

- [COMPUTED, certificates] j=1..40 CERT-FAIL; j=41..266 CERT-NOFAIL.
- [COMPUTED, exact integers] candidate-window sweep j=41..600; band-1
  control j=1..40; shadow-ratio identities at j=147, 226, 452 to 8 digits.
- [PROVED] the shadow-window xspan identity at integer dips
  (exact trig identity; the consecutiveness conditions s* < 1/4 etc. are
  finite grid checks per region).
- [CONJECTURE] full no-resumption for all j ≥ 41: the s* case analysis
  above covers every region with a shadow window or diagonal dominance;
  a careful writeup of the remaining regions (1/3, 2/3 dips at all n,
  hump-region diagonal dominance for all j) is the natural next step.
  The certificates cover j ≤ 266 and the exact sweep j ≤ 600.
- 11×11 open-board UNKNOWN invariant; no verdicts consumed; the
  window/certificate machinery is verbatim-equivalent to the K2673 kit
  (validated), so all prior validation carries over.
