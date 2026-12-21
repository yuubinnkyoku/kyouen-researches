# pq-switch-tip-1045z-20261219

PQ band edge conditions in half-angle coordinates (p, q): exact
algebraization, the three band-edge switch points, the band tip, and an
erratum of the published tip value.

Session: 2026-12-19 fast lane 1045z.
Claim: `research/claims/2026-12-19-1045z-pq-switch-tip-claim.md`.
Base: K2662 / kit `pq-param-0930z-20261219` (model, spanmin, first two edge
conditions E1/E2 and the s1 quartic).

## What is new here

1. **Erratum (the headline).** The published band tip s1 = 0.838920650
   (K2662, from the M=120 grid + bisection) is a grid-detection artifact,
   not the band end. Failures exist at every tested s1 in
   [0.8390, 0.8392867], all above 0.838920650. The true band end is
   s1* = 0.839286755214161..., the unique real root of
   **s1^3 + 2 s1^2 - 2 = 0**. The published value is exactly replicated by
   re-running the published detection procedure (Part 6 of the log).

2. **Two new band edge conditions** beyond E1/E2, completing the picture:
   - E4: 2 x4 = h2 + h3 (low edge for sigma3 < s1 < s1*), and
   - B: 2 x2 = h4 + h3 (the "killer" high edge for sigma2 < s1 < s1*,
     already known numerically as the unidentified 0.82-slice high edge).
   Together with E3 (2 x2 = x3, high edge for sigma1 < s1 < sigma2) these
   close the band structure.

3. **Universal quadratic lemma.** Every edge/degeneration condition
   except E2 reduces in (p, q) to the "root-pair-reciprocal quadratic"
   a(p)(q^2 - 1) + b(p) q = 0. For two such forms F, G with
   det = a_F b_G - b_F a_G:
   - Res_q(F, G) = -(det)^2,
   - a_G F - a_F G = -det q,
   - b_G F - b_F G = det (q^2 - 1).
   All 15 pairs among {E1, E3, E4, B, T1, T2} verified in exact integer
   arithmetic. Proportionality det = 0 is the exact switch locus.

4. **Exact switch points** (Sturm-certified unique root in (0,1); all
   values verified by two independent routes where possible):
   | point | locus | p | s1 |
   |---|---|---|---|
   | sigma1 (E2 -> E3) | 5p^4 + 18p^2 - 3 = 0 | 0.399489416914319 | 0.689017322998188 |
   | sigma2 (E3 -> B) | 3p^4 + 2p^3 - 2p^2 + 2p - 1 = 0 | 0.520072913415584 | 0.818705714785426 |
   | sigma3 (E1 -> E4) | 4p^3 - 5p^2 - 4p + 3 = 0 | 0.542010238147186 | 0.837873968787400 |
   | tip (T1 & T2 = E4 & B) | p^3 + p^2 + p - 1 = 0 | 0.543689012692076 | 0.839286755214161 |

   The published quartic 25t^4 - 6t^2 - 15 (t = tan a) is exactly
   (5u^2 + 18u - 3)(-3u^2 + 18u + 5) with u = p^2 after clearing (1-p^2)^4;
   the second factor has no root in the canonical range, so sigma1 agrees
   with the published value.

5. **Tip algebraization, two independent routes.**
   - det(T1, T2) = 2(p^3 + p^2 + p - 1): the degeneration line a = 2b
     meets the merged K-tie at p*.
   - det(E4, B) = 2(p - 2)(p^3 + p^2 + p - 1): the low-edge E4 branch and
     the high-edge B branch cross exactly at the same p*.
   At (p*, q*): T1 = T2 = E4 = B = 0. In s1 coordinates the tip is the
   unique real root of s1^3 + 2 s1^2 - 2 = 0 (resultant, exact). The tip
   s2-coordinate satisfies s2* = 0.477656250512816 with z = s2*^2 a root
   of 4z^3 - 8z^2 + 6z - 1 (resultant = 4096 (4z^3-8z^2+6z-1)^2, exact).

6. **Band structure** (numeric verification, regime map in the log):
   low edge E1 (s1 < sigma3) -> E4 (sigma3 < s1 < s1*); high edge
   E2 (s1 < sigma1) -> E3 (sigma1 < s1 < sigma2) -> B (sigma2 < s1 < s1*).
   E4 and B are both the rung-3 column subset K = rungs [1,2,3,3,4].
   All 8 published pqedge.log slices are reproduced by the new curve
   formulas (including the previously unidentified 0.82 high edge = B).

7. **Tip convention subtlety.** The tip lies on the degeneration line
   (rung2 = rung4). Under the 18-point multiset convention the tip point
   realizes the merged K-tie and IS a failure; under the deduplicated
   point-set convention the K witness collapses (16 points) and the tip
   point is NOT a failure: the band is then open at the top and s1* is its
   supremum. In both conventions the band is empty for every tested
   s1 > s1*. The earlier probe value "gap 4.4e-16 at the tip" was the
   multiset convention.

## Epistemic status

- **Exact (machine-checked integer/resultant arithmetic):** the seven
  condition polynomials and their cleared geometric equations; the
  universal lemma (15 pairs); all det polynomials; the det(E4,B)
  factorization; the sigma1 substitution identity and octic
  factorization; the s1-space resultants (tip cubic s1^3+2s1^2-2); the
  s2* z-cubic; T1 = T2 = E4 = B = 0 at (p*, q*) as polynomial identities.
- **Sturm-certified:** each switch polynomial has exactly one root in
  (0,1); order sigma1 < sigma2 < sigma3 < s1*.
- **Numeric (float model, deterministic):** the regime map (which curve
  is the active band boundary at 13 sample s1 values); curve coincidences
  at the switches (diff ~1e-16); band = [s2_E4, s2_B] between the K
  branches with pinch-off at s1* (bracketed to 1e-9); no failures above
  the tip on dense grids for s1 in {0.8394 ... 0.95}; the M=120 erratum
  replication. NOT proved universally: that no other competitor subset
  matters anywhere (that is the root-proving lane's job); the regime map
  is a verified-at-samples structure, not a theorem.

## Files

- `scripts/pqswitch.py` - self-contained (Python 3 stdlib only), all of
  the above; prints and writes the log; exit 0 iff all checks pass.
- `outputs/pqswitch.log` - full output (byte-identical across runs;
  deterministic grids/seeds, no randomness beyond a fixed-seed self-test).
- `proof.md` - derivations: the lemma with proof, each condition's
  cleared equation -> (a, b) form, switch/tip derivations, the erratum
  mechanism, and the convention subtlety.

## Reproducing

    python3 scripts/pqswitch.py        # ~40 s, prints and writes the log

Per AGENTS.md: this kit was produced without a repo checkout; run
commands are disclosed here as the convention requires. The script is
self-contained and needs only the Python 3 standard library.
