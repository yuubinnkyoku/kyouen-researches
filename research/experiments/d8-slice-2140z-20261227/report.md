# D8-SLICE LAW kit (fast lane 2026-12-27, 2140z)

## What this kit claims

**D8-SLICE LAW (conjecture, this work).** For the kappa=1 residual game H(pi; X; rho),
the D8 slice is the point set H(s+k; X; s-8), s=sum(X), k>=1. Write sigma=s%2
(base=sigma, flip=1-sigma, k0=(sigma==0?1:2)). The law `d8claim(s, X, k)`
(claims_d8.js) reproduces the engine value on the full verified envelope:

- in-sample census: s=1..18, k=1..30, all 1,596 families — 47,880 points
- OOS: s=19..23, k=1..24 (4,166 families) — 99,984 points; s=24, k=1..20
  (1,575 families) — 31,500 points
- **total 179,364 unique points, bad=0** (check_d8.js; note: the working census
  file held 417,028 lines because concatenated extraction runs duplicated points
  with consistent values — the unique-point count is 179,364)

Law structure (honest split):
- **structural rules** (windows/arithmetic thresholds, believed to generalize):
  all-ones defects; [m] staircase k!≡σ k<=m-9→flip; unified mu>=5 window
  T=u-4/u-5 with terminal-2; unified one-3 window B=u-4/u-5 (k≡σ side);
  [m,1] staircase d=8 (k≡σ k<=m-7→flip); [m,1,1] (k!≡σ k<=m-5→flip);
  [m,1^3]/[m,1^4] analogues; [a,2^j]/[a,b,2^j]/[..,c,2^j] Lp windows;
  [R,2,1]/[R,3,1]/[R,1^r] windows with terminal-2; k0→2 rules for
  [R,3^j,2^n2] families; sigma=0 k1→2 mixed rule (r>=5); [3,1^r] k1→0.
- **census-fit tables** (exact per-(shape,s) entries, NO generalization claimed):
  [3^j] j=3..8, [3^j,2^n2] j,n2 tables, [2^j] j>=4, [2^j,1^r] r-regime tables,
  [4^f,2^n2], [4^f,3^j,2^n2], [a,3^j] a<=9 17-rule block, [a,b,3^j],
  [a,b,c,3^j], [R,3^j,...,1^r] exact entries, and isolated quirks
  ([4,4,4,3] k6,8→2; [6,4,3^3,3]@22 k1 only; [5,4,4,3^3]@22 k1 only;
  [5,5,3^4]@20 k1 only; [4,4,4,4,3,3] k1; [5,4,4,4,3,3] k2; [4,3,3,2,2] k0;
  a=5 regime specials; [5,5,2,2]/[5,3,2,2]/[5,4,2,2] entries; [4,3,2] k1→0;
  [4,3,2,2] {2,4}; [4,2,2,1] k2; [4,4,1] k1→0; [4,4,4,1] k4,6→2; etc.).
  Every table row is an engine-exact entry inside the envelope; rows marked
  "clean" are base inside the envelope only.

## Verification battery (verify_d8.js, deterministic, fail-closed, per-phase child processes)

Engine pin: engine.js sha256 865b2f71... (K3513 blob, same as d1..d7 kits).
claims_d6.js (K3563 blob dce94add...) and claims_d7.js (K3573 blob e43eee7e...)
are the published kit blobs; d5claim is the published K3557 statement
implementation (taken from the K3573 kit verifier).

- **X0** H vs Hraw at D8 points s=1..9 k=1..12 + off0-d9 points: 1,248 ok.
- **V0a** law vs engine, in-sample s=1..18 k=1..30: 47,880 pts, bad=0.
- **V0x1/2/3** OOS s=19..21 / 22..23 (k<=24) / 24 (k<=20): 45,816 + 54,168 +
  31,500 pts, bad=0.
- **V2 D8-REDUCTION identity** (engine child values), s=1..14 k=1..16:
  d8 = mex{ H(s-1+k,Y,s-8) (D7 points of children), H(s-1+k,X∖1,s-7) (D6 point,
  if has-one), 1⊕H(s+k-1,X,s-9) (d9-offset, s>=9) } — 8,112 steps, bad=0.
  The D8 slice closes over the D7/D6 child slices plus the d9-offset C-term.
- **V3 D7-IMPLICATION (claim-only step rewrite)**, s=1..14 k=1..16: the published
  D7 law is rebuilt exactly from claims {D6, D5, D8, OFF0-D8} only
  (no engine values): 8,112 steps, 0 mismatches vs the D7 claim AND vs engine.
  The D8 law plus the published lower-slice laws jointly imply the D7 law on
  this range.
- **V4 D8 obstruction refinement**, s=1..14 k=1..16: the D8 claim rebuilt from
  {D7, D6 claims} + ENGINE d9 values matches the D8 claim and the engine:
  8,112 steps, 0/0 mismatches. The D8 law is exactly the obstruction refinement
  of the published D7/D6 laws (its A/B children are D7/D6 slice points, its
  C-child is the d9-offset point).
- **V5 [m,1] staircase** d=1..12 vs engine (m=2..14, k=1..16) + d8claim
  consistency at d=8: 2,704 ok. **d=12 is beyond the d7 kit's verified d<=11**
  — the published staircase formula holds at d=12 (m=12..14).
