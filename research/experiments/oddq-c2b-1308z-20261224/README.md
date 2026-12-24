# oddq-c2b-1308z (2026-12-24): C2b-ALL — C2b proved for all pair types

1308z fastlane session, addendum to oddq-s2phase-1308z (K3188, pushed
minutes earlier). Closes K3187 residual 10-2 (mixed-pair C2b) and, via
S-CHI, the C2b requirement of K3181 RHO-TRANSFER.

## Result

**C2b-ALL (proved, within the C2-EXIST framework + sqrt convention,
same premises as PAR-CHAR)**: for every rho-pair (fixed rows included),

    chi(det^a * det^{rho a}) = +1 (crossed) / chN (parallel)

hence C2b chi(kappa1*kappa2) = -1 holds for ALL rows.

Proof by pair type, from D-FORM (K3187), S-SIGN (K3188), PAR-CHAR
(K3188), and s^2 = A^2 on C=0 rows (S2-MASTER):

- Cn-Cn: chi(det*det) = chN^2 * chi(s^2) = +1 (S-SIGN); crossed forced.
- Mixed (C0, Cn): chi(det*det) = chi(A_C0)*chN*chi(s_Cn); with
  s_Cn = s_C0 = +/- A_C0 (S-SIGN) the chi(A) factor CANCELS in both
  branches: s = +A (parallel by PAR-CHAR) gives chN, s = -A (crossed)
  gives +1. The character of A is irrelevant.
- C0-C0: chi(det*det) = chi(A_a)chi(A_b) = chi(eps_a eps_b) via
  s = eps_a A_a = eps_b A_b; PAR-CHAR (exactly one C0+ iff parallel)
  gives chi(-1) = chN for parallel, +1 for crossed.
- Fixed rows: chi(det^2) = +1, crossed (FIXED-CHAR). Consistency:
  kappa1*kappa2 = eta^{-1} with chi(eta) = chi_K(g2) = -1 (lemma,
  numerically confirmed q = 5..23).

The census pattern "chi(A_C0) = +1 iff parallel" (9/9 crossed mixed
pairs have chi(A) = -1, 2/2 parallel have +1) is explained as a
by-product of the sqrt branch (parallel iff s = +A); the theorem does
not rely on it.

## Contents

- `notes/notes-1308z-addendum.md` -- proof note (observation, theorem,
  consequences, verification, epistemic status).
- `scripts/check_c2b_all.py` -- full census verification: all 27 pairs
  + fixed rows, chi(det*det) vs prediction, S-SIGN, s = +/-A on C=0
  rows, sig pair-constancy. 0 failures.
- `scripts/check_mixed_sign.py` -- the mixed-pair sign-law observation
  (9/9) that triggered the proof.
- `outputs/*.log` -- run logs.

## Reproduce

```sh
# dependency: anchor_invariants.json from oddq-anchorinv-1330z-20261224
# (scripts resolve it via the relative default path, or ANCHORINV env)
python3 scripts/check_c2b_all.py
python3 scripts/check_mixed_sign.py
```

Expected: 27 pairs, 0 failures; mixed sign law 9/9 OK.

## Items

K3189 (new), K3187 (update: residual 10-2 closed).
