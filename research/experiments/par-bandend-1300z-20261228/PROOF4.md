# PROOF4 — PAR theorems, the type-D wedge, and the reduction of BND-OD to the z=0 row

Session: 1300z fast lane, 2026-12-28 (fourth stage). Companion to PROOF3.md (band-end
characterization). Conventions as in PROOF.md/PROOF2.md/PROOF3.md. This package:

1. proves the **PAR-D theorem** (parity of the band on type D anchor-u diagonals) unconditionally,
2. derives **boundedness on the entire type D wedge** (all cells with 1 ≤ d ≤ z) unconditionally,
3. proves **PAR-Z and BND-OD(z ≥ 1) conditionally** on a single z=0 parity law (T2Z0),
4. reduces **full BND-OD to a single option-set law on the z=0 row** (Z1),
5. proves **one case of Z1 outright** (Theorem G: the three values cannot all come from A-children),
6. machine-verifies everything, including the two z=0 laws that remain open.

## 1. Setup and the counterexample order

Cells (d, z) of a position X (sum s(X), R = s(X) + d). In-domain: d ≤ 0 (K3633: all in-domain
values ≤ 2, unconditionally). Diagonal δ = d − z; type D (δ ≤ 0, anchor (0, −δ) at height h = d,
anchor in-domain), type Z (δ ≥ 1, anchor (δ, 0) at height h = z, anchor out-of-domain, no C-entry).

Order cells by (s(X), d) lexicographically; z-tiebreak is irrelevant because no proof below
reaches another cell with the same (s, d). Let C\* = (X\*, d\*, z\*) be a minimal cell with
v\* = H(R\*, X\*, z\*) ≥ 3. Every cell at (s\*, ≤ d\*−1) and every cell of a position of sum < s\*
has value ≤ 2 ("bounded below C\*"). All of PROOF2/PROOF3's machinery (DC, C2, CB, F1, BE1, BE2,
BE4, BE6, BE7, the L-recursion) holds at every cell ≤ C\* reached by those proofs, because they
only reach cells strictly below C\* in the order.

Notation for a position P and diagonal δ: p = s(P) mod 2, u = 1 − p; the anchor value;
kinds anchor-u / anchor-2 / anchor-p; band L_P(δ) = first child-S height (PROOF3 §2);
child effs (PROOF3 §7): A-child Y: eff = L_Y(δ); B-child: eff = L_Y(δ−1) (type D parent) or
L_Y(δ−1) − 1 (type Z parent); anchor-2 children: ell = 0 (so eff = 0, resp. −1 for B/type Z);
empty child: eff = −1 if u(P) = 0, else +∞ (never the min for anchor-u P).

## 2. The anchor-p exclusion — proven

**Lemma AP.** If P is anchor-u on diagonal δ, no child of P is anchor-p on its slot diagonal.
*Proof.* P's anchor cell (height 0) has value u(P), so u(P) ∉ S(anchor). An A-child Y with
anchor-p on δ contributes p(Y) = u(P) at the anchor slot; a B-child with anchor-p on δ−1
contributes p(Y₁) = u(P) at its anchor slot (0, 1−δ). Both are excluded by mex self-exclusion. ∎
(Machine check: T-NOANCHP, 0 violations.)

So every child of an anchor-u parent is anchor-u (eff = its band) or anchor-2 (eff ∈ {0, −1}).

## 3. AUX-D: anchor-2 children of type D parents — proven from E0/E1

**Lemma AUX-D.** Type D parent P (δ ≤ 0), anchor-u on δ. If an A-child Y = P[x→x−1] is anchor-2
on its slot diagonal δ, then s(P) is even. The same holds for the B-child Y₁ = P∖{1} (slot
diagonal δ−1).
*Proof.* Y's anchor on δ is the cell (0, −δ) of Y: R = s−1, z = −δ ≥ 0 — in-domain for Y.
- z = 0 (δ = 0): a_Y = f_{s−1}(Y): E0 gives s−1 odd, i.e. s even.
- z ≥ 1 even: TSI reduces to a_Y = f_{s−1+δ}(Y): E0 gives s−1+δ odd; δ even ⟹ s even.
- z odd (δ odd): TSI gives a_Y = h_{s−1+δ}(Y): E1 gives s−1+δ even; δ odd ⟹ s even.
B-child: anchor (0, 1−δ), z = 1−δ ≥ 1: z even (δ odd): f_{s+δ−2}: E0 ⟹ s+δ−2 odd ⟹ s even
(δ odd); z odd (δ even): h_{s+δ−2}: E1 ⟹ s+δ−2 even ⟹ s even (δ even). ∎
(Machine: AUXDA 207, AUXDB 92 checked, 0 BAD.)

