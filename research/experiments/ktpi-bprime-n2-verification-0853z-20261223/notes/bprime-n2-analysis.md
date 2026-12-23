# Theorem B/B′ n² term: exact-root audit, winner-mismatch rays, and the
# precise-s* re-verification of the 604-record corpus (0853z, 2026-12-23)

Fast-lane session 0853z. This kit executes the 0652z (K3039) resume items
(a), (c), (d) and part of (b), and adds two things nobody had yet measured:
the exact-sweep confirmation of winner-mismatch rays predicted by the
Theorem B′ n² term, and the behaviour of the closed forms outside
s* ∈ (0, 1/4). Everything is finite computation [COMPUTED] except where a
closed form is quoted from the proved K3039 statements; no new universal
claim is made without proof.

## 0. Setup (from K3039, proved there)

Even-k ray (k, t): N = t² + 1, φ = atan(1/t), eps = kφ − π, s = eps/(2φ),
s = n + s* with s* = frac(s). Band n ∈ [0, 6] means floor(s) = n. The
winner map (Theorem A + tp-envelope lemma, both [PROVED] in K3039):

  - band 0: FAIL-cand ⟺ s* ≤ b_0; winner ZS (s* < b_0) or min-μ span-1
    diagonal window (s* > b_0);
  - bands 1..6: always NOFAIL (D_n < minTT); the only question is the
    winner type (D_n dip window vs diagonal window);
  - W_best_diag = 2N^k sinφ·sin(π/4 + 2φ|μ|) [exact],
    minTT = 2N^k sin(4s*φ) [exact for s* ∈ (0, 1/4)],
    W(D_n) = minTT·cos(4nφ) [exact in regime];
  - Theorem B:  b_0 = √2/8 + c(κ)φ + C₂(κ)φ² + O(φ³);
  - Theorem B′: s*_n = √2/8 + c(κ, n mod 4)φ +
                (√2/8)(8n² − 1/12 − 2μ₀² + (√2/2)μ₀μ₁)φ² + O(φ³).

## 1. Part A — numerical audit of the B/B′ expansions [COMPUTED]

`bprime_audit.py` evaluates the PROVED closed forms of `bprime_model.py`
(μ-residue formula, transition-equation roots with all orders included,
c₁ = (√2/4)μ₀, C₂ = (√2/8)(−1/12 − 2μ₀² + (√2/2)μ₀μ₁)) against exact
numerical roots of the transition equation
sin(π/4 + 2φμ)sinφ = cos(4nφ)sin(4s*φ) on a t-grid.

