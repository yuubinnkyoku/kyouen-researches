# grid-pairwise-ann-tight (K3244 kit)

Session: 2026-12-25 0730z fastlane. Author lane: 高速レーン (yuubinnkyoku/kyouen-researches).
Verdict: **ALL PASS** (core=3728 ext=2072 full=3649, fail=0, deterministic
re-run byte-identical, stdlib only, ~0.4 s, exit 0).

## Attribution and scope

This kit builds on the grid-sum non-coprime kernel series:
K3238 (im μ = ideal((x^N+1)/L), dim identities), K3239 (kernel module
classification: invariant factors = valuations with one argmax dropped;
ann(K) = ∏φ^{second-max v_φ(cof_r)}), K3240/K3241/K3242 (tensor side),
K3243 (μ↔tensor dictionary, C1 ord(τ|_K) | G, negative numeric-duality
result). K3243's C1 proof used the divisibility chain
ann | lcm_{r<s} gcd(cof_r, cof_s) | x^G+1 and left the tightness
condition ord = G open ("ord=tight は未特徴づけ", census 1900/3728).

This kit closes that open question and strengthens the divisibility to
an equality with a pairwise formula:

1. **PAT** ann(K) = lcm_{r<s} gcd(cof_r, cof_s) (equality; the reverse
   divisibility is new).
2. **POI** ord(τ|_K) = lcm_{r<s} ord(x mod gcd(cof_r, cof_s)).
3. **TIGHT** exact per-prime witness criterion for ord = G.
4. **FULL** g_r = 1 for all r ⟹ ord = G always (full-code case is
   universally tight).
5. **C4** the multiset of pairwise gcds determines the whole module K
   up to F₂[x]-isomorphism (more is pairwise than the annihilator).
6. Pairwise reformulations of semisimplicity and τ = id.

The classification of K (invariant factors, dropped-argmax form) remains
K3239's theorem; PAT is an honest corollary of K3239 + the elementary
Lemma L1 below, and the new content is the pairwise formula, its order
identity, the tightness criterion, FULL, and C4.

## Setup

k ≥ 2 lengths n_r ≥ 2 (any parity mix), N = ∏_r n_r, divisors
g_r | x^{n_r}+1, cofactors cof_r = (x^{n_r}+1)/g_r. The component r is
the ideal g_r·F₂[x]/(x^{n_r}+1) ≅ F₂[x]/(cof_r) (basis g_r x^j,
j < deg cof_r), embedded into F₂[x]/(x^N+1) by the spread map
(repition with stride N/n_r, i.e. multiplication by (x^N+1)/(x^{n_r}+1)).
μ = Σ_r spread_r, K = ker μ, τ = x-action on K. This is exactly the
K3238/K3239/K3243 setup (same spread-matrix elimination code lineage).

Write m_r = odd part of n_r, a_r = v₂(n_r). For an irreducible φ | x^{n}+1
the root order d_φ is the minimal odd d with φ | x^d+1; d_φ | m_r, and
v_φ(x^n+1) = 2^{a_r}·[d_φ | m_r] (x^m+1 squarefree for m odd, char-2 LTE
gives v_φ(x^m+1) = [d_φ | m]). Standard unipotent formula in char 2:
ord(x mod φ^u) = d_φ·2^{⌈log₂ u⌉}, because v_φ(x^{d_φ w}−1) = 2^{v₂(w)}.

## Lemma L1 (second-max = max over pairs of min)

For c_1,…,c_k ∈ ℤ≥0 (k ≥ 2) with sorted values s_1 ≥ s_2 ≥ … ≥ s_k:
second-max = s_2 = max_{r<s} min(c_r, c_s).

Proof. Any pair has min ≤ s_2 (two indices with values > s_2 would
contradict the definition of s_2). The two indices attaining s_1 and s_2
form a pair with min = s_2. ∎

## PAT (pairwise annihilator theorem)

**ann(K) = lcm_{r<s} gcd(cof_r, cof_s) =: H.**

