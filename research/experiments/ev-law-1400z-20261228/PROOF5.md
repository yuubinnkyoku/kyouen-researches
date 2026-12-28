# PROOF5 — The EV law: both z=0 laws at once, and the completion of BND-OD

Session: 1400z fast lane, 2026-12-28. Companion to PROOF4 (K3639, the reduction of
BND-OD to the two z=0 laws) and to PROOF3 (K3637, band-end characterization). This
package:

1. proves the **EV theorem**: at even R = s(X)+d, no out-of-domain option set contains
   both 0 and 1 — by a direct lexicographic induction on (s(X), d) with a five-case
   witness descent. The proof uses **no counterexample order, no band machinery, no
   TSI, no JD pairs** — only mex self-exclusion, the in-domain parity base (K3633),
   and the parity alternation of R along options,
2. derives the **parity-binary structure (PBS)**: even R ⟹ H ∈ {0,1}; odd R ⟹
   H ≤ 2 with every option in {0,1}, and H = 2 ⟺ the option set is exactly {0,1},
3. closes **both** laws PROOF4 §9 left open — T2Z0/E0-OD and Z1 — and with them
   **BND-OD entirely**: H(R, X, z) ≤ 2 for every cell of every position
   (in-domain by K3633, out-of-domain by PBS),
4. upgrades every PROOF4 result that was conditional on T2Z0 (E1-OD, PAR-Z,
   BND-OD(z ≥ 1)) to unconditional,
5. machine-verifies all of it over four ranges, with an independent bottom-up DP
   cross-check of the engine and law-side tamper tests.

## 1. Setup

Positions are finite multisets X of positive-integer tokens; s(X) = sum. The engine
(pinned `engine.py`, mirror of the canon `engine.js`): H(0, X, z) = 0 and, for R ≥ 1,
H(R, X, z) = mex of the option set assembled from

- **A** (token value x ≥ 2, one child per distinct value): H(R−1, X[x→x−1], z);
- **B** (a 1-token, if present): H(R−1, X∖{1}, z+1);
- **C** (z ≥ 1): 1 XOR H(R−1, X, z−1).

**Cells.** For d ≥ 1 and z ≥ 0 the *cell (d, z) of X* is the state
v(X, d, z) := H(s(X)+d, X, z), with budget R = s(X)+d. Out-of-domain cells are exactly
the d ≥ 1 cells (R > s(X)); in-domain cells (R ≤ s(X)) are the d ≤ 0 cells and are
fully characterized by K3633. The **option set** S(X, d, z) of a cell is

- A-children: the cells (d, z) of the positions X[x→x−1] (one per distinct value x ≥ 2),
- B-child (if 1 ∈ X): the cell (d, z+1) of X∖{1},
- C-entry (if z ≥ 1): 1 XOR v(X, d−1, z−1),

and v(X, d, z) = mex(S(X, d, z)). Every option of a cell with budget R is a cell with
budget R−1: A/B-children live at positions of sum s(X)−1, the C-entry at the same
position but column d−1. So **options alternate the parity of R**. This alternation,
not any diagonal structure, is the engine of the proof.

**Lemma T1 (mex self-exclusion).** v(X, d, z) ∉ S(X, d, z). In particular:

- (T1A) v(X, d, z) ≠ v(X[x→x−1], d, z) for every token value x ≥ 2 of X;
- (T1B) if 1 ∈ X: v(X, d, z) ≠ v(X∖{1}, d, z+1);
- (T1C) if z ≥ 1: v(X, d, z) ≠ 1 XOR v(X, d−1, z−1).

*Proof.* mex(S) ∉ S, and each right-hand side is an entry of S. ∎

Two children remarks used repeatedly: two distinct A-children decrement different
token values (dedup is by value); the A-children of a position and its B-child are
always distinct positions (an A-child keeps the token count, the B-child drops it).

## 2. The in-domain parity base (from K3633)

