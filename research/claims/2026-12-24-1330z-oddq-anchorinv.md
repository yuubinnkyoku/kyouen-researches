# Claim (1330z fastlane, 2026-12-24): ANCHOR-INVARIANTS — ANCHOR-SWAP existence proved, C2b reduced, S2-LAW discovered

Kit: research/experiments/oddq-anchorinv-1330z-20261224/
Items: K3187 (new), K3181 (status update)

## Claims

1. **PHI-EQV (proved)**: z = κ·τ_K·y with κ ∈ GF(q)* ⟺ cls(z) = cls(y)+h
   (mod ncls), via φ(y) = y^q/y ∈ μ_{q+1} (φ trivial on GF(q)*,
   φ(τ_K) = −1 = θ^h). The K-level proportionality of ANCHOR-SWAP carries
   exactly the class-level information.

2. **C2-EXIST (proved mod F1/F2)**: the existence part of ANCHOR-SWAP
   (K3181 C2) — κ_i(a) ∈ GF(q)*, σ(a) ∈ {id, swap} with
   Y_i^{ρa} = κ_i·τ_K·Y_{σ(i)}^a — follows formally from the pair-level
   definition of ρ plus census facts F1 (row ↔ tangent-pair bijection)
   and F2 (tangent classes = the pair's 2 classes), both machine-verified
   q ≤ 23. This closes the existence half of 1100z §8-1.

3. **D-FORM (proved)**: kdet(Y₁,Y₂) = −4sC² (C≠0) / 4A³ (C=0).

4. **KAP-PROD (proved from C2)**: κ₁κ₂ = −(−1)^{flip}·det^{ρa}/(η·det^a);
   ρ-fixed rows: κ₁κ₂ = η^{-1}. The invariant product is an explicit
   rational function of row invariants. Verified 51/51 rows q ≤ 23.

5. **S-CHI (proved)**: C2b χ(κ₁κ₂) = −1 ⟺ χ(det^a·det^{ρa}) = +1
   (crossed) / chN (parallel); for C≠0 pairs χ(s_a·s_{ρa}) = +1 / chN.

6. **T-NEG (proved)**: t_{ρa} = −t_a (from θ^h = −1 and the class shift);
   ρ-fixed rows have t_a = 0. FIXED-CHAR: ρa = a ⟹ 2τ_a ≡ d−h (mod ncls).

7. **S2-LAW (verified, universal)**: s² = A²+BC = α_q·t_a² + β_q —
   exact on all 51 asym rows q = 5..23 (2-parameter fit per prime, all
   further rows genuine predictions) AND on 416 random normalized pairs
   (0 fail), i.e. an algebraic identity of the normalization map, not of
   the census. χ(α_q) = −1, χ(β_q) = chN (7/7). Closed form of
   (α_q, β_q) in model constants: OPEN.

8. **Corollaries (derived from S2-LAW)**: S-SIGN s_{ρa} = s_a (verified
   51/51); C2b automatic for all C≠0–C≠0 pairs (crossed forced when
   q ≡ 3 mod 4).

9. **Structure (verified)**: the τ=0 row has C=0 (7/7 primes); parallel
   rows occur only in mixed (C=0, C≠0) pairs; all 43 C≠0–C≠0 pairs are
   crossed.

## Status discipline

- proved (with paper proofs in notes §1–§6): PHI-EQV, C2-EXIST
  (modulo the two census facts F1/F2, machine-verified), D-FORM,
  KAP-PROD, S-CHI, T-NEG, FIXED-CHAR.
- derived (conditional on S2-LAW): S-SIGN, C2B-NN.
- verified-only: S2-LAW, TAU0-C0, PAR-MIX.
- Verification (51 rows + 416 random pairs, 0 failures) is NOT part of
  the proofs of items 1–6.

## Impact on K3181 RHO-TRANSFER

The remaining unproved ingredients shrink to: (a) C2b for mixed pairs
(involving C=0 rows), (b) the value formula for κ₁ alone (genuinely
K-level, beyond the class shift), (c) the chart rank-1 identity (§8-4),
plus the formal proof of S2-LAW (mechanical via the given
parametrization).
