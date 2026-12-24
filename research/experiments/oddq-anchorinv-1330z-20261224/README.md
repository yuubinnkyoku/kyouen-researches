# oddq-anchorinv-1330z (2026-12-24): ANCHOR-SWAP existence proved + C2b reduced to invariant chi-identity + S2-LAW

1330z fastlane session, addendum to the ANCHOR-TRANSFER bundle (K3181,
1100z kit). The 1100z open problem §8-1 (proof of ANCHOR-SWAP) is now
partially closed:

- **C2-EXIST (proved, modulo census facts F1/F2)**: the existence of
  kappa_i(a) in GF(q)* with Y_i^{rho a} = kappa_i * tau_K * Y_{sigma(i)}^a
  is a formal consequence of the pair-level definition of rho plus the
  census bijection row <-> tangent pair (F1) and pair coverage (F2).
  The key is PHI-EQV: via phi(y) = y^q/y in mu_{q+1}, K-level
  proportionality by GF(q)* is EXACTLY equivalent to the class shift
  cls(Y_i^{rho a}) = cls(Y_{sigma(i)}^a) + h.
- **D-FORM (proved)**: kdet(Y1,Y2) = -4 s C^2 (C != 0) / 4 A^3 (C = 0).
- **KAP-PROD (proved from C2)**: kappa1*kappa2 =
  -(-1)^flip * det^{rho a}/(eta * det^a); fixed rows kappa1*kappa2 = eta^-1.
- **S-CHI (proved)**: C2b chi(kappa1 kappa2) = -1 is EQUIVALENT to
  chi(det^a * det^{rho a}) = +1 (crossed) / chN (parallel); for C != 0
  pairs: chi(s_a s_{rho a}) = +1 / chN.
- **T-NEG (proved)**: t_{rho a} = -t_a (theta^h = -1); fixed rows t = 0.
- **S2-LAW (verified, universal)**: s^2 = A^2 + BC = alpha_q t^2 + beta_q
  -- exact on all 51 asym rows q = 5..23 (2-parameter fit, all further
  rows genuine predictions) AND on 416 random normalized pairs (0 fail),
  so it is an algebraic identity of the normalization map. chi(alpha_q)
  = -1 and chi(beta_q) = chN (7/7). Corollaries: S-SIGN s_{rho a} = s_a,
  and C2b automatic for all C != 0 - C != 0 pairs (crossed forced when
  q = 3 mod 4).
- Structure (verified): the tau = 0 row has C = 0 (7/7); parallel rows
  occur only in mixed (C = 0, C != 0) pairs; all 43 C != 0 - C != 0
  pairs are crossed.

## Contents

- `notes/notes-1330z.md` -- proof note (PHI-EQV, C2-EXIST, D-FORM,
  KAP-PROD, S-CHI, T-NEG, FIXED-CHAR proofs; S2-LAW verification and
  corollaries; structure observations; open problems).
- `scripts/check_anchor_invariants.py` -- per-row verifier for all new
  identities (D-FORM, KAP-PROD, S-CHI, PHI class shift, T-NEG, FIXED,
  F1/F2 structure), reusing the 1100z model pipeline.
- `scripts/probe_s2_law.py` -- S2-LAW universality probe on random
  normalized pairs (fixed seed, reproducible).
- `outputs/anchor_invariants.json` -- per-q, per-row records
  (A, B, C, s, s^2, t, det, flip, kappa12, sig, tang classes, tau, rho).
- `outputs/s2_law_universal.json` -- universality probe records.

## Reproduce

```sh
python3 scripts/check_anchor_invariants.py 5 7 11 13 17 19 23 --json /tmp/ai.json
python3 scripts/probe_s2_law.py 5 7 11 13 17 19 23 --json /tmp/s2.json
```

Expected: all checks 0 failures (51 rows), universality 416 ok / 0 bad.

## Dependencies

See MANIFEST-dependencies.txt. The kit reuses the 1100z model pipeline
(oddq_norm_model, oddq_norm_model_fast, oddq_census_q19, probe_t3proof)
from the oddq-anchor-transfer-1100z kit; those files are NOT vendored
here (see dependencies manifest for the source kit).

## Claims status

- proved: PHI-EQV, C2-EXIST (mod F1/F2), D-FORM, KAP-PROD, S-CHI, T-NEG,
  FIXED-CHAR.
- derived (from S2-LAW, which is verified-only): S-SIGN, C2B-NN.
- verified-only: S2-LAW, TAU0-C0, PAR-MIX.