## 4. The PAR-D theorem — proven unconditionally

**Theorem PAR-D.** For every position P and every type D anchor-u diagonal δ of P:
L_P(δ) + s(P) ≡ 1 (mod 2).
*Proof.* Strong induction on s(P). By §2 every child is anchor-u or anchor-2.
- Anchor-u A-child Y: its slot diagonal δ is type D; by induction L_Y(δ) + (s−1) ≡ 1, so
  eff = L_Y(δ) ≡ s (mod 2).
- Anchor-u B-child: slot diagonal δ−1 ≤ −1 type D; eff = L_{Y₁}(δ−1) ≡ s (mod 2) as above.
- Anchor-2 child (A or B): eff = 0, and AUX-D gives s even, so eff ≡ s (mod 2).
All effs ≡ s (mod 2). The recursion (PROOF3 §7, valid below C\*) gives
L_P = 1 + min eff ≡ 1 + s (mod 2). Base: positions of sum ≤ 2 are anchor-p on every type D
diagonal (direct computation), so the claim is vacuous and the induction starts. ∎

**Corollary (eff uniformity, type D).** For a type D anchor-u diagonal of P, every child eff
satisfies eff ≡ L_P + 1 (mod 2). *Proof.* All effs ≡ s ≡ L_P + 1 (mod 2) by PAR-D. ∎

**Theorem PAR-Z (conditional).** For a type Z anchor-u diagonal δ ≥ 1 of P:
L_P(δ) + s(P) + δ ≡ 1 (mod 2), **provided** the z=0 law T2Z0 (§7) holds for all positions of
sum < s(P). *Proof.* Same induction; the anchor-u children on type Z slot diagonals contribute
eff ≡ s+δ (mod 2) by induction; anchor-2 children on type Z slot diagonals have their 2-cell at
a z=0 anchor (δ, 0) resp. (δ−1, 0) with R = s−1+δ resp. s+δ−2, and T2Z0 forces
eff = 0 ⟹ s+δ even resp. eff = −1 ⟹ s+δ odd — exactly the uniformity parity; the δ = 1
B-child sits on type D diagonal 0 and is covered by E0 unconditionally. ∎
(Machine: PARZ 101, AUXZA 21, AUXZB 0 occurrences in range, all consistent.)

## 5. Boundedness on the type D wedge — proven unconditionally

**Theorem WEDGE-D.** H(R, X, z) ≤ 2 for every cell with 1 ≤ d ≤ z (i.e. every out-of-domain
cell on a type D diagonal).
*Proof.* Suppose C\* is such a cell, minimal. Its diagonal δ\* ≤ 0 has an in-domain anchor,
bounded unconditionally (K3633), so the full shape theorem applies: C\* is in-domain (excluded),
on an anchor-2 diagonal (values ≤ 2), on an anchor-p diagonal (all p), below-band (BE1: u),
above-band (BE4: p), or the band-end. At the band-end, v\* ≥ 3 forces 2 ∈ S(C\*); the C-entry is
1 XOR u = p ≠ 2, so 2 comes from a child W (child-T) whose 2-cell sits at slot height L\* ≥ 1 on
W's slot diagonal — type D in both cases (δ\* for A, δ\*−1 for B), out-of-domain (d ≥ 1), hence a
band-end of an anchor-u diagonal of W, and eff(W) = L\*. The type D eff uniformity gives
eff(W) ≡ L\* + 1 (mod 2): contradiction. ∎

This is a genuine new unconditional region: the whole wedge 1 ≤ d ≤ z was previously only
empirically bounded (K3635 audit). Together with in-domain boundedness (d ≤ 0, K3633), all cells
with z ≥ d are now proven ≤ 2.

## 6. BND-OD(z ≥ 1) conditional on T2Z0; full BND-OD ⟺ Z1

**Theorem Z≥1 (conditional).** If T2Z0 holds for all positions of sum < s\*, then no minimal
counterexample exists with z\* ≥ 1; hence H ≤ 2 for all cells with z ≥ 1, d ≥ 1.
*Proof.* For z\* ≥ 1 the anchor of C\*'s diagonal is bounded: type D in-domain; type Z at
(δ\*, 0) with δ\* = d\*−z\* < d\*, below C\*. The shape theorem applies; as in §5, C\* must be a
band-end with a child-T W, eff(W) = L\*. The uniformity at X\* is PAR-Z (type δ\* ≥ 1) or PAR-D,
both available by §4 (the type Z case uses T2Z0 at sums ≤ s\*−1 through the induction of §4).
So eff(W) ≡ L\* + 1 (mod 2): contradiction. ∎

