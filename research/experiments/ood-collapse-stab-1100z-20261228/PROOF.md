# Out-of-domain collapse: STAB, TSI-W, G (full proofs) + BND-OD (verified claim)

Lane: 1100z fast lane, 2026-12-28. Knowledge item: K3634. This kit
answers K3633's NEXT item 1: the structure of the region R > s(X),
where TSI (K3632/K3633) is known to fail. Main result: the region
collapses to a single parity value within a sharp explicit window,
TSI recovers beyond the window, and the R -> infinity limit is the
stock-free Grundy value s(X) mod 2.

## 0. Engine and domain (unchanged from K3633)

State (R, X, z): R move budget, X finite multiset of positive-integer
tokens (sorted tuple), z stock counter. H(0, X, z) = 0. For R >= 1
the option set of (R, X, z):

- A (token x >= 2 -> x-1): value H(R-1, Y, z), Y = X[x -> x-1];
- B (token x = 1 removed): value H(R-1, Y, z+1), Y = X \ {1};
- C (z >= 1 -> z-1): value 1 XOR H(R-1, X, z-1);

duplicate token values deduplicated. H = mex of the option set.
s(X) = sum of tokens, n(X) = number of tokens. In-domain: R <= s(X).
Deficit d := R - s(X) >= 1 is the out-of-domain layer; write
v_d(X, z) := H(s(X)+d, X, z) and p(X) := s(X) mod 2, u(X) := 1 XOR
p(X). mex(S) is never a member of S ("mex self-exclusion").

## 1. Trivial facts

**(E0lem) Empty multiset.** H(R, [], z) = 0 for all R, z. Proof:
induction on R. R = 0: 0. R >= 1, z = 0: no options, mex(empty) = 0.
R >= 1, z >= 1: options = {1 XOR H(R-1, [], z-1)} = {1 XOR 0} = {1},
mex = 0. QED. In particular p([]) = 0 is the "stable value" of [].

**(F1) Single-token top line.** For x >= 1: H(x, [x], 0) = x mod 2.
Proof: induction on x. x = 1: options = {H(0, [], 1)} = {0}, mex = 1.
x >= 2: the only option is A: (x-1, [x-1], 0), value H(x-1, [x-1], 0)
= (x-1) mod 2 by IH; mex of the singleton {(x-1) mod 2} is
1 XOR ((x-1) mod 2) = x mod 2 (values in {0,1}). QED.

## 2. Theorem STAB (out-of-domain collapse to parity)

**Theorem STAB.** For every multiset X with s = s(X) >= 0,
n = n(X), every z >= 0 and every d >= max(1, n + z - 1):

    H(s + d, X, z) = s mod 2.

Equivalently: the true stabilization deficit d*(X, z) (the minimal d
such that v_d' = s mod 2 for all d' >= d) satisfies
d*(X, z) <= max(1, n(X) + z - 1), and the stable value is s mod 2,
independent of z.

**Proof.** Strong induction on s (primary). Base s = 0: X = [],
H = 0 = 0 mod 2 by (E0lem), for all d, z (the bound max(1, n+z-1)
is a statement about d >= 1; for X = [] the claim holds for every d).

Inductive step, fixed X with s >= 1. For this X write b(z) :=
max(1, n + z - 1). We prove, by strong induction on d >= 1 (inner),
the statement P(d): for every z >= 0 with d >= b(z),
v_d(X, z) = p(X). (For z with d < b(z) nothing is claimed.)

Inner base d = 1: P(1) claims v_1(X, z) = p(X) for all z with
b(z) <= 1, i.e. n + z <= 2 with z >= 0: the cases (z = 0, n <= 2)
and (z = 1, n = 1).

- (z = 0, n <= 2, d = 1): state (s+1, X, 0). No C-option. A-child
  (s, Y, 0) (exists iff X has a token >= 2): s(Y) = s-1, n(Y) = n,
  deficit 1; child bound b_Y(z=0) = max(1, n-1) = 1 (n <= 2), so by
  the outer IH at sum s-1 the child value is (s-1) mod 2 = u(X).
  B-child (s, Y, 1) (exists iff 1 in X): n(Y) = n-1, child bound
  max(1, (n-1)+1-1) = max(1, n-1) = 1, deficit 1 >= 1: value u(X)
  by outer IH; if Y = [] the value is 0 = u(X) by (E0lem) since
  s = 1, n = 1. All option values are u(X); X nonempty means at
  least one child exists. So S = {u(X)}, mex = 1 XOR u(X) = p(X).
