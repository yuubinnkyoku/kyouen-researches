# The mu-side / tensor-side duality: a structural dictionary, a negative
# numeric result, and an independent re-verification of K3239's kernel
# module classification (0700z kit)

Verification kit for **K3243** (provisional).

**Attribution and scope (read first).** The kernel module classification
itself — invariant factors of ker mu at an irreducible phi are the valuations
v_phi(cof_r) with one copy of the maximum dropped — is **K3239** (0445z
session, 0515z addendum, published 05:07Z), proved there by induction on the
truncation W with a tied-max variable change, and machine-checked on 33405
combos. This session re-derived the same classification *independently*
(different proof, different verifier code) and discovered K3239's priority
during the pre-publication re-fetch of main. Nothing in this kit claims the
classification as new. What this kit adds:

1. **An independent, shorter proof** of K3239's classification (per-phi
   normal form with an EXACT valuation; injectivity of the projection that
   kills an argmax coordinate; dimension match with K3238 Theorem 2) —
   a cross-kit validation of the repo's most structural μ-side theorem by a
   genuinely different route (no induction, no variable change).
2. **A new corollary absent from K3239**:
   ord(tau|K) divides lcm_{r<s} gcd(n_r, n_s) — a bound depending only on
   the LENGTHS, not on the g_r (K3239 系3 gives the exact value
   lcm_phi ord(x mod phi^{u_phi}); the pairwise-gcd bound is a different,
   structural statement, proved in C1 below).
3. **The semisimplicity criterion** (immediate from K3239 系2, but not
   recorded there): tau semisimple on K ⟺ no irreducible phi has two
   factors with v_phi(cof_r) >= 2.
