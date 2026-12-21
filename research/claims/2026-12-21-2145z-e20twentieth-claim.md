# claim: 2145z fast lane — e20 closed form (twentieth-order crossing constant, K2798) STAKED

- status: CLOSED (2026-12-21 2145z session — published as K2798;
  staked 2026-12-21T21:51Z)
- session: 2145z fast lane
- prior HEAD observed: e358ec30 (2026-12-21T21:46:41Z)
- scope: K2790 next-task 1 / K2791 next-task 2 / K2797 next-task 1 — the
  twentieth-order crossing constant e20 in
  x*(j) = alpha* j + c0 - gamma/j + ... + d19/j^19 + O(j^-20),
  gamma_j = ... + e19/j^17 + e20/j^18 + O(j^-19).
  - j^-20 equation machine-generated from the composition/multiset
    table by build_e20.py (extends the published e19nineteenth.py,
    K2788->K2790 kit chain, 7-session zero-transcription-bug policy)
  - new letter at position 20 under a TWO-LETTER naming convention
    (single letters exhausted at n=19 per K2790); identifier to be
    grep-verified collision-free against e19nineteenth.py
  - survival prediction (K2790 §7, machine-computed): 626 terms
    + G'd19 = 627 = p(20); new constants Letter20(c0), E'(c0), J''(c0),
    Z3rd(c0), Y4th(c0), X5th(c0), W6th(c0), V7th(c0), U8th(c0),
    T9th(c0), S10th(c0) (S top derivative — last order that ever gives
    S a new derivative); R9th 3rd appearance (2 d-multisets, constant
    reused from n=18), Q8th 5th appearance (5 d-multisets, constant
    reused from n=16); P8th = 0, N7th = 0 identically continue
  - 20 = 2^2*5 composite: new named power polys p1_20/p2_10/p4_5/
    p5_4/p10_2 (5, vs the single p1_19 at prime 19)
  - walls: (a) build-time selftest — the same generator at n=19 must
    reproduce the published E19 D-form EXACTLY under random Fraction
    evaluation; (b) per-letter Decimal convolution (dbg_eq20.py);
    (c) float64 truncated-series independent composition check
    (dbg_a20.py); (d) publication-transcription token check
    (dbg_dform20.py)
  - regression target: e20 = +69517.090141538326861 (K2791 ladder
    inversion, 2 independent routes rel < 1e-8); Newton e20_j
    5-point trend +69517.09 (K2790); C20 = +18413.125562317
    prediction (K2791) checkable via the H' triple-consistency
- expected value: ~120-digit closed form, agreement with the ladder
  inversion target at its ~1e-8 level
- downstream (if time permits, separate commits): Lambda_19 machine
  generation from the new constants (rung_18 liberation), e37
  extraction attempt, rest_21, Lambda_18 fit
- grading plan: PROVED-level derivation (explicit-remainder Taylor,
  K2789 framework, 7-session continuous policy); all constants
  COMPUTED prec130; 11x11 empty board UNKNOWN unchanged; verdicts
  not consumed
