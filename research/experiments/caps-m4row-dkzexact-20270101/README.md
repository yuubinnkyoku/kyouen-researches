# caps-m4row-dkzexact-20270101

Theorem DKZ-EXACT (caps m=4 row, depth-0 difference coefficients): for all
integers a >= 6, v >= 1, let T0 = floor((a-1)/(v+1)) and t = T0 + 1. Then

  (i)   d_k(0)|(a,v) = 0 for all k <= T0            [K8406 DK-ZEROS, re-derived]
  (ii)  d_t(0)|(a,v) = NumL_a(a, t, v)              [binomial sum collapse:
                                                     NumL(j) = 0 for j <= T0]
  (iii) NumL_a(a, t, v) = W * Q with W >= 1, Q > 0  [K8406 T-FACTOR, W/Q > 0]

Hence the structural-zero block of the depth-0 difference row is exactly
[0, T0] for every a >= 6, v >= 1. This universalizes the K8444 multiplicity
formula T0 + 1 (there observed up to a = 26) to all a >= 6 and resolves
K8444 next-task (b).

Status: **proved** (hand proof, case analysis over t vs v+1 and r vs v);
machine-verified on 15,584 (a, v) points plus 1,440 exact finite-difference
xchecks. Small-a classification (a = 4, 5) is finite and machine-derived, not
part of the universal claim.

## Proof sketch (full case analysis in the K8446 item)

Write a = (t-1)(v+1) + 1 + r with r in [0, v], and u = v - r. With
D = u(u-1)...(u-t+1) and E = u(u-1)...(u-t+2) falling factorials, the
d_t(0) coefficient collapses to NumL(a, t, v) = W * Q where

  W = prod_{m=0}^{t-1} (t*v - m)   [>= 1 since t*v >= t]

and Q is a polynomial in A = a(a-1), L = (a-1)(a-2) with integer
coefficients. Positivity of Q is closed by cases:

- (I) t >= v+2: D = E = 0, a - t - 2v = v(t-3) + r > 0 (t = 3 only at
  (a, v) = (6, 1, 3), Q = 84 direct).
- (II) t = v+1: r >= 1 gives D = E = 0; r = 0 gives D = 0, E = (t-1)!,
  dominated by 4*A*L terms (t >= 4); t = 3 (a = 7) Q = 468 direct.
- (III) t <= v: u <= t-2 gives D = E = 0; u = t-1 gives D = 0 with the
  C-term dominating (t-1)*t*E; u >= t gives D, E > 0 with the C-term
  dominating (t-1)*t*E and 4*A*L dominating 2D. Small t (t = 1, 2, 3)
  closed by explicit inequalities.

## Files

- `scripts/engine.py` — gold-standard NumL_a / diff (sha256-identical to the
  caps-m4row frontier kit engine).
- `scripts/probe_dkzexact.py` — deterministic generator. Writes
  `output/dkzexact_census.json` (byte-deterministic; no timestamps).
- `scripts/verify_dkzexact.py` — fail-closed verifier: recomputes all gates
  independently, compares against the census JSON, then runs 10 tamper tests
  (each mutation must be detected). Exit 0 iff ALL GATES PASS and 10/10
  tampers detected.
- `output/dkzexact_census.json` — the census (G1..G8 gates, 15,584 points).

## Reproduce

    python3 scripts/probe_dkzexact.py     # regenerates census (deterministic)
    python3 scripts/verify_dkzexact.py    # ALL GATES PASS + tamper 10/10

## Gates

- G1: lattice a in [6,50] x v in [1,50] (2,250 pts): W*Q == NumL, W > 0,
  Q > 0, d_{T0+1} == NumL > 0. Violations: 0.
- G2/G3: positivity W > 0, Q > 0 on the same lattice (sampled exactly in the
  verifier, all 2,250 in the probe).
- G4: 155 sparse spots up to a = v = 1000 (incl. (997,998), (998,997),
  (1000,500), (6,1000)): all ok. Violations: 0.
- G5: DK-ZEROS regression a in [6,30] x v in [1,30], all k <= T0:
  d_k(0) == 0. Checks: 1,440, violations: 0.
- G6: small-a finite classification (a = 4, 5), machine-derived.
- G7: hand-proof case pins: (6,1,3) W=6,Q=84; (7,2,3) W=360,Q=468;
  (13,3,4) Q=111888; (9,3,3) Q=1968; (6,2,2) W=24,Q=16.
- G8: exact finite-difference xcheck a in [6,25] x v in [1,25]: difference
  table of NumL rows equals d_k(0) for k <= T0+1. Checks: 1,440,
  mismatches: 0.

## Claims discipline

- Universal (all a >= 6, v >= 1): hand proof; machine gates are consistency
  checks, not the proof.
- Finite/observed: small-a classification (a = 4, 5) and all census numbers.