4. **The duality dictionary with the tensor side** (K3240-K3242), resolving
   the open question recorded in K3239 open_questions ("gcd>1でのテンソル
   積側との対応"), K3241 open_questions and K3242 open_questions[0]
   ("Dとdim im mu = deg lcm(cof_r)の双対的関係"): both sides are governed
   by the same per-factor quantity u_r(phi) = 2^{b_r} − v_phi(g_r), both
   single out one extremal factor per component with OPPOSITE roles
   (essential factor = the only one that acts / argmax = the only one
   dropped), and both flags are min(u, j)-type counting formulas. As a
   **negative result**, there is NO numeric duality between D and
   deg lcm(cof_r): for k=2 full codes both are elementary closed forms
   (deg lcm(x^m+1,x^n+1) = m+n−gcd(m,n) vs D = mn/gcd(m,n)^2) that are
   independent functions of (m,n).

Everything marked *proved* below is proved universally (any k >= 2, any
n_r >= 2, any parities, no coprimality) by elementary F2-algebra arithmetic;
the script is a deterministic finite check (3728 code-level cases over 221
length tuples, k = 2..6, N <= 256, 6031 flag checks + 3157 one-support
checks + full battery, ALL PASS, byte-identical reruns except
`elapsed_sec`, ~0.3 s, stdlib only, exit 0).

## Setup (inherits K3238 / K3239)

- k >= 2; n_r = 2^{b_r}·n'_r >= 2; N = prod n_r; c_r = N/n_r; g_r |
  x^{n_r}+1; cof_r = (x^{n_r}+1)/g_r; h_r = (x^N+1)/(x^{n_r}+1).
- C_r = ideal(g_r) ⊆ P/(x^{n_r}+1), P := F2[x]. As a P-module (x acts as the
  shift tau) C_r ≅ P/(cof_r) via b ↦ b·g_r.
- mu: C_1 x ... x C_k → R := P/(x^N+1), (a_r) ↦ sum_r a_r h_r
  (a_r h_r = spread of a_r: coordinate i is a_r[i mod n_r]).
- K := ker mu; L = lcm(cof_r); dim K = sum_r deg cof_r − deg L (K3238 T2).
- For an irreducible phi | x^N+1: m := v_phi(x^N+1), u_r := v_phi(cof_r)
  ∈ [0, 2^{b_r}] (u_r = 2^{b_r} − v_phi(g_r) when phi | x^{n_r}+1, else 0).

## Lemma A (proved): per-phi normal form of mu

Fix an irreducible phi | x^N+1, m = v_phi(x^N+1). By P-linearity and
primary decomposition (R = ⊕_psi R_psi, ⊕C_r = ⊕_psi ⊕_r (C_r)_psi),
K = ⊕_phi K_phi with K_phi = ker(mu_phi), mu_phi := proj_phi ∘ mu on
⊕_r (C_r)_phi. Under the identifications

  (C_r)_phi ≅ P/(phi^{u_r}),  c ↦ c·(x^{n_r}+1)/phi^{u_r} (mod x^{n_r}+1),
  R_phi ≅ P/(phi^m),           d ↦ d·(x^N+1)/phi^m         (mod x^N+1),

mu_phi is (c_r)_r ↦ sum_r c_r·W_r (mod phi^m) with

  W_r := s_phi·(x^N+1)/phi^{u_r}  (mod phi^m),   **v_phi(W_r) = m − u_r
  EXACTLY**,

where s_phi is any inverse of (x^N+1)/phi^m modulo phi^m (exists, with
v_phi(s_phi) = 0, because v_phi((x^N+1)/phi^m) = 0).

*Proof.* An element of (C_r)_phi is a_r = c_r·(cof_r/phi^{u_r})·g_r
= c_r·(x^{n_r}+1)/phi^{u_r}; its image is c_r·(x^{n_r}+1)·h_r/phi^{u_r}
= c_r·(x^N+1)/phi^{u_r}. Projection to R_phi multiplies by the CRT
idempotent e_phi = s_phi·(x^N+1)/phi^m; dividing by (x^N+1)/phi^m to read
P/(phi^m)-coordinates gives c_r·s_phi·(x^N+1)/phi^{u_r}. Valuations:
v_phi(s_phi) + (m − u_r) = m − u_r. ∎

## Lemma B (proved): the max-coordinate projection is injective on K_phi

Let r* be ANY index achieving u_{r*} = max_r u_r. Then the coordinate
projection pi: K_phi → ⊕_{r ≠ r*} P/(phi^{u_r}) is injective.

*Proof.* pi(a) = 0 means a = (0, ..., c_{r*}, ..., 0) and
mu_phi(a) = c_{r*}·W_{r*} ≡ 0 (mod phi^m). In the local ring P_(phi) (DVR,
uniformizer phi; "≡ 0 mod phi^m" ⟺ valuation >= m; valuations add):

  v(c_{r*}) + (m − u_{r*}) >= m  ⟺  v(c_{r*}) >= u_{r*}  ⟺  c_{r*} = 0
  in P/(phi^{u_{r*}}). ∎

## Theorem M1 (K3239's classification, independent re-proof)

  **ker mu ≅ ⊕_phi ⊕_{r ≠ r*(phi)} P/(phi^{u_r(phi)})**

i.e. for each irreducible phi the multiset of invariant factors of K_phi is
{v_phi(cof_r) : r ≠ r*(phi)} — the valuations with one copy of the maximum
dropped (ties immaterial: the multiset is the same whichever argmax is
dropped).

*Proof (this kit's route).* pi is injective (Lemma B) and P-linear; its
target has dimension sum_{r≠r*} u_r·deg phi = (sum_r u_r − max_r u_r)·deg
phi = dim K_phi (per-phi form of K3238 Theorem 2). An injective linear map
between equal finite dimensions is bijective, hence a P-module isomorphism.
∎

This proof uses only the EXACTNESS of the valuation in Lemma A — the unit
parts of W_r never enter — re-confirming K3239's unit-independence finding
by a different route (K3239 proves it via "only unit-ness is used" in its
Lemma A/B; here the point is that the valuation m − u_r is exact and the
DVR valuation calculus is all that is needed).

## Corollaries

Write e_phi := max_{r ≠ r*(phi)} u_r (second-largest valuation; 0 when
fewer than two factors have u_r > 0). K3239 系2-5 give ann(K) =
prod_phi phi^{e_phi}, ord(tau|K) = lcm_phi ord(x mod phi^{e_phi}), the
cyclicity criterion (cyclic ⟺ per phi at most two factors have u_r > 0)
and the collapse boundary (tau = id ⟺ ann | x+1). Two statements NOT
recorded in K3239:

- **C1 (proved, new): ord(tau|K) | G := lcm_{r<s} gcd(n_r, n_s).**
  *Proof.* ann(K) = prod_phi phi^{e_phi}. For each phi with e_phi > 0, let
  r1 ≠ r2 be two indices with u_{r1}, u_{r2} >= e_phi (they exist: e_phi is
  the second-largest). Then phi^{e_phi} | gcd(cof_{r1}, cof_{r2}) | 
  gcd(x^{n_{r1}}+1, x^{n_{r2}}+1) = x^{gcd(n_{r1},n_{r2})}+1. As phi ranges
  over distinct irreducibles the factors phi^{e_phi} are coprime, so
  ann(K) | lcm_{r<s}(x^{gcd(n_r,n_s)}+1). In char 2,
  lcm(x^a+1, x^b+1) = x^{lcm(a,b)}+1 (because gcd(x^a+1, x^b+1) =
  x^{gcd(a,b)}+1 and lcm·gcd = product), so ann(K) | x^G+1, i.e.
  x^G ≡ 1 mod ann(K), i.e. ord = min{s : ann | x^s+1} divides G. ∎
  Note G depends only on the lengths. Census: tight (ord = G exactly) in
  1900/3728 cases, e.g. (6,10,15) full codes: ord = 30 = lcm(2,3,5).
- **C2 (noted; immediate from K3239 系2): tau semisimple on K ⟺ ann(K)
  squarefree ⟺ e_phi <= 1 for all phi ⟺ no irreducible phi has two factors
  r with v_phi(cof_r) >= 2.** (Several factors with u_r = 1 are fine: those
  blocks have size 1.) Recorded here because it is the μ-side analog of
  K3242's semisimplicity criterion for X on A/T (there: essential factor +
  multiplicity conditions; here: a pure second-max condition).

## The duality with the tensor side (K3240/K3241/K3242)

Both sides are governed by the SAME per-factor quantity

  u_r(phi) = v_phi(cof_r) = 2^{b_r} − v_phi(g_r)   (phi | x^{n_r}+1; else 0)

— on the tensor side this is exactly the per-character quantity
2^{b_r} − v_{pi_r}(g_r) of K3241 T10 (multiplicity of the composition
factor at chi: 2^B − ∏_r u_r(pi_r)). The structural dictionary:

| | tensor side (K3240-K3242) | mu side (K3238/K3239 + C1/C2) |
|---|---|---|
| object | quotient A/T | submodule K ⊆ ⊕C_r |
| operator | X̄ (diagonal transport) | tau (block shift) |
| per-component count | 2^B − ∏_r u_r(pi_r) per character chi | sum_r u_r − max_r u_r per irreducible phi |
| flag formula | K_j(chi) = a_j·P − max(0, a_j−v*)·Q (K3242 TC) | dim ker(phi(tau)^j \| K) = deg phi · sum_{r≠r*} min(u_r, j) (K3239 M1) |
| extremal factor | essential r* = argmax b_r: the ONLY factor acting at Jordan level (all others scalarize, K3242 L2) | argmax u_r: the ONLY factor ABSENT from the kernel (dropped, K3239 M1) |
| full codes | ker psi = ideal(x^D+1), D = lcm_r n_r/gcd(n_r,c_r) | im mu = ideal((x^N+1)/L), dim = deg L |
| semisimplicity | essential factor + multiplicity <= 2^{t*} conditions (K3242 TA') | second-max e_phi <= 1 for all phi (C2) |

Both theories are "drop/keep the extremal factor" structures with opposite
signs, and both flags are min(u, j)-type counting formulas.

**Negative result (numeric duality), proved.** There is NO functional
relation between D and deg lcm(cof_r) in general. For k = 2, g_r = 1:
gcd(x^m+1, x^n+1) = x^{gcd(m,n)}+1 (standard: x^a+1 = x^a−1 in char 2 and
gcd(x^a−1, x^b−1) = x^{gcd(a,b)}−1) and lcm·gcd = product give

  deg lcm(x^m+1, x^n+1) = m + n − gcd(m,n),
  D = lcm(m,n)/gcd(m,n) = mn/gcd(m,n)^2,

which are independent functions of (m,n): (3,3) → (D, degL) = (1, 3) and
(2,2) → (1, 2) have the same D with different degL; (3,5) → (15, 7) and
(7,7) → (1, 7) have the same degL with different D. Hence the honest
content of the "duality" open question is the structural dictionary above,
not a numeric identity. This resolves the open question as recorded in
K3239 open_questions ("gcd>1でのテンソル積側との対応"), K3241
open_questions and K3242 open_questions[0] — with a structural answer and
an explicit refutation of the numeric reading.

## Verification (deterministic, stdlib only)

Direct side (no characters, no valuations): the spread matrix of mu in
module coordinates (rows = images of the basis x^j of each P/(cof_r)) is
eliminated over F2 to get a basis of K and its dimension; tau is the
block-diagonal multiplication by x; the restriction T of tau to K is read
off by tracked reduction (with an explicit reconstruction check
sum_j acc_j·b_j = tau(b_i) per basis vector); then

- flags: dim ker(phi(T)^j) for j = 1..e_phi+1 (all j up to one past the
  predicted largest invariant factor) — this pins the invariant factors
  (#{w_i >= j} = F_j − F_{j−1});
- one-support phi: ker(phi(T)^{u_support}) = 0;
- ann: ann_pred(T) = 0 (exactness of the exponent follows from the
  verified flags: the largest invariant factor at phi IS the
  minimal-polynomial exponent);
- order: T^ord = I and T^s ≠ I for all proper divisors s | ord (ord
  computed independently on the polynomial side as min{s : ann | x^s+1});
  C1's ann | x^G+1 checked on the polynomial side;
- tau = id: T == I vs ann ∈ {1, x+1} vs the collapse criterion;
- cyclic: deg ann == dim K vs K3239 系4's criterion;
- semisimple: ann squarefree vs C2 vs the matrix criterion
  dim ker(phi(T)) = dim ker(phi(T)^2) for all phi with e_phi >= 1.

Closed-form side: u_r = v_phi(cof_r) from a deterministic factorization of
x^{n_r}+1 (x^n+1 = prod_{d | n'} Phi_d^{2^b}; Phi_d is itself irreducible
iff euler_phi(d) = ord_d(2) — fast path; otherwise split by trial division
against all monic irreducibles of degree ord_d(2), enumerated
deterministically, with a completeness check prod = Phi_d).

Battery (all PASS, exit 0, ~0.3 s, byte-identical rerun except
`elapsed_sec`):

- 3728 code cases over 221 length tuples, k = 2..6, N <= 256, mixed
  parities, gcd > 1 in 2564 cases, high-degree irreducibles
  (Phi_9, Phi_11, Phi_13, Phi_17, Phi_19 irreducible; Phi_7, Phi_15,
  Phi_21, Phi_31, Phi_33 split);
- 6031 flag checks + 3157 one-support checks (every phi of every case);
- 3728 annihilator checks, 3728 tau-id boundary checks, 3728 cyclicity
  checks, 3728 semisimplicity checks; ord divisibility C1: 3728/3728;
- 2217 order matrix checks with divisor minimality (plus 1511 zero-kernel
  cases where ord = 1 trivially);
- regressions: k=2 ann(K) = gcd(cof_1, cof_2) (2384 cases, K3238 T3 /
  K3239 系4), identical factors ann = cof (69 cases, K3238 T5 / K3239),
  dim K three ways (3728 cases, K3238 T2), tau-stability reconstruction
  (5578 basis vectors).

This is an INDEPENDENT verifier: it shares no code with K3239's
grid_gcd_kernel_module_verify.py (which recovers invariant factors from the
order spectrum of a differently-computed kernel); here the kernel comes
from spread-matrix elimination in module coordinates and the module data
from the restriction matrix T.

## Worked examples (hand-checkable)

1. (3,3), g = (x+1, x+1) — E_3 × E_3, K3238's designated first object:
   cof = x²+x+1 twice, u = (1,1): K ≅ P/(x²+x+1), dim 2, ann = x²+x+1,
   ord 3, tau ≠ id (3-cycle on the three nonzero elements).
2. (3,3), g = (1,1) — full codes: at x+1 dropped {1}, at x²+x+1 dropped
   {1}: K ≅ P/(x³+1), cyclic, dim 3, ord 3.
3. (3,3,5), g = 1: K ≅ (P/(x+1))² ⊕ P/(x²+x+1), dim 4, ann = x³+1,
   ord 3, NOT cyclic (two x+1 blocks), semisimple.
4. (2,2,2), g = 1: u = (2,2,2) at x+1, dropped {2,2}:
   K ≅ (P/(x+1)²)², dim 4, ann = (x+1)², ord 2, not semisimple.
5. (2,4,8), g = 1: u = (2,4,8), dropped {2,4}:
   K ≅ P/(x+1)² ⊕ P/(x+1)⁴, dim 6, ann = (x+1)⁴, ord 4;
   flags F_1 = 2, F_2 = 4, F_3 = 6, F_4 = 6.
6. (2,4), g = (1, (x+1)³): u = (2,1), dropped {1}: K ≅ P/(x+1), dim 1,
   tau = id on K.
7. (3,6), g = (x²+x+1, (x⁶+1)/(x+1)): u_{x+1} = (1,1), everything else 0:
   K ≅ P/(x+1), dim 1, tau = id — K3238's collapse example
   K = {0, (1_3, 1_6)}.
8. (3,3,3), g = 1 (identical): K ≅ (P/(x³+1))², dim 6, ann = x³+1,
   ord 3, not cyclic — K3238 T5.
9. (4,4), g = 1 (identical): K ≅ P/((x+1)⁴), dim 4, a single Jordan block,
   ord 4 — K3238's "(4,4) g=1".
10. (6,10,15), g = 1: u_{x+1} = (2,2,1), u_{x²+x+1} = (2,0,1),
    u_{Phi_5} = (0,2,1), u_{Phi_15} = (0,0,1) (one-support):
    K ≅ P/(x+1)² ⊕ P/(x+1) ⊕ P/(x²+x+1) ⊕ P/(Phi_5), dim 9,
    ann = (x+1)²(x²+x+1)Phi_5 (deg 8), ord = 30 = lcm(2,3,5) — TIGHT
    against C1's bound G = lcm of pairwise gcds.

## Epistemic status / not claimed

- The classification M1 and 系2-5 are K3239's theorems (proved there;
  re-proved here independently). C1 is new here; C2 is an immediate
  corollary of K3239 系2, recorded for the dictionary.
- The dictionary with the tensor side is an alignment of proved formulas on
  both sides; no deeper (functorial/categorical) equivalence is claimed.
- The negative numeric result is proved (explicit closed forms +
  independence pairs).
- The census (histograms; ord-tightness 1900/3728) is finite data, not a
  claim. The tightness ord = G is observed frequently but NOT characterized
  universally here.
- K3239's remaining opens (orbit structure inside K, explicit generators,
  tau-invariant complements) are NOT addressed here.
- q-point versions, fixed-width boards, r-player / d-dimensional
  generalizations: not reached (open).
- 11x11 empty-board UNKNOWN invariant; no verdicts consumed; check.py /
  build.py not run (no repo checkout, disclosed per convention).

Runtime: Python 3 (stdlib only; no third-party packages).
Inputs: none (all case lists are hardcoded in
scripts/grid_mu_kernel_module_verify.py).
External data: none. Network: none. Randomness: none (deterministic).
Reproduce: python3 scripts/grid_mu_kernel_module_verify.py
  outputs/grid_mu_kernel_module_verify.json
  -> exit 0, stdout "cases=3728 fail=0 flag_checks=6031 flag_1support=3157
  ann_zero=3728 tau_id=3728 ord_matrix=2217 RESULT: ALL PASS";
  rerun -> byte-identical JSON except elapsed_sec.
Inherits (definitions only, re-verified independently here): K3238 setup
(mu, cof_r, dim K per-phi form), K3238 T3/T5 and K3239 系2-5 (regression
targets). Cited (not imported as evidence): K3240 (ker psi, D), K3241 T10,
K3242 TC/L2/TA' — used only in the dictionary section comparing proved
statements.
