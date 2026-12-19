# intfail-census-k60t500 (1345z, 2026-12-19): exact census extension k<=60, t<=500 + resonance rays

Extension of the K2670 integer-failure census (k <= 48, t <= 300) to
**k <= 60, t <= 500**, with Theorem-TT tie extraction (K2669) on every
failure, plus out-of-range lattice-ray predictions and negative controls.

## What is here

- `scripts/intfail_census_ext.py` — the solver/verifier. Model, `WD_core`,
  `rung_coords`, `pt_label` are VERBATIM from the K2670 kit script
  (`research/experiments/intfail-1515z-20261219/scripts/intfail_census.py`,
  which carries `WD_core` verbatim from the K2666 kit). New code:
  `tt_ties` (Theorem TT tie structures, with the R-label convention
  r' = smaller-|x| rung, R = larger-|x| rung), census `tt_winner` /
  `win_ties` fields, a TT biconditional spot-check in `validate`, and the
  `predictions` mode with exact Gaussian-integer resonance diagnostics.
- `outputs/census-merged.json` — 518 exact integer-t failures in
  k = 1..60, t = 2..500: 496 in the k=2 family (t = 5..500, Theorem F)
  + 22 sparse. Every record carries W, D, `value_ids`, `wpair`, `dpair`,
  `tt_winner`, `win_ties`.
- `outputs/validate-ext.json` — all_ok: WD_core vs full C(n,5) enumeration
  18/18 (k=3..8, integer and rational t), 6 published anchors 6/6, TT
  biconditional spot-check 924 cases / 0 bad (direct exact structure spans
  vs (T1)/(T2), plus the P2 identity uspan = vspan, k=2..8 x t=2..12, all
  rung pairs).
- `outputs/xcheck-k2670.json` — cross-check against the published K2670
  census: the published census was reproduced locally from the verbatim
  kit script (314 failures, sparse list identical to the K2670 item), and
  the new census restricted to k <= 48, t <= 300 matches all 314 records
  on (k, t, W, D, value_ids, wpair, dpair): 0 mismatches.
- `outputs/predictions.json` — 44 lattice-ray members verified OUTSIDE the
  census range (all failures, all TT winners) + 9 negative controls (all
  non-failures), with exact sign certificates of Re/Im of (t+i)^n.
- `proof.md` — mechanism notes: the antipodal window proposition (tie
  existence and the R-label criterion), the (11,7) <-> 22/7 resonance, the
  exact flip certificates, and the asymptotic stability argument.
- `MANIFEST-sha256.txt`.

## Main results (epistemic labels)

1. **[COMPUTED]** Census k <= 60, t <= 500 (exact, deterministic; two
   independent full runs byte-identical on all three chunks): **518
   failures = 496 k=2-family (t = 5..500) + 22 sparse**. New sparse vs the
   published census: **(50,16), (54,34), (57,36), (60,19)**. All 518
   failures are TT winners (W = D = 2|x_R| for a Theorem-TT structure
   S(r', R)); this extends the 18/18 observation of K2670 to 518/518.
2. **[COMPUTED]** Two lattice rays with step (11,7) (11/7 is a convergent
   of pi/2; along them 2k/t -> 22/7, a convergent of pi):
   - **Family A** (k,t) = (13+11m, 8+7m): m = 0..20 ALL failures (k up to
     233), tie on rungs {k-1, k}, value rung R = k-1 for m <= 15,
     **R = k for m >= 16**.
   - **Family B** (k,t) = (10+11m, 6+7m): m = 0..11 ALL failures (k up to
     131), tie on rungs {k-1, k}, R = k-1 at m = 0, R = k for m >= 1.
3. **[COMPUTED]** k/t ~ pi family, tie on rungs {k/2, k} (value rung k):
   (10,3), (16,5), (22,7), (38,6), (38,12), (44,14), (50,16), (60,19) in
   census; predictions (66,21), (72,23), (82,26), (88,28), (94,30),
   (104,33), (110,35), (116,37), (126,40), (132,42), (138,44) ALL verified
   failures. The (22,7)-step sub-rays include the exact multiples
   j*(22,7), j = 1..6.
4. **[COMPUTED]** The R-label of every ray member is predicted EXACTLY by
   the sign of Im((t+i)^(2k-1)) (a Gaussian integer): sign > 0 <=> R = k-1,
   sign < 0 <=> R = k. 44/44 correct, including the family-A flip between
   m = 15 and m = 16. The last A-type member is **(178,113), where
   (2k-1)/t = 355/113, the 4th convergent of pi**.
5. **[CONJECTURE]** The rays are infinite families of failures: for every
   m >= 0, (13+11m, 8+7m) and (10+11m, 6+7m) fail with a top-rung TT tie.
   Tie EXISTENCE along the rays is provable (window + flip criterion,
   proof.md); tie WINNING (W = D = tie value) is verified for m <= 20 /
   m <= 11 only.
6. **[OBSERVED]** Resonance is necessary but far from sufficient: e.g.
   (12,7) and (14,8) sit in the same antipodal window (top-rung ties exist)
   but are NOT failures. Negative controls (68,42), (68,44), (67,43),
   (69,43), (68,50), (73,43), (12,7), (14,8), (32,10): 9/9 non-failures.
7. **Record correction (K2670)**: the K2670 title/alias claim "(46,29) is
   the FIRST sparse failure whose value rung R = 45 < k" contradicts
   K2670's own census data: (10,2) has value rung R = 7 < k = 10
   (published in K2666 and in the K2670 census itself) and (10,6),
   (13,8), (24,15), (35,22) all have R = k-1 < k. Correct facts within
   the published range: the first sparse failure with R < k is (10,2)
   (R = k-3); R = k-1 first occurs at (10,6); (46,29) is merely the
   first sparse failure with k > 44, nothing structural.

## Reproduction

```
python3 scripts/intfail_census_ext.py validate > outputs/validate-ext.json
python3 scripts/intfail_census_ext.py census 1 15 500 outputs/cens_chunk1.json
python3 scripts/intfail_census_ext.py census 16 40 500 outputs/cens_chunk2.json
python3 scripts/intfail_census_ext.py census 41 60 500 outputs/cens_chunk3.json
python3 scripts/intfail_census_ext.py merge outputs/cens_chunk1.json,outputs/cens_chunk2.json,outputs/cens_chunk3.json outputs/census-merged.json
python3 scripts/intfail_census_ext.py predictions outputs/predictions.json
```

Runtime ~4 min for the census (chunk 3 ~2.5 min); all integer arithmetic,
no floats in decision paths, deterministic (verified: two full runs of all
three chunks byte-identical, sha256 in MANIFEST).

## Epistemic state

- Census, validations, xcheck, predictions: finite, exact, deterministic
  [COMPUTED]. No universal claim is made beyond the proved window
  proposition and flip criterion in proof.md (which are about tie
  EXISTENCE and labels, not about failure).
- 11x11 empty board UNKNOWN unchanged; verdicts not consumed; check.py /
  build.py not run (no repo checkout, per convention disclosure); user PC
  unreachable (scheduled task).
