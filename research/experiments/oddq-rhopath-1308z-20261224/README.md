# oddq-rhopath-1308z (2026-12-24): RHO-PATH — 10-4 is off the UW critical path

1308z fastlane session, fourth addendum (after K3188, K3189, K3190 +
erratum, K3191, same session). A structural reading of the K3181
RHO-TRANSFER formula that redirects the fastlane's effort.

## Result

**The chi(kappa_1(a)) factor in the RHO-TRANSFER formula
E[rho a][P] = chi(-1)(-1)^{m+isB+flip} chi(kappa_1(a))
vhat_a(ehat) u[P]^{eps2} is P-independent (a row-separable sign).**
Consequently:

- T3(a,P) := E[a][sP]*E[rho a][P] = chi(kappa_1(a))*R(a,P) with R
  built from row a's chart only; the kappa_1 factor squares away in
  T3(a,P)*T3(a,sP) (T3-UW) and cancels in the T3 rectangle
  condition (row scaling preserves rank-1).
- **The UW (K3179) route via RHO-TRANSFER + T3-RANK1 does NOT need
  the kappa_1 value formula (K3187 10-4).** The only remaining open
  ingredient is the single-row chart rank-1 identity for R
  (1100z 8-4). (Within the C2-EXIST framework, i.e. the F1/F2
  census assumptions, as everywhere in this chain.)
- The exact-VALUE version of the transfer claim (reconstructing the
  rho row of E from row a's chart alone) does still need
  chi(kappa_1) -- that is the only place 10-4 remains a dependency.
  After K3190/K3191 (two independent negative searches found no
  chi-level closed form), value reconstruction is best treated as
  requiring K-level (model) arithmetic.
- With C2b proved (K3189), the derivation of the symbolic transfer
  identity has no unproved ingredients left except its own complete
  write-up (UNIF-HALFBIT, ANCHOR-SWAP existence, C2b, T1c all
  proved; adjoint identity and ext flip elementary).

This corrects the record: K3187 (1330z) and later framed "kappa_1
value formula + chart rank-1 identity" as RHO-TRANSFER's remaining
elements, conflating the exact-value claim with the structural
route. K3181's own (i)-(iii) decomposition never listed the value
formula and was right. 10-4 is demoted from "the last algebraic
ingredient of RHO-TRANSFER" to "extra information needed only by
the exact-value version".

## Contents

- `notes/notes-1308z-rhopath.md` -- the observation, the
  cancellations, consequences, the record correction, epistemic
  status, next steps.

## Verification

No new computation: the factorization (chi(kappa_1(a)) independent
of P) is confirmed by the published 1100z kit's C4 check (435
transfer entries, 7 primes, 0 failures -- C4 computes
chi(kappa_1(a)) per row and matches every P entry), the T3
properties by C5/C8 (0 failures), and the cancellation argument is
elementary algebra ((±1)^2 = 1; row scaling preserves rank-1).

## Items

K3192 (new), K3181 (update: positioning note + relation),
K3187 (update: 10-4 demoted off the critical path).