- **V6 TAMPER** 8 perturbations of the law, all detected (det>0) on s=1..14
  k=1..12: flip-base 5638; drop all-ones defect 19; drop [m] staircase 9;
  [m] threshold m-10 5; drop [m,1] staircase 12; drop [3,1^r] rule 7;
  drop r0 [a,3^j] block 1; drop r4 [4^f,3^j,1^4] rule 2.
- **Total: 223,884 checks, bad=0** (audit in output/audit.json).

## OOS degradation probes (beyond the census — reported as results, not failures)

The law's claimed envelope ends at s=24. Probes further out (k=1..8, all
families, engine-direct):

- **s=25: 12/15,664 failures (0.077%)** — [11,5,3^3] k4, [10,6,3^3] k4,
  [8,7,7,2,1] k4, [7,7,7,3,1] k4, [7,7,7,2,2] k4/k6, [7,6,6,3,3] k6,
  [6,5,5,5,3,1] k2, [5,5,5,3^3,1^4] k2, [4^4,3^3] k2, [4,3^7] k4, [3^7,2,2] k2.
- **s=26: 5/19,488 failures (0.026%)** — [8,7,7,2,2] k5, [4^2,3^6] k3,
  [3^8,2] k1, [3^8,1,1] k1, [3^6,2^4] k1.
- Comparison probes of the PUBLISHED laws at the same sizes: D7 law at s=25:
  1/15,664 ([3^7,2,2] k3); D6 law at s=25: 1/15,664 ([3^7,2,2] k4);
  D6 and D7 at s=26: 0/19,488 each.
- **Cross-law finding: [3^7,2,2]@25 deviates from all three census-fit laws at
  consecutive offsets (D6 k=4, D7 k=3, D8 k=2).** This connects to the
  parallel-lane K3575 falsification of the K3573 [3^j,2^2] j-4 row at j>=7
  (D7 side): the family is a genuine structural exception that none of the
  census-fit tables extrapolate. The D8 failure tail concentrates in 3-rich
  families ([3^j,2^n2], [4,3^j], [a,b,3^j] with large parts).
- Epistemic status: the law is a conjecture verified on s<=24; the s=25..26
  probes bound its extrapolation quality (>=99.92% point accuracy at k<=8)
  and identify where the census-fit tables stop generalizing.

## Independent Python cross-check (xcheck_d8.py + d8claim_py.py)

- H re-implemented from the game definition (raw recursion + dict memo).
- The Python port of the law is machine-verified EQUIVALENT to claims_d8.js on
  the full 179,364-point envelope (0 mismatches; eqcheck run recorded in this
  report), so the port is a faithful transcription, not a re-derivation.
- Batteries (output/xcheck.txt): Y1 claim vs PyH s=1..12 k=1..12 (3,252, 0 bad);
  Y2 OOS s=19..21 k=1..6 (11,454, 0 bad); Y3 D8-REDUCTION with PyH s=1..10
  k=1..10 (1,380, 0 bad); Y4 staircase d=1..12 + d8 consistency (1,716, 0 bad);
  Y5 quirk spot audit at the quirk families' own s (204, 0 bad).
  **Total 18,006 checks, 0 bad.**

## Relation to other kits

- extends K3573 (D7-SLICE LAW + OFF0-D8): the D8 slice is the C-term slice of
  the D7 law; V3 shows the D8 law closes the D7 recursion claim-only.
- K3575 (parallel lane, d7-slice-oos-ext): falsified the K3573 [3^j,2^2] row at
  j>=7 and extended the D7 law (v7). This kit uses the K3573 v4.2 claims blob
  (its verified domain s<=24; the falsified row only matters at s>=25, outside
  every battery range here). The [3^7,2,2] cross-law probe finding above is
  the D6/D8-side analogue of their D7 falsification.
- 11x11 status unchanged: UNKNOWN; verdicts NOT consumed; all rows
  adoption-pending scratch; WIN/LOSS adjudication is the chain owner's right.

## Files

- engine.js — K3513 pin (sha256 865b2f71...)
- claims_d6.js — K3563 kit blob (dce94add...)
- claims_d7.js — K3573 kit blob (e43eee7e...)
- claims_d8.js — D8-SLICE LAW claim implementation (this work)
- d8claim_py.py — machine-verified Python port of the law
- verify_d8.js — main verifier (phases via D8_PHASE env; fail-closed)
- check_d8.js — engine-direct checker with grouped mismatch report
- xcheck_d8.py — independent Python cross-check battery
- output/audit.json — verify_d8.js full-battery audit
- output/xcheck.txt — xcheck_d8.py output
- MANIFEST-sha256 — sha256 of all kit files

## Open follow-ups (fast lane)

1. D8 k=31..40 gap closure (K3575 did this for D7; the D8 law is untested
   beyond k=30 in-sample / k=24 OOS).
2. OFF0-D9 law (the C-term of the D8 recursion at k=1): not yet extracted.
3. The [3^j,2^n2] system beyond the census: the s=25..26 failure tail suggests
   a j/n2-dependent structural law exists (as K3575 found for D7); probing
   [3^j,2^2] j=8..14 and [3^j,2] j>=8 on the D8 side would test whether the
   D8 analogue of the K3575 corrected formula exists.