- **A3 (regression)**: the band-0 c/C₂ table of the 0652z note is
  reproduced exactly (c₁ agreement 1e-17, C₂ agreement 5e-5, i.e. the
  note's 5-digit roundings): κ=0: c=(8√2−7)/64, C₂=−0.06928; κ=2:
  (7−4√2)/64, −0.00299; κ=4: 1/64, −0.01404; κ=6: (4√2−5)/64, −0.01957.
  (Implementation note: the μ-residue coefficients must be entered as
  c_m ∈ {−1, 3, −5, 7}/4 — sign-flipped copies make κ=2 disagree while
  κ=0 still matches, because μ₀ coincides; the slope differs.)
- **A2 (flagship, resume item (d))**: for a same-mod-4 pair (n, n+4),
  κ and μ₀ cancel exactly, so Theorem B′ predicts
  (s*_{n+4} − s*_n)/φ² → √2((n+4)² − n²) = 16√2, 24√2, 32√2 for the
  pairs (0,4), (1,5), (2,6). Exact-root differences converge to the
  predicted values: at t = 10⁶ the relative deviations are 1.7e-6, 6.5e-8,
  4.7e-7, and the convergence is linear in φ on the whole grid
  (max grid rel dev 0.33/0.34/0.37 at t = 21, consistent with the O(φ³)
  remainder). The n² coefficient √2(n²−m²) is confirmed to 6 digits.
- **A1**: the band-n residual r_n = (s*_n − √2/8 − c₁φ)/φ² → C₂ + O(φ)
  is bounded in φ on the grid (O(φ³)-consistent), i.e. no missing φ² term.

## 2. Part E — equidistribution arithmetic: what is ray-testable [HEURISTIC]

`bprime_audit.py` Part E sums the expected number of rays whose s*(t)
lands in a test window, E = Σ_t w(t), under the standard equidistribution
heuristic (s*(t) = frac(−ρ(t)) is a rotation orbit with step 2 − π/2):

- C₂ test (|s* − b_0| < φ², resume item (a)): Σ[13, 2·10⁵] = 0.1597.
  To ±50% of C₂: 0.0011. **The C₂ coefficient is not measurable by ray
  hunting** — the expected count over ALL t is < 0.2 and concentrates at
  small t where the O(φ³) remainder pollutes the test. C₂ is accessible
  only through the closed-form proof (K3039 Theorem B). This closes
  resume item (a) as a quantified negative result.
- n² mismatch windows (width √2((n+4)²−n²)φ² = 16/24/32·√2·φ²):
  Σ[21, 2·10⁵] = 1.10 / 1.65 / 2.21 — O(1) expected rays, concentrated at
  small t. This is the right observable for the n² term, and it is exactly
  where `mismatch_scan.py` hunts (next section).
- O(φ)-scale b_0-transition test: Σ ≈ 19.4 over [13, 2·10⁵] — the only
  window family that grows (~2 ln T), consistent with the 0520z/0652z
  bracket practice.

## 3. Parts B/C — winner-mismatch rays: predicted and exactly confirmed
   [COMPUTED, exact integer sweep]

For a same-mod-4 pair of bands (n, n+4), all O(φ) and O(φ²) terms of
Theorem B′ cancel; the pair crossover window has width √2((n+4)²−n²)φ².
A ray (k, t) with s* inside the window (s*_n(t) < s*(t) < s*_{n+4}(t))
must show the **mismatch pattern dD**: band n is past its diagonal
crossover (diag window wins) while band n+4 is before it (D_n dip window
wins) — an observable, exact-integer consequence of the n² term.

- `mismatch_scan.py` (float, t ∈ [21, 100000]) finds **6 INSIDE rays**:
  t = 68 (all three pairs simultaneously, s* = 0.178150240),
  t = 75 (pairs (1,5), (2,6); (0,4) is dd, s* = 0.183294504),
  t = 1410 (pair (2,6), s* = 0.176807873, upper edge margin 1.7e-6 in s*).
- `mismatch_sweep.py` re-swept all bands 0..6 of t ∈ {68, 75, 1410} plus
  the controls t = 61, 1184 (predicted all-D_n/ZS and dd respectively)
  with the published exact-integer sweep `ray_sweep_gen.py` (0421z kit):
  **35/35 winner classifications match the model** (mismatch-
  verification.txt). The dD pattern is confirmed on 6 pair-instances;
  t = 68 shows one ray carrying all three pairs; t = 1410's D_6 win sits
  1.7e-6 from the window edge in s* and survives the exact sweep.
  Classification note: records where Wshadow == Wdiag (tp-subsumption,
  same diagonal window) are classified "diag" — Wdiag is the winner value.

This upgrades the Theorem B′ n² term from "coefficient verified on
roots" (Part A) to "winner structure verified by exact integer sweep".

## 4. Part D — precise-s* re-verification of the 604-record corpus
   [COMPUTED; closes 0652z resume item (c) and its "explained exclusion"]

`tiny_s_recalc.py` recomputes s EXACTLY in 60-digit fixed point from
(k, t) (π by Machin, atan(1/t) by series, s = k/2 − ρ with no
cancellation) and re-runs the closed-form checks on all 564 in-range
records (s* ∈ (0, 1/4), t ≥ 13, s ≥ 0):

- **P3′ (Lemma B, minTT = 2 sin(4s*φ))**: max rel dev drops from
  7.895e-9 (recorded float s, reproducing the 0652z number) to
  **2.052e-13** — and the residual is now fully explained:
- **P4 (published-float floor)**: the published minTT_over_m is produced
  by the sweep's own quantizer rf(a, b) = (a<<64)//b / 2^64, whose
  RELATIVE error is up to 2⁻⁶⁴/(a/b) — ~5e-17 for normal records but
  1e-13..1e-12 for the tiny-s* 710x226 rays (ratio ~1e-7..1e-8). Every
  one of the 564 records satisfies dev ≤ 2.3e-16 + 2⁻⁶⁴/ratio
  (0 bound-exceeded records); the tiny-s* records sit AT the rf floor
  with recorded ≤ model (floor underestimates), and the max
  (dev − 2.3e-16)·ratio = 5.06e-20 ≤ 2⁻⁶⁴ = 5.42e-20.
- **Independent exact verification** (`minTT_direct_verify.py`): for the
  four tiny-s* rays (n = 0, second-smallest rung r₂ = k),
  2|Im((t−i)^{2k})|/N^k computed by direct bigint binary exponentiation
  (i) equals the precise-s* model 2 sin(4s*φ) to all 17 printed digits —
  the identity 2|sin(2kφ)| = 2 sin(4s*φ) is exact — and (ii) quantized
  by rf reproduces the published float BIT-FOR-BIT, 4/4. So the published
  values are exact ratios, coarsely quantized; Lemma B is confirmed to
  the published floats' own floor, not to float64 epsilon.
- **P1′ (Theorem A, Wdiag)**: max rel dev 2.177e-15 (recorded s) →
  **1.555e-15** (precise s*). This residual is ABOVE the rf floor for
  its ratio and is a genuine closed-form remainder of the Theorem A
  value formula (higher-order window structure), improved but not
  closed by the precise s*; honest state, unchanged in kind from 0652z.
- **Verdicts**: band-0 FAIL-cand/NOFAIL from the precise fixed-point
  model: 125/125 match (the 0652z float replica had 128 band-0 records;
  the 3 with t < 13 are excluded here as before).

## 5. Part F — the closed forms outside s* ∈ (0, 1/4) [COMPUTED]

`sigma_extension_check.py` measures the 40 records the 0652z kit
excluded as out-of-theory-range (8 with s < 0, 29 with s* ∈ [1/4, 1),
3 with t < 13):

- **Wdiag (Theorem A value formula)**: holds VERBATIM on all 40
  out-of-range records, max rel dev 1.732e-16 (float level). The
  coset-residue μ formula is algebraic in u = s*/4 and the value depends
  only on μ, so it survives even where the winner window's coset
  membership changes. No extension needed for the VALUE.
- **minTT (σ-symmetric extension)**: the rung identity behind Lemma B,
  minTT = 2N^k|sin(2(k − 2n*)φ)| with n* = round(s), depends only on
  σ = dist(s, ℤ) = min(frac(s), 1 − frac(s)), suggesting
  minTT = 2N^k sin(4σφ). Tested on all 604 records: **583 PASS**
  (every record with σ ≤ 1/4 — the 564 in-range, the 8 s<0 records
  where σ = 1 − s* = |s|, and the 11 with s* ≥ 3/4), **21 FAIL**
  (all with σ ∈ (1/4, 1/2]). The 8 s<0 records (710x226 j=1..8) match
  to the rf floor, 8/8, e.g. j=1: σ = 0.002287, minTT = 8.0942915706e-5
  exact. For σ ∈ (1/4, 1/2] the second-smallest |x| migrates inside the
  half family (rung half − n* ± 1 beats k − 2n*), so the failure is the
  predicted regime change, not noise.
- **Conjecture (natural, unproved)**: minTT = 2N^k sin(4σφ) for all rays
  with σ = dist(s, ℤ) ≤ 1/4 (this subsumes the 0652z lemma's
  s* ∈ (0, 1/4) and the s < 0 rays). The 0652z case analysis should
  extend mutatis mutandis; left as the next session's proof target.
  The σ ∈ (1/4, 1/2] regime needs its own window analysis (also open).

## 6. Epistemic state

- [PROVED, K3039, unchanged] Theorems A/B/B′, minTT lemma (s* ∈ (0,1/4)),
  D_n identity, tp-envelope lemma.
- [COMPUTED, this kit] A1/A2/A3 audit (n² coefficient to 6 digits);
  mismatch rays 6 INSIDE + exact sweep 35/35; precise-s* re-verification
  (minTT to the rf floor, Wdiag 1.555e-15 residual, verdicts 125/125);
  direct bigint Lemma B check 4/4; σ-extension 583/604 with the σ ≤ 1/4
  partition; Wdiag value formula 40/40 out-of-range.
- [HEURISTIC] Part E equidistribution arithmetic (expected counts), and
  the scan-bound extrapolations built on it.
- [CONJECTURE, new] σ-symmetric minTT lemma (σ ≤ 1/4). Not proved here.
- Negative results, recorded honestly: C₂ is not ray-testable
  (quantified); the naive minTT model does NOT extend to σ ∈ (1/4, 1/2].
- 11×11 note: the mismatch windows are an O(φ²)-scale refinement of the
  O(1) candidate-window prediction; they do not change the 11×11
  pruning structure (three exact windows suffice). 11×11 empty-board
  UNKNOWN unchanged, verdicts not consumed, adoption-pending scratch
  unchanged; the 11×11 battery itself is the long lane's business.

## 7. Reproduction

All scripts are pure Python 3 (no dependencies beyond the standard
library; bigints only). Data: the six published slim jsonl files from the
0421z kit (ktpi-diag-coset-general-rays-0421z-20261223) and the 0520z kit
(ktpi-odd-dip-exact-0520z-20261223), laid out as DATA_DIR/<kit>/outputs/
<file>. `ray_sweep_gen.py` is the 0421z kit's published script, copied
into scripts/ per the 0652z convention.

    python3 bprime_audit.py            -> outputs/bprime-audit.txt
    python3 mismatch_scan.py           -> outputs/mismatch-scan.txt
    python3 mismatch_sweep.py OUT      -> outputs/mismatch-sweeps-slim.jsonl
                                           (full integers -> slim via
                                            slim_jsonl.py; sha256 kept)
                                           + outputs/mismatch-verification.txt
    python3 tiny_s_recalc.py DATA_DIR OUT   -> outputs/tiny-s-recalc.txt
    python3 minTT_direct_verify.py DATA_DIR OUT -> outputs/minTT-direct-verify.txt
    python3 sigma_extension_check.py DATA_DIR OUT -> outputs/sigma-extension.txt
