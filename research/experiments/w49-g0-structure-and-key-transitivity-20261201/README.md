# w49: G0 structure theorem (N = P0 = K ⋊ L for ALL prime powers q) and P1–P6 key transitivity

Kit for **K1515**. Date: 2026-12-01. Lane: 高速レーン (fast lane). No branches/PRs; direct to main.

## Results (all proved for every prime power q, characteristic-free; see w49-PROOF.md)

1. **Structure theorem**: P0 = K ⋊ L with K = {κ(c0,c2,x3)} (|K| = q³, explicit group law),
   L = full lift of SL(2,q) fixing e1,p0 pointwise (|L| = q(q²−1)), K ⊴ P0 via the
   conjugation formula l κ l⁻¹ = κ(M⁻ᵀ(c0,c2), x3), K ∩ L = 1, and
   **N = P0 = K ⋊ L, |G0| = q⁴(q²−1)**.
   - Closes K1511 open case (b): even-q constructive proof (previous proof was odd q only).
   - K = ker(P0 → Sp(H/⟨p0⟩) ≅ SL(2,q)).
2. **Refinement / correction found this round** (recorded in K1515): the working claim
   "L = ⟨τ_{e0},τ_{e2}⟩ ≅ SL(2,q)" is **false for q = p^k, k ≥ 2** (word entries stay in F_p;
   machine: |⟨τ_{e0},τ_{e2}⟩| = 6 for q = 4, not 60). Fixed by defining L as the full lift and
   proving L ≤ N via explicit τ-words for every elementary E12(a), E21(b) (char 2: Frobenius
   square roots; odd: differences of squares), plus classical SL(2,q) generation. Consequence:
   any N-BFS from few generators is only valid for prime q; the full-generator BFS (q ≤ 5)
   and the word proof supersede it.
3. **P1–P6 key transitivity** (closes K1507 open item (a)): explicit constructions in
   κ and liftL send every pair of each key to its canonical target; orbit-count formula
   #keys = q+4 (odd) / 2q+3 (even) and all key-size closed forms (sum = C(q³+q²+q,2))
   now hold universally, machine-confirmed by full census q ≤ 13 and full construction
   verification q ≤ 9.

## Files

- `w49.js` — self-contained verifier (no deps), GF(2,3,4,5,7,8,9,11,13,16,17,19).
- `w49-PROOF.md` — full proof with lemmas 1–12, theorems 1–2, disclosure of machine scope.
- `outputs/w49_q*.txt` — one output per q, all **PASS** (ALL OK).

## Verification status

- q = 2,3,4,5: additionally full N-BFS from ALL q³ transvection generators (|N| = q⁴(q²−1)),
  K ⊆ N, L ⊆ N complete.
- All q: field axioms (all triples), |K|, K group law, σ_w formula, |L| (enumerated SL(2,q)),
  conj formula, |K∩L| = 1, elementary-lift τ-words (all a), KL closure, all τ_u symplectic
  fixing p0, R1/R2/R3 κ-words, census (q ≤ 13 full), constructions (q ≤ 9 full; else
  300 sampled pairs/key, both orders).
- **Not run here**: repo check.py / build.py (repo not present in this sandbox). N-BFS is
  q ≤ 5 only (full generator set). |P0| = q⁴(q²−1) cited as classical (Sp transitive on
  nonzero vectors). See w49-PROOF.md §4.

## Standing conventions (standard board)

Standard 11×11 empty board, 19 roots, two-stone roots {60,27}, third move {100,108}: all
closure classes remain UNKNOWN; this kit consumes no verdicts and measures no k-chains.
WIN-line adjudication remains with the chain owner.
