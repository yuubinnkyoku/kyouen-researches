# oddq-kapscale-1308z (2026-12-24): KAP-SCALE — kappa values decompose into per-row GF(q)* scales

1308z fastlane session, second addendum (after K3188 S2-MASTER and
K3189 C2b-ALL, same session). Attacks K3187 residual 10-4 (the value
formula for kappa_1 alone, the last algebraic ingredient of K3181
RHO-TRANSFER) by decomposing it into per-row scalar content.

## Result

From PHI-EQV's section y = kap*g2^{cls(y)} (kap in GF(q)*), every
anchor factors uniquely as Y_i^a = kap_i^a * g2^{c_i^a}. Consequences
(all proved, all verified 0 failures on the 51 census rows / 27
rho-pairs, q = 5..23):

- **Y-PROD**: Y1*Y2 = W*C^2 (C != 0 rows) / W*A^2 (C = 0 rows), with
  W = n^2 - 4*Nu*Nv a frame constant under normalization (W = mu^2).
  Proof from ANCHOR-PHASE (K3188) x_pm-pairing + D-FORM (K3187).
- **KAP-SCALE**: kappa_1(a) = (kap_1^{rho a} / kap_2^a) * N(g2)^{w_1}
  (swap; id uses the same-side indices), where
  w_1 = (c_1^{rho a} - c_2^a - h)/(q+1) is an integer wrap count
  (census: w in {-1, 0}) and chi(N(g2)) = -1. The kappa values carry
  NO K-level information beyond per-row GF(q)* scales plus a known
  power of the known constant N(g2).
- **KAP-PROD-R**: kap_1*kap_2 = W*P/g2^{c1+c2} (row-invariant closed
  form; P = C^2 or A^2).
- **SCALE-C2B**: chi(r_a)*chi(r_{rho a})*(-1)^{w1+w2} = -1 for all
  rho-pairs, where r_a = kap_1/kap_2 -- a pure row-invariant chi
  identity equivalent to C2b (no kappa involved).
- **ROW-ID / PARTNER-SYM**: elementary kdet identities of the anchors
  and the partner-symmetry kappa_1(rho a) = (eta*kappa_2(a))^{-1}.
- **Reduction of 10-4**: the kappa_1 value formula is equivalent to
  ONE BIT per row, u_a = chi(kap_1^a):
  chi(kappa_1(a)) = u_{rho a}*u_a*chi(r_a)*(-1)^{w_1}. The identity
  N-ANCHOR (proved, 51/51): chi(N(Y_i^a)) = (-1)^{c_i^a} shows
  N(Y_1) carries no information about u_a (chi_K is trivial on
  GF(q)*); u_a is the free sign of kap_1 = +/-sqrt(N(Y_1)*eta^{-c_1}).
  (Erratum: the first published version wrongly stated
  u_a = chi(N(Y_1^a))*(-1)^{c_1^a}, which is identically +1 and
  refuted by the census data, chi(kap_1) = -1 on 27/51 rows.)
  A finite negative search (computed, NOT a nonexistence proof) shows
  no product of <= 3 factors from the 18-factor standard row-invariant
  pool fits chi(kapS1), chi(kapS2) or chi(r) on all 51 rows (best
  candidates reach only 8-10/51).

## Contents

- `notes/notes-1308z-kap.md` -- proof note (decomposition, Y-PROD,
  KAP-SCALE, KAP-PROD-R, SCALE-C2B, ROW-ID/PARTNER-SYM, 10-4
  reduction + negative search, N(Nu) observation, verification,
  epistemic status table, residuals).
- `scripts/probe_kappa_scale.py` -- full census verification
  (q = 5..23, 51 rows, 27 pairs): W-CONST, Y-PROD, KAP-PROD-R,
  K-DECOMP (wrap counts; kappa cross-checked against the independent
  ratio-method recomputation), ROW-ID, PARTNER-SYM, CHI-NG2,
  SCALE-C2B. All 8 families, 0 failures. Emits the per-row kap/chi
  data as JSON.
- `scripts/search_kap_chi.py` -- the negative search over <= 3-factor
  products of the 18-factor pool against all 51 rows.
- `outputs/probe_kappa_scale.log` -- run log (8 families x 7 primes,
  0 failures).
- `outputs/search_kap_chi.log` -- negative search log (NONE fits;
  best 10/51, 8/51, 8/51).
- `outputs/kap_scale_q5-23.json` -- per-row records (kap_i, chi(kap_i),
  cls, wrap counts, row invariants) for pattern mining.

## Reproduce

```sh
# dependencies (not vendored): oddq_norm_model.py,
# oddq_norm_model_fast.py (oddq-cprime-core-0400z-20261224/scripts/),
# oddq_census_q19.py (oddq-anchorinv-1330z-20261224/scripts/),
# probe_t3proof.py (oddq-anchor-transfer-1100z-20261224/scripts/).
# Copy them into scripts/ (see MANIFEST-dependencies.txt for sha256s),
# then from the kit root:
python3 scripts/probe_kappa_scale.py 5 7 11 13 17 19 23 --json outputs/kap_scale_q5-23.json
python3 scripts/search_kap_chi.py outputs/kap_scale_q5-23.json
```

Expected: TOTAL failures all 0 (8 families); negative search NONE
for all three targets.

## Items

K3190 (new), K3187 (update: 10-4 progress note, not closed).
