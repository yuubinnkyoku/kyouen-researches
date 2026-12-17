# Exact smoothness test for cubic surfaces over small finite fields

Deliverable: [`exact_smooth.py`](exact_smooth.py) (single file, pure standard library — no numpy, no sympy
required; runs under `uv run --locked python`). Reproduce with

```
python exact_smooth.py            # 50 known-answer cases + full validation, writes output/exact_smooth_report.json
python exact_smooth.py --quick    # known-answer cases only
```

## Verdict: CONFIRMED

The test agrees with the brute-force point scan on every case in which the scan is
exhaustive, and on the three cases where the scan is **not** exhaustive the deeper
analysis decides in favour of the test (explicit singular points over **F_243**).

| run | cases | agree | disagree | resolved for the test | unresolved | test says smooth / singular | mean test | mean scan |
|---|---|---|---|---|---|---|---|---|
| known answers | 50 | 50 | 0 | — | 0 | — | — | — |
| F_2, scan levels 1–4 | 40 | 40 | 0 | — | 0 | 11 / 29 | 5.8 ms | 4.8 ms |
| F_3, scan levels 1–3 (+F_81 on disagreements) | 40 | 37 | 3 | **3** | 0 | 0 / 40 | 35.7 ms | 6.1 ms |
| F_5, scan levels 1–2 | 20 | 20 | 0 | — | 0 | 17 / 3 | 45.8 ms | 67.1 ms |
| F_5, scan levels 1–3 (2 forms) | 2 | 2 | 0 | — | 0 | 1 / 1 | — | 1 ms / 8.5 s |
| structured cubics (F_2, F_3) | 12 | 12 | 0 | — | 0 | 3 / 9 | <1 ms | — |

Engine cross-checks (Buchberger/lex, Buchberger/grevlex, degree-bounded linear algebra, and sympy's
Gröbner bases on every tenth case): **0 disagreements**. Every chart verdict is reproducible by three
independent algorithms.

First singular level of the scan (shows the multi-level scan is genuinely needed):

* F_2: level 1 × 24, level 2 × 4, **level 4 × 1** (an F_2-only scan would miss 5 of 29 singular cubics)
* F_3: level 1 × 34, level 2 × 3, level 3 × 0
* F_5: level 1 × 3

## What the test does

X = {F = 0} is smooth iff ∂F/∂x, ∂F/∂y, ∂F/∂z, ∂F/∂w have no common zero in PG(3) over the closure.
The four partials are homogeneous, so the affine ideal in four variables is **never** the unit ideal —
the origin sees to that. The test is therefore per affine chart: for i = 0..3 dehomogenise every partial
at x_i = 1 (drop that exponent, keep every term) and ask whether the resulting ideal in three variables
is the whole ring. Smooth iff all four chart ideals are the unit ideal.

Unit-ideal decision, two independent engines:

* `buchberger` — Buchberger with the product criterion and the normal strategy in lex order (also grevlex);
  the ideal is the whole ring iff a nonzero constant appears in the basis. Complete in both directions.
* `linear` — 1 ∈ I iff 1 lies in the F_p-span of {m·Q_i : deg m ≤ N−2}; one membership question in linear
  algebra. A hit is a certificate; the converse uses Kollár's bound 2^min(4,3) = 8. Verdicts were stable
  for N = 5, 6, 8, 10 in every case tested.

Neither engine scans points. Cost is milliseconds per surface: 5.8 ms over F_2, 35.7 ms over F_3,
45.8 ms over F_5 (mean, one call = four chart ideals), worst case 170 ms.

## The three F_3 disagreements — the scan was wrong, not the test

All three are the same pattern: the test says **singular**, a scan of PG(3, F_3^r) for r ≤ 3 (and the
r = 4 / F_81 check) finds **nothing**.

| # | form (monomials → coefficients, over F_3) | test | scan r ≤ 3 | scan r ≤ 4 | verdict |
|---|---|---|---|---|---|
| 19 | w³+z w²+ y z w+ y²w+2y²z+2xw²+2x z w+2x z²+x y w+2x y z+x y²+2x²z+2x³ | singular | smooth | smooth | **test right** |
| 21 | w³+2z w²+ z³+2y z w+2y²w+y³+2xw²+x z w+2x z²+x y w+x y z+x y²+2x²w+x²z+x²y+2x³ | singular | smooth | smooth | **test right** |
| 24 | 2w³+z²w+z³+ y w²+2y z w+2y z²+ y²w+y³+2x z w+2x z²+x y w+2x y²+x²w+x²y | singular | smooth | smooth | **test right** |

Resolution. The chart ideal is 0-dimensional, so its lex Gröbner basis contains an elimination polynomial
whose roots are the last coordinate of every singular point of that chart:

