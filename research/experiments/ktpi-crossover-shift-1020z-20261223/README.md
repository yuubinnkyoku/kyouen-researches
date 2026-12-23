# ktpi-crossover-shift-1020z-20261223

Independent derivation of the winner-map crossover-shift laws (O(phi),
O(phi^2)), the equivalence audit tying them to the parallel-session K3046
(1015z), and two structural corollaries (Theorem F, Theorem U).

## Contents

- `notes/crossover-shift-proof.md` — the full note: argmin semantics and
  setup (§0), Theorem A' in the single-band parametrization + the
  term-by-term equivalence lemma with K3046's parity-free form (§1),
  Theorem F (§2), Theorem W and the identity with the K3046 first/second
  order laws (§3), the b_0 row as an exact subsumption of K3039 Theorems
  B/B' verified against the published tables (§4), Theorem U (§5), mu_k
  structure (§6), verification summary (§7), limitations (§8).
- `scripts/crossover_shift_verify.py` — verifier for P0-P6 + PN
  (stdlib only).
- `scripts/form_equivalence_audit.py` — equivalence audit A-D (mu forms vs
  the raw-scan geometric arbiter, grid comparison, w-odd census, shift-law
  identity with K3046).
- `outputs/crossover-shift-verification.txt` — P0-P6 + PN output.
- `outputs/form-equivalence-audit.txt` — audit A-D output.
- `MANIFEST-sha256.txt` — sha256 of all kit files except the manifest itself.

## Headline results

1. **Equivalence Lemma**: the 1020z single-band form
   `beta_m = (k mod 8)/8 - n/4 - (1,-3,5,-7)_m s*/4` is term-by-term
   identical mod 1 to K3046's parity-free `dev_m` form. It passes the
   raw-scan geometric arbiter on all 477 corpus records INCLUDING 93
   w-odd records, so the single-band form is not subject to the w-even
   limitation of K3046's erratum draft variant.
2. **Same shift laws, independent route**: d1 = sqrt(2) mu_k / sigma'_k is
   IDENTICAL to K3046's d_i mu (max dev 0.0 over 128 cases) and d2 is
   algebraically equal to K3046's delta_2 (max rel dev 1.16e-15).
   Independent verification: PN 128/128 (Richardson extraction over the full
   (kmod8, n) grid), P6 16/16 against the PUBLISHED K3039 c(kappa)/
   C_2(kappa,n) tables at 1.78e-15, P1 477/477 at 1.17e-15.
3. **Theorem F** (new): every family window is phi^2-clean,
   `W = 2 sigma phi (1 - (sigma^2/6 + c^2/2) phi^2 + O(phi^4))`.
4. **Theorem U** (new): sign(d1) = sign(sigma'), so the family's
   argmin-territory always extends past the nominal constant by
   sqrt(2) mu_k phi / |sigma'_k|.
5. **Semantics**: the winner map's winner = argmin(W_shadow, W_diag)
   (verdict-relevant tightest window), not the max window.
6. K3044's five observed O(phi) shifts resolve at first order; the two
   c_1@t=31 boundary records need second order (312-record phase-guarded
   classification: 8 misses -> 4 -> 0 asymptotic).

## Run

```
python3 scripts/crossover_shift_verify.py DATA_DIR OUT1
python3 scripts/form_equivalence_audit.py DATA_DIR   # prints, also run as:
python3 scripts/form_equivalence_audit.py DATA_DIR > OUT2
```

DATA_DIR holds the published corpora (K3045 kit t-scan jsonl x 7, K3044 kit
hi-rays-slim.jsonl), sha256-matched to the published manifests. Both scripts
are stdlib-only.

## Status

Theorems A'(via the equivalence lemma), F, U, W(d1/d2) proved; O(phi^3)+ is
K3046's (fifth order). No duplication of K3046 content: the note's new
material is the equivalence lemma, F, U, the argmin semantics, the
published-table b_0 match, and the independent verification certificates.