- (z = 1, n = 1, d = 1): X = [x]. State (s+1, X, 1). A-child
  (x, [x-1], 1) for x >= 2: s(Y) = x-1, deficit 1, child bound
  max(1, 1+1-1) = 1: value (x-1) mod 2 = u(X) by outer IH. B-child
  for x = 1: (1, [], 2) = 0 = u([1]) by (E0lem). C-option:
  1 XOR H(s, X, 0) = 1 XOR (x mod 2) = 1 XOR p(X) = u(X) by (F1).
  S = {u(X)}, mex = p(X).

Inner step d >= 2 (P(d) using P(d-1) and the outer IH): fix z with
d >= b(z). State (s+d, X, z).

- A-child (s+d-1, Y, z): s(Y) = s-1, n(Y) = n, deficit
  (s+d-1)-(s-1) = d; child bound max(1, n+z-1) = b(z) <= d: outer
  IH at sum s-1 gives value (s-1) mod 2 = u(X).
- B-child (s+d-1, Y, z+1): n(Y) = n-1, deficit d, child bound
  max(1, (n-1)+(z+1)-1) = max(1, n+z-1) = b(z) <= d: value u(X)
  by outer IH; Y = [] case by (E0lem) (value 0; note u(X) = 0
  exactly when s odd, which for the B-child-of-[1] case s = 1
  gives 0 = u(X) as needed).
- C-child (z >= 1): (s+d-1, X, z-1), deficit d-1 >= 1, same X.
  Its bound is b(z-1) = max(1, n+z-2). Since d >= b(z) =
  max(1, n+z-1): if n+z-1 >= 2 then d >= n+z-1, so
  d-1 >= n+z-2 >= max(1, n+z-2) = b(z-1): P(d-1) at z-1 gives
  value p(X). If n+z-1 = 1 (only (n,z) = (1,1)) then b(z) = 1 and
  the inner step has d >= 2, so d-1 >= 1 = max(1, 1+1-2) = b(0):
  P(d-1) at z = 0 gives value p(X). Either way C-child value is
  p(X), C-entry = 1 XOR p(X) = u(X).

All option values are u(X) (X nonempty has at least one A/B child;
if z = 0 there is no C-entry, and the A/B entries already give
S = {u(X)}; if z >= 1 the C-entry also equals u(X)). So
S = {u(X)}, mex = 1 XOR u(X) = p(X). This proves P(d); the inner
induction completes the fixed-X statement; the outer induction
completes the theorem. QED.

**Sharpness.** The bound is attained (audit T5: 787 equality cases
d* = max(1, n+z-1) at s <= 16): single tokens X = [k] have
d*(z) = min(z, k) for 2 <= z <= k (e.g. [7]: d*(2..7) = 2..7), and
X = [k, 1] has d*(z) = z+1 for 2 <= z <= k-1. So no uniform bound
smaller than n+z-1 (z >= 1) exists. The exact d* law remains open
(see Section 6).

## 3. Theorem TSI-W (TSI beyond the boundary)

**Theorem TSI-W.** For every X and every z >= 2:

    H(R, X, z) = H(R-2, X, z-2)  for all R >= s(X) + max(1, n(X)+z-1).

Combined with in-domain TSI (K3633: all R <= s(X)), the out-of-domain
TSI failures are confined to the finite window
s(X)+1 <= R <= s(X) + max(1, n(X)+z-1) - 1.

**Proof.** Let b := max(1, n+z-1), d := R - s >= b. By STAB,
H(R, X, z) = s mod 2. The target state (R-2, X, z-2) has deficit
d-2 and stock z-2; its bound is b' := max(1, n+(z-2)-1) =
max(1, n+z-3).

- If n+z-1 >= 3: d-2 >= n+z-3 >= b' (n+z-3 >= 1), so STAB at
  (z-2, d-2) gives H(R-2, X, z-2) = s mod 2. Equal.
- If n+z-1 = 2 with z >= 2: (n, z) = (1, 2), b = 2, d >= 2.
  d = 2: target (s, X, 0): H = s mod 2 by (F1) (single token).
  d >= 3: target deficit d-2 >= 1, bound b'(0) = max(1, n-1) = 1:
  STAB gives s mod 2. Equal. QED.

(The audit census counts the in-window failures: 13,633 at s <= 16,
z <= 12, all with deficit d < b; zero beyond.)