**Lemma IDP.** For every position X, all 0 ≤ R ≤ s(X), z ≥ 0:
H(R, X, z) = 2 ⟹ R odd. Equivalently: in-domain even-R cells are binary {0,1}.

*Proof.* K3633 proves in-domain boundedness (H ≤ 2), E0 (f_t = 2 ⟹ t odd; z = 0 row,
R = t), E1 (h_t = 2 ⟹ t even; z = 1 row, R = t+1 odd), and TSI
(H(R, X, z) = H(R−2, X, z−2) for 2 ≤ R ≤ s(X), z ≥ 2), which chains every z ≥ 2 cell
to a z ∈ {0,1} cell of the same R-parity, within the in-domain budget. The base
values H(0, ·, ·) = 0, H(1, X, z ≥ 1) = 2 (B0; R = 1 odd), H(2, X, z ≥ 2) = 0 (B1),
H(3, X, z ≥ 3) = 2 (B2; R = 3 odd) are all 2-free at even R. So an in-domain 2 always
sits at odd R. ∎

(Machine: T2A-IDOM, 0 violations over all in-domain cells at s ≤ 14, z ≤ 8 and
s ≤ 17, z ≤ 5.)

## 3. The EV theorem

**Theorem EV.** For every position X, every d ≥ 1, z ≥ 0 with R = s(X)+d **even**:
the option set S(X, d, z) does not contain both 0 and 1.

*Proof.* Induction on (s(X), d) lexicographic (z free). Hypothesis at the point of
proof: EV holds for every cell (d′ ≥ 1, z′ ≥ 0) of every position Y with
(s(Y), d′) < (s, d) lexicographic, where s = s(X); hence, by Lemma VL below, every
**even-R** cell with (s′, d′) < (s, d) — out-of-domain or in-domain (Lemma IDP) —
has value in {0,1}.

**Lemma VL (value law).** If EV holds at an even-R cell, its value lies in {0,1}:
mex(S) ∉ S and ¬(0, 1 ∈ S) force mex(S) ≤ 1. ∎

Now suppose, for contradiction, 0 ∈ S(X, d, z) and 1 ∈ S(X, d, z) at even R = s+d.
Each of the two values has a witness:

- **A-witnesses**: an A-child Y₀ = X[x₀→x₀−1] with v(Y₀, d, z) = 0 (resp. an A-child
  Y₁ with value 1);
- **B-witness**: the B-child Y_B = X∖{1} with v(Y_B, d, z+1) = 0 resp. 1 (a single
  cell, so it witnesses at most one of the two values);
- **C-witness**: the C-entry 1 XOR w with w = v(X, d−1, z−1) (requires z ≥ 1); it
  equals 0 iff w = 1, and equals 1 iff w = 0. (w itself is an odd-R cell of the same
  position X at column d−1; the proof below only ever uses the *given value* of w,
  never a law at (s, d).)

**Case (A, A).** Y₀ ≠ Y₁, hence x₀ ≠ x₁. Let G = X[x₀→x₀−1, x₁→x₁−1] (sum s−2).
G is an A-child of Y₀ (decrement x₁ in Y₀) and an A-child of Y₁ (decrement x₀), so
T1A twice gives v(G, d, z) ∉ {0, 1}. But G's cell (d, z) has budget R−2 even and
(s−2, d) < (s, d), so VL gives v(G, d, z) ∈ {0, 1}. Contradiction.

**Case (A, B).** Y₀ an A-child with v(Y₀, d, z) = 0; the B-child with
v(Y_B, d, z+1) = 1. Let W = X[x₀→x₀−1]∖{1} (sum s−2; the 1-token exists since the
B-child does). W is the B-child of Y₀, so T1B gives v(W, d, z+1) ≠ v(Y₀, d, z) = 0.
W is an A-child of Y_B (the x₀-token, x₀ ≥ 2, survives the 1-removal), so T1A at the
(d, z+1)-cell of Y_B gives v(W, d, z+1) ≠ v(Y_B, d, z+1) = 1. The cell (d, z+1) of W
has budget R−2 even and (s−2, d) < (s, d): VL gives v(W, d, z+1) ∈ {0, 1}.
Contradiction.

