# Claim (1550z fastlane, 2026-12-24): COMP-RANK — the rank-1 structure of the assembly residual PROVED; the g-identification reduced to HALF-NEG + U-CF

Kit: research/experiments/oddq-comp-rank-1550z-20261224/
Items: K3197 (new), K3196 (update: K3197 relation + remaining-burden
update), assembly kit erratum (verify_assembly.py argv slice +
MANIFEST-sha256).

## Claims

1. **COMP-RANK is PROVED.** On every sec entry (a,P) of every odd-q
   norm model (sec = Q := s(P) != tau_a; then P != tau_{rho a}
   automatically by T1c corollary 1, K3183 proved):

   S(a,P) = (-1)^[crossed_a] * X(P),
   X(P) := -(-1)^{[(d-s(P))%ncls >= h]},

   where S(a,P) = (-1)^{m(c2)+[crossed_a]} * (-chN*(-1)^{P+Q})^{eps1}
   is the K3196 assembly residual. The row factor is exactly the
   crossed/parallel indicator and the pair factor is the NEW
   explicit X(P). Proof = T1c (proved) + WRAP lemma
   (m(c2) = 1 - m(ec1), arithmetic with 2h = ncls) + PAIR-EQ
   (X0 = X1, 5-branch case analysis, arithmetic + d odd proved
   K3177). Verified end-to-end: 384 sec entries over q=5..23,
   0 failures.

2. **PAIR-EQ is PROVED (pure arithmetic given d odd).**
   X0(P) = -(-1)^{[(d-Q)%ncls>=h]} and
   X1(P) = (-1)^{[Q>=h]}*chN*(-1)^{P+Q} are equal for all pair
   reps P, for every odd d (5-branch case analysis; brute force
   over ALL odd d, q <= 47: 0 failures, fails only for even d).
   d odd is proved (K3177); an independent one-line proof:
   chi_{K*}(tau^2) = tau^{q^2-1} = -1 (from tau^{q^2} = -tau), so
   dlog_{g2}(tau^2) is odd, and q+1 even keeps d odd.

3. **XIMATCH is PROVED (arithmetic).** On xi=1 pairs
   (xi(P) = [Q == (P+h) mod ncls], the proved K3181/K3183 closed
   form), [Q>=h] = [Q>d] (2-case proof). Brute force over all odd
   d, q <= 47: (-1)^{1+[Q>=h]+[Q>d]} = -1 whenever the xi=1 set
   is non-empty, 0 exceptions.

4. **The G-EQ identification is DECOMPOSED (proved reduction).**
   The remaining g(P) = X(P) (the exact g-form of K3196's COMP-CF)
   is equivalent, given PAIR-EQ + XIMATCH, to the disjoint union
   of two pair-level scalar claims:
   - **HALF-NEG** (xi=1 pairs): chi(c*/2) = -1. Computed for
     q=7..23. At q=5 the xi=1 set is empty (d = ncls-1) and
     chi(c*/2) = +1 — no constraint, consistent. Since
     c* = m2*g2^{-d} = eta^{k+1} (eta = g2^{q+1},
     k = (dlog_{g2}(tau^2)-d)/(q+1)), chi(c*/2) =
     chi(eta)^{k+1}*chi(2): determining k closes it.
   - **U-CF** (xi=0 pairs): u[P] =
     (-1)^{[Q*>=h]+P+Q+[Q>d]}*chN*gamma_q*chi(c*/2). Computed,
     0 failures q=5..23. The formula does NOT extend to xi=1
     pairs (by design: u[P] is absent from the xi=1 branch).

   Consequence: the proof burden of the full COMP-CF, and of the
   sec column of the T3-CF assembly (B1), is now exactly
   HALF-NEG + U-CF (plus the RHO-TRANSFER write-up whose
   ingredients are all proved; EPS-XOR is already proved, K3181).

5. **Erratum fixed (assembly kit):** verify_assembly.py used
   sys.argv[1:7], silently dropping the 7th prime from the README
   reproduction command. Fixed to sys.argv[1:]; the assembly kit's
   MANIFEST-sha256 updated. (The published outputs file is
   complete — it was generated with all 7 primes.)

## Epistemic status

- proved (this kit): WRAP lemma; PAIR-EQ; COMP-RANK; XIMATCH;
  the G-EQ decomposition (reduction to HALF-NEG + U-CF).
- proved elsewhere, used: T1c (K3183), d odd (K3177, with an
  independent one-line re-proof), xi closed form (K3181/K3183),
  CPP-SEC/CORE (K3195), EPS-XOR closed form (K3181).
- computed, no universal claim: HALF-NEG (q=7..23); U-CF (xi=0
  pairs, q=5..23); the all-odd-d brute-force controls (q<=47)
  are finite verifications supporting, not part of, the
  arithmetic proofs.
- Verification (verify_comprank.py, q=5..23, all 0 failures,
  deterministic, output byte-identical to
  outputs/comprank_q5_23.json) is not part of the proofs; it is
  independent recomputation support.

## Reproduction

python3 scripts/verify_comprank.py 5 7 11 13 17 19 23
(~2.5 min; writes outputs_comprank_q5_23.json, byte-identical to
outputs/comprank_q5_23.json)