**Corollary (C-parity window).** C-parity H(R,X,z) = H(R-1,X,z-1)
(mod 2) holds for all R >= s(X) + max(2, n(X)+z-1) (both sides
stable by STAB; d-1 >= b(z-1) needs d >= max(2, n+z-1)); it can
fail inside the window.

## 4. Theorem G (stock-free limit)

**Theorem G.** (a) For every X, z: lim_{R->inf} H(R, X, z) exists,
equals s(X) mod 2, and is independent of z (immediate from STAB).
(b) The stock-free mex function
G(X) := mex({G(Y) : A- or B-child Y of X}) (G([]) := 0) satisfies
G(X) = s(X) mod 2 for every X.

**Proof of (b).** Induction on s. s = 0: G([]) = 0. s >= 1: every
A/B child Y has s(Y) = s-1, so by IH every child value is
(s-1) mod 2 = u; X nonempty has at least one child; G(X) =
mex({u}) = 1 XOR u = s mod 2. QED.

(a) and (b) agree: the large-R limit of H is the stock-free value.
Note the tamper engine t6_noc (C-option deleted) computes exactly G,
and its STAB audit passes (t1_bad = 0) - an independent confirmation
that the collapse is a token/parity phenomenon, not a stock
phenomenon.

## 5. BND-OD (full-plane boundedness): verified CLAIM + reduction

**Claim BND-OD.** H(R, X, z) <= 2 for ALL R >= 0, X, z >= 0
(extending K3633's in-domain Theorem B to the full plane).

Machine-verified: s <= 16, z <= 12, d <= 24: BAD = 0 (audit T2;
in-domain is K3633 Theorem B). Out-of-domain value histogram
(s <= 12, z <= 10, d <= 20): {0: 34169, 1: 24587, 2: 864}, no
value >= 3.

**Reduction (value calculus).** At an out-of-domain state
(X, z, d), all option values lie in {p(Y), u(Y), 2} = {u(X), p(X),
2} for children (by BND-OD at smaller (s, d), lex) and the C-entry
lies in {1 XOR p, 1 XOR u, 1 XOR 2} = {u(X), p(X), 3}. So S is a
subset of {p, u, 2, 3} and

    v >= 3  <=>  p in S and u in S and 2 in S
             <=>  [child-U or C-U] and [child-S or C-S] and [child-T]

where child-S / child-U / child-T means some child Y sits at its
stable value p(Y) / at u(Y) / at 2 in the slot (z, d) (A) or
(z+1, d) (B), and C-U / C-S refers to the C-chain value
v_{d-1}(X, z-1) (or the in-domain tau(z-1) at d = 1). Since the
C-chain has a single value, C-U and C-S are exclusive, so:

    v >= 3  <=>  (child-T and child-S and D) or (child-T and C-S and child-U)

with D := deviation (p in S). Both disjuncts are blocked by the
following two lemmas:

**Lemma L-CU (C-chain lock; verified).** At every deviation state,
the C-chain value is u(X): D(X, z, d) => C-value(X, z-1, d-1) =
u(X) (d >= 2), resp. tau_X(z-1) = u(X) (d = 1). Verified: 0
violations in 8,285 deviation states (s <= 16, z <= 10, d <= 16).

**Lemma L-NSA (no S/T mixing; verified).** At every deviation state
the children do not mix S and T statuses. Verified: 0 violations in
the same census. A stronger pattern also verified with 0
violations: at deviation states, X is T (value 2) iff some child is
S, and the C-status is always U or absent.

**Lemma CB (C-stable blocking; PROVEN given L-CU below the state).**
If the C-chain value is p(X) (C-stable), then v_d(X, z) = p(X).
Proof: otherwise p in S via some child-U: v_d(Y, w) = u(Y) = p(X)
(w = z for A, z+1 for B). By L-CU applied at (Y, w, d) (sum s-1,
where L-CU is available by induction), the C-value of Y at
(w-1, d-1) is u(Y) = p(X). But the slot (w-1, d-1) is exactly Y's
slot in X's option set at (z-1, d-1) (A: (z-1, d-1); B: (z, d-1) =
(z-1)+1, d-1); for d = 1 read the in-domain state (s, X, z-1),
whose A/B entries are H(s-1, Y, z-1) resp. H(s-1, Y, z) - the same
slots. So p(X) is in the option set of the C-chain state, whose
value is p(X): contradicts mex self-exclusion. QED.

