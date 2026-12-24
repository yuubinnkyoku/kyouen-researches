# oddq-t3cf-1500z (2026-12-24): T3-CF / PAIR-UW — the explicit rank-1 closed form of T3 and the pair-level UW identity

1500z fastlane session, first kit (follows K3192 RHO-PATH, same day).
Direct attack on the single remaining open ingredient of the UW
(K3179) route: the "single-row chart rank-1 identity" (1100z 8-4).

## Results

1. **T3-CF (computed, 435/435, q=5..23)**: the T3 matrix has an
   explicit rank-1 factorization with named ingredients:

   T3(a,P) = E[a][sP]*E[rho a][P]
          = chi(kappa_1(a)) * (-1)^(cls(Y_{sigma(2)}^a)+1)
            * gamma_q^xi(P) * (-1)^P * u[P]

   This sharpens C5 (T3-RANK1) from "rank-1 exists" to the explicit
   row x pair factors. Epistemic note: the gamma_q^xi(P) factor only
   manifests as pair-dependent at q=17,19 (gamma=-1 with mixed xi);
   q=11 is a uniform (gauge) case, gamma=+1 primes are insensitive.

2. **PAIR-UW (computed, 51/51)**: u[P]*u[sP] = chN * (-1)^(P+sP).
   Together with T3-CF and XI-INV (xi(sP)=xi(P), 51/51) this is the
   complete remaining content of C8/T3-UW, hence of the UW route:
   T3(a,P)*T3(a,sP) = chN follows elementarily.

3. **BRIDGE (C13, 102/102)**: the per-class swap chart bridge
   vhat_{rho a}(c) = chi(kappa_i^a)*(-1)^(m(c)+flip(c))*chN
   *vhat_a((c+h) mod ncls) — elementary from the adjoint identity +
   ext flip; the first step of the RHO-TRANSFER write-up, verified
   per class at the tangent rows.

4. **PAIR-UW derivation skeleton**: BRIDGE + the h-shift of pair
   classes (classes of pair sP shift to classes of pair P) + C2b
   (proved, K3189; case B always holds because anchor classes ARE
   the tangent classes, K3181) reduce PAIR-UW to the finite sign
   identity SIG (C14, 51/51):
   chi(kappa_1 kappa_2)*(-1)^(m(sP)+m(d-sP)+flip(sP)+flip(d-sP))
   = chN*(-1)^(P+sP). Only the case analysis of SIG remains to make
   PAIR-UW proved-in-framework.

5. **ANCHOR-SUM (proved corollary + 51/51)**: cls(Y_1)+cls(Y_2) = d
   (mod ncls), i.e. the anchor classes are exactly the tangent pair
   classes {tau_a, d-tau_a}. Corollary of the proved K3181 fact
   (tangent classes = anchor classes; C=0 via K3185/K3186).

6. **CPP**: T3-CF is equivalent (via RHO-TRANSFER + the E definition)
   to the fully explicit per-(a,P) chart identity
   chN*(-1)^(m+isB+flip)*V_a(sP)*u[sP]^eps1*u[P]^eps2
   = (-1)^(cls(Y_{sigma(2)})+1)*gamma^xi(P)*(-1)^P*u[P],
   where V_a(Q) = vhat_a(Q)*vhat_a(d-Q) is the row's pair chart
   product. CPP is the exact formulation of the 1100z 8-4 identity;
   V_a alone is NOT rank-1 (the switches are essential), consistent
   with the 1100z observation.

## Kit layout

- scripts/verify_t3cf.py — self-contained verifier (recomputes
  everything from the census/model; does not read 1100z outputs).
  Checks C9 T3-CF, C10 PAIR-UW, C11 XI-INV, C12 ANCHOR-SUM,
  C13 BRIDGE, C14 SIG, and re-runs the 1100z C1-C8 checks.
- scripts/oddq_norm_model.py, oddq_norm_model_fast.py,
  oddq_census_q19.py, probe_t3proof.py — vendored dependencies
  (byte-identical to the 1100z kit blobs).
- outputs/t3cf_q5_23.json — per-prime dumps (E, T3, vhat, entry
  ingredients, row data, u/xi/s_map/kappa/sig, check counters).
- notes/notes-1500z-t3cf.md — statements, derivations, status.

Run: python3 scripts/verify_t3cf.py 5 7 11 13 17 19 23
     [--json outputs/t3cf_q5_23.json]   (~24 s total)

## Verification summary (all 0 failures)

| q | rows | C9 | C10 | C11 | C12 | C13 | C14 |
|---|------|----|----|-----|-----|-----|-----|
| 5 | 3 | 0/9 | 0/3 | 0/3 | 0/3 | 0/6 | 0/3 |
| 7 | 4 | 0/16 | 0/4 | 0/4 | 0/4 | 0/8 | 0/4 |
| 11 | 6 | 0/36 | 0/6 | 0/6 | 0/6 | 0/12 | 0/6 |
| 13 | 7 | 0/49 | 0/7 | 0/7 | 0/7 | 0/14 | 0/7 |
| 17 | 9 | 0/81 | 0/9 | 0/9 | 0/9 | 0/18 | 0/9 |
| 19 | 10 | 0/100 | 0/10 | 0/10 | 0/10 | 0/20 | 0/10 |
| 23 | 12 | 0/144 | 0/12 | 0/12 | 0/12 | 0/24 | 0/12 |

Totals: C9 435, C10/C11/C14 51 each, C12 51 rows, C13 102 class
checks. The 1100z C1-C8 checks are re-run inside extract() and also
pass (the extractor is the 1100z verifier plus dumps).

## Status discipline

- computed: T3-CF, PAIR-UW, SIG, XI-INV (verified q<=23 only; no
  universal claim is made).
- derived (elementary, write-up pending): BRIDGE; the transfer
  itself remains a write-up task (K3192).
- proved: ANCHOR-SUM (corollary of K3181 proved facts).
- proved-as-implication: T3-CF + PAIR-UW + XI-INV => C5 + C8
  (hence the UW route's remaining content is exactly T3-CF + PAIR-UW).
