# Theorem A′: exact diagonal windows in the hi range (parity-free form), crossover shift laws, and Q(√2) μ-tables — 1015z 2026-12-23

This note proves the exact structure of the best diagonal ("diag") window for
general resonance rays (k even, band n ≥ 0, s* ∈ (0,1)), verifies it exactly
against the published 633-record slim corpus, and derives the first- through
fifth-order crossover shift laws that quantify the O(φ) shift observed at
the K3044/K3045 crossover brackets. Epistemic tags: [PROVED] (mathematical
proof on the stated clean domain), [COMPUTED] (finite exact verification), and
[PROVED-1] (proof to first order with explicit O(φ²) remainder control).

## §1 Setup and conventions

A ray is a pair (k, t) with k even, t ≥ 2, N = t² + 1, φ = atan(1/t).
Points are the first-quadrant representatives of N^k·e^{iθ} at angles
θ ∈ {2rφ mod π : r = 1..k}, i.e. for each rung r the point
(xa_r, ha_r) = (N^k|sin 2rφ|, N^k|cos 2rφ|) (exact bigints via
(t−i)^{2r}·N^{k−r}). A **window** is 5 points; its value is
W = max(xspan, yspan). minTT is the best 5-consecutive-rung window on the
"tt" axis (rungs sorted by xa); Wshadow the best sliding window over the full
candidate set; Wdiag the best sliding window whose 5 angles are consecutive
within a cutoff arc around one of the four diagonal directions π/4 + mπ/2
(generator `ray_sweep_gen.sweep_ray`, published 0421z; P0 regresses it
byte-level against the published record).

The resonance parameter of the ray is

  eps = kφ − π,   s = eps/(2φ),   s* = frac(s),   band n = floor(s),

so that exactly

  (k − 2s)·φ = π.                                    (R)

κ = k/2. Throughout, "clean domain" means: all window angles of the records
considered lie inside a single monotonic branch of |sin| and |cos| (no
quadrant kink inside the arc). Every claim below is proved on the clean
domain; §9 lists what is verified per record beyond it.

## §2 The diagonal lattice: families, positions, rungs [PROVED]

For m = 0..3 define the family centers

  c_m = (2m+1)·(k/8 − s/4),   s = n + s*.

By (R), 2c_m·φ = (2m+1)·(kφ − 2sφ)/4 = (2m+1)π/4 exactly: the four family
centers sit exactly on the four diagonal directions. Family m contributes
rungs r with r = c_m − p (m even) resp. r = c_m + p (m odd), where p is the
**position** of the point. Since r must be an integer, the positions of
family m form the arithmetic progression p ≡ (−1)^m·c_m (mod 1).

**Universal position–angle map.** The first-quadrant rep of a point at
position p of any family is f(π/4 − 2pφ), where f(θ) = (|sin θ|, |cos θ|):
for m even the angle is 2rφ = (2m+1)π/4 − 2pφ ≡ π/4 − 2pφ (mod π), and for
m odd, 2rφ = (2m+1)π/4 + 2pφ, whose rep equals f(π/4 − 2pφ) because
f(θ) = f(−θ) and f has period π. Hence **position is the universal angle
coordinate**: p measures the angular offset from the diagonal direction in
units of 2φ, uniformly across the four families.

**Position residues (parity-free form).** With

  w = (κ − n) mod 4,   A_m = frac((2m+1)·w/4),   u = s*/4,

the position residue of family m is

  ρ_m = frac((−1)^m·(A_m − (2m+1)·u)).            (P)

*Proof.* (−1)^m·c_m = (−1)^m(2m+1)k/8 − (−1)^m(2m+1)(n+s*)/4. Since
(2m+1)k/8 = (2m+1)κ/4 and (κ − n) ≡ w (mod 4),
(2m+1)κ/4 − (2m+1)n/4 ≡ (2m+1)w/4 (mod 1). Substituting s* = 4u gives (P). ∎

The residues depend on (k, s*) only through (k mod 8, n mod 4, s*): κ mod 4
is k/2 mod 4 = (k mod 8)/2, and w uses n mod 4.

## §3 The residual μ and the w-parity erratum [PROVED]

