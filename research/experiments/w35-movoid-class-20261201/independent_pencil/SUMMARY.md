# Independent local analysis of the W(3,7) near-miss pencil (K1474)

Experiment: `research/experiments/w35-movoid-class-20261201/independent_pencil/`
Code: `pencil_analysis.py` (single file, `python -B pencil_analysis.py`), output: `result.json`.

## Question

K1474 found no 3-ovoid of W(3,7) in ~985M tabu steps; every near-miss (F = 32) has
exactly 8 bad lines, all through one point `p`, with `|S| = 151` (8 lines with 4 points,
`p ∉ S`, `|S ∩ p⊥| = 32`; type A) or `|S| = 149` (8 lines with 2 points, `p ∈ S`,
`|S ∩ p⊥| = 9`; type B).  Ask: is this localised defect repairable, and does it force
a contradiction?

## 1. Board (built from scratch, verified)

W(3,7) = GQ(7,7) from the symplectic form `B(x,y) = x0y1 − x1y0 + x2y3 − x3y2` on GF(7)^4.

- 400 points, 400 lines, every line 8 points, every point on 8 lines, 56 collinear
  neighbours per point, λ = 6, μ = 8: verified `srg(400,56,6,8)`.
- `p⊥ = {q : B(p,q) = 0}` has 57 points and equals the union of the 8 lines through `p`
  for every `p` (the tangent plane / pencil).
- All 400 "planes" of the analysis are the tangent planes `Π_p = p⊥` (in W(3,q) every
  plane is a tangent plane).

## 2. Near-misses reconstructed (both types)

208 stored certificates (`bestz_m3_p1_*.bin` of the prior K1474 run) were parsed,
remapped by coordinates onto this independently built board, and re-verified:

| type | |S| | line histogram | bad lines | p | p ∈ S | |S ∩ p⊥| |
|------|-----|-----------------|-----------|---|-------|-----------|
| A | 151 | 392×3, 8×4 | 8, all through p | 220 | no | 32 |
| B | 149 | 392×3, 8×2 | 8, all through p | 327 | yes | 9 |

(`near_miss_regenerated = true`; provenance: re-verified certificates, not re-searched.)

## 3. Local search: no repair, at any depth

All flips are supported in `p⊥` (57 points).

| k | sets checked | min ΔF | min #bad lines after | ΔF < 0 |
|---|--------------|--------|----------------------|--------|
| 1 | 57 | +24 | 8 (adding/removing p) | 0 |
| 2 | 1596 | +48 | 15 | 0 |
| 3 | 29260 | +72 | 21 | 0 |

The exhaustive result is explained by a local theorem (verified structurally, and valid
for arbitrary flip sets, not only k ≤ 3):

- every point of `p⊥ \ {p}` lies on **exactly one** bad line and on **seven** correct
  lines, and each of those seven meets `p⊥` only in that point;
- hence for removals `r` / additions `a` of points ≠ p: `ΔF = 24r + 28a` (type A) or
  `24a + 28r` (type B), both ≥ 0; flipping `p` costs +96.
- So the near-miss is a **strict local minimum with respect to all 2^57 flip sets
  supported in the tangent plane**, and the number of bad lines never drops below 8.

Note: K1474 quotes "+52 for 2-flips". The exhaustive pairwise minimum is +48
(two removals from two distinct bad lines: 2·(−4) + 14·4); +52 is the value of two
greedy sequential flips (+24 then +28).  The conclusion (no improving 2-flip) is unchanged.

## 4. Plane constraints

For any m-ovoid, the lines through a point `q` partition `Π_q \ {q}`, so
`|S ∩ Π_q| = 8m − 7·[q ∈ S]`; for m = 3 this is `24 − 7·[q ∈ S] ∈ {17, 24}`, with
150 planes of size 17 and 250 of size 24 (`150·17 + 250·24 = 8550 = 150·57`).
This identity was sanity-checked on a known 2-ovoid (100 points): plane values 9 (on S)
and 16 (off S), 100/300 — exactly as predicted.

Observed near-miss plane histograms:

- type A: `{17: 119, 18: 32, 24: 224, 25: 24, 32: 1}`
- type B: `{9: 1, 16: 8, 17: 140, 23: 48, 24: 203}`

Both split cleanly into

- the **343 planes not containing p**: all have 17 or 24 and satisfy the 3-ovoid
  identity exactly (`24 − 7·[x ∈ S]`);
- the **57 planes through p** (the pencil): all are off, and **none has 17 or 24**
  (type A: 18 on 32, 25 on 24, 32 on 1; type B: 9 on 1, 16 on 8, 23 on 48).

The pencil values obey the closed forms `25 − 7·[x ∈ S]` (A) and `23 − 7·[x ∈ S]` (B).

**Local extension is excluded.** `F = 0` forces `|S| = 150` (from `8|S| = 3·400`).  A
3-ovoid has `|S ∩ p⊥| ∈ {17, 24}`.  Flips inside `p⊥` change `|S|` and `|S ∩ p⊥|` by the
same amount, so an `S'` agreeing with `S` off `p⊥` has

- type A: `|S' ∩ p⊥| = 150 − (151 − 32) = 31 ∉ {17, 24}`;
- type B: `|S' ∩ p⊥| = 150 − (149 − 9) = 10 ∉ {17, 24}`.

Contradiction.  Equivalently, every 3-ovoid differs from these near-misses in at least
**15 points** (type A: ≥8 inside `p⊥` and ≥7 outside; type B: mirror image).

## 5. What is proven / what remains

Proven (finite, exact, reproducible):

1. The board is W(3,7); both near-miss types are reproduced and re-verified.
2. No flip set supported in the 57-point pencil at `p` lowers F or produces a 3-ovoid;
   the near-miss is a strict local minimum of arbitrary depth inside `p⊥`.
3. The 3-ovoid tangent-plane identity `|S ∩ Π_q| = 24 − 7·[q ∈ S]` and the {17, 24}
   plane split; the near-miss is plane-correct on all 343 planes off the pencil and
   plane-wrong on all 57 planes through `p`.
4. Any 3-ovoid agreeing with a near-miss off `p⊥` is impossible (31 or 10 ∉ {17, 24}).

Not proven: non-existence of a 3-ovoid of W(3,7).  The plane system is globally
consistent, so the local pencil argument — however strong inside `p⊥` — does not
upgrade to a global contradiction.  A 3-ovoid, if it exists, must differ from every
near-miss in at least 15 points; the K1474 search suggests it is far away, but no
argument here excludes it.

## Files

- `pencil_analysis.py` — board construction, verification, certificate re-check,
  exhaustive 1/2/3-flip search, plane analysis, `result.json` writer.
- `result.json` — keys `board`, `near_miss_regenerated`, `local_search`,
  `local_theorem`, `plane_constraints`, `conclusion` (+ provenance details).
