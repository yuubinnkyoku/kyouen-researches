# PROOF2 — The Grandchild Theorem (C2), full diagonal characterization (DC), and the final reduction BND-OD ⟸ L-NSA

Session: 1100z fast lane, 2026-12-28 (second stage). Companion to PROOF.md (K3634/K3635).
All engine conventions as in PROOF.md: `A_X(d,z) := H(s+d, X, z)`, `p(X) = s mod 2`, `u(X) = 1 XOR p(X)`,
child kinds A (token t≥2 → t−1), B (remove a 1 → z+1), C (z≥1 → z−1, entry value `1 XOR A_X(d−1,z−1)`),
`v = mex(S)` over deduplicated option values.

## 0. Statuses and the value calculus

For a cell (X, z, d) with child Y at slot w (A: w=z; B: w=z+1), child value `c = A_Y(d,w)`:

- **child-S(Y)**: `c = p(Y) = u(X)` (stable child)
- **child-U(Y)**: `c = u(Y) = p(X)` (deviating child)
- **child-T(Y)**: `c = 2`

Calculus (mechanical): `v ≥ 3 ⟺ {p, u, 2} ⊆ S ⟺ child-T ∧ (p ∈ S) ∧ (u ∈ S)`, where
`p ∈ S ⟺ child-U ∨ Cval = u` (C-entry `= 1 XOR Cval`; only at z ≥ 1) and
`u ∈ S ⟺ child-S ∨ Cval = p`.

## 1. Lemma F1 (child-U downward)

**F1.** child-U at (X,z,d) — child Y at slot w with `A_Y(d,w) = u(Y)` — implies `A_Y(d−1, w−1) = u(Y)` (for w ≥ 1, d ≥ 1).

*Proof.* `A_Y(d,w) = u(Y) ≠ p(Y)`: Y deviates at (d,w). By DC at Y (sum s−1, outer induction; see §4 for the dependency order): deviation ⟺ `Cval(Y) = A_Y(d−1,w−1) = u(Y)`. ∎

## 2. Lemma CB (Cval = p ⟹ stable)

**CB.** If `Cval(X) := A_X(d−1, z−1) = p(X)` (z ≥ 1, d ≥ 1), then `A_X(d,z) = p(X)`.

*Proof.* Suppose `v = A_X(d,z) ≠ p(X)`; then `p(X) ∈ S`, and since `Cval ≠ u(X)`, the entry `p(X) ∈ S` must come from a child-U: some child Y′ at slot w′ with `A_Y′(d,w′) = u(Y′) = p(X)`. F1 at Y′ (sum s−1): `A_Y′(d−1, w′−1) = p(X)`. Slot check: A-child (w′=z): `w′−1 = z−1`; B-child (w′=z+1): `w′−1 = z`. In both cases `A_Y′(d−1, w′−1)` is an option value of X's cell (d−1, z−1) (A-child at slot z−1 resp. B-child at slot z... for the B case the option slot of X's cell (d−1,z−1) at stock z−1 is (d−1, z) ✓). Hence `p(X) ∈ S(X's cell (d−1,z−1))`, so that cell's value `Cval ≠ p(X)` — contradicting the hypothesis. ∎

## 3. Theorem C2 (Grandchild Theorem)

**C2.** For all X, z ≥ 1, d ≥ 1: `A_X(d−1, z−1) = 2 ⟹ A_X(d, z) = p(X)`.

*Proof.* Strong induction on s = s(X). Assume C2, CB, F1, DC hold at all sums < s (dependency order justified in §4). Let the **2-cell** be X's cell (d−1, z−1) with value 2.

