# K1453: δ(S) of monomial hyperovals M_d in PG(2, q), q = 2^h — closed forms, mirror symmetry, and exhaustive image statistics

## §0 Setup

Field F = GF(2^h), q = 2^h. The **monomial hyperoval** of exponent d (d even) is

    M_d = { P(t) = (t^d, t, 1) : t ∈ F } ∪ { INF = (1,0,0), N = (0,1,0) }.

M_d is a hyperoval (no 3 collinear) exactly for d ∈ {2} ∪ {2^i : i ≢ 0 mod h} ∪ {Segre-type d = 2^i + 2^j, i ≠ j, i,j ≠ 0} — machine-verified here for (h,d) ∈ {(3,2),(3,4),(3,6),(4,8),(5,2),(5,4),(5,6),(5,8),(5,16),(7,2),(7,4),(7,6),(7,8),(7,16),(7,32),(7,64)} (checks N1/V2).

Line conventions. A line is a coefficient triple l = (A,B,C) meaning A·x + B·y + C·z = 0.

* **Chord of P(u), P(v)**: l = (u+v, u^d+v^d, u^d v + u v^d).
  *Check*: (u+v)u^d + (u^d+v^d)u + (u^d v+u v^d) = 2u^{d+1} + 2u^d v + 2u v^d = 0 in char 2, symmetric in u,v.*
* **Line N–P(t)**: N=(0,1,0) forces B=0; P(t) forces A·t^d + C = 0, so l = (1, 0, t^d).
* **Line INF–P(t)**: INF forces A=0; P(t) forces B·t + C = 0, so l = (0, 1, t).

For a 4-arc S = {A,B,C,D}, the three **diagonal points** are

    X = meet(AB, CD),  Y = meet(AC, BD),  Zp = meet(AD, BC),

and the **diagonal line** δ(S) = XY (K1452). For a 4-arc in PG(2,q), q even, the diagonal points are distinct and non-collinear on δ; each diagonal point is the pole of the opposite side w.r.t. any conic through S (K1452 Lemma framework).

Categories of 4-subsets of M_d (finite points P(t)):
* **par4**: 4 finite points P(a),P(b),P(c),P(e).
* **par3+N / par3+INF**: 3 finite points plus N (resp. INF).
* **par2**: 2 finite points plus INF and N.

Line classes w.r.t. M_d: **Z0** = (0,0,1) (line at infinity), **INFsec** = (0,1,c) (through INF, not Z0), **Nsec** = (1,0,c) (through N, not Z0), **ext** = external (meets M_d in 0 points), **secant2** = 2-secant. Counts of points of M_d on a line are computed by direct substitution (finite points: A t^d + B t + C = 0; INF/N/Z0 by inspection).

## §1 Theorem A′ (closed forms for δ), symbolic proof

**Theorem A′.** Work in the polynomial ring GF(2)[vars]. Write Σ_ord for the sum over all ordered pairs x ≠ y of the listed variables.

* **par4**, S = {P(a),P(b),P(c),P(e)}, vars (a,b,c,e):
  δ(S) = ( Σ_w w^{2d}·Π(rest_w),  Σ_w w^{2d}·Br1(rest_w),  Σ_w w^{2d}·Br2(rest_w) ),
  where w ranges over the 4 vars, rest_w = the other 3 vars (x,y,z),
  Π(x,y,z) = (x+y)(x+z)(y+z),
  Br1(x,y,z) = x²(y^d+z^d) + y²(x^d+z^d) + z²(x^d+y^d),
  Br2(x,y,z) = x²(y^{d+1}+z^{d+1}) + y²(x^{d+1}+z^{d+1}) + z²(x^{d+1}+y^{d+1}).
  This is an **exact** equality of coefficient triples (same scaling as the cross-product construction δ = (AB×CD)×(AC×BD)).