Define

  dev_m = |frac_bar(A_m − (2m+1)u + 1/2)| = dist(ρ_m, ℤ + 1/2),   μ = min_m dev_m,

where frac_bar is the representative in (−1/2, 1/2]. dev_m is the distance of
the family-m position residue from the half-integers; by §5 below it is the
angular offset of the window that closes on family m.

**Erratum (pre-publication).** An earlier working-note form of this session
lane wrote the family constant as a single band term,
β_m = κ′/8 − n₄/4 + q_m·u with q = (−1, 3, −5, 7) and n₄ = n mod 4, i.e. with
the m-dependence carried only by q_m·u. That form is exact **iff w is even**
(κ ≡ n mod 2): for w ∈ {0, 2} one has A_m ∈ {0, 1/2} for all m, and the
m-dependence of β_m reduces to the q_m·u term (both forms then agree, and
both reproduce the published K3039 Theorem B b0-row). For w ∈ {1, 3} the
required A_m ∈ {1/4, 3/4} alternation has no single-band-constant equivalent;
the two forms disagree already at k ≡ 6 (mod 8), n = 0, c = √2/8 (devs
{0.206, 0.383, 0.029, 0.441} vs {0.169, 0.008, 0.346, 0.184}). Theorem A′
below is stated only in the parity-free form (P), which the 633-record exact
verification confirms for all four parities of w. No published K-item used
the w-odd case of the old form: the K3039 b0-row predictions are reproduced
exactly by (P) (§8).

## §4 Multiset span-1 lemma and window reconstruction [PROVED]

