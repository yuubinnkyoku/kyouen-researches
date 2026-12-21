# w80 proof — N_exact^PSL universal closed form (Theorem Z)

q a prime power, G = PGL(2,q), P = P^1(F_q). For q even PGL = PSL and
N_exact^PSL = N_exact^PGL (w79 Theorem Y, char 2 branch). **Throughout, q is odd.**

Γ = PSL(2,q) ⊂ G, index 2. χ : G → {±1}, χ(g) = quadratic character of det of
any representative matrix (well-defined: rescaling changes det by a square).
Γ = ker χ.

Goal: count PSL-orbits of 6-subsets S ⊂ P whose PSL-stabilizer Stab_Γ(S)
contains an S3 acting freely transitively on S ("S3-regular PSL orbit").

## Lemma 1 (L1): every order-3 element of G lies in Γ

Order-3 elements fall into three conjugacy classes of subgroups:

1. split semisimple (exists iff 3 | q−1): conjugate to x ↦ ωx, ω a primitive
   cube root of unity. det = ω. q odd with 3 | q−1 forces q ≡ 1 (mod 6), so
   (q−1)/3 is even and ω = α^{(q−1)/3} = (α^{(q−1)/6})² is a square.
2. nonsplit semisimple (exists iff 3 | q+1): parameterized by the nonsplit
   torus T ≅ F_{q²}^×/F_q^× of order q+1. For a representative μ ∈ F_{q²}^×
   whose class has order 3, det = N(μ) and
   χ(det) = N(μ)^{(q−1)/2} = μ^{(q²−1)/2} = the quadratic character of μ in
   F_{q²}. Class order 3 means μ = β^{j(q+1)/3} with gcd(j,3) = 1 (β
   primitive in F_{q²}^×); q odd with 3 | q+1 forces q ≡ 5 (mod 6), so
   (q+1)/3 is even, so μ is a square in F_{q²}, so χ(det) = +1.
3. unipotent (char 3): conjugate to x ↦ x+1 with det 1.

χ is a class function, so every order-3 element has χ = +1. ∎

## Lemma 2 (L2): involutions

An involution (projective order 2) has a trace-0 representative
[[0,B],[C,0]], acting as x ↦ B/(Cx); det = −BC, fixed points solve x² = B/C.
Write u = B/C. Then χ(det) = χ(−1)χ(u), the involution is split (2 fixed
points) iff u is a square, and

    χ = +1  ⟺  (split ∧ q ≡ 1 mod 4) ∨ (nonsplit ∧ q ≡ 3 mod 4).  ∎

## Lemma 3 (L3): uniformity inside a regular S3

Let H ≅ S3 ≤ G act freely transitively on a 6-set S. Any two involutions
h, h′ of H satisfy h′h^{-1} ∈ {c, c²} (c an order-3 element), so
χ(h′) = χ(h)χ(c) = χ(h) by L1. By L2 the two involution flavors carry
opposite χ for any fixed q mod 4, so all three involutions share both χ and
flavor. Likewise the two order-3 elements are inverses, χ(g²) = χ(g)² = 1 and
they are conjugate in H. Hence H ≤ Γ ⟺ its involutions lie in Γ, a condition
depending only on (class of H) × (q mod 4). ∎

Class of H: key = (fp of order-3 elements, fp of involutions) — well-defined
by L3; this is exactly the w76 class system.

## Lemma 4 (L4): class condition

    H ≤ Γ ⟺ (involution flavor split ∧ q ≡ 1 mod 4)
            ∨ (involution flavor nonsplit ∧ q ≡ 3 mod 4).            ∎

## Class accounting (w76 Theorem B / Theorem D, per class)

Classes and free points of a representative (w76 Thm B, proved):

| char        | classes  | ff (free points) |
|-------------|----------|-------------------|
| odd ≠ 3, 3\|q−1 | (2,2) | q−7 |
|             | (2,0)    | q−1 |
| odd ≠ 3, 3\|q+1 | (0,2) | q−5 |
|             | (0,0)    | q+1 |
| 3           | (1,2)    | q−3 |

