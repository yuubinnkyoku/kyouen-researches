**Verdict:** the a=24 trade is not dead for *switching*, but probably dead for enlargement/gluing. Connectedness already certifies no proper subtrade inside it; the cheap tests below separate that from completion to a cover, which remains open.

### 1. Nearest catalogue cover containing R — seek new m=4 ◷ <5 min first pass
**Insight:** Catalogue covers already contain 20/24 lines of R (21/24 of A), so the gap is only 4 forced lines — a guided nearest-cover optimisation may succeed where plain feasibility timed out.
**First computation:** Take a catalogue cover C₀ maximising |C₀∩R|. Binary x_L (400 line-vars), per-point Σ_{L∋p}x_L=4 (400 eqs, 8 vars each), x_R=1, x_A=0, minimise Hamming distance to C₀. OR-Tools CP-SAT with C₀ as repair-hint, 5-min first budget, then HiGHS MIP 30 min.
**Cost:** seconds–minutes on one workstation.
**Pitfalls/odds:** Prior forced-side UNKNOWN may reflect genuine infeasibility or weak LP dual bounds; degeneracy is high. ~20% new m=4 (its A-switch gives a second), ~40% a certified distance lower bound. Yield: new m=4.

### 2. Paired completion minimising overlap — seek disjoint 2-cover pair
**Insight:** Anchor the disjoint-pair search on the trade itself: X a 2-cover containing R, Y containing A; minimising |X∩Y| turns an all-or-nothing search into one with a progress signal (incumbent overlap + dual bound).
**First computation:** Binaries x_L,y_L (800), per-point sums =2 for both, x_R=1,x_A=0,y_A=1,y_R=0, z_L≤x_L,z_L≤y_L, minimise Σz_L. Stage A: solve X alone (400 vars, 60 s). Stage B: CP-SAT, 30-min budget.
**Cost:** CP-SAT, tens of minutes.
**Pitfalls/odds:** Coupling is harder than the stalled unseeded two-colour search; local-search energy 24 suggests minimum overlap may be well above 0. <5% disjoint pair, ~10–15% a new asymmetric 2-cover from Stage A, ~30% a bound ≥1 excluding this trade. Yield: disjoint pair, new 2-cover, or negative.

### 3. Mine catalogue differences for a 14–23 trade — seek smaller trade / hybrid ◷ <5 min first pass
**Insight:** Any two catalogue m=4 covers differ by a disjoint union of trades; near neighbours may expose a component smaller than 24 that spread-based searches missed. Switching one component yields a hybrid cover.
**First computation:** Store covers as 400-bit Python ints (+hash set). For 200 sampled covers, compute bit_count overlaps against all 14162, take top-20 neighbours each (~4000 pairs). Symmetric difference → union–find components linked by shared points; record per-side component sizes. Switch any 14–23 component into one parent; check sums and non-membership in hash set.
**Cost:** Python bit operations, minutes.
**Pitfalls/odds:** Random pairs give one giant component; catalogue may be switch-closed under known trades (components ≥24). ~15% sub-24 trade, ~25% new hybrid m=4. Yield: smaller trade or new m=4.

### 4. Structural certificates: internal lines, spectrum, automorphisms ◷ <5 min
**Insight:** Any enlargement keeping both sides must add lines inside the uncovered 208 points (a line meeting S intersects an existing same-side line); and the 8-regular bipartite graph's BBᵀ/spectrum/automorphism group decide whether classification or group constructions are viable.
**First computation:** (a) Enumerate lines with all 8 points in the complement (Python, seconds). Fewer than 28 such lines ⇒ no disjoint-support extension/gluing (needs ≥2×14). (b) Build 24×24 adjacency B; compute BBᵀ off-diagonal distribution, eigenvalues (numpy), Aut(B) via bliss/nauty on the 48-vertex graph. (c) If coordinates available, hyperplane-section counts of the 192-point support over F₇.
**Cost:** <5 min total.
**Pitfalls/odds:** ~80% this certifies the enlargement route dead (expected internal lines ≈ small); ~5% reveals a strongly regular/group structure usable in Ideas 1–2. Yield: proof/negative, possibly a construction seed.

**Bottom line:** Run 4 and 3 immediately (cheap, decisive negatives possible); run 1 next for a new m=4; run 2 only if a single completion (Stage A) succeeds.