Proof. By K3239, K ≅ ⊕_φ ⊕_{r≠r*(φ)} F₂[x]/(φ^{v_φ(cof_r)}) where r*(φ)
is one argmax of v_φ(cof_·). The annihilator of a direct sum is the lcm
of the summand annihilators, so
v_φ(ann(K)) = max_{r≠r*} v_φ(cof_r) = second-max_r v_φ(cof_r)
(the last step: if the max is attained once the max over the rest is the
second-max; if attained t ≥ 2 times the dropped list still contains it).
On the other side v_φ(gcd(cof_r, cof_s)) = min(v_φ(cof_r), v_φ(cof_s)) and
v_φ(lcm of the pairwise gcds) = max_{r<s} min(…) = second-max by L1.
Equal φ-valuations for all φ ⟹ equal monic polynomials. ∎

Three independent verification routes agree on every case:
(i) K3239 closed form (valuations), (ii) pure polynomial
lcm of pairwise gcds, (iii) the minimal polynomial m_T of the directly
computed restricted shift: H(T) = 0 gives m_T | H, and the flag jump
nullity(φ(T)^u) > nullity(φ(T)^{u−1}) at u = v_φ(H) gives
v_φ(m_T) ≥ u; together v_φ(m_T) = v_φ(H) for all φ, so m_T = H; and
ann(K) = (m_T) because ann(K) = {f : f(T) = 0}.

## POI (pairwise order identity)

**ord(τ|_K) = lcm_{r<s} ord(x mod gcd(cof_r, cof_s)).**

Proof. ord(τ|_K) = ord(x mod ann(K)) (τ is x on K). For any family h_i:
x^s ≡ 1 mod lcm(h_i) ⟺ x^s ≡ 1 mod each h_i ⟺ ord(x mod h_i) | s for all
i, so ord(x mod lcm) = lcm of the ords. Apply to ann(K) = lcm of pairwise
gcds (PAT). ∎

Matrix anchor: T^{ord_pw} = I and T^s ≠ I for every proper divisor s
(divisor minimality), on all 3728 core cases.

## C1 reproof (one line, K3243)

gcd(cof_r, cof_s) | gcd(x^{n_r}+1, x^{n_s}+1) = x^{gcd(n_r,n_s)}+1 and
ord(x mod x^g+1) = g (each φ | x^g+1 has v_φ = 2^{v₂(g)} and the lcm of
all root orders of x^{odd(g)}+1 is odd(g)). So each pairwise ord divides
gcd(n_r,n_s), hence ord(τ|_K) | G := lcm_{r<s} gcd(n_r,n_s). ∎

## TIGHT (criterion for ord = G)

Let G = lcm_{r<s} gcd(n_r,n_s). Note v_p(G) = second-max_r v_p(m_r) =: E_p
for odd p, and v₂(G) = second-max_r a_r =: A (both by L1 applied to the
pairwise gcds of the lengths). Then:

**ord(τ|_K) = G ⟺ for every prime p | G a witness exists:**
- **odd p (E_p ≥ 1):** some irreducible φ with
  p^{E_p} | d_φ divides some pairwise gcd(cof_r, cof_s);
- **p = 2 (A ≥ 1):** some irreducible φ and pair (r,s) with
  v_φ(gcd(cof_r, cof_s)) ∈ (2^{A−1}, 2^A], i.e.
  ⌈log₂ v_φ(gcd)⌉ = A.

Proof. By POI and the order formula, for odd p
v_p(ord) = max{v_p(d_φ) : φ | gcd(cof_r,cof_s) for some pair}, and for
p = 2, v₂(ord) = max over pairs, φ of ⌈log₂ v_φ(gcd)⌉. Bounds: if
φ | cof_r ∩ cof_s then d_φ | gcd(m_r, m_s), so v_p(d_φ) ≤ E_p; and
v_φ(gcd(cof_r,cof_s)) ≤ 2^{min(a_r,a_s)} ≤ 2^A (at most one length has
a_r > A). Hence v_p(ord) ≤ v_p(G) (C1 again), and v_p(ord) = v_p(G)
holds iff the respective witness exists. By unique factorization,
ord = G ⟺ v_p(ord) = v_p(G) for all primes p | G. ∎

