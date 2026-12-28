# PROOF3 — Band-end characterization: the shape theorem modulo one cell

Session: 1100z fast lane, 2026-12-28 (third stage). Companion to PROOF2.md (C2/DC/CB/F1).
Conventions as in PROOF.md/PROOF2.md. This file proves the **entire diagonal shape theorem**
except a single cell value (BE3), and reduces BND-OD to that one cell.

## 1. Diagonals, anchors, heights

Fix X and a diagonal δ = d − z.
- **Type D** (δ ≤ 0): the diagonal meets the in-domain column at the anchor (0, −δ); height of (d, z) is h = d.
- **Type Z** (δ ≥ 1): the diagonal starts at the z = 0 cell (δ, 0) (out of domain, no C-entry); height of (d, z) is h = z.
In both cases the C-chain descends the diagonal: Cval of the cell at height h ≥ 1 is the value at height h−1 (for type Z at h = 1 the Cval is the z = 0 anchor; at h = 0 there is no C-entry).

Anchor value = value at height 0. Three cases: anchor-u, anchor-2, anchor-p.

## 2. The band L and below-band values (BE1) — proven

For an **anchor-u** diagonal define **L := the first height h ≥ 1 with child-S at h** (child value = p(child) = u(X)); if none exists in range, the diagonal is all-u (no band-end).

**BE1.** Values at heights 1..L−1 are u(X).
*Proof.* Induction on h. v(h) = u ⟺ u ∉ S ∧ {0..u−1} ⊆ S. u ∉ S ⟺ ¬child-S ∧ Cval ≠ p: ¬child-S holds for h < L by definition of L; Cval = v(h−1) = u ≠ p by induction (base h = 1: Cval = anchor = u). For u = 1: 0 = p ∈ S via the C-entry = 1 XOR Cval = 1 XOR u = p (z ≥ 1 at h ≥ 1 in both types). ∎ (No DC needed.)

## 3. The band-end (BE2) — proven

**BE2.** At h = L: child-S exists (by definition), Cval = v(L−1) = u, the C-entry = p ∈ S, and u ∈ S via child-S; hence v(L) ∈ {2} ∪ {≥ 3}, and v(L) = 2 ⟺ ¬child-T. Also v(L) ≠ p (p ∈ S) and v(L) ≠ u (u ∈ S).
*Proof.* Immediate from BE1 and mex. ∎

## 4. Above-band stability (BE4) — proven

**BE4.** Values at all heights h > L are p(X).
*Proof.* At h = L+1: DC at X gives deviation ⟺ Cval = u; Cval = v(L) ∈ {2, ≥3} ≠ u, so ¬deviation, v(L+1) = p. (This step does not need v(L) = 2, only v(L) ≠ u — so BE4 is independent of BE3.) At h = L+2: Cval = v(L+1) = p, so CB gives v(L+2) = p; inductively Cval = p forever, CB gives p forever. ∎

## 5. Anchor-2 and anchor-p diagonals (BE6, BE7) — proven

**BE6.** Anchor-2: v(0) = 2, v(h) = p for h ≥ 1. *Proof:* h = 1 is C2 (anchor 2 ⟹ next cell stable); h ≥ 2: Cval = p, CB chain. ∎
**BE7.** Anchor-p: v(h) = p for all h ≥ 1. *Proof:* Cval(1) = anchor = p, CB; inductively. ∎

## 6. The open cell (BE3) and the final equivalence

**BE3 (open).** v(L) = 2 at the band-end — equivalently ¬child-T at h = L.

**Theorem (BE5 reduction).** BND-OD (all values ≤ 2) ⟺ BE3.
*Proof.* (⟸) By BE1/BE2/BE4/BE6/BE7 every value is in {p, u, 2} provided v(L) = 2 at band-ends; anchors are ≤ 2 by in-domain boundedness (K3633). (⟹) If BE3 fails at some band-end, v(L) ≥ 3 there. ∎

So the entire boundedness question is now **one cell value**: the value at the first child-S height of each anchor-u diagonal.

## 7. The L-recursion — proven

**Recursion.** L_X(δ) = 1 + min( min_A L_Y(δ), min_B L_Y(δ−1) − (δ ≥ 1 ? 1 : 0) ) for anchor-u diagonals.
*Proof.* child-S at height h via A-child Y ⟺ Y stable at height h on Y's diagonal δ ⟺ h > L_Y(δ) (child shape BE1/BE2/BE4: values at h ≤ L_Y are ≠ p(Y), values above are p(Y); this uses only v(L_Y) ≠ p, true whether v(L_Y) = 2 or ≥ 3). The first such h over A-children is 1 + min_A L_Y(δ). B-children sit at slot (d, z+1): on Y's diagonal δ−1 at height h (type D) resp. h+1 (type Z), giving 1 + min_B L_Y(δ−1) (type D) resp. min_B L_Y(δ−1) (type Z: first h with h+1 > L_Y(δ−1) is h = L_Y(δ−1)) — the −1 offset. ∎

## 8. The ±1 law — both bounds proven, middle open

**Law (empirical, s ≤ 10: 0 exceptions).** For A-children Y of X on an anchor-u diagonal: L_Y(δ) ∈ {L_X(δ) − 1, L_X(δ) + 1}. Similarly B-children: L_Y(δ−1) ∈ {L_X, L_X + 2} (type D), L_Y(δ−1) ∈ {L_X + 1 ± 1} (type Z).

*Lower bound (proven).* L_Y(δ) ≥ L_X − 1: the recursion gives every child eff ≥ min eff = L_X − 1. ∎
*Upper bound (proven).* L_Y(δ) ≤ L_X + 1: if L_Y ≥ L_X + 2 then Y is in-band at height L_X + 1, so Y's value there is u(Y) = p(X): child-U at X's cell (L+1); but BE4 gives v(L+1) = p, so p ∉ S: contradiction. ∎
*Middle exclusion (open).* L_Y(δ) = L_X(δ) is exactly the child-T-at-band-end configuration (Y's value at height L_X is 2), i.e. ¬BE3. So the middle exclusion ⟺ BE3 ⟺ BND-OD.

## 9. Machine verification

- `bandend.py S H`: BE1–BE7 over all X (s ≤ 11), δ ∈ [−6, 6], h ≤ 12: **all BAD = 0** (428 anchor-u diagonals with band-ends, 375 anchor-2, 1719 anchor-p).
- `Leq.py S H`: the ±1 law, s ≤ 10, δ ∈ [−5, 5]: histograms exactly {−1: 146, +1: 102} (A), {−1: 34, +1: 40} (B type D), {−1: 48, +1: 7} (B type Z); **0** occurrences of the middle value.
- `audit_c2.py 14 11 15` (PROOF2): BND/L-NSA 0 violations at s ≤ 14.

Status summary: shape theorem proven modulo BE3; BND-OD ⟺ BE3 ⟺ the middle exclusion of the ±1 law. The remaining open question is a single mex value at one height per anchor-u diagonal.