**(i) child-S at the 2-cell exists.** `v(2\text{-}cell) = 2 = mex(S) ⟹ {p(X), u(X)} ⊆ S`. The value `u(X) ∈ S` comes from a child or from the C-entry of the 2-cell. The C-entry of the 2-cell is `1 XOR A_X(d−2, z−2)` (d ≥ 2, z ≥ 2), or `1 XOR H(s−1, X, z−2)` (d = 1, z ≥ 2), or absent (z = 1).
  - d ≥ 2, z ≥ 2: C-entry `= u(X) ⟺ A_X(d−2,z−2) = p(X)`, excluded by CB at X's cell (d−1, z−1).
  - z = 1: no C-entry at the 2-cell.
  - d = 1, z ≥ 2: the 2-cell is the in-domain anchor (0, z−1) with `H(s, X, z−1) = 2`. By TSI, `H(s,X,z−1) = H(s−(z−1), X, 0)` if z−1 even, `= H(s−(z−1), X, 1)` if z−1 odd; by E0 (f_t = 2 ⟹ t odd) and E1 (h_t = 2 ⟹ t even) [K3633], s even forces the anchor ≠ 2. So s is odd, `p(X) = 1`, `u(X) = 0`. C-parity [K3633]: `H(s−1, X, z−2) ≡ H(s, X, z−1) ≡ 0 (mod 2)`, so the C-entry `= 1 XOR {0,2} ∈ {1,3} ∌ 0 = u(X)`.
  In all cases the C-entry ≠ u(X), so `u(X) ∈ S(2\text{-}cell)` via a **child-S**: ∃ W₀ ∈ ch(X) at the 2-cell's slot (A: (d−1, z−1); B: (d−1, z)) with value `p(W₀) = u(X)`.

**(ii) suppose child-U above**: ∃ Y ∈ ch(X) at slot (d, w), w = z (A) or z+1 (B), with `A_Y(d,w) = u(Y) = p(X)`.

**(iii) Y ≠ W₀.** If Y = W₀: Y deviates at (d,w) (value u(Y) ≠ p(Y)), so DC at Y (sum s−1) gives `A_Y(d−1, w−1) = u(Y)`; but Y = W₀ is child-S at the 2-cell, i.e. `A_Y(d−1, w−1) = p(Y)` (slot match: A: w−1 = z−1; B: w−1 = z), and `p(Y) ≠ u(Y)`. Contradiction.

**(iv) common grandchild Z.** Four subcases (B-child requires 1 ∈ X):
  - **A1** (Y A-child on x, W₀ A-child on y, x ≠ y by (iii)): `Z = X[x→x−1, y→y−1] ∈ A(Y) ∩ A(W₀)`.
  - **A2** (Y A-child on x, W₀ B-child): `Z = X[x→x−1] \ {1} ∈ B(Y) ∩ A(W₀)` (1 ∈ X since W₀ is a B-child).
  - **A3** (Y B-child, W₀ A-child on y): `Z = X[y→y−1] \ {1} ∈ A(Y) ∩ B(W₀)`.
  - **A4** (Y B-child ∧ W₀ B-child): Y = W₀ = X\{1}, excluded by (iii).
  Single-child X (e.g. X=(k) or X=(1,1)): (iii) already contradicts (ii).

**(v) via Y.** `A_Y(d,w) = u(Y)` ⟹ `u(Y) ∉ S(Y's cell (d,w))` (mex self-exclusion) ⟹ ¬child-S(Y) ⟹ Z's value at Y's slot ≠ p(Z).

**(vi) via W₀.** `A_W₀(2\text{-}cell slot) = p(W₀)` ⟹ `p(W₀) ∉ S(W₀'s cell)` ⟹ ¬child-U(W₀) ⟹ Z's value at W₀'s slot ≠ u(Z).

**(vii) slot table.** Z's cell addressed by Y (call it the Y-slot) and the Cval of that cell is Z's value at W₀'s slot:

| subcase | Y-slot (via Y) | W₀-slot (via W₀) | Cval of Z's Y-slot cell |
|---|---|---|---|
| A1 | (d, z) | (d−1, z−1) | `A_Z(d−1, z−1)` ✓ |
| A2 | (d, z+1) | (d−1, z) | `A_Z(d−1, z)` ✓ |
| A3 | (d, z+1) | (d−1, z) | `A_Z(d−1, z)` ✓ |

In every subcase `Cval(Z at Y-slot) = A_Z(W₀-slot)`.

**(viii) DC at Z (sum s−2) closes.** By (vi), `Cval(Z at Y-slot) ≠ u(Z)`. By DC at Z, deviation at the Y-slot would force `Cval = u(Z)`; hence Z is stable there: `A_Z(Y-slot) = p(Z)`. This contradicts (v). ∎

