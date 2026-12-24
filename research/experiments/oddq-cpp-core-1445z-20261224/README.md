# oddq-cpp-core-1445z (2026-12-24): CPP-CORE — the CORE theorem proved; the sec-sector CPP closed form proved

1445z fastlane session, follows K3193 (T3-CF/PAIR-UW, 1500z) and K3194
(SIG-PROOF/XI-INV, 1600z), same day. Attacks the single remaining open
ingredient of the UW (K3179) route identified by K3193/K3194: the CPP
(pair-chart-product rank-1 identity, 1100z §8-4). Result: the algebraic
core of CPP is now **proved**, and the sec-sector closed form of the
corrected pair-chart product is **proved** as a composition of CORE with
already-proved ingredients (SEC-CHAR K3176, disc law K3174/K3183,
N-ANCHOR K3190/K3191).

## Results

1. **Structural fact m2 = c*·g2^d (proved, one line).** By the
   definition of d in the census structure (d := dlog_{g2}(tau^2) mod
   (q+1), oddq_census_q19.py structure()), tau^2 = g2^d·eta^j with
   eta = g2^(q+1) in GF(q)*, and tau_K^2 = g2^(q+1), hence
   m2 := tau^2·tau_K^2 = c*·g2^d with c* := m2·g2^(-d) in GF(q)*.
   (The initially guessed form m2 = b·omega^(-d) was refuted by dlog;
   the correct form follows immediately from the definition.)

2. **Ztilde(c,Q) = g_c^4·theta^(3c)·(1-theta^(Q-c))(1-theta^(d-c-Q))
   ·g_d/D^2 lies in GF(q) (proved).** Direct conjugation check; the
   theta-exponent telescopes to 3c. Numerically: all (c,Q), q=5..23,
   0 non-rational exceptions.

3. **CORE theorem (proved; main result).** For every class c and pair
   representative Q (Q not congruent to c, d-c mod (q+1)):

   chi(T(c,Q)·Ztilde(c,Q)) = -chi(c*/2),

   a global constant independent of both c and Q, where
   T(c,Q) := t(Q)-t(c) = tr(m2(theta^c - theta^Q))/2.
   Proof: decompose T = (1-theta^(Q-c))·W with
   W = (c*/2)·g2^d·theta^c·(1-theta^(d-c-Q)). In T·Ztilde each of the
   factors (1-theta^(Q-c)) and (1-theta^(d-c-Q)) appears exactly twice
   (once in the T decomposition, once in Ztilde), so the eta
   computation (eta(x) := x^((q-1)/2)) squares them and the
   square-root sign ambiguity cancels structurally. The exponent
   arithmetic collapses to -chi(c*/2)·theta^(2h) = -chi(c*/2).

4. **Row-level closed form (proved corollary).**
   chi(z_a(Q)) = -chi(c*/2)·(-1)^[Q>d], where
   z_a(Q) := det(Y1^a,g_Q)·det(Y1^a,g_{d-Q})·N(Y1^a)·(t_a+t(Q)).
   The [Q>d] factor comes from the class-index wraparound
   (g_{(d-Q) mod ncls} = g2^(d-Q)·eta^[Q>d]). Numerically: 384 entries
   over q=5..23, single value per (q, half), 0 exceptions.

5. **CPP-SEC (proved): the sec-sector corrected pair-chart product is
   rank-1.**
   correctedPP(a,Q) := V_a(Q)·(-1)^eps1(a,Q)
   = C_q·(-1)^(cls(Y1^a))·(-1)^Q·(-1)^[Q>d],
   C_q := -gamma_q·chi(c*/2) (depends on q only).
   Composition: SEC-CHAR (K3176 proved) + vhat reduction gives
   PP = chi(det·det) = V_a; disc law (K3174/K3183 proved) evaluates the
   eps1 sign; N-ANCHOR (K3190/K3191 proved) converts the norm character
   to the class parity; CORE evaluates the remaining chi(z_a(Q)).
   E2E numerically: 384 entries, single value, 0 exceptions. By
   ANCHOR-SUM (K3193 proved) the row factor is anchor-swap invariant.