* #19: every chart has elimination polynomial **w⁵ − w² + w + 1**, irreducible of degree 5 over F_3.
  Explicit certificate: with `y = w⁴−w³−w²−w−1`, `z = w³−w²+w−1` and `w⁵ = w²−w−1`, all four partials
  reduce to 0 modulo that quintic — an exact symbolic computation, no numerics. In the other charts the
  elimination quintics are `w⁵−w³+w²−w−1`, `w⁵+w⁴−w³−w²−1`, `z⁵+z³+z²−z−1`, all irreducible.
* #21, #24: each chart again has an irreducible quintic factor; an F_243 scan of the four chart systems
  finds explicit common zeros, and evaluating the four *four-variable* partials at them gives `[0,0,0,0]`
  for all eight points, e.g. `(1, 241, 213, 35)`, `(88, 1, 91, 37)`, `(11, 42, 1, 12)`, `(141, 148, 45, 1)`
  for #21. These witnesses are embedded in `exact_smooth.py` (`DEGREE5_WITNESSES`) and re-verified by the
  self-test on every run: `verified_singular_point(form, 3, 5, pt)`.

So the singular points of these cubics have **residue degree 5** and live over F_243. That also settles
the disagreement: a scan of levels 1–4 cannot see them, while three independent Gröbner engines and
sympy agree that each chart ideal is not the unit ideal, and the F_243 witnesses prove the surface is
singular.

## Correction to the stated oracle bound (important)

The claim "the singular locus is a rational line or at most four points with orbit degrees summing to at
most four, so scanning F_q, F_{q²}, F_{q³}, F_{q⁴} is exhaustive" is **false**. Cubics over F_3 exist
whose singular points all have degree 5 (three explicit examples above, verified). A four-level scan is
therefore a *heuristic* oracle, not an exhaustive one. `exact_smooth.py` documents this and resolves
disagreements by the chart ideals' elimination degrees (`scan_cannot_see`, `singular_degree_profile`),
never by assuming the scan is right.

## Known-answer cases (50, all pass)

Ideal level: `{x,y}` not unit; `{x,x−1}` unit over F_3; `x²+x+1` not unit over F_2 (roots in F_4);
`(x²+x+1, x)` unit; `x²−2` not unit over F_3 (roots in F_9, none in F_3); `x+1` not unit (a constant
*term* is not a constant); `(x²+1, x−1)` unit; `{x−y, x+y, z−1}` **not** unit (it has the common zero
(0,0,1) — the easy trap); `(x−2,y−3,z−4)` not unit over F_5; `{x+y, x+y+1}` unit over F_2;
`(x²+x+1, y−x)` not unit.

Surface level: Fermat cubic smooth over F_2 and F_5, **singular** over F_3 (in characteristic 3 it is
(x+y+z+w)³, all four partials vanish identically); cones over plane cubics singular; xyz and x²y
singular; plane × quadric singular; x²z+y²z+w³ singular at (0:0:0:1); the naive four-variable ideal of
the partials is never the unit ideal (which is exactly why the chart step is needed).

Oracle level: |PG(3, F_{q^r})| = 1+N+N²+N³ for nine fields; F_4 has no zero divisors; the oracle finds
the cone point and finds nothing on the Fermat cubic over F_5; the three degree-5 witnesses verify and
levels 1–4 find nothing on them.

## Caveats

* F_5 was scanned at levels 1–2 for all 20 forms (level 3 for two forms: 1,968,876 points, 8.5 s each).
  By the corrected theory a level-5 singular point could still hide, so the F_5 evidence is "no
  disagreement found", not a proof of exhaustiveness.
* Random cubics over F_3 are almost always singular (40/40 here). This is real and was confirmed
  independently with sympy's own arithmetic: 11 of 12 random cubics over F_3 have a *rational* singular
  point, 0 of 12 over F_5, and the scan agreed 12/12 at both primes. It is a characteristic-3 phenomenon
  (Euler's relation Σ x_i ∂_i F = 3F = 0 makes the four partials linearly dependent), and it is why the
  F_3 column has no smooth cases.
* The scan is a validation device only; nothing in `is_smooth` scans points.

## Timing summary (per call = one surface, four chart ideals)

| field | mean | worst observed | oracle cost per form |
|---|---|---|---|
| F_2 | 5.8 ms | 14 ms | 4.8 ms (5,054 points, levels 1–4) |
| F_3 | 35.7 ms | 78 ms | 6.1 ms typical, 0.1–1 s when the scan is exhaustive |
| F_5 | 45.8 ms | 66 ms | 67 ms (levels 1–2), 8.5 s (levels 1–3) |

Raw evidence: [`output/exact_smooth_report.json`](output/exact_smooth_report.json) (every form, verdict,
match flag, per-chart elimination degrees, timings).