The verifier checks on every case: (tight_actual == tight_criterion) and,
stronger, per prime p the exact predicted value
v_p(ord) = max witness valuation equals the actual v_p(ord_pw).

**Corollaries (pairwise reformulations).**
- C2': K semisimple ⟺ H squarefree ⟺ every pairwise gcd(cof_r, cof_s)
  is squarefree (equivalent to K3239 系2 / K3243 C2).
- C3': τ|_K = id ⟺ H | x+1 ⟺ every pairwise gcd ∈ {1, x+1}
  (equivalent to the K3239/K3243 τ = id boundary).
- k = 2: ann = gcd(cof_1, cof_2) (K3238 T3 instance); all-identical:
  ann = cof (K3238 T5 instance).

## FULL (full-code case is always tight)

**If g_r = 1 for all r then ord(τ|_K) = G.**

Proof. cof_r = x^{n_r}+1, so gcd(cof_r, cof_s) = x^{gcd(n_r,n_s)}+1
(classical), whose x-order is exactly gcd(n_r,n_s). Every pairwise term
in POI is tight, so the lcm is G. ∎

Census: 3649/3649 full-case tuples tight (2-tuples to 100, 3-tuples to
20 with product ≤ 8000, 4-tuples with entries 2..6, k = 5,6 samples;
conservative safe_n filter). This is a theorem, the census is a
consistency check of the implementation.

## C4 (pairwise gcds determine the module)

**The multiset {gcd(cof_r, cof_s) : r < s} determines K up to
F₂[x]-isomorphism (given k).**

Proof. Per irreducible φ, sort the valuations
v_φ(cof_1..cof_k) = s_1 ≥ s_2 ≥ … ≥ s_k. The pairwise gcds give the
multiset of pairwise mins {min(c_r,c_s)} = {s_j with multiplicity j−1,
j = 2..k} (the pair of sorted ranks i < j has min = s_j). K3239's
dropped multiset is {s_2, …, s_k} (full profile minus one argmax).
Reconstruction: process distinct values top-down; if value v occupies
sorted ranks j0+1..m then its multiplicity in the mins is
μ = Σ_{j0<j≤m}(j−1) = (m−1)m/2 − (j0−1)j0/2, strictly increasing in m,
so m is recovered from μ by m = (1+√(1+8μ+4j0(j0−1)))/2, and the dropped
multiplicity of v is m − j0. Induction over distinct values recovers
{v_φ(cof_r) : r ≠ r*} for every φ, i.e. the full invariant-factor
decomposition of K. ∎

Verified: 17704 per-φ reconstructions (5800 cases) all match the K3239
closed-form dropped multisets. Note the pairwise gcds lose exactly the
argmax information, which K forgets too; the annihilator alone does not
determine K (it keeps only the max dropped valuation per φ), so C4 is
strictly stronger than PAT.

## Verification design

- **Core (matrices, 3728 cases):** identical case space to the K3243 kit
  (same 221 tuples, same divisor sampling) for census comparability.
  Direct side uses no characters and no valuations: kernel basis by
  spread-matrix elimination, restricted shift T by tracked
  back-substitution (invariant rem + Σ acc_i·kbasis_i = w re-verified),
  then H(T) = 0, per-φ flag jumps at u = v_φ(H), T^{ord_pw} = I with
  divisor minimality, dim K = W − deg lcm(cof_r) (K3238 T2).
- **EXT (poly-only, 2072 cases):** extra tuples (2-tuples ≤ 40 with
  product ≤ 256, 3-tuples ≤ 10 with product ≤ 256), PAT/POI/C4/TIGHT
  poly-level + per-prime exactness.
