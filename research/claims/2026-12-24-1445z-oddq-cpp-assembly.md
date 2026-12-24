# Claim (1445z fastlane, 2026-12-24): CPP-ASSEMBLY — ZT-CHAR proved; the T3-CF assembly closed on both columns (computed)

Kit: research/experiments/oddq-cpp-assembly-1445z-20261224/
Items: K3196 (new), K3195 (update: K3196 relation + remaining-issues note)

## Claims

1. **ZT-CHAR is PROVED (elementary).** For all classes c and pair
   reps Q (Q not congruent to c, d-c mod (q+1)):

   chi(Ztilde(c,Q)) = (-1)^(c+m) * chi(Cstar) * eps[u1] * eps[u2],

   u1 = (Q-c) mod (q+1), u2 = (d-c-Q) mod (q+1) (lifts in [1,q]),
   m = [Q<c] + [c+Q>d] (wrap count, 0..3),
   Cstar = omega^(-d) * g_d^((q-1)/2) in GF(q)*,
   eps[u] = eta(1-theta^u) * omega^(u-h) in {+-1},
   omega = g2^((q-1)/2) (omega^2 = theta, omega^(q+1) = -1).
   Proof: eta restricted to GF(q)* is chi (Ztilde in GF(q) by
   K3195); factor eta(Ztilde) multiplicatively over K*; the wrap
   difference u1+u2 = d-2c+m(q+1) is absorbed by omega^(2h) = -1
   and omega^(q+1) = -1; everything collapses via theta^(-1)omega^2
   = 1. No model computation needed. Numerically 768 entries over
   q=5..23, 0 failures. chi(Cstar) = +1 observed for all 7 primes
   (no universal claim).

2. **DISC-CHAR is PROVED (corollary of CORE + ZT-CHAR).** With the
   tangent condition t_a = -t(tau_a) (disc law 0-case, proved
   K3174/K3183; t(tau_a) = t(d-tau_a), 0 exceptions):

   chi(t_a + t(Q)) = -chi(c*/2) * (-1)^(tau_a + m(tau_a,Q))
                     * chi(Cstar) * eps[u1] * eps[u2]

   for all (a,Q) with t_a+t(Q) != 0. The disc-law character is now
   explicit at every class in named chart parts.

3. **The eps1-matrix is made explicit (proved composition).**
   Substituting DISC-CHAR into the disc law gives

   (-1)^eps1(a,Q) = -gamma_q * chi(c*/2) * chi(Cstar)
                   * (-1)^(Q+tau_a+m(a,Q)) * eps[u1] * eps[u2]

   (X2 re-verified, 0/384). This is the CORE-like character
   evaluation that K3195's remaining issue 1 asked for.

4. **COMP-CF is COMPUTED (0/384 + 0/5940 quadruples at q=23): the
   assembly residual is rank-1.** After CPP-SEC (K3195 proved) +
   EPS-XOR (C6) + PAIR-UW (K3194 proved-in-framework), the non
   rank-1 remainder of T3 on sec entries is
   S(a,P) := (-1)^(m(c2)+[crossed_a]) * (-chN*(-1)^(P+Q))^eps1(a,sP),
   and it factors as S(a,P) = (-1)^[crossed_a] * g(P) with row
   factor exactly the crossed/parallel indicator
   (= (-1)^(cls(Y_{sigma(2)}^a)+1+cls(Y1^a)): crossed rows even,
   parallel rows cls(Y1)+cls(Y2) = d odd) and pair factor
   g(P) = gamma^xi(P) * (-1)^P * u[P]
          / (chN*Cq*(-1)^Q*(-1)^[Q>d]*u[P]^xi(P)).
   The u-factor eps1-dependence K3195 left open is therefore
   rank-1 after compensation by the transfer sign m(c2).
   Rank-1 quadruple consistency verified on sec-only entries
   (tangent entries excluded: mixing them gives false failures).

5. **TAN-CF is COMPUTED (0/51): the tangent column has its own
   closed form.** On the tangent column (Q = tau_a, P = tau_{ra},
   ehat = (P+h) mod ncls):

   vhat_a(tau_a) * vhat_a(ehat) = (-1)^(cls(Y_{sigma(2)}^a)+1)
     * gamma^xi(P) * (-1)^P * u[P] * chN * (-1)^(m(P)+isB).

   The naive extension of CPP-SEC to the tangent pair fails on
   about half the entries (ehat can be tau_a or d-tau_a).

6. **Assembly closure is COMPUTED.** B1: the CPP identity holds
   per-entry on all sec entries (0 failures); TC: the tangent
   column reproduces T3-CF per-entry (0 failures). Both columns of
   T3-CF now reproduce from the per-entry-verified RHO-TRANSFER
   form + proved/proved-in-framework ingredients + COMP-CF + TAN-CF.

7. **u-convention agreement (computed, 0 failures):**
   u[P]*u[sP] = chN*(-1)^(P+sP) = (-1)^xi(P); the K3193 and 1100z
   normalizations agree.

## Consequence for the UW (K3179) route

The remaining proof burden for T3-CF is now exactly: (1) the
RHO-TRANSFER write-up (per-entry verified, all ingredients proved
framework facts), (2) EPS-XOR, (3) COMP-CF, (4) TAN-CF. COMP-CF
should close via the explicit eps1-matrix (both eps-quantities are
ZT-CHAR characters; the m(c2) case split is explicit).

## Epistemic status

- proved: ZT-CHAR; DISC-CHAR (CORE corollary); eps1-matrix
  explicit form (composition with the proved disc law).
- computed, no universal claim: chi(Cstar)=+1 (7 primes);
  COMP-CF; TAN-CF; the per-entry assembly closure (B1, TC); the
  u-convention agreement.
- proved-in-framework (K3194): PAIR-UW. proved (K3195): CPP-SEC,
  CORE.
- computed (K3193): T3-CF 435/435 — its proof burden is now
  reduced to the RHO-TRANSFER write-up + EPS-XOR + COMP-CF +
  TAN-CF.
- Verification (verify_assembly.py, q=5..23, all 0 failures,
  deterministic, output byte-identical to
  outputs/assembly_q5_23.json) is not part of the proofs; it is
  independent recomputation support.

## Reproduction

python3 scripts/verify_assembly.py 5 7 11 13 17 19 23
(~2.5 min; writes outputs_assembly_q5_23.json, byte-identical to
outputs/assembly_q5_23.json)
