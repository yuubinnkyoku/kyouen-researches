# Proof notes: T3-INV — T3-RANK1 implies s(ker2 B(E)) = ker2 B(E) (1200z fastlane, 2026-12-24)

Session target: the 0830z residual (a) / 1300z carried-over lead
"s(ker2 B(E)) = ker2 B(E) の全称化" (4 computed cases q = 11, 17, 41, 59).
Two results:

1. **T3-INV (proved implication, all odd primes q).** T3-RANK1 — the rank-1
   law of the anchor-transfer thread (1100z C5, there verified q <= 23) —
   IMPLIES s(ker2 B(E_q)) = ker2 B(E_q) by elementary F2-linear algebra.
   T3-RANK1 itself is verified here at all 15 saved primes q = 3..61
   (including the dim-4 shadow exception q = 59), extending 1100z's q <= 23.
2. **UW alone is logically insufficient** (finite counterexample): the
   K3177/K3179 route note "UW 全称証明が最有力" is corrected — UW constrains
   only the rho-symmetrized row space and cannot close the residual;
   T3-RANK1 (which with the mu-law IMPLIES UW, 1100z §5) is the correct
   lever, and it is strictly stronger in the abstract class.

## 0. Setup and conventions

Odd prime q, h = (q+1)/2, pairs = class pairs {c, d-c} with reps
P = min(c, d-c), ncls = q+1. E = E_q is the h x h extraction matrix
(0400z format): rows = asym rep lines j, columns = pairs P,

    E[j][P] = tang_D0(j)                 if P = tau_j   (tangent diagonal)
            = dl(P,j) * (1 if sel=+1 else u_P)   otherwise,

u_P = tang_D0 * tang_D1 of the row with tau = P. s = the half-period pair
involution s(pair(c)) = pair(c+h) (K3177 NEG-pair, proved well-defined
involution). rho = the row involution with tau_{rho(j)} = s(tau_j)
(K3177 NEG-row; an involution because tau is a bijection rows -> pairs
and s^2 = id). B = B(E) is the mod-2 core reduction (K3138/K3162):

    row 0 of B = all-ones 1
    row i >= 1:  R_i(c) = [E[i][c] != E[0][c]]   in F2.

ker2 B(E) = the F2-kernel of B; vectors are indexed by pairs (columns).
S = the permutation matrix of P -> s(P) on columns: (Sv)[sP] = v[P].

## 1. The hypothesis: T3-RANK1

**T3-RANK1 (1100z C5; conjectural, verified q <= 23 there).** With

    T3(a,P) := E[a][sP] * E[rho(a)][P]        (all a, P; diagonal included)

there exist lam, mu in {+-1}^h with T3(a,P) = lam(a) * mu(P) for all (a,P).
(Equivalently every rectangle T3(a,P) T3(a',P') = T3(a,P') T3(a',P).)

Status after this session: verified 0 failures at all 15 saved primes
q = 3..61 (scripts/verify_t3_ker.py C3; the q <= 23 part reproduces the
1100z C5 result through an independent implementation).

## 2. Theorem T3-INV (proved)

**Theorem.** For every odd prime q: T3-RANK1 ⟹ S(ker2 B(E_q)) = ker2 B(E_q).

**Proof.** Work over F2. Write the sign log of E:

    e_j(P) := [E[j][P] = -1]  in F2,   so E[j][P] = (-1)^{e_j(P)}.

T3-RANK1 in log form: for all a, P,

    e_a(sP) + e_{rho(a)}(P) = psi_a + phi_P,                     (1)

with lam(a) = (-1)^{psi_a}, mu(P) = (-1)^{phi_P}.

The rows of B are 1 and R_i = e_i + e_0 (i >= 1); extend the notation by
R_0 := e_0 + e_0 = 0. Let W := rowsp_F2(B) = span{1, R_1, ..., R_{h-1}}.

**Step 1: S(W) = W.** First, S 1 = 1 (s is a permutation of the pairs).
Next, fix i >= 1 and evaluate the permuted row at any pair P. Using (1)
twice (at (i, P) and at (0, P)):

    (S R_i)(P) = R_i(sP) = e_i(sP) + e_0(sP)
    = [psi_i + phi_P + e_{rho(i)}(P)] + [psi_0 + phi_P + e_{rho(0)}(P)]
    = (psi_i + psi_0) + e_{rho(i)}(P) + e_{rho(0)}(P).

