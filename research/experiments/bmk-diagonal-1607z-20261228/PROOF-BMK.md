# PROOF-BMK — Theorem BMK: the (m,1^k) B-diagonal spike law

Engine pin: `engine.py` sha256 `952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248`
(1042 bytes). Machine verification: `verify_bmk.py` → `output/output_verify_bmk.txt`,
**TOTAL BAD = 0, ALL PASS** (sha256 of output `615956c31655052d551948aeb6c9c99c44555775488d3e20e1f0531b125dc692`).

## Main result

**Theorem BMK.** Let m ≥ 2, k ≥ 1, z ≥ 0, X = (m, 1^k) (one token of size m plus k
tokens of size 1), and consider the cell H(R, X, z) on the diagonal

  d − z = k − 1   (i.e. d = z + k − 1, R = m + 2k + z − 1, s = m + k),

with parity σ = (m + k) mod 2. Then

  - **prefix** (z < m − 2k):  H = 1 ⊕ σ,
  - **spike** (z = m − 2k):   H = 2  (this cell exists iff m ≥ 2k),
  - **suffix** (z > m − 2k):  H = σ.

The spike position is exactly z = m − 2k: a sandwich in z around the point m − 2k.
For m ≤ 2k − 1 the spike lies at negative z and the whole accessible diagonal
(z ≥ 0) is the suffix, i.e. H = σ everywhere.

The k = 0 slice (X = (m), diagonal d − z = −1) is not new: it is the single-token
diagonal corollary g of K3643 (ST), whose spike sits at z = m = m − 2·0. The law
is therefore uniform in k ≥ 0, with ST covering k = 0; the theorem below proves
k ≥ 1.

### What BMK unifies

- k = 1 is the B(m) diagonal law: the spikes of MW1's (3,1) (K3657), MW3's
  (4,1) (K3659), and the bound−4 census cell (5,1) all sit at z = m − 2.
- k = 2: MW3(0)'s (4,1,1) spike (m=4, z=0) and the bound−4 census cell
  (5,1,1) (m=5, z=1) sit at z = m − 4.
- m = 2: the family (2,1^k) has m − 2k ≤ 0, so BMK predicts σ on the whole
  diagonal for k ≥ 2 and the single spike (2,1)@z=0,d=0 → 2 for k = 1 —
  consistent with the E/S/R/M lines of K3654, where (2,1^k) cells on these
  diagonals are generic.
- The (3,1^k)@z=0 → 2 spike of MW3(0) (K3659) is BMK(m=3, k, z=0) with
  0 = m − 2k ⟺ k = 3/2 — not covered (X = (3,1^k) has m=3, k tokens: the
  spike condition z = m−2k holds at k=3/2, impossible), and indeed that spike
  is a *different* phenomenon (GM M=3, K3656); BMK's (3,1)@z=1 (m−2k = 1) is
  the MW1 spike. The two laws partition the (3,1^k) diagonal observations.

## Proof

Throughout, "the claim" is the BMK value function
  V(m,k,z) = 1⊕σ(m,k) if z < m−2k; 2 if z = m−2k; σ(m,k) if z > m−2k,
where σ(m,k) = (m+k) mod 2. Note the two parities that drive the induction:

  σ(m−1, k) = 1 ⊕ σ(m, k),      σ(m, k−1) = 1 ⊕ σ(m, k).

Children of the cell (R, X, z) with X = (m,1^k), d = z+k−1 (option values are
1 ⊕ child values; recall the option set O and H = mex(O)):

- **A** (m ≥ 3): child (m−1, 1^k)@(z, d), same diagonal → BMK(m−1, k, z).
  **A** (m = 2): child (1^{k+1})@(z, d), all-ones → AO (K3641); d = z+k−1 ≥ 1
  for k ≥ 2 (main domain), and d = 0 only for k = 1, z = 0 (overstocked AO).