**Case (B, A).** Symmetric: W = X[x₁→x₁−1]∖{1} is the B-child of Y₁ (T1B:
v(W, d, z+1) ≠ 1) and an A-child of Y_B (T1A: v(W, d, z+1) ≠ 0); VL at even R−2.
Contradiction.

**Case (C, A) — the C-entry witnesses 1 (w = 0), an A-child witnesses 0.**
Since w = v(X, d−1, z−1) = 0 = mex(S(X, d−1, z−1)), we have 0 ∉ S(X, d−1, z−1).
Every A-child Y of X contributes its cell (d−1, z−1) to that option set, so
v(Y, d−1, z−1) ≠ 0; these cells have budget R−2 even and (s−1, d−1) < (s, d), so
VL/IDP give v(Y, d−1, z−1) ∈ {0,1}, hence v(Y, d−1, z−1) = 1 for **every** A-child Y.
In particular v(Y₀, d−1, z−1) = 1, so the C-entry of the cell (d, z) of Y₀ is
1 XOR 1 = 0 ∈ S(Y₀, d, z). But the witness says v(Y₀, d, z) = 0, and mex
self-exclusion forbids 0 ∈ S(Y₀, d, z). Contradiction.

**Case (C, B) — w = 0, the B-child witnesses 0.** Same forcing at the B-entry: the
B-child of the cell (d−1, z−1) of X is the cell (d−1, z) of Y_B = X∖{1}, so
v(Y_B, d−1, z) ≠ 0 and (budget R−2 even, (s−1, d−1) < (s, d)) v(Y_B, d−1, z) = 1.
The C-entry of the cell (d, z+1) of Y_B is 1 XOR 1 = 0 ∈ S(Y_B, d, z+1), contradicting
v(Y_B, d, z+1) = 0. Contradiction.

**Case (C, A) with w = 1 — the C-entry witnesses 0, an A-child witnesses 1.**
Since w = 1 = mex(S(X, d−1, z−1)), we have 1 ∉ S(X, d−1, z−1), so every A-child Y has
v(Y, d−1, z−1) ≠ 1, and VL/IDP (budget R−2 even) force v(Y, d−1, z−1) = 0. Then the
C-entry of the cell (d, z) of the 1-witness Y₁ is 1 XOR 0 = 1 ∈ S(Y₁, d, z),
contradicting v(Y₁, d, z) = 1. Contradiction.

**Case (C, B) with w = 1.** Same: v(Y_B, d−1, z) = 0, so the C-entry of the
(d, z+1)-cell of Y_B is 1 XOR 0 = 1 ∈ S(Y_B, d, z+1), contradicting
v(Y_B, d, z+1) = 1. Contradiction.

**Cases (B, B) and (C, C).** Impossible: the B-child is a single cell and the
C-entry a single value; neither can witness both 0 and 1. ∎

**Remarks on the proof.**

- The descent is two-level (sum s−2) in the A/B cases and one-level (sum s−1,
  column d−1) in the C cases; every cell used sits strictly below (s, d) in the
  lexicographic order, so the induction is well-founded. The witness values
  themselves (0/1 at children, w ∈ {0,1}) are *hypotheses of the contradiction*, not
  induction facts.
- The C-entry of an **odd**-R cell references an even-R cell of the *same* position
  (column d−1). This is why the induction is on (s, d) lexicographic and not on s
  alone: the odd-R value law (Theorem PBS below) needs VL at (s, d−1, ·), which the
  lex order supplies. The EV cases themselves never use a law at (s, d).
- The in-domain boundary d = 1 needs no special case: the C-entry then references
  column 0, where Lemma IDP supplies the even-R binary law.