|N_G(H)| = nGH = 12 (odd, char ≠ 3), 6 (char 3); classSize = |G|/nGH. With
R_c = classSize_c · ff_c/6 (number of pairs (H, S), H in class c fixfree on
S — each fixfree S is a free H-orbit on the ff_c free points), the per-class
Theorem-D identity Σ_O s_c(O)/|K_O| = R_c/|G| gives

    nExact_c := #{|K| = 6 regular orbits of class c}
             = 6 R_c/|G| − 6 Σ_{absorption orbits} s_c(K)/|K|
             = ff_c/12 − Σ_{abs} 6 s_c(K)/|K|     (char ≠ 3)
             = ff_c/6  − Σ_{abs} 6 s_c(K)/|K|     (char 3).

## Absorption orbits (inventory: w79/K1552 — D12, S4, S5 only)

### D12 orbit (odd char ∉ {3,5}; exists always)

K = N(⟨λ⟩), λ of projective order 6 (split iff 6 | q−1, nonsplit iff 6 | q+1),
S = a free ⟨λ⟩-orbit (w77 Theorem F standard form). All 6 reflections
stabilize S; the two S3s are ⟨λ², h_even⟩, ⟨λ², h_odd⟩; exactly one acts
freely on S (w76: s(D12) = 1).

Split λ: reflections h_k : x ↦ c²λ^k/x; h_k fixes ±c√(λ^k), and √(λ^k) ∈ ⟨λ⟩
iff k is even, so the free S3 is ⟨λ², h_odd⟩ (odd k). Its χ:
χ(det h_odd) = χ(−c²λ^odd) = χ(λ^{odd+3}) = χ(λ)^{even} = **+1**: the free S3
of a split D12 orbit is always in Γ. Its involution flavor: χ(u) = χ(λ)^odd =
χ(λ) = +1 iff 12 | q−1 → **class (2, split iff 12|q−1)**.

Nonsplit λ: in the torus model (w78 §3), reflections are h_{k} = λ^{k}ρ with
ρ the Frobenius reflection, det ρ = −1 (basis {1, β}, β² a nonsquare:
ρ(1)=1, ρ(β)=−β), and det(λ^kρ) = N(λ)^k·(−1). Writing λ = β^{j(q+1)/6}
(class order 6), χ_q(N(λ)) = β^{j(q+1)/6·(q+1)(q−1)/2} = (−1)^{j(q+1)/6·...}
reduces to χ(N(λ)^k) = (−1)^{k·j(q+1)/6·(q+1)/6}: with k even iff 12 | q+1:

* 12 | q+1 (q ≡ 11 mod 12): all reflections have χ = χ(−1) = −1 → free S3 ⊄ Γ.
* 12 ∤ q+1 (q ≡ 5 mod 12): χ(h_{k}) = (−1)^k, the free S3 is ⟨λ², h_odd⟩
  (its even-k rival fixes two points of S; census-confirmed at q = 17, 29),
  so χ(free S3) = −1 ⊄ Γ.

In both nonsplit cases the free S3 is **never** in Γ — uniformly because the
flavor bit (12 | q+1) is locked against q mod 4: q ≡ 11 mod 12 ⟺ q ≡ 3 mod 4,
q ≡ 5 mod 12 ⟺ q ≡ 1 mod 4, and L4 then fails on both branches. The same
lock makes the split-6 free S3 always pass L4. (Nonsplit free-parity step:
machine-verified at q = 11, 17, 23, 29, 41; the χ algebra above is proved.)

Contribution of the D12 orbit to N^PSL: 2 if K ≤ Γ (⟺ 12 | q∓1), 1 if
K ⊄ Γ but free S3 ≤ Γ (split-6 only), 0 (nonsplit-6). Net:
**contrib_D12 = [6|q−1] + [12|q−1]**.

### S4 orbit (4 | q−1, char ≠ 5; includes char 3)

K ≅ S4 octahedral, standard form S = {0, ∞} ∪ x·μ4 (w77 Theorem G). Det
classes of K: ⟨2, i⟩ mod squares (x ↦ ix has det i; the order-3 rotation
(x−1)/(x+1) has det 2; involutions have det −1 = i²). Hence
K ≤ Γ ⟺ χ(2) = χ(i) = +1 ⟺ **8 | q−1** (both equivalent to q ≡ 1 mod 8);
otherwise K ∩ Γ ≅ A4, which contains no order-6 subgroup, so the 4 free S3s
(all conjugate inside K → one class) lie outside Γ: s⁺ = 0. When K ≤ Γ the
4 free S3s are in Γ, so both PSL orbits of the split PGL orbit are
S3-regular. Free-S3 class: (c3 flavor, involution flavor split iff 8 | q−1)
(by L2 at q ≡ 1 mod 4). **contrib_S4 = 2·[8|q−1]** (char ≠ 5, 4 | q−1).