The phi_P terms cancel because (1) is used at the SAME P on both sides —
this is where the cross-chart structure of T3 (column sP against column P
of the rho-partner row) is essential; the within-row chart
w_j(P) = E[j][P] E[j][sP] has no such cancellation, which is exactly why
the w-chart rank-1 law (Case B, section 5) is a DIFFERENT and false law.
Now

    e_{rho(i)} + e_{rho(0)} = (e_{rho(i)} + e_0) + (e_0 + e_{rho(0)})
                            = R_{rho(i)} + R_{rho(0)},

with the convention R_0 = 0 (used exactly when rho(i) = 0 or rho(0) = 0,
i.e. when 0 is a fixed row of rho, which happens iff q = 1 mod 4,
K3177 RHO-FIX). Hence

    S R_i = R_{rho(i)} + R_{rho(0)} + (psi_i + psi_0) * 1   in W,

because R_{rho(i)}, R_{rho(0)} are rows of B (or 0) and 1 in W. So S maps
a spanning set of W into W; S is linear, so S(W) ⊆ W, and S^2 = id gives
S(W) = W.

**Step 2: orthogonal complement.** With the standard bilinear form
<x, y> = sum_P x_P y_P on F2^h, ker2 B = W^⊥ (the null space of B is the
orthogonal complement of its row space), and S is orthogonal (a
permutation matrix): <Sx, Sy> = <x, y>. For v in ker2 B and any w' in
W = S(W), write w' = Sw with w in W: <w', Sv> = <Sw, Sv> = <w, v> = 0.
So Sv in W^⊥ = ker2 B, i.e. S(ker2 B) ⊆ ker2 B, and S^2 = id gives
equality. ∎

**Remark (reference row).** W does not depend on the reference row 0 of
the core reduction: span{1, e_i + e_0} = span{1, e_i + e_k} for any k
(e_i + e_0 = (e_i + e_k) + (e_k + e_0)). The proof only uses that the
rows are pairwise sign-log differences plus the constant row.

## 3. Corollary: canonical partition s-compatibility (conditional chain)

K3163/K3177 observed (computed, q = 11, 17, 41, 59) that the canonical
zero-sum block structure is s-compatible. The 0830z notes §6 argument
becomes a theorem conditional on T3-RANK1:

**Corollary.** Assume T3-RANK1, dim ker2 B(E_q) = 2, and that the
canonical partition of K3163 is the unique full-lift zero-sum 3-partition
(exact enumeration at q = 41: unique among 39824 partitions; q = 11, 17:
the partition itself is unique). Then the canonical partition is
s-compatible (s permutes its blocks), and s permutes the three nonzero
kernel vectors.

Proof: zero-sum is s-invariant (NEG-pair: tP(sP) = -tP(P), so a block sum
over s(S) is the negated block sum over S). By T3-INV, s(ker2 B) =
ker2 B, so the s-image of the canonical partition is again a full-lift
partition; uniqueness forces it to be the canonical partition itself. ∎

## 4. UW alone is insufficient (finite counterexample, proved)

The K3177 relation note (0930z) recorded "s(ker2 B(E)) = ker2 B(E) の
証明ルートは UW 全称証明が最有力". This route is logically too weak:

**Proposition.** UW does not imply S(ker2 B) = ker2 B, even in
combination with the full B-construction. Concretely: at h = 4 with
fixed-point-free s = (01)(23) (columns), rho = (01)(23) (rows) and
chi(-1) = -1, the complete enumeration of all 2^16 abstract +-1 matrices
(scripts/abstract_lab.py) gives:

  - UW class: 4096 matrices; **1024 of them have S-non-invariant ker2 B**
    (samples in outputs/abstract_lab.json);
  - T3-RANK1 class: 4096 matrices; **all 4096 have S-invariant ker2 B**
    (consistent with section 2 — no counterexample can exist);
  - UW ∩ T3: 2048, so neither class contains the other in the abstract.

At h = 6 the UW class has (2^6 · 8)^3 = 134,217,728 members; a seeded
sample of 20000 gives 7278 with S-non-invariant kernels. ∎ (finite
computation, complete at h = 4)