- Contrast with PROOF4 §11(d): the failed ports (JD pairs, C-parity, TSI) are all
  absent here. The proof does not reduce z ≥ 2 states and never touches a band; the
  z ≥ 2 layer is handled by the same option-set descent as every other height.

## 4. The parity-binary structure

**Theorem PBS.** For every position X, every d ≥ 1, z ≥ 0 (out-of-domain cells),
with R = s(X)+d:

1. R even ⟹ v(X, d, z) ∈ {0, 1};
2. R odd ⟹ S(X, d, z) ⊆ {0, 1} and v(X, d, z) ≤ 2; moreover
   v(X, d, z) = 2 ⟺ S(X, d, z) = {0, 1}.

*Proof.* (1) is Lemma VL. (2): the options of an odd-R cell are even-R cells — the
A/B-children at (s−1, d, ·), the C-entry 1 XOR v(X, d−1, z−1) at (s, d−1, z−1) — all
below (s, d) lexicographically, hence in {0, 1} by (1) (and IDP at d = 1). So
S ⊆ {0, 1}, mex(S) ≤ 2, and mex(S) = 2 exactly when 0, 1 ∈ S, i.e. S = {0, 1}. ∎

**Corollary BND (global boundedness).** H(R, X, z) ≤ 2 for every position X, every
R ≥ 0, z ≥ 0. *Proof.* In-domain: K3633 Theorem B. Out-of-domain: PBS. ∎

**Corollary T2-ALL.** H(R, X, z) = 2 ⟹ R odd, in every domain. *Proof.* IDP
in-domain; PBS(1) out-of-domain. ∎

## 5. The two z=0 laws, closed

**Corollary T2Z0 (= E0-OD).** For every position V and d ≥ 1: f_d(V) = 2 ⟹
R = s(V)+d odd. *Proof.* f_d(V) is the z = 0 cell; PBS(1). ∎

**Corollary Z1.** For every position X and d ≥ 1: O(X, d) ≠ {0, 1, 2}, where
O(X, d) = {f_d(A-children)} ∪ {g_d(B-child)} is the z = 0 option set. *Proof.*
R odd: O ⊆ {0, 1} by PBS(2) (no C-entry at z = 0). R even: EV forbids 0, 1 ∈ O. ∎

**Corollary E1-OD (now unconditional).** g_d(V) = 2 ⟹ s(V)+d odd. PROOF4 proved this
conditional on T2Z0 below; T2Z0 is now a theorem, so E1-OD is unconditional. (Direct
form: the z = 1 cell, PBS(1).) ∎

**Corollary SUP (supply law).** On the z = 0 row: 2 ∈ O(X, d) ⟹ R = s(X)+d even.
*Proof.* A 2 in O is a child value 2 at budget R−1; T2-ALL forces R−1 odd. ∎

**Corollary MEX21.** On the z = 0 row at odd R: f_d(X) = 2 ⟺ O(X, d) = {0, 1}.
*Proof.* PBS(2). ∎

**Corollary (census structure).** On the z = 0 row: at odd R the option sets are
subsets of {0, 1}; at even R they never contain both 0 and 1. The empirical census of
PROOF4 §8 — {0, 1} only at odd R, {0, 2}/{1, 2} only at even R, {0, 1, 2} never — is
now theorem-grade except for one residue: the absence of the option set {2}
(at even R; at odd R it is already excluded by PBS(2)), which remains census-grade
(0 occurrences at s ≤ 17, d ≤ 5; s ≤ 14, d ≤ 8; s ≤ 11, d ≤ 13; s ≤ 9, d ≤ 16). ∎

**Corollary (unconditional upgrades).** Every PROOF4 result conditioned on T2Z0 or on
a minimal counterexample is now unconditional: PAR-Z (its proof consumed T2Z0 at
smaller sums and shape machinery below the minimal counterexample, which no longer
exists), Theorem Z≥1, and with them the whole K3637 shape-theorem apparatus on all
diagonals. By K3637's equivalence chain (BND-OD ⟺ BE3 ⟺ the ±1 law's central
exclusion), those equivalent forms hold unconditionally.