- **B** (k ≥ 2): child (m, 1^{k−1})@(z+1, d), child diagonal d−(z+1) = k−2
  → BMK(m, k−1, z+1).
  **B** (k = 1): child (m)@(z+1, d = z), single token → ST (K3643); d ≥ 1 for
  z ≥ 1 (main domain), d = 0 for z = 0 (overstocked ST).
- **C** (z ≥ 1): child (m, 1^k)@(z−1, d−1), same diagonal → BMK(m, k, z−1),
  contributing option 1 ⊕ V(m,k,z−1).

**Well-foundedness.** Order triples (m, k, z) lexicographically. A strictly
decreases m; B keeps m and strictly decreases k; C keeps (m, k) and strictly
decreases z. All recursive calls are to strictly smaller triples, except the
base calls AO (m = 2), ST (k = 1), and the absence of C at z = 0. The
induction is therefore well-founded, and AO/ST are published theorems.

### Case 1: prefix, z < m − 2k (target 1 ⊕ σ)

- A (m ≥ 3): z ≤ m−2k−1, and the child's spike point is (m−1)−2k = m−2k−1.
  - If z < m−2k−1: child prefix → 1⊕σ(m−1,k) = σ.
  - If z = m−2k−1: child spike → 2. (This forces m ≥ 2k+1 when z ≥ 1.)
- B (k ≥ 2): child z′ = z+1 ≤ m−2k < m−2k+2 = m−2(k−1): child prefix →
  1⊕σ(m,k−1) = σ.
  B (k = 1): child z′ = z+1 ≤ m−2k = m−2 < m: ST main/overstocked gives
  1⊕(m mod 2) = σ(m,1) = σ.
- C (z ≥ 1): z−1 < m−2k: child prefix → 1⊕σ: option σ.

Assemble. If z < m−2k−1: O = {σ}: mex = 1⊕σ ✓.
If z = m−2k−1 ≥ 1: O = {2, σ, σ}: mex{σ,2} = 1⊕σ ✓.
If z = 0 (so m ≥ 2k+1, no C): A-child is BMK(m−1,k,0); 0 vs (m−1)−2k = m−2k−1:
prefix (σ) if m ≥ 2k+2, spike (2) if m = 2k+1; B-child = σ. So
m ≥ 2k+2: O = {σ}: mex = 1⊕σ ✓; m = 2k+1: O = {2, σ}: mex = 1⊕σ ✓.

### Case 2: spike, z = m − 2k (target 2; m ≥ 2k)

- A (m ≥ 3): child spike point m−2k−1 < z: child suffix → σ(m−1,k) = 1⊕σ.
  (m = 2, k = 1: AO(1^2, d=0, z=0), overstocked n=2: z=0 ≢ 1 (mod 4) → 0
  = 1⊕σ(2,1) = 1⊕1 ✓.)
- B (k ≥ 2): child z′ = m−2k+1 = m−2(k−1) − 1: child prefix →
  1⊕σ(m,k−1) = σ.
  B (k = 1): child (m)@(m−1, d = m−2), ST main: z′ = m−1 < m →
  1⊕(m mod 2) = σ(m,1) = σ.
- C (z ≥ 1, i.e. m ≥ 2k+1): z−1 < m−2k: child prefix → 1⊕σ: option σ.

Assemble: O = {1⊕σ, σ, σ} = {σ, 1⊕σ}: mex = 2 ✓. (z = 0, m = 2k: no C,
O = {1⊕σ, σ}: mex = 2 ✓.)

### Case 3: suffix, z > m − 2k (target σ)

- A (m ≥ 3): z ≥ m−2k+1 > m−2k−1: child suffix → σ(m−1,k) = 1⊕σ.
  (m = 2, k ≥ 2: AO(1^{k+1}, d = z+k−1, z): main domain d ≥ 1; the mod-4
  conditions fail for every z (they would require 2z ≡ 5 or 2z ≡ 3 mod 4,
  impossible), and the anti-diagonal d = k−z+1 fails (2z = 3), so the value is
  (k+1) mod 2 = 1⊕σ(2,k) ✓. m = 2, k = 1, z ≥ 1: AO(1,1)@d = z ≥ 1, z ≥ 1:
  value 0 = 1⊕σ(2,1) ✓.)