**Lemma (span 1).** Assume the four residues ρ_m are distinct. Then any five
consecutive elements of the position lattice (the sorted union of the four
families' progressions) span exactly 1: if x₁ < … < x₅ are consecutive, then
x₅ = x₁ + 1, and x₁, x₅ belong to the same family m (the **closing family**).

*Proof.* Consecutive elements cycle through the four residues in a fixed
cyclic order; four consecutive gaps close one full residue period, whose
total length is exactly 1. The elements four steps apart carry the same
residue, hence the same family. ∎

**Reconstruction.** Let m* = argmin_m dev_m. The optimal window is

  [ρ_{m*} − 1, ρ_{m*}],  entries: ρ_m + j_m (m ≠ m*, j_m ∈ {−1, 0}
  chosen so the entry lies in the window) and the two closing entries
  ρ_{m*} − 1, ρ_{m*} of family m*,

with rungs r = c_m − p (m even), r = c_m + p (m odd), all integers by §2.
This is the window implemented by `reconstruct_window` and verified exact in
P1/P2 (633/633 bigint sha equality, span deviation exactly 0.0, rung-set
equality 633/633, μ-ties 0, fallback 0).

## §5 Theorem A′ (exact window and value) [PROVED, clean domain]

**Theorem A′.** On the clean domain, with distinct residues:

1. Every 5-consecutive diagonal window closes on some family m, has
   position span exactly 1 (§4), and its angular arc has width exactly 2φ
   centered at π/4 − 2φ·(ρ_m − 1/2); the center's offset from the diagonal
   is |ρ_m − 1/2| = dev_m.
2. Its value is W_m = 2N^k·sin φ·sin(π/4 + 2φ·dev_m).
3. W_m is strictly increasing in dev_m (2φ·dev_m < π/4), so the best
   diagonal window closes on m* = argmin_m dev_m and

      **Wdiag = 2N^k·sin φ·sin(π/4 + 2φ·μ),  μ = min_m dev_m.**

*Proof.* (1) is §4 plus the position–angle map of §2. (2): the five angles
lie in an arc of width 2φ inside one monotonic branch of |sin| and |cos|,
so xspan = N^k(max sin θ − min sin θ) = 2N^k·cos θ_c·sin φ and
yspan = 2N^k·sin θ_c·sin φ with θ_c the arc center (sum-to-product; the arc
endpoints realize the extremes since sin, cos are monotonic on the branch).
θ_c = π/4 − 2φ(ρ_m − 1/2) up to the f-symmetries f(θ) = f(−θ) and
f(π/2 − θ) = swap(f(θ)); the latter swaps xspan/yspan and leaves W invariant,
so W_m = 2N^k sin φ·max(cos θ_c, sin θ_c) = 2N^k sin φ·sin(π/4 + 2φ·dev_m)
after normalizing the center to π/4 + 2φ·dev_m ≥ π/4. (3) is monotonicity of
sin on [π/4, π/4 + φ]. ∎

The formula is *exact*, not asymptotic: the only approximation-free inputs
are the integer rungs; P1 confirms the reconstructed window's bigint W equals
the recorded Wdiag sha for 633/633 records (k up to 203906, W up to
~1.2·10^6 digits), and the float model 2 sin φ sin(π/4 + 2φμ) matches the
recorded Wdiag/N^k to max rel dev 2.177e-15, i.e. the rf quantization floor
2.488e-15 of the published 2^-64 fixed-point encoding (P1; the same floor
identified as the Wdiag residual in the 0853z K3043 erratum).

## §6 Six-phase residue/gap table [PROVED]

Sorting the four residues {ρ_m} = {3u, 7u, 1−5u, 1−u} (representatives
relative to the closing entry B) gives six order regimes in s*, delimited by
the collision/wrap points s* ∈ {1/3, 1/2, 4/7, 2/3, 4/5}
(7u ≡ 1−5u at u = 1/12, 1/6; 3u ≡ 1−5u and 7u ≡ 1−u at u = 1/8; 7u wraps at
u = 1/7; 1−5u wraps at u = 1/5):

  phase (0,1/3):   residues {3u, 7u, 1−5u, 1−u}   gaps (s*, 1−3s*, s*, s*)
  phase (1/3,1/2): residues {3u, 1−5u, 7u, 1−u}   gaps (1−2s*, 3s*−1, 1−2s*, s*)
  phase (1/2,4/7): residues {1−5u, 3u, 7u, 1−u}   gaps (2s*−1, s*, 1−2s*, s*)
  phase (4/7,2/3): residues {7u−1, 1−5u, 3u, 1−u} gaps (2−3s*, 2s*−1, 1−s*, 2s*−1)
  phase (2/3,4/5): residues {1−5u, 7u−1, 3u, 1−u} gaps (3s*−2, 1−s*, 1−s*, 1−s*)
  phase (4/5,1):   residues {7u−1, 3u, 2−5u, 1−u} gaps (1−s*, 2−2s*, s*−1, 2s*−1)

Each gap row sums to 1 identically (the span-1 lemma in phase-resolved
form). The phase boundaries differ from the K3045 vertex-side regimes
(the two lattices are different: Λ = ℤ + {0, ±s*, ±2s*} there, the
4-family diagonal lattice here); the axis families' a_2 values used by the
crossover model are the K3045 phase table (ph0: 4s*, ph1: 2−4s*, ph2: 2s*,
ph3: 2−2s*, ph4: 2−2s*, ph5: 4−4s*).

## §7 μ(c_i) as exact Q(√2) data; σ-symmetry parity [PROVED]

At a crossover constant c_i ∈ Q(√2), u = c_i/4 ∈ Q(√2), so μ(c_i; k mod 8,
n mod 4) is exactly computable in Q(√2) arithmetic (class QE in the
verifier: exact comparison via the sign of a + b√2). The 128-entry table
(8 constants × k mod 8 ∈ {0,2,4,6} × n mod 4) is published as
`outputs/mu-crossover-tables.txt`. Only four distinct μ-values occur per
constant, cycled by (k mod 8, n mod 4).

**σ-symmetry parity.** μ(c; κ, n) = μ(1−c; κ, n−1) for all c iff
w = (κ−n) mod 4 is even.

*Proof.* Under (n, s) → (n−1, 1−s): w′ = w + 1 (mod 4),
u′ = 1/4 − u, and β_m′ = A_m′ − (2m+1)u′ ≡ A_m + (2m+1)u (mod 1) for the
constant pair (c, 1−c). Since dev_m = dist(A_m ∓ (2m+1)u, ℤ + 1/2) and the
set ℤ + 1/2 is symmetric under x → 2a − x exactly for a ∈ ℤ + 1/2,
dev_m′ = dev_m for all u iff A_m ∈ {0, 1/2} for all m, i.e. iff w even
(w ∈ {1,3} gives A_m ∈ {1/4, 3/4}). ∎

Census [COMPUTED]: 128/128 consistent (all w-even pairs equal, all w-odd
pairs unequal). The d-table sign flip under σ (d(1−c_i) = −d(c_i), from the
antisymmetry of the axis amplitude slopes a′(1−s) = −a′(s)) holds for both
parities; only the μ-equality needs w even.

## §8 Crossover shift laws [PROVED-1 + COMPUTED]

The eight crossover constants of the K3044/K3045 winner map are the solutions
of A(s) = 1/√2, where A(s) is the axis family's sin-amplitude:

  b0 = √2/8, c1 = 1−√2/2, c2 = √2/4, c3 = (4−√2)/6, c4 = (2+√2)/6,
  c5 = 1−√2/4, c6 = √2/2, c7 = 1−√2/8,

with axis form W_axis/(2N^k) = sin(A(s)φ)·cos(B(s)φ), amplitude slope a′
(b0:+4, c1:−1, c2:+2, c3:−3, c4:+3, c5:−2, c6:+1, c7:−4), and B(s) the
cos-argument (b0: 4n, c1: 4n+1+s, c2: 4n+2, c3: 4n+2+s, c4: 4n+3−s,
c5: 4n+2+2s, c6: 4n+4−s, c7: 4n+4; exact product forms from K3045 §4).

**First-order law.** The exact crossover s_c (bisection on the two closed
forms) satisfies

  s_c = c_i + d_i·μ(c_i; κ, n)·φ + O(φ²),   d_i = √2/a′_i  (d-table:
  b0: √2/4, c1: −√2, c2: √2/2, c3: −√2/3, c4: √2/3, c5: −√2/2, c6: √2,
  c7: −√2/4).

*Derivation.* Expand both forms at s = c_i + δ:
diag = (1/√2)[φ + 2μφ² + (…)φ³] with μ(s) = μ + μ′δ (μ piecewise linear);
axis = (1/√2)φ + a′δφ + O(φ³). The φ² balance gives
δ = (√2/a′)μφ + O(φ²). ∎

The b0 row reproduces K3039 Theorem B, c(κ) = (√2/4)·μ₀·φ, exactly.

**Second-order law.** With μ′ the one-sided slope of μ at c_i (side =
sign a′), A = 1/√2, B = B(c_i):

  s_c = c_i + d_i·μ·φ + δ₂·φ² + O(φ³),
  δ₂ = [2·d_i·μ·μ′ − 2μ² − 1/6 + A²/6 + B²/2] / (√2·a′).

*Derivation.* φ³ balance of the same expansion: the diag side contributes
2μ′δ₁ (from μ(s_c) = μ + μ′δ) − 2μ² − 1/6; the axis side contributes
−A³/6 − AB²/2 with A = 1/√2; solving for δ₂ gives the formula. ∎

[COMPUTED] P5 verifies this on all 86 exact solves: resid/φ² matches δ₂
to ≤0.7% for φ < 5e-3 (median 0.03%), and even at the largest φ = 4.0e-2
(t = 25, c6) the mismatch is 4.98% = O(φ³) scale. The B²/2 term carries the
n-dependence: for the b0 family (a′ = 4, B = 4n) the n² coefficient of δ₂ is
√2, i.e. the n²φ² term of K3039 Theorem B′ with coefficient √2 (second
differences of δ₂ across n = 2√2, confirmed at t ∈ {506,…,1191, 31687,
64902}).

**Third-order law.** Write d₁c = √2·μ/a′ for the φ-coefficient of the shift
(equal to d_i·μ), δ₂ as above, and b′ = dB/ds* at c_i (b0/c2/c7: 0, c1/c3:
+1, c4/c6: −1, c5: +2). Then

  s_c = c_i + d₁c·φ + δ₂·φ² + d₃·φ³ + O(φ⁴),
  d₃ = [ (1/√2)(2μ′δ₂ − 4μμ′d₁c − (4/3)μ³ − μ/3)
         + d₁c·(a′(B²/2 + 1/4) + B·b′/√2) ] / a′.

*Derivation.* φ⁴ balance. Axis side: with Θ± = (A₀±B₀) + (a′±b′)δ,
A₀ = 1/√2, the form is ½[sin(Θ₊φ) + sin(Θ₋φ)] and Θφ = Θ₀φ + θ′δφ, so
the φ⁴ terms are a′d₃ − d₁c·ΣΘ₀²θ′/4 with ΣΘ₀²θ′ = 2a′(A₀²+B₀²) +
4A₀B₀b′. Diag side: sin(π/4+x) = A₀(1+x−x²/2−x³/6+…) with
x = 2φ(μ+μ′δ) and sin φ = φ−φ³/6 gives the φ⁴ coefficient
(1/√2)(2μ′δ₂ − 4μμ′d₁c − (4/3)μ³ − μ/3). Solving a′d₃ = diagφ⁴ +
d₁c[a′(A₀²+B₀²)/2 + A₀B₀b′] (A₀² = 1/2) gives the formula. Note b′ enters
at φ⁴ (d₃) but not at φ³ (δ₂): the −A₀B₀b′δφ³ term of the working notes is
genuinely φ⁴ order. ∎

**Fourth-order law.** With A₀ = 1/√2 and d₁c, δ₂, d₃ as above:

  s_c = c_i + d₁c·φ + δ₂·φ² + d₃·φ³ + d₄·φ⁴ + O(φ⁵),
  d₄ = { A₀[2μ′d₃ − 4μμ′δ₂ − 2μ′²d₁c² − 4μ²μ′d₁c + (2/3)μ⁴
             − μ′d₁c/3 + μ²/3 + 1/120]
       + δ₂[a′(A₀²+B²)/2 + A₀Bb′] + d₁c²[A₀(a′²+b′²)/2 + Ba′b′]
       − (A₀⁵ + 10A₀³B² + 5A₀B⁴)/120 } / a′.

*Derivation.* φ⁵ balance of the same expansion. Axis φ⁵ = a′d₄ −
¼Σ(Θ₀²θ′δ₂ + Θ₀θ′²d₁c²) + ΣΘ₀⁵/240 with ΣΘ₀⁵ = 2(A₀⁵+10A₀³B²+5A₀B⁴)
and the ΣΘ₀²θ′, ΣΘ₀θ′² sums as in the third-order law; diag φ⁵ = A₀ times
the bracket (from φ·x⁴/24, −φ³x²/12, φ⁵/120 and the x³ cross terms). ∎

For the b0 family (b′ = 0, a′ = 4, B = 4n) the B⁴ part of d₄ is exactly
5B⁴/(96√2) (μ-independent, from δ₂B²/2 − 5A₀B⁴/(120a′) with
δ₂ = (B²/2−1/12)/(4√2)): the empirical gap/φ ≈ 0.0369·B⁴ scaling below is
this term (5/(96√2) = 0.036828).

**Fifth-order law.** With d₁c, δ₂, d₃, d₄ as above and A₀ = 1/√2:

  s_c = c_i + d₁c·φ + δ₂·φ² + d₃·φ³ + d₄·φ⁴ + d₅·φ⁵ + O(φ⁶),
  d₅ = { A₀[2μ′d₄ − 4μμ′d₃ − 4μ′²d₁cδ₂ − 4μ²μ′δ₂ − 8μμ′²d₁c²
             − (8/3)μ³μ′d₁c + (4/15)μ⁵ − μ′δ₂/3 + (2/3)μμ′d₁c
             + (2/9)μ³ + μ/60]
       + d₃[a′(A₀²+B²)/2 + A₀Bb′] + d₁cδ₂[A₀(a′²+b′²) + 2Ba′b′]
       + d₁c³(a′³ + 3a′b′²)/6
       − d₁c[a′(A₀⁴ + 6A₀²B² + B⁴) + 4A₀B(A₀²+B²)b′]/24 } / a′.

*Derivation.* φ⁶ balance. Axis side: the φ⁶ terms are a′d₅ (from θ′δφ with
δ = d₅φ⁵) − d₃[a′(A₀²+B²)/2+A₀Bb′] − d₁δ₂[A₀(a′²+b′²)+2Ba′b′] −
d₁³(a′³+3a′b′²)/6 + d₁[a′(A₀⁴+6A₀²B²+B⁴)+4A₀B(A₀²+B²)b′]/24 (from the
(Θφ)³ and (Θφ)⁵ expansions; the Θ⁷/5040 term is φ⁷ and does not enter).
Diag side: sin(π/4+x) = A₀(1+x−x²/2−x³/6+x⁴/24+x⁵/120) with
x = 2φ(μ+μ′δ) gives the bracket; d₅ does not enter the diag side at φ⁶. ∎

[COMPUTED] Verification of the third- and fourth-order laws:

(i) On the 86 float64 exact solves (P5, φ ∈ [1.0e-3, 4.0e-2]): resid3/φ³
matches d₃ (median rel dev 4.8% on the 57 rows with φ < 1.5e-3 and
|r₃| > 0.02), and the residual gap is exactly ∝ φ: gap/φ = (r₃−d₃)/φ is
constant per (cx, κ mod 8, n) group to <0.1% across t ∈ [506, 1191]
(e.g. (b0, κ≡2, n=2): 152.0, 152.1, 152.1 at t = 506, 725, 1191), i.e.
gap = δ₄φ⁴ + O(φ⁵). This simultaneously extracts empirical δ₄ values
that obey the σ-symmetry pairings ((κ,n) → (κ+4, n) and (κ,n) → (κ+4, n−1)
give equal δ₄).

(ii) Sixty-digit decimal re-solves (scripts/diag_hi_hp_check.py,
outputs/diag-hi-hp-bigt.txt) of all 8 crossovers at the 12 big-t corpus
records, t ∈ {31687, 64902} (φ ∈ {3.16e-5, 1.54e-5}): 96/96 solved;
r₃ matches d₃ and gap/φ matches d₄ to ~1e-4 relative, the residual being
δ₅φ with empirical δ₅ = (gap/φ − d₄)/φ per case, O(10²–10⁵) (e.g.
(b0, κ≡0, n=2): emp gap/φ = 151.3864 vs d₄ = 151.3851, δ₅ = +43;
(c6, κ≡2, n=3): 7396.83 vs 7397.70, δ₅ = −27464). Small-t cross-references
(t ∈ {25, 513, 732, 951, 965, 1191}) agree with the float64 P5 values and
show emp δ₅ drifting toward the big-t value as φ → 0 (δ₆φ² contamination),
e.g. (b0, κ≡0, n=2): δ₅ = 50.8, 48.4, 47.2, 43.1 at φ = 2.0e-3, 1.4e-3,
1.1e-3, 3.2e-5.

(iii) float64 noise floor. At t ≥ 31687 the float64 P5 residuals deviate
from the laws (e.g. (b0, κ≡0, n=2) at t = 31687: float64 gap/φ = 104.6
vs 151.4). This is an evaluation-precision floor, not a law failure: the
window forms are O(φ), so float64 evaluation carries absolute error
~ε·φ, the bisection root carries ~ε, and r₃ = resid3/φ³ inherits noise
~ε/φ³ ≈ 3e-3 at t = 31687 and 3e-2 at t = 64902 — the same size as the
observed deviations. The 60-digit re-solve (ii) confirms the laws hold
uniformly down to φ = 1.5e-5. Consequence: float64 P5 rows with
φ < 1e-4 must not be used for third- and higher-order residuals;
extended-precision evaluation (as in diag_hi_hp_check.py) is required.

(iv) Fifth-order law. On the same 96 sixty-digit re-solves, the empirical
δ₅ = (gap/φ − d₄)/φ matches the d₅ closed form: median rel dev 0.09%,
p90 0.7% over the 92 cases with |d₅| ≥ 0.5 (best 1e-5 at t = 64902); the
residual is δ₆φ, confirmed by its B-scaling within the c3 family
(δ₆ ≈ 0.021·B⁶ constant across n = 3,4,5). Small-t cross-references
show the same drift toward the prediction as φ → 0.

**Quantitative explanation of the K3044/K3045 shift observations.** The
bracket-edge records of the 0920z hi-rays xcheck are exactly the O(φ)-shift
predicted here, e.g. (exact solves, P5):

  c_2 @ t=1012: s_c = 0.3536158168 = c2 + 6.24e-5; the E-win ray sits at
    s* = c2 + 4.65e-5 (inside the fam side, as observed).
  c_6 @ t=25: s_c = 0.7152289957 = c6 + 8.12e-3; the VFAM(H′)-win ray at
    s* = c6 + 2.05e-3 is on the fam side; the first-order prediction
    (+1.71e-3) is insufficient at this large φ and the second-order term
    (+6.4e-3) closes the gap.
  c_5 @ t=125: s_c = c5 − 4.46e-4; the H-win ray at s* = c5 − 1.76e-4 is
    on the fam side (observed shift smaller than the crossover shift).
  c_7 @ t=1076: s_c = 0.8232075738 (inside the published bracket
    (0.82267, 0.82453)); c_1 @ t=1140: 0.2927490007; c_3 @ t=1131:
    0.4309333691 (both inside their brackets).

## §9 Verification summary [COMPUTED]

Against the published slim corpus (633 records, 7 files: 6 from the
0421z/0520z kits, hi-rays from the 0952z K3044 kit; k up to 203906):

- P0: sweep_ray(544,173) reproduces the published hi-rays record on all 18
  fields including the three bigint sha256; P6 determinism 2/2.
- P1: theory-window reconstruction → exact bigint W → sha256 equals the
  recorded Wdiag sha for **633/633** (μ-ties 0, fallback 0). Float model at
  the rf floor (max rel dev 2.177e-15, floor 2.488e-15).
- P2: span deviation exactly 0.0 (633/633); rung-set equality 633/633.
- P3: verdict consistency (model W < minTT iff recorded diag_beats):
  633/633, TIGHT 0.
- P4: near-crossover audit (|s*−c_i| < 5e-3, 86 records): exact closed-form
  winner prediction vs recorded winner **86/86 AGREE** (both fam-side and
  diag-side, including the K3044 shift observations).
- P5: 86 exact crossover solves; first-, second-, and third-order laws as
  in §8 (third-order columns in the output).
- HP: 96 sixty-digit decimal crossover re-solves at t ∈ {31687, 64902}
  (all 8 crossovers × 12 big-t records); third- and fourth-order laws
  verified to ~1e-4 relative, fifth-order law to ~1e-3 (median), with
  empirical δ₅/δ₆ extraction
  (scripts/diag_hi_hp_check.py, outputs/diag-hi-hp-bigt.txt).

## §10 Limits, 11×11 connection, provenance

- Theorem A′ is proved on the clean domain with distinct residues. Exact
  residue collisions (μ-tie, s* at a phase boundary of §6) degenerate the
  window; the corpus contains none (census 0). Non-consecutive 5-subsets are
  outside the generator's diag candidate definition and are not claimed
  about.
- The crossover laws are [PROVED-1]: first order with O(φ²) remainder
  control by the verified second-order law; the second through fifth orders
  are derived by the same order-by-order balance (φ³/φ⁴/φ⁵/φ⁶) and verified
  on the 86 float64 solves plus the 96 sixty-digit big-t re-solves; the
  O(φ⁶) remainder is finite-φ only, and the float64 evaluation floor
  (§8(iii)) bounds which corpus rows can test it.
- The σ-symmetry μ-equality needs w even (§7); the d-table sign flip is
  unconditional. The erratum of §3 concerns this session lane's unpublished
  working notes only; K3039 Theorem B (b0 row) is reproduced exactly by the
  parity-free form.
- 11×11 connection: the per-ray O(1) window prediction now has exact
  diag-side structure (Theorem A′) for all four w-parities, which removes
  the w-odd blind spot of the previous working notes for any future
  per-ray 3-window prediction at 11×11. No 11×11 verdict is consumed;
  empty-board UNKNOWN unchanged; adoption-pending scratch untouched.
- Provenance: derived and verified by the 1015z fast-lane session
  (2026-12-23). The 633-record corpus, the generator, and the crossover
  constants are prior work (0421z, 0520z, 0952z K3044, 0920z K3045); this
  kit adds the parity-free exact window theorem, the span-1 lemma with its
  reconstruction, the six-phase residue/gap table, the Q(√2) μ-tables with
  the σ-parity theorem, and the two crossover shift laws with their exact
  verification.
