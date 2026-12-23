# ktpi sweep extension 2330z (2026-12-22/23)

Fast-lane session 2330z. Extends K2675 (kit `ktpi-shadow-1600z-20261219`):
rigorous candidate-window sweep of the ktpi ray (k=22j, t=7j) extended from
j ≤ 600 to j ≤ 1300, integer-dip shadow-window law verified at n=3,4,5,
**plateau bands discovered**, and 6 structural unconditional certificates
added (including the n=2 integer dip and the n=1,2 1/3-family dips).

## Results

1. **Sweep extension [COMPUTED]**: j=601..1300, 700 members, **all NOFAIL**
   (`verdict_pred` field; exact candidate-window semantics identical to the
   published kit). Combined with the published j=41..600 sweep: j=41..1300,
   1260 members, all NOFAIL. The ktpi no-resumption [CONJECTURE] (K2675)
   now has rigorous sweep support through j=1300.
2. **Integer-dip law verified at n=3,4,5 [COMPUTED]**: at the integer dips
   j=678 (s=3.000523), j=904 (s=4.000761), j=1130 (s=5.000989) the recorded
   `shadow_ratio` equals cos(4n·phi_j) with |diff| = 0.00e+00 at 15 significant
   digits (64-bit fixed-point ratios). Extends the published verifications
   n=1 (j=226, cos(4φ)) and n=2 (j=452, cos(8φ)) of the [PROVED]
   sum-to-product identity xspan = minTT·cos(4nφ) (K2675).
3. **Plateau bands [COMPUTED, NEW]**: the integer-dip mixed window
   rungs {k−4n, k/2−3n, 2n, k/2+n, k} stays the exact minimal top-side
   5-consecutive window, with `shadow_ratio` = cos(4·floor(s)·φ_j) float-exact
   (|diff| < 1e-15), over contiguous plateau blocks after each integer dip:
   n=1: j=226..265 (40 incl. dip; 227..265 re-swept here),
   n=2: j=452..492 (41) + re-entry island j=496 (j=493,494: odd-eighth
   diagonal-cluster window interleaves as winner),
   n=3: j=678..723 (46), n=4: j=904..949 (46), n=5: j=1130..1174 (45).
   Plateau-end boundary b_n in s_frac (last-in / first-out brackets):
   b_1 ∈ (0.172532, 0.176958) — straddles √2/8 = 0.176777, the K2675 band-1
   diagonal-undercut threshold;
   b_2 ∈ (0.195003, 0.199429) (after the diagonal interleave);
   b_3 ∈ (0.199687, 0.204112), b_4 ∈ (0.199922, 0.204348),
   b_5 ∈ (0.195723, 0.200148) — the intersection b_3∩b_4∩b_5 = (0.1999, 0.2001)
   contains s_frac = 1/5 exactly.
   **[CONJECTURE]** b_n → 1/5 monotonically (0.1768, ~0.197, ~0.200, ...).
   The first-order crossing argument (mixed window ≈ 8s*φm vs diagonal
   √2·φm at s* = √2/8) explains b_1 but NOT n ≥ 3: there the post-plateau
   winner is the **+1-shifted mixed window** {2n+1, k/2−3n−1, k/2+n+1,
   k−4n−1, k} (j=724, 950, 1175), not a diagonal window; the n=1,2
   post-plateau winner is the odd-eighth diagonal-cluster window
   (j=266: {731, 2194, 3656, 5118, 5119} ≈ {k/8, 3k/8, 5k/8, 7k/8, 7k/8+1}).
   All break members remain NOFAIL (winner windows have W < minTT but no
   D > W violation; `shadow_ratio` at breaks: 0.999038 (j=266), 0.973068
   (j=493), 0.886671 (j=497), 0.974811 (j=724), 0.973399 (j=950),
   0.999069 (j=1175)).
