# oddq-cpp-assembly-1445z (2026-12-24): CPP-ASSEMBLY — ZT-CHAR proved; the T3-CF assembly closed on both columns

1445z fastlane session, second kit (follows the CPP-CORE kit of the
same session, K3195). Attacks the two pieces K3195 left open in the
T3-CF (CPP) assembly: the u-factor eps1-dependence and the tangent
column. Result: the missing character lemma ZT-CHAR is PROVED, the
disc-law character becomes explicit at all classes, and the assembly
residual is rank-1 with an identified row factor (COMP-CF); the
tangent column gets its own closed form (TAN-CF). Both columns of
T3-CF now reproduce per-entry from the RHO-TRANSFER form plus
proved/proved-in-framework ingredients plus these two computed
lemmas.

## Results

1. **ZT-CHAR is PROVED (elementary).** For all classes c and pair
   reps Q (Q not congruent to c, d-c mod (q+1)):

   chi(Ztilde(c,Q)) = (-1)^(c+m) * chi(Cstar) * eps[u1] * eps[u2],

   u1 = (Q-c) mod (q+1), u2 = (d-c-Q) mod (q+1) (lifts in [1,q]),
   m = [Q<c] + [c+Q>d] (wrap count, equivalently
   (u1+u2-d+2c)/(q+1)), Cstar = omega^(-d) * g_d^((q-1)/2) in GF(q),
   eps[u] = eta(1-theta^u)*omega^(u-h) in {+-1}.
   Proof: eta restricted to GF(q)* is chi; factor eta(Ztilde)
   multiplicatively over K*; use omega^(2h) = theta^h = -1 and
   omega^(q+1) = -1 to absorb the wrap difference between u1+u2 and
   d-2c. Numerically 768 entries over q=5..23, 0 failures.
   Note: chi(Cstar) = +1 observed for all 7 primes (no universal
   claim).

2. **DISC-CHAR (proved corollary of CORE + ZT-CHAR).** With the
   tangent condition t_a = -t(tau_a) (disc law 0-case; also
   t(tau_a) = t(d-tau_a), 0 exceptions):

   chi(t_a + t(Q)) = -chi(c*/2) * (-1)^(tau_a + m(tau_a,Q))
                     * chi(Cstar) * eps[u1] * eps[u2]

   for all (a, Q) with t_a+t(Q) != 0. The disc-law character is now
   explicit at every class in named chart parts.

3. **eps1-matrix made explicit (proved composition).** The disc law
   (-1)^eps1(a,Q) = gamma_q (-1)^Q chi(t_a+t(Q)) with DISC-CHAR gives
   the full closed form of the eps1 chart (X2 re-verified, 0/384).

4. **COMP-CF (computed, 0/384 + 0/5940 quadruples at q=23).** The
   assembly residual
   S(a,P) := (-1)^(m(c2)+[crossed_a]) * (-chN (-1)^(P+Q))^eps1(a,sP)
   (transfer sign times the u-switch residual after CPP-SEC +
   EPS-XOR + PAIR-UW) is rank-1 on sec entries with row factor
   exactly (-1)^[crossed_a] (= (-1)^(cls(Y_{sigma(2)}^a)+1+cls(Y1^a))):
   crossed rows give even exponent, parallel rows give cls(Y1)+cls(Y2)
   = d odd), and pair factor
   g(P) = gamma^xi(P) (-1)^P u[P] / (chN Cq (-1)^Q (-1)^[Q>d] u[P]^xi(P)).
   The u-factor eps1-dependence K3195 left open is therefore rank-1
   after compensation by the transfer sign m(c2).

5. **TAN-CF (computed, 0/51).** On the tangent column
   (Q = tau_a, P = tau_{ra}, ehat = (P+h) mod ncls):

   vhat_a(tau_a) * vhat_a(ehat) = (-1)^(cls(Y_{sigma(2)}^a)+1)
     * gamma^xi(P) * (-1)^P * u[P] * chN * (-1)^(m(P)+isB).

   The naive extension of CPP-SEC to the tangent pair fails on about
   half the entries (ehat can be tau_a or d-tau_a); the tangent column
   has its own closed form.

6. **Assembly closure (computed).** B1: the CPP identity holds
   per-entry on all sec entries (0 failures); TC: the tangent column
   reproduces T3-CF per-entry (0 failures). The remaining proof burden
   for T3-CF is now exactly: (1) the RHO-TRANSFER write-up (per-entry
   verified, all ingredients proved framework facts), (2) EPS-XOR,
   (3) COMP-CF, (4) TAN-CF. COMP-CF should close via the explicit
   eps1-matrix (both eps-quantities are ZT-CHAR characters).

## Kit layout

- scripts/verify_assembly.py — the consolidated verifier (ZC, X1, X2,
  UC, B1, B2, B3, CC, TC). Run from scripts/: python3
  verify_assembly.py 5 7 11 13 17 19 23  (~2.5 min; writes
  outputs_assembly_q5_23.json, byte-identical to
  outputs/assembly_q5_23.json).
- scripts/probe_ztchar.py, verify_ztchar.py — ZT-CHAR discovery and
  first verification (rank-1 test that failed, motivating the closed
  form).
- scripts/probe_assembly2.py, probe_comp.py, probe_tangent.py,
  debug_assembly.py — the assembly decomposition chain as run
  (D1/D2 piecewise debugging, sec-only quadruple rank-1 test,
  COMP-CF and TAN-CF identification).
- scripts/anchor_full.py — the extended 1100z verifier (same blob as
  the CPP-CORE kit).
- scripts/probe_t3proof.py, oddq_norm_model.py,
  oddq_norm_model_fast.py, oddq_census_q19.py — vendored dependencies
  (byte-identical to the published 1100z/0400z kit blobs).
- outputs/assembly_q5_23.json — per-prime check counters (all 0).
- notes/notes-1445z-cpp-assembly.md — full statements and proofs.

## Verification summary (all 0 failures, q=5..23)

| q | ZC (768 tot) | X2 | UC | B1 | B2 | B3 quadruples | CC | TC |
|---|---|---|---|---|---|---|---|---|
| 5 | 0/12 | 0/6 | 0 | 0/6 | 0/6 | 0/0 | 0/6 | 0/3 |
| 7 | 0/24 | 0/12 | 0 | 0/12 | 0/12 | 0/12 | 0/12 | 0/4 |
| 11 | 0/60 | 0/30 | 0 | 0/30 | 0/30 | 0/180 | 0/30 | 0/6 |
| 13 | 0/84 | 0/42 | 0 | 0/42 | 0/42 | 0/420 | 0/42 | 0/7 |
| 17 | 0/144 | 0/72 | 0 | 0/72 | 0/72 | 0/1512 | 0/72 | 0/9 |
| 19 | 0/180 | 0/90 | 0 | 0/90 | 0/90 | 0/2520 | 0/90 | 0/10 |
| 23 | 0/264 | 0/132 | 0 | 0/132 | 0/132 | 0/5940 | 0/132 | 0/12 |

## Status discipline

- proved: ZT-CHAR, DISC-CHAR (CORE corollary), eps1-matrix explicit
  form (composition).
- computed (no universal claim): chi(Cstar)=+1 (7 primes); COMP-CF;
  TAN-CF; the per-entry assembly closure (B1, TC).
- proved-in-framework (K3194): PAIR-UW. proved (K3195): CPP-SEC.
- computed (K3193): T3-CF 435/435 — its proof burden is now reduced to
  the RHO-TRANSFER write-up + EPS-XOR + COMP-CF + TAN-CF.
- Verification is not part of the proofs; it is independent
  recomputation support.
