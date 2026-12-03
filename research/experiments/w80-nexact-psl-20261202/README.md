# w80 — N_exact^PSL: universal closed form for S3-regular 6-subset orbits of PSL(2,q)

Follow-up to w79/K1552 (N_exact^PGL closed form), resolving its listed next
task: "N_exact^PSL (connection with K1542's G_split)".

## Theorem Z (proved; proof.md)

For q odd, with G = PGL(2,q), Γ = PSL(2,q), χ = det mod squares:

    N_exact^PSL(q) = 2·Σ_c [cond_c]·nExact_c
                   + [6|q−1] + [12|q−1]            (D12 orbit; odd char ∉ {3,5})
                   + 2·[8|q−1]·[4|q−1]·[char ≠ 5]   (S4 orbit)
                   + 2·[8|q−1]·[char 5]             (S5 orbit)

* classes c = (fp of order-3, fp of involution), cond_c from Lemma 4:
  involution flavor split → q ≡ 1 mod 4; nonsplit → q ≡ 3 mod 4;
* nExact_c (per-class count of |K| = 6 regular orbits), char ≠ 3:
  ff_c/12 − (1/2)[c = c_D] − [4|q−1][c = c_S] − (1/2)[char 5][c = c_S5];
  char 3: single class (1,2), (q−3)/6 − [4|q−1];
* ff: (2,2): q−7, (2,0): q−1 (3|q−1); (0,2): q−5, (0,0): q+1 (3|q+1);
  (1,2): q−3 (char 3) — w76 Theorem B;
* c_D = (c3f, split iff 12|q∓1), c_S = (c3f, split iff 8|q−1),
  c_S5 = (c3f, split iff m even).

char 2: PGL = PSL → N^PSL = N^PGL (w79 Theorem Y).

## Structural lemmas (proved in proof.md)

* **L1**: every order-3 element of PGL(2,q) (q odd) lies in PSL(2,q).
  (split ω is always a square since 6 | q−1; nonsplit via the F_{q²}
  quadratic character with (q+1)/3 even since q ≡ 5 mod 6; char 3 det 1.)
* **L2**: involution ∈ PSL ⟺ (split ∧ q≡1 mod 4) ∨ (nonsplit ∧ q≡3 mod 4).
* **L3**: in a regular S3 all three involutions share χ and flavor
  (h′h^{-1} ∈ ⟨c⟩ and χ(c) = +1), so H ≤ Γ is decided by class × q mod 4.
* **D12 asymmetry**: the free S3 of a *split* D12 orbit is always in PSL
  (χ(h_odd) = χ(λ^{odd+3}) = 1); the free S3 of a *nonsplit* D12 orbit is
  **never** in PSL — the flavor bit (12 | q+1) is locked against q mod 4
  (q≡11 mod 12 ⟺ q≡3 mod 4; q≡5 mod 12 ⟺ q≡1 mod 4).
* **S4**: K ≤ PSL ⟺ 8 | q−1 (det classes ⟨2, i⟩); otherwise K∩PSL = A4 has
  no S3 → the orbit contributes 0. (Both "PSL-regular" and "not at all".)
* **S5 (char 5)**: the 10 free S3s are the 10 *outside* A5; K ≤ PSL ⟺
  8 | q−1 ⟺ m even (F_5^× inside squares). At m odd the S5 orbit is NOT
  S3-regular under PSL — e.g. N^PSL(5) = 0 although N^PGL(5) = 1 orbit of
  S5 type exists (its PSL-stabilizer A5 acts 3+3, not freely).

## Values (census-verified, q = all prime powers ≤ 49)

q:      2  3  4  5  7  8  9  11 13 16 17 19 23 25 27 29 31 32 37 41 49
N^PGL:  0  0  0  0  0  1  0  1  0  2  1  2  3  3  4  3  4  5  4  5  6
N^PSL:  0  0  0  0  1  1  2  2  2  2  2  3  4  4  0  4  5  5  6  6  8

Notable: **q = 27: N^PSL = 0** (all 4 regular orbits have split involutions
but 27 ≡ 3 mod 4, so none descend to PSL); q = 5: S5 orbit fully non-regular
under PSL.

## Verification (w80.js)

* LEVEL B: 23 bodies (q = 2..49 prime powers), full PGL census from scratch
  (GF field axioms, |G| assert, generator closure assert, per-orbit
  stabilizer rescan), per-S3 class + PSL membership, per-orbit PSL-BFS split
  verification; per-class |K| = 6 counts checked against the nExact_c table;
  absorption inventory checked against w79 (D12/S4/S5, s = 1/4/10, classes).
* Independent direct PSL census for odd q ≤ 31: orbit BFS under PSL
  generators (x↦x+1, x↦a²x, x↦−1/x) with K^PSL rescan and s⁺ recounted from
  scratch — matches the derived count everywhere.
* LEVEL A: integrality + non-negativity of Theorem Z for all prime powers
  ≤ 100000 (9700 bodies) + cross-check against all LEVEL B census bodies.
* L1/L2/L3 are also machine-asserted per element / per S3 in every census run.

## Relation to K1542 (G_split)

N^PSL − N^PGL-regular-refinement: the S3-regular part of the PSL/PGL orbit
split G_split(6,q) now has a universal closed form
(Σ_orbits (contrib−1) = Theorem Z − N_exact); the remainder isolates the
non-regular part of G_split(6,q).

## Files

* w80.js — census + closed form (modes: levelA <bound>, levelB <qs>)
* proof.md — Theorem Z and Lemmas L1–L4 with the D12/S4/S5 descent analysis
* outputs/w80_levelB.json — 23-body census with per-class data
* outputs/w80_levelA.json — LEVEL A integrality scan + LEVEL B cross-check
