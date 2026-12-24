# oddq-secchar-0800z-20261224

SEC-CHAR: secant half-bit closed form via tangent-anchor determinants
(K3176) verification kit (0800z fastlane, 2026-12-24; continuation of the
0500z→0630z oddq deck/cprime line).

## Contents

- `notes/notes-0800z.md` — proof notes: PLUECK (2D Pluecker identity),
  TANSEC (anchor determinant factorization det(Z1,g)det(Z2,g) = C^2*Delta_g),
  VIETA (secant y-value symmetric functions, s=1 parametrization), the
  unified chi-lemma CHI-SQ, and the main theorem SEC-CHAR
  delta_{j,c} = chi(-1)*chi(det(Z1,g_c)) for every secant class of an asym
  rep line, including the degenerate class c0 and the C=0 rows; corollaries
  HB (half-bit consistency, now proved for secant classes), EXTRA, TANG,
  ANCHOR-PROD remark.
- `scripts/verify_secchar.py` — independent verifier against the odd-q norm
  model (oddq_norm_model / oddq_norm_model_fast / oddq_census_q19):
  chart-det convention (kdet = (x^q y - x y^q)/(g2-g2^q) = +chart det; the
  model-script kdet is its NEGATIVE — deckchk cross-checks A,B,C against the
  split formulas), all asym rep lines x all classes, checks PLUECK/TANSEC/
  TANSEC-DEG/VIETA/SEC-CHAR/SEC-CHAR-deg/SEC-CHAR-C0/EXTRA/TANG/HB.
- `outputs/secchar.json` — full verification output, q in {5,7,11,13,17,19},
  ALL PASS (fails 0; counts in the notes §6).

## Reproduce

```
python3 scripts/verify_secchar.py outputs/secchar.json 5 7 11 13 17 19
```

Requires the cprime-core kit scripts on the path (see
MANIFEST-dependencies.txt); run from a directory containing those scripts
in `scripts/` (same layout as research/experiments/oddq-cprime-core-0400z-20261224).

## Claims status

- PLUECK, TANSEC (+DEG), VIETA, SEC-CHAR (+deg, +C0): proved (notes §1-§4),
  universal over odd q; the finite verification is an independent
  cross-check, NOT part of the proof.
- E-matrix consequence (row factor chi(lambda_1) cancellation in
  G = E^T E): route note, NOT proved here (notes §5.2, next steps §6).