So BND-OD follows from L-CU + L-NSA; L-CU's C-stable case is
essentially what Lemma CB consumes, and the remaining open gap is
the C = 2 case of L-CU (X T-deviating at (z-1, d-1) must also lock
the chain) together with L-NSA. Both are empirically clean (0
violations at s <= 16) and are the natural NEXT target; note that
every deviation's C-chain bottoms out either at an in-domain
top-line value (tau = f_s or h_{s-1}) or at a z = 0 child-U root,
so closing the gap is tied to the in-domain top-line structure
(K3633 NEXT item 3).

**Robustness observation (not a claim about the game).** Tamper
engines t1 (C-constant 1 XOR -> 2 XOR) and t2 (B-slot z+1 -> z)
change values everywhere (detected by checksum) but still satisfy
STAB (t1_bad = 0): the STAB proof only needs a C-entry different
from p(X) (any nonzero constant XOR p != p) and children stable in
whichever slot they are read. The collapse is thus robust to the
details of the stock mechanics; t3 (A removes instead of
decrementing) and t5 (mex off-by-one) break STAB (detected).
t4 (dedup removed) is semantically inert (identical tokens give
identical child values; set semantics dedup anyway) and is
excluded from the tamper set.

## 6. What is and is not proven

PROVEN (theorem grade): (E0lem), (F1), Theorem STAB (with sharpness
examples), Theorem TSI-W, Corollary C-parity window, Theorem G,
Lemma CB (relative to L-CU below the state).

VERIFIED CLAIM (machine, 0 violations, s <= 16 / z <= 12 / d <= 24):
BND-OD (full-plane boundedness <= 2); L-CU; L-NSA; the stronger
deviation pattern [X T <=> child-S at deviation states].

OPEN (NEXT): (1) exact law of the true stabilization deficit
d*(X, z) <= max(1, n+z-1) - single tokens follow d* = min(z, x)
(2 <= z <= x, 1 beyond), all-ones X = [1^k] follow d*(0) = k-2,
d*(1) = k-1, d*(2) = k, but the general law is open; d*(z) is
non-monotone in z (e.g. [3,1]: 1, 2, 1, 1, 2, 1, ...). (2) Prove
L-CU (C = 2 case) and L-NSA to upgrade BND-OD to theorem grade; the
reduction in Section 5 is complete, so this closes the last gap.
(3) The in-domain top line (f_s, h_{s-1}) governs the d = 1 roots
of all deviations (Section 5); its law is the shared obstruction.
(4) TSI failure census inside the window (13,633 at s <= 16):
classify which (X, z, d) fail; conjecture: failures at deficit d
require the C-chain root condition tau = u at depth d.

NOT claimed: anything about the 11x11 empty board (UNKNOWN,
untouched); WIN/LOSS adjudication (chain owner's exclusive right);
value laws for the pre-stable window beyond the calculus of
Section 5.

## 7. Machine audit

- audit_stab.py, s <= 16, z <= 12, d <= 24 (output/audit_stab_s16.txt):
  T1 STAB 171,615 checks BAD=0; T2 BND-OD BAD=0; T3 TSI beyond
  window 135,173 checks BAD=0 (in-window failure census 13,633, all
  d < bound); T4 stable value BAD=0; T5 d* <= bound 0 violations,
  787 sharpness equalities.
- audit_lemmas.py, s <= 16 (output/audit_lemmas_s16.txt): 8,285
  deviation states; L-CU 0, L-NSA 0, pattern 0 violations.
- xcheck: pinned engine.js (git-blob 563e361f, sha256 865b2f71
  canon from K3633 kit) Hraw vs Python engine, s <= 12, z <= 8,
  d <= 12: 29,268 states, checksum 4753363, per-s checksums
  identical (output/xcheck_match.txt).
- Tamper (output/tamper.txt): 5 semantic mutations all
  value-detected; t3/t5 also break the STAB audit; t1/t2/t6
  preserve STAB (robustness, Section 5).
- Conjecture-refutation record (output/sweep_od_initial.txt): the
  naive first conjecture "d >= 2 suffices" (OD1) is refuted (991
  violations at s <= 12) and was corrected to max(1, n+z-1); the
  intermediate "d* <= n+z" (output/seq_od.txt, 0 violations) was
  sharpened by the proof to max(1, n+z-1).

Kit: research/experiments/ood-collapse-stab-1100z-20261228/ (this
directory). Knowledge item: K3634. Log:
research/log/2026-12-28-ood-collapse.md.
