# Theorem U1/U2: cap-filter unification of Theorems Q, Q' and Q20 (d=2m)

Kit date: 2026-12-13 22:12Z session (fast lane, s0 parabola moment curve).
Unifies K2284 (Theorem Q: cap 14m-70 -> S41, m >= 22; Q': cap 14m-14 ->
S54, m >= 50) with K2288 (Theorem Q20: cap 20m -> S20, m >= 111) into
ONE statement, and generalizes it to EVERY cap.

## Setting

Same register as both kits: d = 2m, W = candidate(2m, m) (K2284 absolute
coords [A..B] = [-2m..2m], hole at H = -m; the q20 kit's relative coords
are absolute + 2m, so an affine form (alpha, beta) translates to
(alpha + 2, beta)). Unit exchange = block bottom x -> x-1 paired with
block top y -> y+1 (sum-preserving); inc is a state function (each step
adds 2(y-x)+2 = the exact norm difference, so cumulative inc along any
path telescopes to inc(X)); states kept while the cumulative inc <= cap.

## Theorem U2 (cap filter, general) — PROVED for all m >= 111

For every integer m >= 111 and every cap 0 <= C <= 20m:

    reachable(m, C) == S20(m) ∩ {inc <= C}

Proof:
- (subset) inc telescopes along any path, so X ∈ reachable(m, C)
  implies inc(X) <= C; and reachable(m, C) ⊆ reachable(m, 20m) =
  S20(m) by Theorem Q20 (proved, m >= 111).
- (superset) the canonical parent chains of the 207 S20 patterns
  (q20 kit, proved valid step-by-step for m >= m_big = 111; re-run
  here as G0: 207/207, 0 fails) have step increments that are affine
  forms; G1 checks every one of the 1,409 step forms is >= 0 for all
  m >= 111 (value at 111 >= 0, and lead >= 0 or root <= 111; min step
  inc at 111 = 186, no decreasing-below-zero step exists). Hence the
  cumulative inc along a canonical chain is non-decreasing and every
  prefix is <= the final inc = inc(X) (telescoping re-verified as
  forms in G2: the step forms sum exactly to the pattern's (c, d)).
  So X is reachable at cap C whenever inc(X) <= C.

## Corollary U1 (explicit identifications) — PROVED for all m >= 111

    S41(m) == S20(m) ∩ {inc <= 14m - 70}     (Theorem Q facet)
    S54(m) == S20(m) ∩ {inc <= 14m - 14}     (Theorem Q' facet)

via U2 + Theorem Q (m >= 22) + Theorem Q' (m >= 50). The script also
verifies this independently:
- C1: set equality at the two consecutive points m = 111, 112
  (41/41 and 54/54 states);
- C2: an explicit bijection of patterns (per-pair two-point agreement
  + boundary-form crossing bound M* <= 18 <= 111, the affine
  set-identity argument: constant form order + agreement at two
  points => identical boundary forms => agreement for all m >= M*).
  The full pair dictionaries are in output/capfilter_unification.json
  (e.g. I(a=0,c=1) <-> P001, G(2,1,1) <-> P037, RP1 <-> P003,
  H(1;3) <-> P045, D(i=1,j=m-7) <-> P085);
- C3: the filtered member set is constant for m >= 111 (exact
  entry/drop thresholds computed from the affine comparison
  (c-14)m + (d+70) <= 0 resp. (c-14)m + (d+14) <= 0; all flips
  below 111; per-pattern validity order bound M_v <= 111);
- C5: value spectra — the 40 moved S41 patterns carry exactly 34
  distinct inc forms (K2284 §3: mu_2..mu_35 for m >= 45) and the 13
  S54 extras carry exactly the published 13 forms 14m-60, 14m-56,
  14m-54, 14m-48, 14m-44, 14m-42, 14m-40, 14m-36, 14m-30, 14m-28,
  14m-24, 14m-16, 14m-14 (47 distinct for S54);
- C4: direct BFS corroboration at m in {111, 112, 150} for both
  caps (41/54 states, equal to the filtered S20);
- C6: set equality at m in {200, 500, 1000};
- G3: BFS at EVERY distinct inc value of the m = 111 spectrum
  (159 caps) equals the filtered S20 at that cap, plus spot checks
  at 112 and 150.

## Further corollaries

- EVERY cap c*m + d <= 20m has the closed form
  reachable(m, c*m+d) = S20(m) ∩ {inc <= c*m+d} for m >= 111.
  E.g. cap 16m: |S20(m) ∩ {inc <= 16m}| gives the closed form in
  the m >= 111 regime — the m >= 111 part of K2284's stated next
  task ("cap 16m J/K families") closes without a new critical-value
  run. The TIGHT threshold below 111 stays open per cap.
- The mu-spectra of all caps <= 20m are value filters of the 159 S20
  forms (the cap never changes the state family for m >= 111, only
  the value cut).
- Structural: there is no "cap shadowing from above" for m >= 111 —
  every low-inc S20 state is reachable at its own inc (monotone
  canonical chains). Contrast with the 2150z lane's shadowing lesson
  (cap-FIT of high-c witnesses != reachability): at the state level,
  for m >= 111 the cap acts as a pure value filter.

## Reproduction

Inputs (pinned, NOT republished): q20-patterns.json — sha256
1900c3ea318ee35998e1620e86870333ff06d9b25235aeea96eb3acb5a4fe58f
(== q20 2035z kit output/q20-patterns.json). Fetch it, copy to the
working directory as q20_patterns.json (q20_theorem.load() opens the
underscore name), then run `python3 capfilter_verify.py` twice and
diff the logs (byte-identical: run1 == run2, sha256 20c4923f...).

Dependencies: q20_theorem.py / q20_extract.py are byte-identical to
the q20 2035z kit scripts; s41_patterns.py / s0_minnorm_theorem.py /
d2m_deep_census.py / d2m_deep_model.py are byte-identical to the
theorem-q 1915z kit scripts (s41_patterns imports the last two at
module level; they are unused by the checks but required for import).
Theorem Q' extra 13 patterns are transcribed verbatim from
theorem_q_verify.py lines 33-52 of the 1915z kit (the transcription
is validated by C1/C2 set equality and C5 form equality against the
published value list).

## Epistemic status and limits

- Theorem U2: proved for m >= 111 (uses proved Q20 machinery + the
  machine checks G0-G3; all affine comparisons exact, Fraction
  arithmetic).
- Corollary U1: proved for m >= 111 (uses proved Q, Q', Q20).
- Below m = 111 the picture has per-cap sporadic/boundary states
  (K2284 §4, K2288 §3a-3b) — U2 does not claim anything there.
- 11x11 empty board remains UNKNOWN; this kit does not touch
  verdicts, the n11 lane, or generated regions; check.py/build.py
  not run (no repo checkout, fast-lane convention); user's computer
  unreachable (scheduled task).