- B (k ≥ 2): child z′ = z+1 vs m−2k+2: z′ = m−2k+2 ⟺ z = m−2k+1 (child
  spike → 2); z′ > m−2k+2 ⟺ z > m−2k+1 (child suffix → σ(m,k−1) = 1⊕σ).
  B (k = 1): child (m)@(z+1, d = z): z+1 = m ⟺ z = m−1 = m−2k+1 (ST spike
  → 2); z+1 > m (ST suffix → (m mod 2) = 1⊕σ(m,1) = 1⊕σ).
- C (z ≥ 1): z−1 vs m−2k: z−1 = m−2k ⟺ z = m−2k+1 (child spike → option
  3); z−1 > m−2k (child suffix σ → option 1⊕σ).

Assemble. If z = m−2k+1 (≥ 1 here): O = {1⊕σ, 2, 3}: mex = σ ✓
(σ=0: mex{1,2,3}=0; σ=1: mex{0,2,3}=1).
If z > m−2k+1: O = {1⊕σ, 1⊕σ, 1⊕σ}: mex = σ ✓.
If z = 0 (no C; forces m < 2k, i.e. m ≤ 2k−1, and k ≥ 2 since k=1,z=0 is
prefix or spike): A-child suffix → 1⊕σ; B-child BMK(m, k−1, 1): 1 vs
m−2k+2: spike (2) if m = 2k−1, suffix (1⊕σ) if m < 2k−1.
m = 2k−1, z = 0: O = {1⊕σ, 2}: mex = σ ✓ (σ = (3k−1) mod 2; k ≥ 2:
σ=1 → mex{0,2}=1 ✓; σ=0 → mex{1,2}=0 ✓).
m < 2k−1, z = 0: O = {1⊕σ, 1⊕σ}: mex = σ ✓.

This closes all cases; every cell of the diagonal d−z = k−1 with m ≥ 2,
k ≥ 1, z ≥ 0 satisfies BMK. ∎

## Machine verification (verify_bmk.py)

- **L0**: AO classifier (main + overstocked) vs engine: 2744 cells, 0 bad.
- **L0b**: ST classifier (main + overstocked) vs engine: 3528 cells, 0 bad.
- **BMK statement**: engine vs claim, m ∈ [2,14], k ∈ [1,8], z ∈ [0,12]:
  1352 cells, 0 bad.
- **BMK KERNEL**: option-level audit of the hand proof, m ∈ [2,10],
  k ∈ [1,6], z ∈ [0,10]: 594 cells. For each cell the three child predictions
  (A: BMK(m−1)/AO, B: BMK(m,k−1)/ST, C: BMK(m,k,z−1)) are checked against
  engine values of the children, and mex(preds) is checked against both the
  engine value and the claim. 0 bad.
- **X1**: k = 0 slice (ST diagonal g) as observation: m ∈ [2,12],
  z ∈ [0,11]: sandwich with spike at z = m holds, 0 bad (this is ST's
  corollary, not new).
- **X2**: agreement with published cells: MW1 (3,1)@z=1,d=1 = 2; MW3
  (4,1)@z=1,d=1 = 0, (4,1)@z=2,d=2 = 2, (4,1,1)@z=0,d=1 = 2; BMK m=2,k=1
  spike (2,1)@z=0,d=0 = 2; bound−4 census (5,1)@z=3,d=3 = 2 and
  (5,1,1)@z=1,d=2 = 2. All match.

## Scope and limitations

- BMK is proved for the single diagonal d−z = k−1 of X = (m,1^k) only. Other
  diagonals of the same X (e.g. the C-diagonal behaviour studied in
  K3654/K3656) are governed by different laws.
- The theorem is a closed form for H, not for winning moves; it says nothing
  about which option realises the value.
- The machine check is a finite audit of the induction step on a bounded box
  plus the full hand proof above; the hand proof covers all (m,k,z).
- The k = 0 slice is ST's corollary g (K3654/K3643 lineage), included only as
  a consistency observation (X1).