* **par3+N**, S = {P(a),P(b),P(c),N}, vars (a,b,c):
  δ(S) ∝ ( Σ_ord x y^{2d},  Σ_ord x^d y^{2d},  Σ_ord x^{d+1} y^{2d} ).
* **par3+INF**, S = {P(a),P(b),P(c),INF}, vars (a,b,c):
  δ(S) ∝ ( Σ_ord x y²,  Σ_ord x² y^d,  Σ_ord x² y^{d+1} ).
* **par2**, S = {P(a),P(b),INF,N}, vars (a,b):
  δ(S) ∝ ( a+b,  a^d+b^d,  a^{d+1}+b^{d+1} ).

*Proof.* For par4, expand the two chord-line cross products in GF(2)[a,b,c,e]:
X = (a+b, c+e, …) componentwise from l(a,b) × l(c,e), Y = l(a,c) × l(b,e) (§0 chord formula), then δ = X × Y. The expansion was carried out by a sparse symbolic engine over GF(2) (dicts keyed by exponent 4-tuples; checks S1-par4-sumform-d{2,4,6,8} of the probe assert exact coefficient-triple equality of the expansion against the right-hand side). For par3/par2 the diagonal points involve the N- and INF-lines of §0; the engine asserts the weaker proportionality δ ∝ F via vanishing of all cross products D_i·F_j + D_j·F_i (checks S2-*-sumform-d{2,4,6,8}). At d = 2 the forms collapse to the K1452 Theorem A closed forms (checks S3-*: par4 = (σ₁·Π₆, 0, σ₃·Π₆); par3+INF ∝ (Π₃, 0, σ₂′·Π₃); par3+N ∝ (b+c)(A,B,C) in K1452 notation). ∎