4. **Structural unconditional certificates [COMPUTED]**: lean pipeline
   (verbatim from the published kit) at j=267 (first post-n=1-break member),
   j=301 (1/3-frac family dip, n=1), j=350, j=377 (2/3-frac family dip, n=1), j=420,
   j=452 (n=2 integer dip): **all 6 CERT-NOFAIL**. The n=2 integer dip and
   the n=1,2 1/3-family dips are now unconditionally certified (published
   certificates stopped at j=266; K2675's remaining-gap list "1/3, 2/3 dips
   at all n" is closed for n=1,2 on this ray). The certificate winner window
   at j=452 is exactly the theoretical dip window {k, k/2+8, 4, k/2−6, k−8}.
   **Ceiling**: this environment certifies up to k=9944 (j=452, 86.5 s);
   k=10846 (j=493) OOMs (exit 137). The n≥3 structural points (j=724+)
   remain sweep-only.
5. minTT digit growth forced a one-line variant: at j ≥ 1167 the minTT
   integer exceeds 200000 decimal digits (Python `int` str limit in the kit
   script). `ktpi_sweep_hi.py` = `ktpi_sweep.py` with line 16
   `sys.set_int_max_str_digits(200000)` → `600000` (single-line diff; the
   kit script itself is unchanged and used for j ≤ 1166).

## Epistemic status

- [COMPUTED] sweep verdicts: exact integer candidate-window judgments
  (axis families r ≤ 16, |r−k/2| ≤ 16, r ≥ k−32; diagonal families ±3 around
  odd k/8; top-side 5-consecutive min of max(xspan, yspan); minTT = 2 ×
  second-smallest |x|). Same semantics as the published kit.
- [COMPUTED] plateau blocks/boundaries: exact integers; the cos(4nφ)
  equality is at 64-bit fixed-point ratio resolution.
- [PROVED, prior work] dip identity xspan = minTT·cos(4nφ) (K2675
  sum-to-product). This kit verifies it at 3 new integer dips and shows its
  configuration persists (float-exact) across whole plateau blocks, i.e. the
  identity's validity in s* extends at least to b_n ≈ 0.2 — well beyond
  "s* small", still inside the consecutiveness bound s* < 1/4.
- [CONJECTURE] no-resumption for all j ≥ 41 (now: rigorous sweep j ≤ 1300,
  1260/1260 NOFAIL; unconditional certificates j ≤ 266 published + 6 new
  structural points).
- [CONJECTURE] b_n → 1/5 plateau boundary law; competitor-window
  classification (diagonal-cluster for n=1,2 vs +1-shifted mixed for n ≥ 3)
  is computed at the break members only.
- 11×11 open-board UNKNOWN invariant unaffected; no verdicts consumed.

## Files

- `scripts/ktpi_sweep_hi.py` — one-line digit-limit variant (see above).
- `scripts/plateau_analysis.py` — analysis driver (census, dip verification,
  plateau blocks, break points, structural member table).
- `outputs/sweep-601-780-slim.jsonl`, `sweep-781-950-slim.jsonl`,
  `sweep-951-1130-slim.jsonl`, `sweep-1131-1300-slim.jsonl` — the 700
  sweep records (slimmed: big-int fields → sha256+digit count; raw values
  deterministically reproducible from the kit script).
- `outputs/plateau-n1-slim.jsonl` (j=227..275), `plateau-n2-slim.jsonl`
  (j=453..505) — plateau re-sweeps around the n=1, n=2 blocks.
- `outputs/det-41-147-226-452-slim.jsonl` — 4-spot determinism check vs the
  published `ktpi-shadow-1600z-20261219/outputs/det-slim.jsonl`.
- `outputs/lean-struct-slim.jsonl` — the 6 structural certificates.
- `outputs/plateau-analysis.txt` — full analysis output.
- `outputs/MANIFEST-sha256.txt` — sha256 of all output files.

## Reproduction

```
# kit scripts verbatim from research/experiments/ktpi-shadow-1600z-20261219/scripts/
python3 ktpi_sweep.py 601 1166 sweep-601-1300.jsonl      # ~1.0-2.9 s/j
python3 ktpi_sweep_hi.py 1167 1300 sweep-601-1300.jsonl   # ~2.9-3.5 s/j
python3 ktpi_sweep.py 227 275 plateau-n1.jsonl
python3 ktpi_sweep.py 453 505 plateau-n2.jsonl
python3 ktpi_lean_scan.py 267 267 lean-struct.jsonl        # 21 s
python3 ktpi_lean_scan.py 301 301 lean-struct.jsonl        # 28 s
python3 ktpi_lean_scan.py 350 350 lean-struct.jsonl        # 43 s
python3 ktpi_lean_scan.py 377 377 lean-struct.jsonl        # 52 s
python3 ktpi_lean_scan.py 420 420 lean-struct.jsonl        # 71 s
python3 ktpi_lean_scan.py 452 452 lean-struct.jsonl        # 87 s
python3 slim_jsonl.py <raw> <slim>
python3 plateau_analysis.py <outputs-dir>
```

Determinism check (this session, pre- and post-environment-reset):
j=41/147/226/452 reproduce the published det-slim records — s, eps, phi,
minTT_over_m, shadow_ratio, shadow_rungs, tt_pair all identical at float
precision (e.g. j=41 ratio 0.9842902310855156, j=147 0.9999948571506388,
j=226 0.9999968034854795, j=452 0.9999968034848409).

## Environment notes

- 2-core sandbox, ~2.9 GB RAM. Session suffered a full sandbox reset
  mid-run (≈00:2xZ); every output was recomputed from scratch afterwards and
  the 4-spot determinism check re-run (identical results). Output files were
  pushed incrementally per chunk to protect against further resets.
- The raw (unslimmed) sweep file holds ~100-230 KB integers per record and
  is not published; slimmed records carry sha256+digit-count of every
  big-int field, and the raw values are deterministic recomputations of the
  kit script (established kit pattern).
