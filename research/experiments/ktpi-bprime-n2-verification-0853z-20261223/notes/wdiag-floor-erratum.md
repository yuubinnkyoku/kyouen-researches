# Erratum: the Wdiag 1.555e-15 residual is the rf floor, not a closed-form
# remainder — Theorem A value formula confirmed to the published floats' own
# quantization floor

Session 0853z part 3, 2026-12-23. Fast lane. This note corrects one
interpretation published in this kit's part 1 (bprime-n2-analysis.md §4 P1′
and the session log/K3041 wording). The numbers published there are
unchanged; the interpretation "genuine closed-form remainder of Theorem A
(higher-order window structure)" is wrong and is retracted. Verification:
`scripts/wdiag_floor_check.py` → `outputs/wdiag-floor-check.txt`
[COMPUTED, 604/604]. Nothing here touches verdicts or the 11×11 search
state.

## 1. The corrected claim

Published (part 1, P1′):

> max rel dev ... 1.555e-15 (precise s*). This residual is ABOVE the rf
> floor for its ratio and is a genuine closed-form remainder of the
> Theorem A value formula (higher-order window structure).

Correction: the published floats are produced by the sweep's quantizer
rf(a,b) = (a<<64)//b / 2^64, whose relative error is up to 2⁻⁶⁴/(a/b)
(this is exactly the P4 mechanism that part 1 itself established for
minTT). For Wdiag the ratio a/b = Wdiag/N^k = 2 sin(φ) sin(π/4+2φμ) is
**small** on the max-deviation records: the six t=64902 records
(k = 203896..203906) carry ratio 2.179e-5, so their rf floor is
2⁻⁶⁴/2.179e-5 = **2.488e-15 > 1.555e-15**. The residual is BELOW its own
floor. Part 1 applied the floor analysis to minTT only and then judged
Wdiag against the wrong (minTT-scale) floor; the "ABOVE the floor" claim
was never checked numerically for Wdiag.

## 2. Verification [COMPUTED]

`wdiag_floor_check.py` recomputes the Theorem A model
Wdiag/m = 2 sin(φ) sin(π/4 + 2φμ) with precise 60-digit s* (fixed point,
same helpers as tiny_s_recalc.py) on all 604 records and tests:

- **T1 bound test** dev ≤ 2.3e-16 + 2⁻⁶⁴/ratio:
  in-range 564: **0 exceedances**; out-of-range 40: **0**; all 604: **0**.
- **T2 sharp test** max (dev − 2.3e-16)·ratio = 2.887e-20 ≤ 2⁻⁶⁴ = 5.421e-20
  (in-range; the minTT analogue in part 1 P4 gave 5.06e-20).
- **T3 sign test** floor quantization underestimates, so recorded ≤ model
  up to float noise: 0 violations on 604. On the twelve tscan-big
  residual carriers the offset (model − recorded)/2⁻⁶⁴ is **exactly
  +0.6250** (t=64902, six records) and **+0.3750** (t=31687, six records)
  — pure floor truncation, one dyadic fraction of a 2⁻⁶⁴ unit.
- **T4 window-type pinning** the four coset window values
  W_β = 2 sin(φ) sin(π/4 + 2φμ_β) differ pairwise; the best-to-second-best
  relative gap is ≥ 1.364e-8 over the in-range corpus. A winner window of
  the wrong type would deviate by ≥ 1.4e-8, seven orders above the
  1.555e-15 residual, so the residual cannot be a window-identity effect.

The twelve residual carriers are exactly the twelve small-ratio tscan-big
records (t=64902: dev 1.555e-15, floor 2.488e-15; t=31687: dev 4.555e-16,
floor 1.215e-15); every other record sits at ≤ ~2 ulp float rounding.

## 3. Epistemic state after this erratum

- **Theorem A value formula (K3039)**: now confirmed to the published
  floats' own rf quantization floor on **604/604** records (564 in-range
  to the floor; 40 out-of-range at float level, max dev 1.732e-16,
  reconfirmed here with precise s*). Same status as minTT/Lemma B after
  part 1 P4. **No higher-order window structure exists at the 1e-15
  level**; the search for one (resume item (a)) is closed with a negative
  answer.
- Part 1's P1′ numbers (2.177e-15 recorded-s, 1.555e-15 precise-s*) remain
  correct as measured deviations; only the "above the floor / genuine
  remainder" reading is retracted. The 0652z 2.177e-15 reading carries the
  same mechanism.
- K3041's wording "Wdiag 2.177e-15 → 1.555e-15 は rf floor 以上の本物の
  閉形式残差" is superseded by this note (K3043). K3039/K3041/K3042
  propositions and all other part 1/2 results are unchanged.
- 11×11 empty-board UNKNOWN unchanged; verdicts not consumed;
  adoption-pending scratch unchanged.

## 4. Lesson (recorded for future sessions)

The rf floor 2⁻⁶⁴/(a/b) must be evaluated at the record's OWN ratio before
calling any residual "genuine". Small-ratio quantities (Wdiag ~ 2 sin(φ)
on large-t rays; minTT on tiny-s* rays) have floors 5-8 orders above
2⁻⁶⁴. A residual that improves only slightly when the input precision
improves (2.177e-15 → 1.555e-15) is a floor signature, not a model defect:
the floor does not move when s* precision does.