**Theorem Z0-RED.** Full BND-OD is equivalent to the z=0 option-set law
**Z1**: for every position X and d ≥ 1, the option set
O(X, d) = { f_d(A_k) : A-children } ∪ { g_d(B) }  (f_d(V) := H(s(V)+d, V, 0), g_d(V) := H(s(V)+d, V, 1))
never equals {0, 1, 2}.
*Proof.* A z=0 cell has no C-entry; its value is mex(O(X, d)). All options are cells of
positions of sum s−1, bounded below C\*. So v = 3 ⟺ O = {0,1,2}. By Theorem Z≥1, a minimal
counterexample with z\* ≥ 1 is impossible (given T2Z0), and with z\* = 0 it is exactly a failure
of Z1. ∎

So the entire out-of-domain boundedness problem now lives on the z=0 row, in two precise laws:
- **T2Z0**: f_d(V) = 2 ⟹ s(V) + d odd (gives BND-OD for z ≥ 1 via PAR-Z),
- **Z1**: O(X, d) ≠ {0,1,2} (gives BND-OD outright, including the z=0 row).

## 7. Theorem G: Case A of Z1 is impossible — proven

**Lemma T1 (mex self-exclusion on rows).** For any position V, token x ≥ 2, d ≥ 1:
f_d(V[x−1]) ≠ f_d(V) and g_d(V[x−1]) ≠ g_d(V).
*Proof.* f_d(V[x−1]) is the A-child's slot value at V's cell (d, 0), i.e. an element of
O(V, d); mex excludes it. Same for the g-row at (d, 1). ∎
With boundedness below C\*: f_d(V) ∈ {0,1} ⟹ f_d(V[x−1]) ∈ {1 − f_d(V), 2} (the "flip law";
machine: 0 violations in parity form, T1p/T4p).

**Theorem G.** Let X have distinct tokens x₀, x₁, x₂ ≥ 2 with A-children A_i = X[x_i−1] and
f_d(A₀) = 0, f_d(A₁) = 1, f_d(A₂) = 2. This is impossible (all values ≤ 2 below C\*).
*Proof.* Apply Lemma T1 at the six double-decrement positions (all of sum s−2, bounded):
- G₀₁ := X[x₀−1, x₁−1]: T1 at A₀ (dec x₁) ⟹ f_d(G₀₁) ≠ 0; T1 at A₁ (dec x₀) ⟹ ≠ 1. So f_d(G₀₁) = 2.
- P₀₂ := X[x₀−1, x₂−1]: T1 at A₀ (dec x₂) ⟹ ≠ 0; T1 at A₂ (dec x₀) ⟹ ≠ 2. So f_d(P₀₂) = 1.
- P₁₂ := X[x₁−1, x₂−1]: T1 at A₁ (dec x₂) ⟹ ≠ 1; T1 at A₂ (dec x₁) ⟹ ≠ 2. So f_d(P₁₂) = 0.
Now the triple T := X[x₀−1, x₁−1, x₂−1] (sum s−3, bounded) is the A-child of each:
T1 at P₀₂ (dec x₁) ⟹ f_d(T) ≠ 1; T1 at P₁₂ (dec x₀) ⟹ f_d(T) ≠ 0; T1 at G₀₁ (dec x₂) ⟹
f_d(T) ≠ 2. No value in {0,1,2} remains: contradiction. ∎
(Machine: TG 0 occurrences at s ≤ 11, d ≤ 13.)

So in a hypothetical Z1 failure, the value 2 (or one of {0,1}) must be supplied by the B-child:
the remaining open cases are exactly those where the B-child of X contributes to O(X, d).
Note the B-child's contribution structure: g_d(B) = 2 ⟺ B is anchor-u on diagonal d−1 with band
L_B(d−1) = 1 (a band-end at height 1); g_d(B) = u(X) ⟺ B anchor-2 or anchor-p on d−1;
g_d(B) = p(X) ⟺ B anchor-u with L_B ≥ 2.

## 8. Empirical structure of the z=0 row (machine census, s ≤ 11, d ≤ 13; 2522 cells)

- Option sets occur only as {0}, {1}, {0,1}, {0,2}, {1,2} — never {2}, never {0,1,2}.
  In particular: 2 ∈ O ⟹ O ∖ {2} is a single parity, and O = {0,1} ⟺ f_d(X) = 2.