Structural reason: UW is the statement w_{rho(j)} = chi(-1) w_j, i.e. in
logs g_{rho(j)} = g_j + c with g_j = e_j + S e_j; it constrains only the
rho-symmetrized functions f_j = e_j + e_{rho(j)} (S f_j = f_j + c·1), a
subspace of dimension <= ceil(h/2) + 1, whereas W has dimension
h - dim ker2 B. The s-invariance of W needs S(e_i + e_0) in W for EVERY
row, which UW does not reach. T3-RANK1 supplies exactly the missing
per-row transfer (1).

## 5. Negative result: the w-chart is NOT rank-1 (Case B is false)

The within-row pairing chart w_j(P) = E[j][P] · E[j][sP] being rank-1
(i.e. E[j][sP] = eps_j · nu_P · E[j][P] for row signs eps_j and column
signs nu_P) is a DIFFERENT law from T3-RANK1 and is FALSE in general:
verify_t3_ker.py C9 gives 0 failures only at q in {3, 11, 17} and
failures at all of q = 5, 7, 13, 19, 23, 29, 31, 37, 41, 43, 59, 61
(e.g. 212/441 at q = 41, 408/900 at q = 59). Recorded to prevent
re-search: the rank-1 structure of the involution lives on the CROSS
chart T3(a,P) = E[a][sP] · E[rho(a)][P] (column sP against the rho-partner
row), not on the within-row chart w. (If both charts were rank-1, the
ratio E[a][sP]/E[a][P] = T3/X would be rank-1 on (a,P), which is Case B.)

## 6. Verification (verify_t3_ker.py, all from published data)

Data: the published extraction JSONs (byte-exact, git blob sha1 checked
for cprime_small.json = 7438aa1a..., sha256 of all dependencies in
MANIFEST-dependencies.txt). 15 primes q = 3..61 (q = 47, 53 have no full
extraction data on main, only core files; not re-extracted here).

| check | content | result |
|---|---|---|
| C1 | E reconstruction vs stored E (q = 41, 43) | 0 mismatches |
| C2 | dim ker2 B vs published table | 15/15 match |
| C3 | T3-RANK1, all (a,P), diagonal included | **0 fails, 15/15 primes** (1100z C5 was q <= 23; new: 29, 31, 37, 41, 43, 59, 61) |
| C4 | mu-law mu(sP) = chi(-1) mu(P) | 0 fails, 15/15 |
| C5 | lam-law lam(a) lam(rho(a)) = chi(-1) | 0 fails, 15/15 |
| C6 | UW direct (K3179 re-check) | 0 fails, 15/15 |
| C7 | S(ker2 B) = ker2 B, all 2^dim kernel vectors | 0 fails (nontrivial at 11, 17, 41, 59) |
| C8 | rowspace s-invariance (the proof's arithmetic) | 0 fails, 15/15 |
| C9 | w-chart rank-1 (Case B) | FALSE at 12/15 (see section 5) |

Logical relations made explicit by the data + 1100z §5:
  T3-RANK1 + mu-law ⟹ UW (1100z, elementary: w_a(P) w_{rho a}(P) =
  T3(a,P) T3(a,sP) = mu(P) mu(sP) = chi(-1)); under T3-RANK1 the lam-law
  (C5) is equivalent to UW; T3-RANK1 ⟹ S(ker2 B) = ker2 B (section 2).
So T3-RANK1 is the single master law of the s/rho involution structure;
UW and the ker-invariance are both its corollaries (UW via the mu-law).

No closed form found for lam, mu against the published row/column
invariants (u_P, epsP, tang_D): only partial coincidences (e.g.
mu(P) = u_P · epsP holds at q = 7, 11, 13 entirely, fails elsewhere).

## 7. Residual leads

- (a) Prove T3-RANK1. The 1100z §5 route stands: RHO-TRANSFER (derived)
  removes rho, and the remaining burden is (i) ANCHOR-SWAP (the geometric
  nature of rho: Y_i^{rho a} = kappa_i tau_K Y_{sigma(i)}^a), (ii) the
  single-row chart rank-1 identity (u-switch + flip + m factors). T1c is
  now proved (K3183), so (ii) is the algebraic core. T3-INV makes this
  route close BOTH the UW lane (K3179) and the ker-structure lane
  (K3163/K3177 residual (a)) at once.
- (b) The lam/mu factors of T3-RANK1 are new ±1 invariants of the model;
  a closed form (chart-level or label-level) would itself be a new
  theorem and would likely make the mu-law provable.
- (c) twin rows: E is asym-only; a twin-row analogue of T3-RANK1 would
  need a twin E-matrix (not currently extracted).