### S5 orbit (char 5)

K ≅ PGL(2,5), a subfield subgroup (w77 Theorem X). Its 20 S3s split into 10
inside A5 = K ∩ SL-side and 10 outside; the 10 free S3s (s = 10) are the
outside ones (at q = 5 the census shows their class (0,0) with χ = −1; A5's
S3s act on P^1(F_5) with orbit type 3+3, not freely — w78 Lemma 1). Det
classes of K = image of F_5^× ⊂ F_q^×/(squares), trivial ⟺ 8 | q−1 ⟺ m even
(q = 5^m: 5² ≡ 1 mod 8). So K ≤ Γ ⟺ m even; then both PSL orbits are
S3-regular with s⁺ = 10. If m odd, K ∩ Γ = A5 contains only the non-free
S3s → s⁺ = 0. **contrib_S5 = 2·[8|q−1]** (char 5). Free-S3 class:
(c3 flavor by m parity, involution flavor split iff m even).

## Theorem Z (universal closed form)

    N_exact^PSL(q) = 2·Σ_c [cond_c]·nExact_c
                   + [6|q−1] + [12|q−1]                       (D12; odd char ∉ {3,5})
                   + 2·[8|q−1]·[4|q−1]·[char ≠ 5]              (S4)
                   + 2·[8|q−1]·[char 5]                        (S5)

with the nExact_c table above, abs-class targets
c_D = (c3f, split iff 12|q∓1), c_S = (c3f, split iff 8|q−1),
c_S5 = (c3f, split iff m even), absorption subtractions
(1/2)·[c = c_D] (D12), 1·[c = c_S] (S4, |K| = 24, s = 4),
(1/2)·[c = c_S5] (S5, |K| = 120, s = 10), and cond_c = L4. char 2: N^PSL =
N^PGL (Theorem Y). This is exactly `nExactPSLClosed` in w80.js.

Proof of the assembly: every S3-regular PGL orbit O contributes to N^PSL:
2 if K ≤ Γ (splits into two PSL orbits with stabilizer K), else [s⁺(K) ≥ 1]
(its unique PSL orbit has stabilizer K ∩ Γ). For |K| = 6 orbits, K ≅ S3 so
K ≤ Γ ⟺ cond_class, giving 2·Σ_c cond_c·nExact_c. Absorption orbits
contribute contrib_D12 + contrib_S4 + contrib_S5, and their free S3s are
exactly the s_c that the class accounting subtracts from nExact_c, so no
orbit is counted twice. ∎

## Relation to K1542 (G_split)

The S3-regular contribution to the PSL/PGL total-orbit split is
N^PSL − N_exact = Σ_orbits (contrib − 1); by Theorem Z this is a universal
closed form too, and can be subtracted from G_split(6,q) to isolate the
non-regular part.

## Machine verification (w80.js)

LEVEL B (23 bodies, q = 2..49 all prime powers): full PGL census (GF from
scratch with field-axiom checks, |G| assert, generator closure assert),
per-orbit stabilizer rescan, free-S3 detection with per-S3 class + PSL
membership, per-orbit PSL-BFS split verification (orbit sizes under PSL
generators x↦x+1, x↦a²x, x↦−1/x), and — independently — a direct PSL census
for odd q ≤ 31: orbit BFS under PSL generators only, K^PSL rescanned
directly, s⁺ recounted from scratch. Checks (all pass):
(a) L1, L2 as per-element asserts for every element of every q.
(b) L3 as per-S3 asserts (3 involutions share flavor and χ).
(c) nExactPSL(census) = closed form; nExactPGL(census) = Theorem Y.
(d) stab-6 per-class census counts = nExact_c table (per class, per q).
(e) absorption inventory = w79 (D12/S4/S5 with s = 1/4/10) and their
    contributions and classes match the closed-form targets.
(f) direct PSL census = derived PSL count (odd q ≤ 31).
LEVEL A: Theorem Z integrality + non-negativity for all prime powers
q ≤ 100000 (9700 bodies) plus cross-check against the LEVEL B census values.
