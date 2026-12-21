# w74: S₃-regular 6-subset orbits of PGL(2,q) — direct N_G(H)-orbit computation, two proved theorems, census cross-verification

Date: 2026-12-02. Fast lane, follows w73 (K1546). K1546 left the S₃-regular
per-q orbit counts (11:1, 13:0, 17:1, 19:2, 23:3, 29:3, 31:4, 37:4, 41:5)
without a closed form. This run (a) re-derives them by a completely
different algorithm (no subset enumeration), (b) proves two universal
theorems that reduce most of the count to closed form, and (c) isolates
the remaining obstruction ("absorption" into D₁₂/A₄/S₄ overgroups) as the
concrete next target.

## Method (independent of w73.js)

Let G = PGL(2,q), q odd prime, q ≠ 3, and H ≅ S₃ ≤ G.

Reduction lemma (proved in proof.md, Lemma 1): a 6-subset S ⊂ P¹(F_q) whose
stabilizer is H acting as the regular S₃-action is exactly a size-6 H-orbit
on P¹ whose full G-stabilizer has order 6. G-orbits of such subsets are in
bijection with N_G(H)-orbits of exact size-6 H-orbits (fixed H; the two
flavors are handled separately).

Computation per q (w74.js):
- enumerate PGL(2,q) as matrices mod scalar (canonical first-nonzero = 1);
- σ: x↦1/(1−x) (order 3); find every involution τ with τστ⁻¹ = σ²;
- flavor = split if τ fixes 2 points of P¹, nonsplit if 0;
- H = ⟨σ, τ⟩ (order 6); H-orbits on P¹; keep size-6 orbits;
- exact = those with |Stab_G(O)| = 6 (stabOrder by full G-scan);
- N_G(H) computed by conjugation test (order 12 in all 11 q);
- nOrb = number of N_G(H)-orbits on exact orbits.

## Results

theory_check.txt (11/11 q, all checks PASS):

| q | f₃ | split nH (pred) | split nExact/nOrb | nonsplit nH (pred) | nonsplit nExact/nOrb | total | w73 census |
|---|---|---|---|---|---|---|---|
| 11 | 0 | 1 (1) | 0/0 | 2 (2) | 2/1 | 1 | 1 |
| 13 | 2 | 1 (1) | 0/0 | 2 (2) | 0/0 | 0 | 0 |
| 17 | 0 | 2 (2) | 0/0 | 3 (3) | 2/1 | 1 | 1 |
| 19 | 2 | 2 (2) | 2/1 | 3 (3) | 2/1 | 2 | 2 |
| 23 | 0 | 3 (3) | 2/1 | 4 (4) | 4/2 | 3 | 3 |
| 29 | 0 | 4 (4) | 4/2 | 5 (5) | 2/1 | 3 | 3 |
| 31 | 2 | 4 (4) | 4/2 | 5 (5) | 4/2 | 4 | 4 |
| 37 | 2 | 5 (5) | 4/2 | 6 (6) | 4/2 | 4 | 4 |
| 41 | 0 | 6 (6) | 4/2 | 7 (7) | 6/3 | 5 | 5 |
| 43 | 2 | 6 (6) | 6/3 | 7 (7) | 6/3 | 6 | (prediction) |
| 47 | 0 | 7 (7) | 6/3 | 8 (8) | 8/4 | 7 | (prediction) |

- nH formula (Theorem A) verified 11/11 (okT).
- nOrb = nExact/2 (Theorem B) verified 11/11 (okFree).
- totals match the w73/K1546 census 9/9 on the overlap q ≤ 41.
- New testable predictions beyond the census range: q=43 → 6, q=47 → 7.

## Theorems (proofs: proof.md)

- **Theorem A (nH closed form, universal)**. Let f₃ = 2 if q ≡ 1 (mod 3), else 0.
  For H ≅ S₃ with nonsplit involutions, the number of points of P¹ with
  trivial H-stabilizer is T = q + 1 − f₃, so nH = (q+1−f₃)/6.
  With split involutions, T = q − 5 − f₃, so nH = (q−5−f₃)/6.
  Proof: Möbius inversion over the subgroup lattice of S₃, using: an order-3
  element fixes f₃ points; a split involution fixes 2 and a nonsplit 0;
  no point is fixed by all of H; distinct involutions of H share no fixed point.
- **Theorem B (free involution action, universal)**. If O is a size-6 H-orbit
  with |Stab_G(O)| = 6 exactly, then every n ∈ N_G(H) ∖ H moves O to a
  different H-orbit. Hence N_G(H) acts on exact orbits with all orbits of
  size 2 and nOrb = nExact/2. Proof: n(O) = O would give ⟨H, n⟩ ≤ Stab_G(O)
  of order > 6, contradiction.
- **Lemma 1 (regular = exact size-6 orbit)**. If |Stab_G(S)| = 6 then the
  action on S is transitive and faithful, hence regular; Stab ⊇ H with equal
  order forces Stab = H. In particular C₆-regular sets never arise from exact
  H-orbits (S₃ is not a subgroup of the abelian C₆), consistent with the
  absence of a C₆ type in K1546.

## Open gap (next target)

nExact = nH − absorbed. Absorbed orbits are size-6 H-orbits whose full
stabilizer is a proper overgroup of H: D₁₂ (6-cycle sets, exist iff 6 | q−1;
the two S₃-flavors inside D₁₂ behave differently — one absorbs the 6-orbit,
the other splits it 3+3, matching K1546 Theorem 4), A₄ (q² ≡ 1 mod 16),
S₄ (octahedral, q ≡ 1 mod 8), S₅ (q=5 only). Observed absorbed counts are
irregular (e.g. nonsplit: 13:2, 17:1, 19:1, 29:3, 31:1, 37:2; split: 23:1,
37:1, 41:2, else 0); a closed form for absorption is the remaining piece of
the full orbit-count formula (w74 continuation).

## Disclosure

- check.py / build.py not executed (sandbox lacks the full repo checkout);
  customary disclosure as in w72/w73.
- All content here is finite verification over q ∈ {11,…,47} plus universal
  proofs explicitly marked as such; nothing else is claimed as a theorem.