- **FULL (poly-only, 3649 tuples):** gcd identity + tightness.
- **Census cross-check:** core tight count 1900/3728 exactly reproduces
  the published K3243 census (ord here computed by the pairwise route,
  there by ord(x mod ann)) — an independent consistency anchor.
- Deterministic: re-run byte-identical (elapsed field aside). stdlib only.

## Census anatomy (finite data, not universal claims)

5800 general cases: 3193 tight, 2607 untight. Failing primes by case
count: 2 → 1632, 3 → 849, 5 → 247, 7 → 78, 11 → 38, 13 → 12. The prime
2 is the most fragile: its witness needs both top-2-adic cofactors to
keep φ-depth > 2^{A−1} at a common φ, so any g_r eating one (x+1)-power
at the wrong place loses it. All-pairs-tight: 2975 cases; some pair
untight: 2825; globally tight with some pair untight: 218 (pairwise
tightness is sufficient, not necessary); globally tight with ALL pairs
untight: exactly one core case, see the (6,6,6) worked example.

## Worked examples (15, all pass)

| ns | g | H | ord | G | tight | note |
|---|---|---|---|---|---|---|
| (3,3) | (x+1, x+1) | x²+x+1 | 3 | 3 | ✓ | E₃×E₃ |
| (3,3) | (1,1) | x³+1 | 3 | 3 | ✓ | full |
| (3,3,5) | (1,1,1) | x³+1 | 3 | 3 | ✓ | full |
| (2,2,2) | (1,1,1) | (x+1)² | 2 | 2 | ✓ | full |
| (2,4,8) | (1,1,1) | (x+1)⁴ | 4 | 4 | ✓ | full |
| (2,4) | (1,(x+1)³) | x+1 | 1 | 2 | ✗ | prime 2 lost |
| (3,6) | (1,1) | x³+1 | 3 | 3 | ✓ | full |
| (3,6) | (x²+x+1, (x+1)(x²+x+1)²) | x+1 | 1 | 3 | ✗ | prime 3 lost |
| (3,3,3) | (1,1,1) | x³+1 | 3 | 3 | ✓ | identical |
| (4,4) | (1,1) | (x+1)⁴ | 4 | 4 | ✓ | identical |
| (6,10,15) | (1,1,1) | deg 8 | 30 | 30 | ✓ | K3243 example |
| (2,6,18) | (1,1,1) | — | 6 | 6 | ✓ | full |
| (2,2) | (x+1, 1) | x+1 | 1 | 2 | ✗ | minimal untight |
| (2,2,2) | ((x+1)²,1,1) | (x+1)² | 2 | 2 | ✓ | tight, pair (0,1) untight |
| (6,6,6) | (x²+x+1, x⁴+x³+x+1, (x²+x+1)²) | (x+1)²(x²+x+1) | 6 | 6 | ✓ | ALL pairs untight (ords 3,2,1), each prime witnessed by a different pair |

The last example is the structural gem: cof = (27, 7, 5), pairwise gcds
(x²+x+1), (x+1)², 1 with ords 3, 2, 1; lcm = 6 = G while no single pair
achieves its own gcd-order 6. Tightness is genuinely per-prime, not
per-pair.

## Not claimed

- The invariant-factor multiplicities are not given by a pairwise lcm/gcd
  formula (only determined by the pairwise gcd multiset via the
  reconstruction); no claim that H alone determines K (it does not).
- The tightness criterion is a decision procedure per prime; no simpler
  closed form for the set of witnesses is claimed, and the census
  statistics (fragility of 2, the 218/1 counts) are finite data.
- q-point versions, fixed-width boards, r-player and d-dimensional
  generalizations: untouched (open questions).
- 11×11 empty-board UNKNOWN invariants and verdicts: not consumed.
- repo checkout was not available in this session, so check.py /
  build.py were not run (customary disclosure).
- Environment incident disclosure: the sandbox was reset mid-session
  (07:31Z) destroying the first local build of this kit; the verifier
  was rebuilt from scratch and re-run from a clean state, and all
  numbers above come from the post-reset run only.
