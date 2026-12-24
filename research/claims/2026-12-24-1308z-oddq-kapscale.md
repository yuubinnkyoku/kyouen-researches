# Claim (1308z fastlane, 2026-12-24): KAP-SCALE — kappa values decompose into per-row GF(q)* scales; 10-4 reduced to one bit per row

Kit: research/experiments/oddq-kapscale-1308z-20261224/
Items: K3190 (new), K3187 (update: 10-4 progress note, not closed)

## Claims

1. **Y-PROD (proved, within the C2-EXIST framework + sqrt
   convention)**: Y1*Y2 = W*C^2 (C != 0 rows) / W*A^2 (C = 0 rows),
   where W = n^2 - 4*Nu*Nv is a frame constant under normalization
   (W = mu^2; frame-level W-CONST numerically confirmed).
   Proof from the ANCHOR-PHASE (K3188) x_pm-pairing x_pm*Y_pm =
   W*Y_pm^q and D-FORM (K3187): det = -4s*(Y1Y2/W) equals
   -4s*C^2 (resp. the C=0 pairing-table factorization gives
   Y1Y2 = A^2*W).

2. **KAP-SCALE (proved)**: via the PHI-EQV section decomposition
   Y_i^a = kap_i^a * g2^{c_i^a} (kap_i^a in GF(q)*, unique),
   kappa_1(a) = (kap_1^{rho a} / kap_2^a) * N(g2)^{w_1}
   (swap; id uses same-side indices), where
   w_1 = (c_1^{rho a} - c_2^a - h)/(q+1) is an INTEGER wrap count
   (census: w in {-1, 0}) and chi(N(g2)) = -1 (CHI-ETA, K3189).
   The kappa values carry no K-level information beyond per-row
   GF(q)* scales plus a known power of a known constant.

3. **KAP-PROD-R (proved)**: kap_1*kap_2 = W*P/g2^{c1+c2}
   (P = C^2 or A^2) -- a row-invariant closed form for the scale
   product. **SCALE-C2B (proved)**: with r_a = kap_1/kap_2,
   chi(r_a)*chi(r_{rho a})*(-1)^{w1+w2} = -1 for all rho-pairs --
   a pure row-invariant chi identity equivalent to C2b, with no
   kappa involved. Also ROW-ID (elementary kdet identities of the
   anchors) and PARTNER-SYM (kappa_1(rho a) = (eta*kappa_2(a))^{-1}
   swap / (eta*kappa_1(a))^{-1} id), both proved.

4. **Reduction of K3187 10-4 (proved)**: the kappa_1 value formula
   is equivalent to ONE BIT per row, u_a = chi(kap_1^a):
   chi(kappa_1(a)) = u_{rho a}*u_a*chi(r_a)*(-1)^{w_1}, with
   chi(r_a) computable from row data (KAP-PROD-R + frame).
   Identity N-ANCHOR (proved, 51/51): chi(N(Y_i^a)) = (-1)^{c_i^a}
   (from N(Y_i) = kap_i^2*eta^{c_i}, chi(eta) = -1; chi_K is
   TRIVIAL on GF(q)*: chi_K(x) = chi(x)^{q+1} = 1) -- N(Y_1)
   carries no information about u_a, which is the free sign of
   kap_1 = +/-sqrt(N(Y_1)*eta^{-c_1}).
   ERRATUM: the first published version of this claim stated
   u_a = chi(N(Y_1^a))*(-1)^{c_1^a} (mistaking chi_K(kap_1) for
   chi(kap_1)); that expression is identically +1 by N-ANCHOR and
   is refuted by the census data (chi(kap_1) = -1 on 27/51 rows).
   Corrected in the erratum commit; the one-bit reduction itself
   is unaffected.
   A finite negative search (computed, NOT a nonexistence proof)
   over all products of <= 3 factors from an 18-factor standard
   row-invariant pool finds NO formula for chi(kapS1), chi(kapS2)
   or chi(r) valid on all 51 census rows (best candidates 8-10/51).

5. **Observation (observed, unexplained)**: N(Nu) = 1 on 46/51
   census rows (exceptions q=13 row23, q=17 row27/31, q=23
   row34/45); convention-dependent, left open.

## Status discipline

- proved (hand proof in notes, from proved ingredients, within the
  C2-EXIST framework + sqrt convention): Y-PROD, KAP-SCALE,
  KAP-PROD-R, SCALE-C2B, ROW-ID, PARTNER-SYM, the 10-4 reduction.
- computed (verification, not part of proofs): census 51 rows /
  27 pairs, all 8 check families 0 failures (W-CONST, Y-PROD,
  KAP-PROD-R, K-DECOMP with wrap counts and independent
  ratio-method kappa cross-check, ROW-ID, PARTNER-SYM, CHI-NG2,
  SCALE-C2B); the <= 3-factor negative search; row data
  cross-checked 51/51 against the published anchor_invariants.json.
- observed: N(Nu) = 1 (46/51).

## Verification

- probe_kappa_scale.py: q = 5..23, 8 families, TOTAL failures all 0.
- search_kap_chi.py: NONE fits for all three targets.
- Dependencies: oddq_norm_model.py, oddq_norm_model_fast.py
  (oddq-cprime-core-0400z-20261224), oddq_census_q19.py
  (oddq-anchorinv-1330z-20261224), probe_t3proof.py
  (oddq-anchor-transfer-1100z-20261224); sha256s and the
  transcription note in MANIFEST-dependencies.txt.