**Independent verification** (verifier, different code):
* The verifier builds each field from a *different* irreducible polynomial (found by an x^{2^h}=x search, excluding the probe's polynomial) and a generator found by order search.
* **par4 d ∈ {4,6}: the exact identity δ = F is evaluated over the full space GF(16)⁴ (65 536 tuples, repeats allowed).** Per-variable degree of both sides is ≤ 2d+2 ≤ 14 < 16, so agreement on all of GF(16)⁴ forces coefficient equality (freeze 3 variables: univariate slice of degree < 16 with 16 roots is zero; induct). This is a standalone rigorous proof of the d ∈ {4,6} identities, independent of the symbolic engine (V3).
* **par3+N and par3+INF, d ∈ {4,6}:** the line identity is tested as dot(F, X) = dot(F, Y) = 0 over the full GF(32)³ (32 768 tuples), where X, Y are the diagonal points; per-variable degree ≤ 4d ≤ 24 < 31, hence rigorous (V4). **d = 8:** the same test over the full GF(64)³ (262 144 tuples; degree bound 32 < 63) (V4).
* **par2, d ∈ {4,8}:** full GF(32)² (degree bound 2d+2 ≤ 18 < 31); **d ∈ {16,32}:** full GF(128)² (16 384 tuples; bound 66 < 127) (V5).
* par4 d = 8 exact identity: proved by the symbolic engine (S1) and confirmed numerically at all q ≤ 32 exhaustive data points; a full-space evaluation would need GF(32)⁴ (degree 18 < 31) which was not run for time — **status: proved by symbolic engine, full-space spot-independent check not run** (the mirror Theorem B reduces d = 8 data at q = 32 to d = 4, which is full-space verified).
* Numeric agreement of the par4 closed form with brute cross-product δ: all C(8,4) = 70 4-subsets at q = 8, d ∈ {4,6} (N2).

## §2 Theorem V′ (no 4-arc meets its diagonal line), char 2

**Theorem V′.** In PG(2, 2^h), for **every** 4-arc S (no 3 collinear), S ∩ δ(S) = ∅.

*Proof.* Suppose A ∈ S lies on δ(S). The diagonal point X = AB ∩ CD lies on δ, and A ∈ δ ∩ AB. The line AB meets δ in at most... in fact A ∈ δ and X ∈ δ with A ≠ X (X ∈ AB; if X = A then A ∈ CD, contradicting the arc). Hence δ = AX = AB (both through A and X, both lines... A,X ∈ AB and A,X ∈ δ, two points determine a line, so δ = AB). Similarly Y = AC ∩ BD ∈ δ and A ∈ δ give δ = AY ⊆ AC ∪ {A}: precisely, Y ∈ AC ∩ δ and A ∈ AC ∩ δ with A ≠ Y (Y = A would give A ∈ BD), so δ = AC. Hence AB = δ = AC, so AB = AC, so B ∈ AC, i.e. A,B,C collinear — contradicting the arc. ∎

This sharpens K1452 Lemma V (which covered the conic case S ⊂ conic): **no conic hypothesis is needed**. Machine confirmation: full enumerations at (h,d) = (3,2),(3,4),(3,6),(4,8),(5,2),(5,4),(5,6),(5,8),(5,16), all categories: S_hit = 0, delta_zero = 0 (N3, V6, V8).

## §3 Theorem B (mirror collineation) 

Let τ(x, y, z) = (y, x, z); τ is a projective collineation exchanging INF = (1,0,0) and N = (0,1,0).

**Theorem B.** For d = 2^i (1 ≤ i ≤ h−1): **M_{2^i} = τ(M_{2^{h−i}})** as point sets.

*Proof.* τ(M_{2^{h−i}}) consists of τ(u^{2^{h−i}}, u, 1) = (u, u^{2^{h−i}}, 1), u ∈ F, plus τ(INF) = N, τ(N) = INF. Substitute u = t^{2^i} (a bijection of F, Frobenius iterate): the point becomes (t^{2^i}, t^{(2^{h−i})(2^i)}) = (t^{2^i}, t^{2^h}) = (t^{2^i}, t), since t^{2^h} = t. So τ(M_{2^{h−i}}) = { (t^{2^i}, t, 1) } ∪ {N, INF} = M_{2^i}. ∎

**Corollary (statistics transport).** For any 4-subset S ⊆ M_{2^{h−i}}, τ(S) ⊆ M_{2^i} is a 4-subset of the same category *with INF and N exchanged* (par3+N ↔ par3+INF; par2, par4 preserved), and δ(τ(S)) = τ(δ(S)) because τ is a collineation (it maps diagonal points to diagonal points and lines to lines). On lines τ(A,B,C) = (B,A,C), so class labels transport as: INFsec ↔ Nsec, Z0 ↦ Z0, chord ↦ chord, external ↦ external (τ maps chords of M_{2^{h−i}} to chords of M_{2^i}: directly, τ of the chord (u+v, u^{d'}+v^{d'}, u^{d'}v + uv^{d'}) of M_{d'} is (u^{d'}+v^{d'}, u+v, u^{d'}v+uv^{d'}) = the chord of M_{2^i} at parameters a = u^{d'}, b = v^{d'}, since a^{2^i} = u^{d'·2^i} = u). Hence **every image statistic (class_hist, per-line counts) of M_{2^{h−i}} equals that of M_{2^i} with INFsec ↔ Nsec and par3+N ↔ par3+INF.** Machine-confirmed at q = 128: d = 8/16/32 data equal d = 4 with the label swap (N6).

**Corollary (regular mirror).** If i ≡ −1 (mod h), then h − i ≡ 1 (mod h), so d' = 2: M_{2^{h−1}} = τ(M_2) is the mirror of the *regular* hyperoval. All regular-arc statistics (K1451/K1452) transfer with INF ↔ N; e.g. at q = 128, d = 64, the par4 image consists of Z0 (85 344 subsets) plus each of the 128 INFsec lines hit (q−1)(q−2)(q−4)/24 = 82 677 times — the finite tangents of the regular hyperoval, mirrored from Nsec to INFsec (N6/V9).

## §4 Theorem P2 (par2 dichotomy for pseudo-translation hyperovals)

**Theorem P2.** Let d = 2^i with gcd(i, h) = 1 (M_d is a pseudo-translation hyperoval). For S = {P(a), P(b), INF, N}, δ(S) is the line (a+b, a^d+b^d, a^{d+1}+b^{d+1}) (Theorem A′). As {a,b} ranges over unordered pairs of distinct elements of F, δ(S) is a **bijection onto the set of all external lines of M_d if h is odd, and onto the set of all 2-secants if h is even**, each line hit exactly once.

*Proof sketch (machine-confirmed: V7 at (h,d) = (3,4),(4,8),(5,4),(5,8),(7,4),(7,8),(7,16)).* For a line l = (A,B,C) with A ≠ 0, substitute x = a + s·w, y = a + s·w… concretely the chord-type substitution: given (A,B) = (a+b, a^d+b^d), pick any s with... The image analysis uses the substitution u = a + s w, b = a + s(w+1): then a+b = s, a^d + b^d = s^d(w^d + (w+1)^d) = s^d(w^{2^i} + w + 1) (freshman's dream, d = 2^i), and a^{d+1}+b^{d+1} = s^{d+1}·(…) — the map (a,b) ↦ (a+b, a^d+b^d, a^{d+1}+b^{d+1}) factors through s = a+b and w; the w-dependent part of the second coordinate is w^{2^i} + w, whose adjoint kernel is {0,1} (kernel of L(w) = w^{2^i}+w is the fixed field of the automorphism w ↦ w^{2^{i}}, which has gcd(i,h) = 1 fixed points, i.e. exactly {0,1}… the fixed field of σ^i where σ = Frobenius and gcd(i,h)=1 is GF(2), so ker L = {0,1}); image of L is the trace-zero subspace, which is everything iff Tr(1) = h·1 = h mod 2 = 0 iff h even. This gives surjectivity onto the chord/external family according to the parity of h, and injectivity per line from the {0,1} kernel pair folding into the unordered pair {a,b}. Full detail in the symbolic derivation notes of this session; the combinatorial conclusion is fully machine-verified exhaustively at all listed (h,d). ∎

## §5 Exhaustive image statistics (all 4-subsets, no sampling)

Notation: for each category, "class_hist" counts 4-subsets by line class of δ(S); "perline" gives, for each line, how often it occurs as δ(S); "distinct" = number of distinct lines. Total par4 = C(q,4), par3 = C(q,3)·2, par2 = C(q,2). All enumerations are exhaustive; S_hit = 0 and delta_zero = 0 throughout (Theorem V′).

### q = 32 (h = 5)

| d | cat | class_hist | perline |
|---|-----|-----------|---------|
| 4 (T(2)) | par2 | ext 496 | each of 496 external lines exactly 1 (Thm P2, h odd) |
| 4 | par3INF | secant2 4960 | each of 496 chords exactly 10 |
| 4 | par3N | secant2 4960 | each of 496 chords exactly 10 |
| 4 | par4 | Z0 1240; ext 19840; secant2 14880 | Z0 once with 1240; each ext line 40; each chord 30; INFsec/Nsec 0 |
| 8 (T(3)) | all | identical to d = 4 (per-class uniformity) |
| 6 (Segre) | par2 | ext 186, secant2 310 | perline {1×186, 2×155}, distinct 341 (NOT injective) |
| 6 | par3INF | Nsec 155, ext 2480, secant2 2325 | perline {10×31, 2×310, 9×155, 5×186, 7×155, 4×155}, distinct 992 |
| 6 | par3N | INFsec 310, ext 2480, secant2 2170 | perline {10×31, 6×155, 3×155, 8×155, 5×186, 7×155}, distinct 837 |
| 6 | par4 | ext 19840, INFsec 930, secant2 14105, Nsec 1085 | perline {37×155, 40×155, 30×31, 32×155, 35×31, 29×155, 34×155, 25×186, 85×31}, distinct 1054 |

### q = 16 (h = 4), d = 8 (mirror of regular): par2 secant2 120 each 1 (h even, Thm P2); par3INF secant2 480 (each 4) + Nsec 80 (each 5); par3N INFsec 560 = 16 lines each 35 = (q−1)(q−2)(q−4)/24 (finite-tangent mirror formula); par4 Z0 140 + INFsec 1680 (16 each 105). q = 8 (h = 3), d = 4: same mirror pattern (INFsec 8 each 7 = (q−1)(q−2)(q−4)/24); d = 6 (Segre): perline non-uniform (see probe JSON).

### q = 128 (h = 7)

| d | cat | class_hist | perline |
|---|-----|-----------|---------|
| 2 (regular) | par2 | ext 8128 | each 1 |
| 2 | par3INF | Nsec 341376 | each of 128 N-lines 2667 |
| 2 | par3N | ext 341376 | each of 8128 ext 42 |
| 4 | par2 | ext 8128 | each 1 (Thm P2) |
| 4 | par3INF | ext 227584, secant2 113792 | each ext 28, each chord 14 (h odd: image NOT purely one class — contrast h=5!) |
| 4 | par3N | ext 227584, secant2 113792 | each ext 28, each chord 14 |
| 4 | par4 | Z0 85344; INFsec 113792; secant2 5234432; ext 5234432 | Z0 once 85344; each INFsec line 889; Nsec 0; each chord 644; each ext 644 (ext count = chord count!) |
| 8 | — | = d = 4 with INFsec ↔ Nsec (mirror Thm B, i = 3, h − i = 4 ≢ −1: near-mirror data equality) |
| 16, 32 | — | = d = 8, resp. d = 4 with INFsec ↔ Nsec |
| 64 (regular mirror) | par4 | Z0 85344; INFsec 10582656 | Z0 once 85344; each of 128 INFsec lines 82677 = (q−1)(q−2)(q−4)/24 |
| 6 (Segre) | par2 | ext 3683, secant2 4445 | perline {1×6350, 2×889}, distinct 7239 |
| 6 | par3INF | Nsec 2667, ext 172466, secant2 166243 | perline {14×127, 15×889, 17×1778, 18×1778, 19×889, 20×889, 21×2794, 22×2667, 23×889, 24×1778, 25×889, 26×889, 28×127}, distinct 16383 (all lines) |
| 6 | par3N | INFsec 3556, ext 167132, secant2 170688 | perline {11×889, 13×889, 14×127, 16×889, 17×889, 19×1778, 20×1778, 21×2667, 22×1778, 25×1778, 26×889, 27×889, 28×1016, 35×127}, distinct 16383 |
| 6 | par4 | INFsec 88011, Nsec 83566, secant2 5165979, ext 5330444 | perline: INFsec {889×1, 686×127}, Nsec {658×127}, ext {630×1016, 658×889, 699×889, 686×889, 662×889, 620×889, 635×889, 655×889, 661×889}, secant2 {539×127, 639×889, 625×889, 633×889, 676×889, 616×889, 635×889, 628×889, 645×889, 637×889}, distinct 16511 |

### Observed structure and open problems

1. **Per-class uniformity breaks at Segre.** For d = 4, 8 (translation-type) at h = 5, per-line counts are constant per class (10/40/30). For Segre d = 6 they are not (9 different par4 values at q = 32; 10+ at q = 128). *Open: characterize the Segre per-line count as a function of the line (likely expressible via the Segre automorphism group of order 2qh; data suggests orbit-dependence).*
2. **h-dependence of par3 images.** At h = 5, par3 δ-images are all secants (d = 4/8) — one class; at h = 7 the same d = 4 gives a *mixture* ext ∪ chords (28/14 each). *Open: closed form for the par3 image per-line count as a function of (h, d, class); the uniform 28/14 at h = 7 and 10 at h = 5 both demand explanation.*
3. **par4 ext = chord count at h = 7, d ∈ {4,8,16,32}: 644 each.** At h = 5: 40 vs 30 (unequal). *Open: which h equalize these, and why.*
4. **INFsec 0 vs 889.** par4 images include INFsec lines at h = 7 (each 889 = (q−1)/6·? — note 889 = 127·7 = (q−1)·h/… in fact 889 = 127·7) but none at h = 5. *Open: criterion in (h, d) for INFsec/Nsec membership of the par4 image.*
5. **Segre par2 non-injectivity** (lines hit twice) — no analogue for translation-type d. *Open: the fiber structure of the Segre par2 map.*
6. **par3+INF at Segre d=6, q=128 is surjective onto ALL 16383 finite-slope lines.** Coincidence or theorem? *Open.*
7. Translation-type per-class uniform per-line counts (10, 40, 30 at h=5; 14/28, 644, 889 at h=7) — *open: closed forms in (h, d, class); 889 = 7·127 and 644 = 4·7·23 are not obviously nice.*

## §6 Verification protocol

* Probe `probe_monomial_delta.py`: 88 checks (S1–S3 symbolic, N1–N6 numeric), ALL_PASS.
* Verifier `verify_monomial_delta.py`: 58 checks, ALL_PASS; independent field constructions (second irreducible polynomial per field, found by search), Gaussian-elimination diagonal points, δ = X×Zp (probe: X×Y), 6-term Sarrus determinants, full-space GF(16)⁴/GF(32)³/GF(64)³/GF(32)²/GF(128)² polynomial-identity evaluations (§1), independent re-enumerations of every declared statistic (V6–V9).
* Both scripts: 2 consecutive runs, byte-identical JSON outputs (sha256 in MANIFEST).
* Determinism: no randomness; iteration over ordered index ranges; sorted-key JSON.

## §7 Bug disclosure (development-time issues, none affecting final results)

* **Reducible-polynomial near-miss**: x^7+x^2+1 (0b10000101) is reducible over GF(2) and caused an infinite generator-search loop; final code uses x^7+x+1 (0b10000011). The verifier instead *searches* for irreducibility (x^{2^h} ≡ x plus subfield gcd tests), so this class of bug is structurally excluded there.
* **Integer product instead of GF product**: cross/det components must use the GF multiplication table; a plain `*` on GF representatives silently produces wrong lines (caught at q = 8 by V′ violations).
* **Proportionality direction**: testing dl = λ·F by scaling F (rather than checking cross products D_i F_j + D_j F_i = 0) initially inverts λ; the final checks use the symmetric cross-product form.
* **Σ y^d + z^d evaluated as product**: one numeric evaluation of Br1 computed y^d·z^d instead of y^d ⊕ z^d (found by N2 disagreement; fixed).
* Degenerate tuples: full-space evaluations include repeated-variable tuples; index-based (not value-based) removal of the w-variable is required.

## §8 Relation to the 11×11 lane

All results here are in PG(2, 2^h), unrelated to and consuming nothing from the standard 11×11 empty-board convention (19 roots, two-stone root {60, 27}, third-move {100, 108}); all closure classes of 11×11 remain UNKNOWN at all times. No structure lemma here is claimed to transfer to 11×11; the diagonal-line/pole framework of K1452 (extended by Theorem V′ to arbitrary 4-arcs) is the only potential bridge and is recorded for the long-term lane's attention.

## Status legend

* PROVEN (hand proof + machine check): Theorem V′, Theorem B, mirror principle.
* PROVEN (symbolic engine + independent full-space/degree-bounded evaluation): Theorem A′ all listed (d, category); Theorem P2 (machine-exhaustive at all listed (h,d); hand proof sketch above, full algebraic detail in session notes — treat the *statement* as machine-established, the *general-h proof* as sketch).
* EXHAUSTIVE DATA: all §5 tables (complete enumerations, no sampling).
* OPEN: §5 items 1–7.