- T2Z0: all 21 z=0 2-cells in range have R odd (0 violations; s ≤ 12 gives 39/39).
- f_d and g_d are never both 2 at the same d **in the range s ≤ 11** ((f,g) census: (2,2)
  absent there). **Correction (addendum)**: this fails at s = 12 — witness X = (3,2,2,1,1,1,1,1),
  d = 1: f = g = 2 with O = {0,1} (see §11). The correct general statement is the within-line
  pair law (f_t, h_t) ≠ (2,2), which follows from E0-OD ∧ E1-OD (§11).
- Anchor kinds on the z=0 row: anchor-p 3521, anchor-u 132, anchor-2 39 (A-children census);
  the z=0 row is overwhelmingly anchor-p, consistent with STAB (K3634).
- Full-plane re-verification: BND 43,650 cells ≤ 2; T2 1665 2-cells all R odd; T2E 21,600
  even-R cells all binary (audit2, s ≤ 11, δ ∈ [−7,7], d,z ≤ 14).

## 9. What remains open

The z=0 row, in two forms (either would finish BND-OD):
1. **Z1, remaining cases**: O(X, d) = {0,1,2} with the B-child supplying the 2 (B anchor-u,
   band 1 on diagonal d−1) or one of {0,1}. The B-child's band-end sits at height 1, and its
   interaction with the A-children's anchor kinds is the unproven part. Theorem G removes the
   all-A case; the mixed A/B cases are open.
2. **T2Z0**: f_d(V) = 2 ⟹ R odd on the z=0 row. Together with §4-§6 this alone would give
   BND-OD for every cell with z ≥ 1, leaving only the z=0 row bounded by Z1.

Suggested next attacks: (a) the descent argument — a Z1 failure forces f_d(G₀₁) = 2 whose own
option set must be {0,1}, and the mixed pair inside it forces a 2 two levels deeper (Lemma T1
pairs); the descent terminates at small sums where 2-cells are directly impossible, but it can
escape through B-pairs, which is exactly the open interaction; (b) a direct analysis of the
B-child band-1 configuration via PAR on B's diagonal d−1 (B's children P_z = A_z∖{1} have
even-parity bands there by PAR-Z at B, which constrains g_d(P_z) ∈ {0,1} and the coverage of
B's own band-end option set).

## 10. Machine verification summary

- `audit2.py` (s ≤ 11, δ ∈ [−7,7], cells d,z ≤ 14): PARD 377, PARZ 101, EFFUNIF 1016,
  BE3 1016, AUXDA 207, AUXDB 92, AUXZA 21, AUXZB 0, NOANCHP, BND 43,650, T2 1665, T2E 21,600 —
  **all BAD = 0**.
- `z0law.py` (s ≤ 11, d ≤ 13, 2522 z=0 cells): Z1, TG, T2Z0, T1, T1p, T4, T4p, FG — **all BAD = 0**.
- `audit1.py` (s ≤ 9): structural audit REC/BE3/ANCH/IDOM/D2A/D2T/D2B — all BAD = 0.
- `par.py` (s ≤ 11): parity pattern census — L+s odd (type D), L+s+δ odd (type Z) exactly.

Status: the shape theorem is now fully proven on type D diagonals (band-ends included: PAR-D
kills BE3 there), the wedge 1 ≤ d ≤ z is unconditionally bounded, BND-OD(z ≥ 1) is one z=0
parity law away, and full BND-OD is one z=0 option-set law away, with the all-A case of that
law already proven impossible.

## 11. Addendum (same session): the E1-OD law, the even-column reduction, and the failure of naive proof ports

Line decomposition t = R − z: f_t(X) = H(t, X, 0), h_t(X) = H(t+1, X, 1). In-domain
(t+1 ≤ s), K3633 proved the 4-pair law (f_t, h_t) ∈ {(0,0),(1,1),(2,0),(0,2)}, E0
(f_t = 2 ⟹ t odd) and E1 (h_t = 2 ⟹ t even). The z=0/z=1 rows out-of-domain are exactly
the lines t > s, so the open laws T2Z0/E1 have line forms. New results:

**Theorem E1-OD (conditional on T2Z0 below; unconditional at d = 1).** Below a minimal
boundedness counterexample, every z=1 row 2-cell has t = s+d−1 even; equivalently
g_d(V) = 2 ⟹ s(V) + d odd.
*Proof.* A z=1 cell (d, 1) is never an anchor (type Z anchors sit at z = 0; type D anchors
(0, −δ) have z = −δ = 0 when δ = 0, i.e. only d = 1, and that anchor is the cell (0,0),
not (1,1)). By the shape theorem (K3637), a value 2 at height 1 forces an anchor-u diagonal
with band L = 1 (anchor-2 diagonals are p above height 0 by BE6; anchor-p diagonals are all
p by BE7; in-band heights < L are u by BE1). So the cell is a band-end at L = 1. For d ≥ 2
the diagonal δ = d−1 ≥ 1 is type Z and PAR-Z gives L + s + δ ≡ 1 (mod 2), i.e.
1 + s + (d−1) ≡ 1, i.e. s + d odd, i.e. t = s+d−1 even. For d = 1 the diagonal δ = 0 is
type D with in-domain anchor, and PAR-D (unconditional) gives L + s ≡ 1, i.e. s = t even. ∎
(Machine: 0 violations at s ≤ 15, o = t−s ≤ 18; line.py.)

**Corollary (even-column reduction of Z1).** Given T2Z0 (= E0-OD) below, any Z1 failure
O(X, d) = {0,1,2} has s + d even.
*Proof.* The 2 ∈ O comes from a child W. If W is an A-child, f_d(W) = 2 and E0-OD at W
(sum s−1 < s) gives (s−1)+d odd, i.e. s+d even. If W is the B-child, g_d(W) = 2 and E1-OD
at W (sum s−1 < s) gives (s−1)+d odd, i.e. s+d even. ∎
So the residual z=0 problem lives on even columns only, where f_d(X) itself is binary
(E0-OD) and the failure value would be exactly 3.

**Empirical law FG is refuted.** The s ≤ 11 census "f_d = 2 and g_d = 2 never co-occur"
does not extend: at s = 12, X = (3,2,2,1,1,1,1,1), d = 1 (R = 13): f = 2, g = 2,
O = {0,1} (A-values {0,0}, B-value {1}). This is consistent with E0-OD ∧ E1-OD (f = 2 at
R = 13 odd ✓; g = 2 at t = 12 even ✓): the adjacent-line co-occurrence (f_t, h_{t−1}) = (2,2)
is not excluded by the parity laws; only the within-line pair (f_t, h_t) = (2,2) is
(t cannot be both odd and even).

**Why the in-domain proof does not port (negative results, with witnesses).**
- The JD 4-pair law fails out-of-domain: pairs (2,1) and (1,2) occur (40+89 cells at
  s ≤ 13; smallest witnesses X = (2,1), t = 3 → (2,1) and X = (3,1), t = 4 → (1,2)).
  The out-of-domain line pair set (s ≤ 15, o ≤ 18) is the 6 pairs
  {(0,0),(1,1),(2,0),(0,2),(2,1),(1,2)}: (0,1),(1,0) are excluded by mex self-exclusion
  (the h-cell's C-entry is 1 XOR f_t, an option), (2,2) by E0-OD ∧ E1-OD; the rest is
  boundedness. So the pair law adds nothing beyond its components — the real content of the
  out-of-domain line is E0-OD ∧ E1-OD ∧ boundedness.
- C-parity H(R,X,z) ≡ H(R−1,X,z−1) (mod 2) fails out-of-domain (970 violations at s ≤ 15,
  z ≤ 3; witness X = (2,1), R = 4, z = 1: H = 1 vs C-child value 2).
- The TSI reduction H(R,X,2) = H(R−2,X,0) fails out-of-domain (414/9144 of the h-row's
  B-options disagree; parity also fails). This is the precise point where K3633's in-domain
  JD/E0/E1 proof breaks: it reduces the h-row's z=2 B-option via TSI, which is unavailable
  here. A port must handle the z=2 B-option directly (its C-entry is 1 XOR h_{t−2}(B),
  which is an f-row option of the same parent — a possible replacement lever).

**Verification (final ranges).** line.py at s ≤ 17, o = t−s ≤ 20 (26,642 pairs): E0-OD and
E1-OD both 0 violations. z0law.py at s ≤ 14, d ≤ 16 (8,112 z=0 cells): Z1 0, T2Z0 78/78
R-odd, T1/T4 0, FG 2 (further refutation witnesses beyond the s = 12 one). osetparity.py
at s ≤ 14, d ≤ 16: the supply law "2 ∈ O(X,d) ⟹ s+d even" holds unconditionally in range
(152/152 at even columns, 0 violations) — the direct empirical form of the even-column
corollary; the oset-type census by R parity is exactly {0,1}→odd, {0,2}/{1,2}→even,
{0}/{1}→both. JD-OD/CP-OD/TSI2-OD failures are the reported negative results, not law
violations.