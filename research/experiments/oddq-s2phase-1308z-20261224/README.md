# oddq-s2phase-1308z (2026-12-24): S2-MASTER proved + closed forms + ANCHOR-PHASE + PAR-CHAR

1308z fastlane session. Closes K3187 (ANCHOR-INVARIANTS, 1330z) residual
problems 10-1 (formal proof of S2-LAW + closed form of (alpha_q, beta_q))
and 10-3 (complete characterization of parallel), and upgrades S-SIGN
from derived to proved.

## Results

- **S2-MASTER (proved)**: t^2 - 4*Dg^2*(A^2 + B*C) = N(W) as a
  Z-coefficient polynomial identity in the split coordinates
  (nu0..n1, Tg, eta) -- hence valid in every commutative ring, in
  particular every GF(q^2) frame and every GF(q^4) deck level. Proof:
  (I) Y - Y^q = -4*Dg*A, (II) classical Tr^2 - 4N = (x - x^q)^2,
  (III) N(Y) = N(W) + 4*Dg^2*B*C (the core step, hand proof via the
  lemmas ALT x*y^q - x^q*y = -kdet(x,y)*Dg and
  SYM2 kdet(x,n)y - kdet(y,n)x = kdet(x,y)n), (IV) assembly.
  Machine-checked as zero polynomials by scripts/prove_s2law.py
  (11 identities, all PASS).
- **S2-LAW closed form (proved)**: under the normalization W = mu^2,
  s^2 = alpha_q*t^2 + beta_q with **alpha_q = 1/(4*Dg^2) = 1/(4*disc)**
  (frame-only, normalization-independent) and
  **beta_q = -N(mu^2)/(4*Dg^2)**. Matches the census FITS 7/7 and the
  2-parameter fits for q = 5..31 (12 primes).
- **chi-facts (proved)**: chi(alpha_q) = -1 (disc is a non-square);
  chi(beta_q) = chN = chi(-1), via mu^2 being a K-nonsquare
  (mu^{q^2} = -mu) and the lemma chi(N(x)) = chi_K(x).
  **S-SIGN s_{rho a} = s_a upgraded to proved** (S2-MASTER + T-NEG).
- **ANCHOR-PHASE (proved)**: with x_pm = t +/- 2*Dg*s and
  Y_pm = C*n + 2*(A +/- s)*Nu, the identities
  x_+ * Y_+ = W * Y_+^q and x_- * Y_- = W * Y_-^q hold as polynomial
  identities modulo s^2 = A^2 + B*C. In phase form: u_pm = x_pm/mu^2
  equals phi(Y_pm) = theta^{cls(Y_pm)} -- the torus phase IS the class
  of the x-paired anchor. Consequences: CLASS-SUM
  cls(Y_1) + cls(Y_2) = cls(W), and PHASE-RHO
  k(a) + k(rho a) = cls(mu^2) + h (the census constant, now proved).
- **Pairing table (proved)**: which published anchor pairs with x_+
  / x_- in all three row types (C != 0; C = 0 with s = -A; C = 0 with
  s = +A), via the C=0 factorization n = lam*Nu, Y = Nu*Z^q,
  W = Nu*Z with Z = lam^2*Nu - 4*Nv, and the universal identities
  t - 2*Dg*A = Y, t + 2*Dg*A = Y^q.
- **PAR-CHAR (proved within the C2-EXIST framework)**: sigma(a) = id
  (parallel) if and only if exactly one member of the rho-pair is a
  C=0 row with s = +A. Census: 51/51 rows consistent (the two C0+
  rows q=17 row13 / q=23 row6 are exactly the parallel pairs; all
  other pairs, including the C0-/C0- pair at q=13, are crossed).
- Mixed-pair C2b (K3187 10-2) is thereby reduced to the single
  cross-row sign law chi(A_{C0}) * chi(s_{Cn}) = chi(-1)^[crossed].

## Contents

- `notes/notes-1308z.md` -- full proof note (S2-MASTER 3-step proof,
  closed forms, chi-facts, ANCHOR-PHASE, pairing table, CLASS-SUM,
  PHASE-RHO, PAR-CHAR, epistemic status table, open problems).
- `scripts/prove_s2law.py` -- symbolic prover: Z-coefficient polynomial
  engine, verifies 11 identities as zero polynomials (standalone, no
  imports).
- `scripts/verify_s2law.py` -- numeric verifier: (1) 960 random K-level
  decks q = 5..29 (random frames, 25% forced C=0), (2) closed forms vs
  fits + FITS + chi-facts + K-nonsquare for q = 5..31, (3) census
  pair law.
- `scripts/check_full51.py` -- end-to-end census check: k(a) = class of
  the x_+-paired anchor (pairing table) and sig = PAR-CHAR prediction,
  51/51 rows.
- `scripts/check_pair_law.py` -- pair-type structure aggregation.
- `scripts/explore_s2.py`, `scripts/probe_torus.py` -- session libraries
  (K arithmetic, model constants, torus dlog) used by the verifiers.
- `outputs/prove_s2law.log`, `outputs/verify_s2law.log`,
  `outputs/check_full51.log`, `outputs/check_pair_law.log` -- run logs.

## Reproduce

```sh
# dependency: oddq_norm_model.py (see MANIFEST-dependencies.txt) must be
# importable from scripts/ or PYTHONPATH
python3 scripts/prove_s2law.py
python3 scripts/verify_s2law.py   # part1+part3 fast; part2 (q<=31) ~3 min
python3 scripts/check_full51.py   # needs anchor_invariants.json (1330z kit)
python3 scripts/check_pair_law.py
```

Expected: ALL IDENTITIES PROVED (zero polynomial); 960 decks OK;
closed forms + chi facts for 12 primes; 51 rows 0 mismatches.

## Epistemic status

- proved: S2-MASTER, S2-LAW closed form, chi-facts, S-SIGN,
  ANCHOR-PHASE, pairing table, CLASS-SUM, PHASE-RHO.
- proved (mod F1/F2 census framework, as K3187 C2-EXIST): PAR-CHAR.
- verified (not part of proofs): census FITS/51-row/pair-type matches,
  960-deck numeric sweep, 12-prime closed-form sweep.

## Items

K3188 (new), K3187 (status update: S2-LAW verified -> proved,
residuals 10-1 and 10-3 closed).
