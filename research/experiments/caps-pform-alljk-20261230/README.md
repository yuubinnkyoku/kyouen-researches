# caps-pform-alljk-20261230 — K8080 product form as an ALL-JK theorem (fast lane)

Extends K8080 (product form, previously verified at isolated jk) and
K8145 (G1b all-jk identity theorem; same engine quotients R, same
gamma-algebra method). Fourth result of the 2026-12-30 1100z fast-lane
session. Run in the upgraded sandbox (sympy 1.14, Python 3.12);
one-shot gate run 2026-12-30, ALL GATES PASS
(`output/pform_alljk_verification.json`).

## Theorem (all-jk product form, both families, both parities)

Let n = jk - 2 >= 1, half = (n+1)//2, fl = n//2 (parity split:
n = 2s even -> half = fl = s; n = 2s+1 odd -> half = s+1, fl = s),

    O_n(t)  = prod_{i=1}^{fl} (2t - 2i - 1),
    B_num(t)   = (1 - 2jk) t + (jk + 2),
    B_cross(t) = (3 - 2jk) t + (jk + 2),
    D(t) = 2^half * B(t) * O_n(t)
           + FF(t - half - 1, fl) * (t^2 + t - 2n - 2),
    Q_n(t) = 2^ceil(n/2) (t - 1) O_n(t)   (K8076 closed form).

For BOTH families (num, cross) and BOTH parities, as an identity of
rational functions in (t, s):

    R(t, jk) * Q_n(t) - D(t) == 0   for all (t, s),

where R is the engine quotient of the family (the K8145 G1b
identities num_jk = A*P/Q - (jk+3), Delta_jk = A*P/Q - (jk-3) use
P/Q = R reduced). Hence R = D/Q_n for EVERY jk: after clearing the
K8076 closed-form denominator, the numerator of the engine quotient
admits the K8080 product form for every jk.

## Proof structure (machine-checked, fail-closed gates)

- **G1 (symbolic).** For each of the 4 cases (num/cross x even/odd
  n, symbolic (t, s)): cancel(together(R*Q_n - D)) followed by
  gammasimp leaves exactly c(t,s) * (t*Gamma(t) - Gamma(t+1)) with a
  universal rational c. The bracket vanishes identically by the
  gamma recurrence Gamma(z+1) = z*Gamma(z) (the defining functional
  equation of Gamma); applying it (subs) gives exactly 0. All
  denominators encountered are nonzero on the integer domain
  t >= jk+1 = n+3 (in particular t - 2s - 1 >= 4 resp. t - 2s >= 3,
  t - s >= 3, 2t - 1 > 0), so the identity holds on the domain.
- **G2 (numeric regression).** jk = 3..22, both families: the
  derived monic numerator P_jk equals expand(D) and the derived Q
  equals the closed form Q_n (i.e. beyond the previously verified
  jk, Q_n is exactly the reduced denominator and P = D).
- **G3 (tables).** jk = 3..22: P monic of degree jk//2 + 1,
  LC(Q_n) = 2^(ceil(n/2) + n//2), deg Q_n = n//2 + 1.

## Scope / claims

- Claimed: the identity R*Q_n = D for all jk (rational-function
  level), both families, both parities; P = D and exact reduced
  denominator at jk = 3..22 (regression).
- NOT claimed: P = D as the reduced numerator for all jk (a further
  gcd statement beyond jk = 22, plausible but unproven here);
  root structure of P (Sturm) beyond the previously published rows;
  any new threshold values; w >= 4; d = 1/d = 0; game outcomes.
- check.py / build.py not run (scheduled task, no PC access;
  standard disclosure). Engine not invoked: this kit is pure
  algebra on the engine quotients whose engine identity is the
  K8145 G1b theorem; the per-jk tie-in to the engine is inherited
  from the K8142/K8144/K8145 kits.

## Files

- `scripts/verify_pform_alljk.py` — self-contained G1-G3 verifier.
- `output/pform_alljk_verification.json` — gate report (fresh run).
- `MANIFEST.sha256` — checksums.
