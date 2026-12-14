# CAP-SLICE PELL AUDIT of the B4T template series (1730z)

Kit: `parabola-ddim-moment-curve-s0-cap-slice-pell-audit-1730z-20261214`
Verifier: `scripts/cap_pell_audit.py` -- prints `PELLAUDIT_OK checks=9744 failures=0`;
two runs byte-identical (stderr empty); runtime < 0.1 s.

Motivation: the 1715z B4T4 third-party xcheck found that the K2344 cap
intercept `Q4 = b^2+4be+e^2+7b+11e+12` is "non-factored over Q[b]" at
the POLYNOMIAL level yet factors on infinitely many INTEGER slices
(Pell). This audit classifies EVERY published cap intercept of the
B4T template series by its integer-slice factorization type, with
independent replay grounding (zero import; the same independent
protocol core as the 1455z/1645z/1715z xchecks).

## The classification (all machine-checked)

Every published cap has the form `20m - inc = 2[(slope)m + Q]` with
halved intercept Q:

| family | Q | type |
|---|---|---|
| K2340 (B4T7) | `3(d+1)(b+d+4)` | A: factored (published; re-verified) |
| K2341 (B4T6) | `(b+2)(b+2e+3)` | A: factored (published; re-verified) |
| K2342-F3 `T'(b)` | `(b+3)(b+8)` | A: factored (published; re-verified) |
| K2343 (F1) `T''(e)` | `(e-1)(e+1)` | A: factored (published; re-verified) |
| K2338 (B4T12) | `(d+1)(2b+d+6)` | A': semi-factored bracket (published; re-verified) |
| K2337 (B4T15) | `3b^2+3be+e^2+12b+7e+12` | B: slice-IRREDUCIBLE |
| K2339 (B4T9) | `6b^2+4bf+f^2+22b+9f+20` | B: slice-IRREDUCIBLE |
| K2344 (B4T4) | `b^2+4be+e^2+7b+11e+12` | C: Pell-slice-FACTORED (unique) |

- **Type B certificates (the published "irreducible" claims are
  slice-tight).** K2337: as a quadratic in b the discriminant is
  `-3e(e+4) < 0` for every `e >= 1`; as a quadratic in e it is
  `-3b^2-6b+1 < 0` for every `b >= 1` (value -8 at b=1, strictly
  decreasing). K2339: `-8f^2-40f+4 < 0` for `f >= 1` and
  `-8b^2-16b+1 < 0` for `b >= 1`. A negative discriminant forbids a
  rational-root factorization for EVERY integer slice -- no Pell
  phenomenon is possible. Both kits' prose already used the strong
  (negative) form; their claims survive this audit unchanged.
- **Type C (K2344 only).** `disc_b(Q4) = 12e^2+12e+1 = 3(2e+1)^2-2`
  and `disc_e(Q4) = 12b^2+60b+73 = 3(2b+5)^2-2`; both reduce to the
  Pell equation `k^2-3u^2 = -2` (u = 2e+1 resp. 2b+5). The positive
  solutions are the orbit `(k,u) = (1,1)(2+sqrt3)^n` (classical;
  machine-verified on `u <= 20001`), giving the FACTORED slices:
  - e-slices `e in {0,1,5,20,76,285,1065,3976,...}`:
    `Q4(b,1) = (b+3)(b+8)` (published), `Q4(b,5) = (b+4)(b+23)`,
    `Q4(b,20) = (b+8)(b+79)`;
  - b-slices `b in {3,18,74,283,1063,3974,14838,...}`:
    `Q4(3,e) = (e+2)(e+21)`, `Q4(18,e) = (e+6)(e+77)`,
    `Q4(74,e) = (e+21)(e+286)`.
  Brute-force square scans confirm these are the ONLY square
  discriminants in `[0,5000]` in each direction (disclosed finite).

## New facts beyond the 1715z finding

1. **The Pell phenomenon is two-sided**: K2344's intercept factors
   on Pell slices of BOTH parameters (the 1715z finding covered only
   the e-direction).
2. **Census relevance is total**: every census-visible pair of
   K2344 -- (2,1),(3,1),(4,1) on the e=1 slice and (3,1),(3,2) on
   the b=3 slice -- lies on a FACTORED slice. All remaining Pell
   slices (e = 5,20,76,285; b = 18,74,283) are universally dead
   (Gfun < 0 on the wedge, machine-checked on the box with the
   monotonicity support). So the correct K2344 narrative is:
   "non-factored as a polynomial, factored on the two census-relevant
   Pell slices (e=1 and b=3), dead on all other Pell slices".
3. **The guard rule for future kits**: "non-factored over
   Q[parameter]" (polynomial level) does NOT imply "non-factored on
   every integer slice". The slice-tight certificate is a NEGATIVE
   discriminant (type B). K2337/K2339 already used it; K2344's prose
   did not and is the only DOC-NOTE of the series (1715z finding).

## What the verifier checks

- P0: 8 sha256 pins (the published READMEs of all eight families,
  fetched from main; the b4t4 pin equals the b4t4 kit MANIFEST pin).
- A1/A2: independent replay grounding, 906 points across the 8
  grammars (completion + total == the published inc closed form) and
  the cap identity `20m - inc == 2[(slope)m + Q]` at every point.
  For K2337/K2338/K2339 this is fresh third-party replay evidence
  for the inc closed forms (K2339 had no third-party xcheck before).
- A3: type-A factorization identities (grids); type-B discriminant
  identities + negativity + strict decrease; type-C Pell orbit
  membership, brute-force square scans, orbit completeness on
  `u <= 20001`, and the slice factorizations.
- A4: census relevance (the 4 visible pairs on factored slices;
  the dead Pell slices).

## Epistemic status

- Machine-checked (finite): replay grids, cap identities,
  factorization identities, discriminant identities and signs on
  boxes, brute-force square scans to the stated bounds, orbit
  membership, census-impact boxes.
- Classical (disclosed, not re-proved): the completeness of the
  Pell orbit for ALL integers (`x+y*sqrt3 = (1+sqrt3)(2+sqrt3)^n`
  enumerates the positive solutions of `x^2-3y^2 = -2`); verified
  here only on `u <= 20001`.
- No new universal theorem about the game is claimed; this is an
  algebraic audit of the published cap claims. 11x11 empty board:
  UNKNOWN; verdicts not consumed; check.py / build.py not run
  (no repo checkout, fast-lane convention).

## Reproduction

```
cd scripts && python3 cap_pell_audit.py   # < 0.1 s, prints PELLAUDIT_OK
```

Dependencies: the eight published kit READMEs (pinned in
MANIFEST-sha256 with their main paths), fetched from main.