## 6. What is and is not proven

PROVEN (theorem grade, machine-audited, this kit): T1 (all forms); IDP (in-domain
parity base, from K3633); **EV**; **PBS**; **BND global (H ≤ 2 everywhere)**;
**T2-ALL**; T2Z0/E0-OD; Z1; E1-OD; SUP; MEX21; the option-set census structure
modulo the {2} residue.

CENSUS-GRADE (observed, not proven): the option set {2} never occurs on the z = 0
row (0 occurrences over the audited ranges); the value distribution beyond the
parity skeleton (which odd-R cells are 0/1/2, the kappa-layers of earlier kits).

NOT claimed: anything about the 11×11 empty board (UNKNOWN, untouched); WIN/LOSS
adjudication (chain owner's exclusive right); check.py/build.py not run (scheduled
task, no desktop access).

## 7. Machine verification summary

- `pbsaudit.py`, four ranges — main s ≤ 11, d ≤ 13, z ≤ 13 (26,838 in-domain +
  35,490 out-of-domain cells); deep s ≤ 14, d ≤ 8, z ≤ 8 (57,213 + 36,576); wide
  s ≤ 9, d ≤ 16, z ≤ 16 (13,311 + 26,384); linedeep s ≤ 17, d ≤ 5, z ≤ 5
  (110,676 + 36,360):
  EV, VLE, VLO (+ option-subset form), T2A (both domains), T1A/T1B/T1C, MEXC
  (engine-vs-oset mex recomputation), CF0/CF0-B/CF1/CF1-B (the C-case forcing laws),
  Z1, SUP, MEX21 — **all BAD = 0**.
- Tamper (law-side, detection capability): EV claimed at odd R — 557/1,446/222/1,934
  violations across the ranges; CF0 with conclusion 2 — 8,690+; VLE weakened to
  v = 0 — 10,788+. The laws are load-bearing and parity-sensitive.
- Coverage: at even R, cells with 0 ∈ S: 10,788 (main); with 1 ∈ S: 7,154; with
  C-entry ∈ {0, 1}: 15,225 — the C-case analysis is exercised at scale.
- `xcheck_dp.py`: an independent bottom-up DP implementation (own child-enumeration
  code, iterative in R, z-cap handled explicitly) agrees with the pinned recursion
  engine on **all 62,328 cells** of the main range; spot values match published
  witnesses (H(5,(3,1),1) = 2; the s = 12 FG-refutation pair both 2).
- z = 0 census by R parity (main range): even R — {0} ×732, {1} ×490, {0,2} ×27,
  {1,2} ×27, ∅ ×6; odd R — {0} ×664, {1} ×561, {0,1} ×21, ∅ ×7. Exactly the
  PBS/EV prediction; {2} and {0,1,2} never occur.

## 8. Relation to prior kits

- K3633 (lemmaz-proof): the in-domain base (IDP) is derived from its E0/E1/TSI/BND
  theorems; nothing else is imported.
- K3634/K3635 (ood-collapse-stab): the empirical out-of-domain boundedness and
  stabilization censuses are superseded by the theorem.
- K3636/K3637 (grandchild-c2, band-end): the L-framework and shape theorem are now
  unconditional; K3637's equivalence chain transfers BND-OD to BE3 and the ±1 law.
- K3639 (par-bandend): both residual laws of its §9 (T2Z0, Z1) are closed; the
  even-column reduction, E1-OD and the supply law are now unconditional; the
  negative port results (JD-OD/CP-OD/TSI2-OD) stand as reported — the EV proof
  circumvents them rather than repairing them.

The 11×11 connection: any consumer of H (residual Grundy values) may now assume
H ≤ 2 with the exact parity structure (even-R binary; odd-R values determined by
whether the option set is {0,1}), on every cell, without domain case-splitting.