6. **kappa = 1 re-verified**: xi(Q) = 1 xor [Q<h] xor [(d-Q)%ncls<h],
   0 exceptions (the K3194 SAME-HALF closed form, re-derived in this
   kit's normalization).

## What remains for T3-CF (the last open piece of the UW route)

Substituting CPP-SEC at R := sP into the K3193 CPP expression leaves a
single residual factor (chN·(-1)^(P+sP))^(eps1(a,sP)) whose base
depends on the pair only but whose exponent eps1(a,sP) still depends on
the row. Closing it needs the eps1-matrix structure (disc law gives
eps1(a,sP) = [gamma_q·(-1)^sP·chi(t_a+t(sP)) = -1], a CORE-like
character evaluation). The tangent column (isB=1, P = tau_{rho a})
also remains. Both are finite and light. See notes §7.

## Kit layout

- scripts/verify_all.py — the consolidated verifier (CORE1 rationality,
  CORE2 c-independence over all classes, CORE3 row closed form, E2E
  correctedPP, KAPPA). Imports extract() from anchor_full.py.
- scripts/anchor_full.py — the 1100z verify_anchor_transfer.py
  extended with Zt/eps/epsp/cstar_gfq/detY1/detY2/NY1/NY2/ta exports
  (needed for the per-entry character computations). Re-runs the 1100z
  C1-C8 checks inside extract().
- scripts/analyze_rank1.py, fit*.py, dump_pp.py, probe_m2.py,
  check_zt.py, verify_core*.py, verify_e2e.py, verify_zt.py,
  verify_link.py, verify_chain.py, verify_final.py, verify_main.py,
  debug_eta.py, debug_ii.py — the discovery/verification chain as it
  was run (rank-1 fitting, m2 probing, sign debugging).
- scripts/oddq_norm_model.py, oddq_norm_model_fast.py,
  oddq_census_q19.py, probe_t3proof.py — vendored dependencies
  (byte-identical to the published 0400z/1100z kit blobs).
- outputs/core_q5_23.json — per-prime check counters (all 0 failures).
- notes/notes-1445z-cpp-core.md — full statements and proofs (§1-§9),
  including the epistemic status table and the lessons-learned section.

Run: python3 scripts/verify_all.py 5 7 11 13 17 19 23
     (~2 min total; writes outputs_core_q5_23.json, byte-identical to
     outputs/core_q5_23.json)

## Verification summary (all 0 failures, q=5..23)

| q | core1 nonrational | core2 pairs | core3 entries | e2e entries | kappa |
|---|---|---|---|---|---|
| 5 | 0 | 0/3 | 6 | 6 | 0 |
| 7 | 0 | 0/4 | 12 | 12 | 0 |
| 11 | 0 | 0/6 | 30 | 30 | 0 |
| 13 | 0 | 0/7 | 42 | 42 | 0 |
| 17 | 0 | 0/9 | 72 | 72 | 0 |
| 19 | 0 | 0/10 | 90 | 90 | 0 |
| 23 | 0 | 0/12 | 132 | 132 | 0 |

core3/e2e: single value per prime, equal to the predicted
-chi(c*/2) / C_q·(-1)^(cls(Y1^a))(-1)^Q(-1)^[Q>d] respectively.

## Status discipline

- proved: m2 = c*·g2^d; Ztilde in GF(q); CORE
  chi(T·Ztilde) = -chi(c*/2); row closed form chi(z_a(Q));
  CPP-SEC (composition with K3176/K3174/K3183/K3190/K3191).
- proved elsewhere: kappa=1/SAME-HALF (K3194), re-verified here.
- computed (no universal claim): the T3-CF assembly itself remains
  computed (K3193, 435/435) with its sec-sector now proved; the
  u-factor eps1-dependence and the tangent column remain open.
- Verification is not part of the proofs; it is independent
  recomputation support.