## 4. Dependency order (no circularity)

Within a fixed sum σ, the statements used are:

- `C2(σ, d)` uses: CB(σ) [⟸ F1(σ) ⟸ DC(σ−1)], DC(σ−1) [step (iii),(v)], DC(σ−2) [step (viii)].
- `DC(σ, d)` (⟸ direction is free: Cval = u ⟹ C-entry = p ∈ S ⟹ deviation) uses for ⟹: C2(σ, d) (kills Cval = 2) and the observation that the remaining escape "cell below ≥ 3" is exactly a triple (child-U ∧ child-S ∧ child-T) at the cell below.
- Hence, below a **minimal H > 2 counterexample** (in the (s, d) lex order), all values are ≤ 2, so DC, C2, CB, F1 all hold at every cell strictly below it, and the proofs above are unconditional in that region.

## 5. The final reduction: BND-OD ⟸ L-NSA (alone)

**L-NSA.** At every deviation cell (value ≠ p(X)), the children do not mix S and T: ¬(child-S ∧ child-T).

**Theorem.** L-NSA ⟹ BND-OD (H ≤ 2 at every out-of-domain cell).

*Proof.* Suppose a minimal counterexample (s, d)-lex: cell (X, z, d) with `v ≥ 3`, all cells below it ≤ 2. By the calculus (§0): child-T ∧ `u ∈ S` ∧ `p ∈ S`. CB (which holds here, as its proof only reaches cells below) excludes Cval = p, so `u ∈ S` via **child-S**. For `p ∈ S`: child-U or Cval = u.
  - If Cval = u: the cell deviates (C-entry = p ∈ S) with child-S ∧ child-T — an L-NSA violation.
  - If child-U (and Cval ≠ u): Cval ∈ {2, p} is excluded by C2 and CB (both valid here), so this case is impossible; if z = 0 there is no Cval and the cell deviates via child-U, with child-S ∧ child-T — again an L-NSA violation.
Every minimal counterexample violates L-NSA. ∎

**Corollary (sharpened K3635).** The gap for BND-OD shrinks from {L-CU (c=2 case), L-NSA} to **{L-NSA} alone**: the c=2 case of L-CU is C2 (§3), the c=p case is CB (§2), and DC (§4) is the full characterization `deviation ⟺ Cval = u` wherever values below are ≤ 2.

## 6. Consequences for the L-framework

With DC established (relative to BND-below), the L-framework of L_framework.py/L_verify.py becomes theorem-grade:

- **Shape**: along a diagonal δ = d−z with anchor value a (u / 2 / p), cells at height h from the anchor are: h < L → u, h = L → 2, h > L → p (L = u-run length; anchor p ⟹ all p; anchor 2 ⟹ 2 sits at the anchor itself).
- **L-recursion**: `L_X(δ) = 1 + min(min_A L_Y(δ), min_B L_Y(δ−1) − (δ ≥ 1 ? 1 : 0))` (type-Z vs type-D B-offset), anchor-u ⟺ L ≥ 1.
- **Lipschitz**: A-children `|L_Y(δ) − L_X(δ)| ≤ 1`; B-children `L_Y(δ−1) ≤ L_X(δ) + 2` (type Z) resp. `≤ +1` (type D). The upper bound for A-children is exactly C2.

## 7. Machine verification

`audit_c2.py S Z D` verifies, by direct engine evaluation:

- T-DC (both directions), T-C2, T-CB, T-F1, T-LNSA, T-NT0, T-BND, T-E0E1 — see header of the script.
- Run `audit_c2.py 12 10 13`: all BAD = 0 (38,753 cells).
- Run `audit_c2.py 14 11 15`: all BAD = 0 (91,260 cells; 3,727 DC-forward, 4,141 F1, 4,154 deviation cells).
- L-package (L_verify.py): 12 checks, 0 violations (s ≤ 11, |δ| ≤ 5, h ≤ 26).

Verification status: the finite checks confirm the statements empirically; the proofs in §1–§5 are the mathematical content and are written to be checkable line by line. L-NSA remains a conjecture (0 violations at s ≤ 14); it is now the **single** remaining input for BND-OD.
