# Lemma Z -> TSI: a complete, machine-audited proof

Lane: 1030z fast lane, 2026-12-28. Knowledge item: K3633. This closes
the single remaining gap of K3632 (Lemma Z), upgrading TSI, the
diagonal parity collapse and the par/parp layer of all 90 shape-law
instances (K3627-K3631) to theorem grade.

## 0. Engine and domain

State (R, X, z): R move budget, X a finite multiset of positive-integer
tokens (sorted tuple), z stock counter. H(0, X, z) = 0. For R >= 1 the
option set of (R, X, z) is:

- A (token x >= 2 -> x-1): value H(R-1, Y, z), Y = X[x -> x-1];
- B (token x = 1 removed): value H(R-1, Y, z+1), Y = X \ {1};
- C (z >= 1 -> z-1): value 1 XOR H(R-1, X, z-1);

with duplicate token values deduplicated (identical children merged).
H is mex of the option set; s(X) = sum of tokens. **In-domain**:
1 <= R <= s(X). For R > s(X) TSI fails (sharp boundary, K3632: first
counterexample s=1, X=[1], R=2, z=2); nothing below claims anything
out of domain. Note: mex(S) is never a member of S ("mex
self-exclusion"), used repeatedly.

Basic values (direct from the rules; X nonempty means s(X) >= 1):

- (B0) H(1, X, z) = 2 for z >= 1, X nonempty. Options: A/B give
  H(0, .) = 0, C gives 1 XOR 0 = 1; S = {0,1}.
- (B1) H(2, X, z) = 0 for z >= 2, in-domain (s(X) >= 2). Options:
  A: H(1, Y, z) = 2 (A-child Y nonempty), B: H(1, Y, z+1) = 2
  (B-child Y = X\{1} nonempty because s(X) >= 2), C: 1 XOR H(1, X,
  z-1) = 1 XOR 2 = 3; S = {2,3}.
- (B2) H(3, X, z) = 2 for z >= 3, in-domain (s(X) >= 3). Options:
  A: H(2, Y, z) = 0 by (B1) at Y (s(Y) = s(X)-1 >= 2), B: H(2, Y,
  z+1) = 0, C: 1 XOR H(2, X, z-1) = 1 XOR 0 = 1; S = {0,1}.
- (B3) f_1^X = 1 and h_1^X = 1 for in-domain line 1 (s(X) >= 2).
  f_1 = H(1, X, 0): options A/B: H(0, .) = 0; S = {0}. h_1 =
  H(2, X, 1): A: H(1, Y, 1) = 2, B: H(1, Y, 2) = 2, C: 1 XOR
  H(1, X, 0) = 0; S = {2, 0}; mex = 1. Also h_0 = H(1, X, 1) = 2
  (B0) and f_0 = 0, so line 0 has JD pair (2, 0).

## 1. Line decomposition (states with z in {0,1})

For a multiset X and integer line t (t = R - z, the invariant of the
decomposition):

    f_t^X := H(t, X, 0)          (in-domain: 0 <= t <= s(X))
    h_t^X := H(t+1, X, 1)        (in-domain: 0 <= t <= s(X)-1)

**L1 (f-recursion, exact).** For 1 <= t <= s(X), X nonempty:

    f_t^X = mex( Sf_t^X ),   Sf_t^X = { f_{t-1}^Y : A-children Y }
                                  U { h_{t-2}^Y : B-children Y },

with h_{-1}^Y := H(0, Y, 1) = 0. Proof: the A-child of (t, X, 0) is
(t-1, Y, 0) = f_{t-1}^Y; the B-child is (t-1, Y, 1) = h_{t-2}^Y; there
is no C-option (z = 0). No z >= 2 state is touched.

**L1b (h-recursion).** For 0 <= t <= s(X)-1, X nonempty:

    h_t^X = mex( Sh_t^X U { 1 XOR f_t^X } ),
    Sh_t^X = { h_{t-1}^Y : A-children } U { H(t, Y, 2) : B-children },

with h_{-1}^Y := 0, H(0, Y, 2) = 0 (t = 0), H(1, Y, 2) = 2 by (B0)
(t = 1; in-domain B-children are nonempty since s(X) >= 2). Proof:
the A-child of (t+1, X, 1) is (t, Y, 1) = h_{t-1}^Y; the B-child is
(t, Y, 2); the C-option is 1 XOR H(t, X, 0) = 1 XOR f_t^X.

**TSI-reduced form.** For t >= 2 the B-entry H(t, Y, 2) equals
f_{t-2}^Y = H(t-2, Y, 0) by TSI at the child Y (sum s(X)-1), giving
the form the audit uses:

    h_t^X = mex( { h_{t-1}^Y } U { f_{t-2}^Y } U { 1 XOR f_t^X } )

with conventions f_{-1}^Y := 2, f_{-2}^Y := 0 (these are the true
values H(1, Y, 2) = 2, H(0, Y, 2) = 0; in-domain uses never hit Y
empty). This use of TSI at strictly smaller sum is licensed by the
induction architecture (Section 2); it is not circular.

## 2. Induction architecture (no circularity)

Everything is proven for every multiset X by strong induction on
s = s(X) (primary), and within fixed X by strong induction on R where
a step keeps X (secondary). The statement proven at each sum s is
the conjunction, for every X with s(X) = s, of:

- (JD)  (h_t^X, f_t^X) in {(0,0), (1,1), (2,0), (0,2)} for all
        0 <= t <= s-1; in all four pairs h_t = f_t (mod 2);
- (FB)  f_t^X <= 2 and h_t^X <= 2 for all in-domain lines
        (t <= s resp. t <= s-1);
- (E0)  f_t^X = 2 implies t odd;
- (E1)  h_t^X = 2 implies t even;
- (TSI) H(R, X, z) = H(R-2, X, z-2) for 2 <= R <= s, z >= 2;
- (BND) H(R, X, z) <= 2 for 0 <= R <= s, all z >= 0.

Proof order within fixed s (each step uses only earlier steps at the
same s, or the full bundle at sum s-1, or pure lemmas):

    L1, L1b  (recursions; L1b's B-entry via TSI at sum s-1)
    L2       per-child map      (= JD + TSI at sum s-1)
    L3       noflip-0 char.     (L2)
    L5       increment lemma    (pure)
    NFF1     L4a/L4b            (L3, L5, L2, JD at sum s-1)
    E0       f=2 => t odd       (L2, L3, NFF1, JD/E0/E1 at s-1)
    Omega2   g=2 => all a=0 children flip, h=0
                               (E0 at X, L2, NFF1, JD at s-1)
    E1       h=2 => t even      (L2, L11, Omega2, E0/E1 at s-1)
    FB       f_t <= 2           (E0 at X, E0/E1 at s-1)
    JD       four pairs; h_t <= 2 falls out (L2, Omega2, FB)
    TSI      z=2 closing + z>=3 chain (JD at X, TSI at s-1, bases)
    CP       C-parity           (JD, TSI, bases)
    BND      all z              (JD, TSI, trivial R <= 1)

Base s = 1 (X = (1)): f_0 = 0, h_0 = 2: JD pair (2,0); FB holds; E0
vacuous; E1 vacuous (t = 0 is even and h_0 = 2 is the E1 direction
itself: h = 2 with t even is consistent); TSI vacuous (R <= 1); BND:
H(1, (1), z) = 2 for z >= 1 (B0), H(1, (1), 0) = 1, H(0, .) = 0.

## 3. Lemmas, dependency order

**L2 (per-child map).** Fix X, line t with 2 <= t <= s-1. For each
child Y of X define (a, b) = (Sf-entry, Sh-entry):

- A-child: a = f_{t-1}^Y, b = h_{t-1}^Y;
- B-child: a = h_{t-2}^Y, b = H(t, Y, 2) = f_{t-2}^Y (TSI at Y,
  sum s-1, in-domain since t <= s-1 gives t-2 <= s-3 <= s(Y)-1).

In the A-case the JD pair of Y at line t-1 is (b, a); in the B-case
it is (a, b) (line t-2). Either way the map is:

    a = 1 -> b = 1;   a = 2 -> b = 0;   a = 0 -> b in {0, 2};

and per value: b = 1 only from a = 1; b = 0 from a = 2 or from a = 0
("noflip"); b = 2 only from a = 0 ("flip").

**L3 (noflip-0 characterization).** For 2 <= t <= s-1:

    (h_t^X, f_t^X) = (0,0)  <=>  Sf_t^X = {1}.

Proof. (=>) f_t = 0: no a = 0 child. h_t = 0 = mex(Sh U {1 XOR 0}):
0 not in Sh U {1}, so 0 not in Sh; by L2, b = 0 with a = 0 excluded
leaves only a = 2, which would give b = 0 in Sh - excluded; so no a
in {0,2}, every child has a = 1, Sf = {1}. (<=) all a = 1 gives all
b = 1 (L2), f_t = mex({1}) = 0, h_t = mex({1} U {1}) = 0. QED.

Call (h_t^X, f_t^X) = (0,0) "noflip-0 at line t".

**L5 (increment lemma; pure).** For nonempty Z, token index i, and
in-domain lines: f_{t+1}^{Z+} != f_t^Z and h_{t+1}^{Z+} != h_t^Z,
where Z+ = Z[i -> i+1]. Proof: Z is an A-child of Z+ (decrement the
incremented token, value >= 2), so f_t^Z (resp. h_t^Z) is an entry of
Sf_{t+1}^{Z+} (resp. Sh_{t+1}^{Z+}), and mex never equals a member
of its own option set. QED.

**NFF1 (noflip-forces-1; the crux).** Let Y be noflip-0 at line tl
(2 <= tl <= s(Y)-1). Then:

(a) every A-parent X = Y[i -> i+1] has f_{tl+1}^X = 1;
(b) the B-parent X = Y U {1} has f_{tl+2}^X = 1.

Proof of (a). By L3, Sf_{tl}^Y = {1}: every A-child Y' of Y has
f_{tl-1}^{Y'} = 1, every B-child Y' of Y has h_{tl-2}^{Y'} = 1.
X = Y[i -> i+1] has s(X) = s(Y)+1 and line tl+1 <= s(X) (in-domain
since tl <= s(Y)-1). The entries of Sf_{tl+1}^X:

- A-child via the i-token (value Y[i]+1 >= 2): Y itself, entry
  f_{tl}^Y = 0. So 0 in Sf.
- Any other A-child: decrement token j != i: Z = Y'[i -> i+1] with
  Y' = Y[j -> Y[j]-1] an A-child of Y. Entry f_{tl}^Z; by L5,
  f_{tl}^Z != f_{tl-1}^{Y'} = 1.
- Any B-child (exists iff X has a 1-token): Z = X \ {1} =
  Y'[i -> i+1] with Y' = Y \ {1} a B-child of Y. Entry h_{tl-1}^Z;
  by L5 (h-version), h_{tl-1}^Z != h_{tl-2}^{Y'} = 1.

So Sf_{tl+1}^X contains 0 and never 1: mex = 1. (Coinciding
children are deduplicated; the argument is per distinct child.)

Proof of (b). X = Y U {1}, line tl+2 <= s(Y)+1 = s(X), in-domain.
Entries of Sf_{tl+2}^X:

- B-child (remove a 1): Y itself, entry h_{tl}^Y = 0. So 0 in Sf.
- A-child: decrement token j with Y[j] >= 2: Z = Y' U {1} with
  Y' = Y[j -> Y[j]-1] an A-child of Y. Entry f_{tl+1}^Z. Now Y' is
  a B-child of Z, so h_{tl-1}^{Y'} is an entry of Sf_{tl+1}^Z; and
  the JD pair of Y' at line tl-1 (sum s(Y)-1, in-domain since
  tl-1 <= s(Y)-2 = s(Y')-1) has f_{tl-1}^{Y'} = 1, hence is (1,1)
  and h_{tl-1}^{Y'} = 1. So 1 in Sf_{tl+1}^Z and
  f_{tl+1}^Z = mex(Sf_{tl+1}^Z) != 1 (mex self-exclusion).

So Sf_{tl+2}^X contains 0 and never 1: mex = 1. QED.

**E0 (f = 2 forces odd line).** t even implies f_t^X in {0,1}.
Proof. If 0 not in Sf_t then f_t = 0. If 0 in Sf_t, take a witness:

- A-child Y with f_{t-1}^Y = 0 (t-1 odd). JD at Y (line t-1, sum
  s-1): (h_{t-1}^Y, 0) in {(0,0), (2,0)}. If (2,0), E1 at Y forces
  t-1 even - contradiction. So (0,0): Y noflip-0 at line t-1, X =
  Y[i -> i+1] is an A-parent (Y is an A-child of X), NFF1(a) gives
  f_t^X = 1.
- B-child Y with h_{t-2}^Y = 0 (t-2 even). JD at Y (line t-2):
  (0, f_{t-2}^Y) in {(0,0), (0,2)}. If (0,2), E0 at Y forces t-2
  odd - contradiction. So (0,0): Y noflip-0 at line t-2, X = Y U
  {1} is the B-parent, NFF1(b) gives f_t^X = 1. QED.

**Omega2 (flips at g = 2).** f_t^X = 2 implies t odd (E0), every
a = 0 child flips (b = 2), and h_t^X = 0 (pair (0,2)). Proof. Let Y
be a child with a = 0:

- A-child (a = f_{t-1}^Y = 0; t odd -> t-1 even): JD at Y (line
  t-1): (h_{t-1}^Y, 0) in {(0,0), (2,0)}. If (0,0): NFF1(a) with
  X = Y[i -> i+1] gives f_t^X = 1 - contradicting g = 2. So (2,0):
  b = 2. Flip.
- B-child (a = h_{t-2}^Y = 0; t-2 odd): JD at Y (line t-2):
  (0, f_{t-2}^Y) in {(0,0), (0,2)}. If (0,0): NFF1(b) with X = Y U
  {1} gives f_t^X = 1 - contradiction. So (0,2): b = 2. Flip.

Then all children have a in {0,1} (2 not in Sf_t because g = 2), so
b in {2, 1}: 0 not in Sh_t, and h_t = mex(Sh U {1 XOR 2}) =
mex(Sh U {3}) = 0. QED.

**L11 / F1 (flip rule at g = 0).** f_t^X = 0 implies
h_t^X = 2 <=> 2 in Sf_t. Proof. g = 0: no a = 0 child, so all b in
{1 (a=1), 0 (a=2)}. h_t = mex(Sh U {1 XOR 0}) = mex(Sh U {1}) = 2
iff 0 in Sh (some a = 2 child) iff 2 in Sf_t; otherwise
h_t = 0 (mex({1}) = 0 or mex({0,1}) = 2... precisely: if 0 not in
Sh, mex(Sh U {1}) = 0). QED.

**E1 (h = 2 forces even line).** h_t^X = 2 implies t even. Proof.
First eliminate g = f_t^X in {1,2}:

- g = 1: h_t = mex(Sh U {0}) = 2 would need 1 in Sh, i.e. some b = 1,
  i.e. some a = 1, i.e. 1 in Sf_t - contradicting g = 1. (h_t = 1
  by JD's g = 1 case below.)
- g = 2: Omega2 gives h_t = 0 outright.

So h_t = 2 only possible at g = 0, where L11 applies: h_t = 2 =>
2 in Sf_t, with witness:

- A-child: f_{t-1}^Y = 2; E0 at Y (sum s-1) gives t-1 odd, t even.
- B-child: h_{t-2}^Y = 2; E1 at Y (line t-2, sum s-1) gives t-2
  even, t even. QED.

**FB (line boundedness of f).** For in-domain lines: t even: f_t in
{0,1} (E0). t odd: 2 not in Sf_t - an a = 2 witness would be an
A-child with f_{t-1}^Y = 2 at even t-1 (contradicts E0 at Y) or a
B-child with h_{t-2}^Y = 2 at odd t-2 (contradicts E1 at Y) - so
f_t = mex(Sf_t) <= 2. (h_t <= 2 then falls out of JD's case
analysis, which consumes only this f-bound; no circularity.) QED.

**JD (Lemma Z, full form).** For every in-domain line 0 <= t <=
s(X)-1:

    (h_t^X, f_t^X) in {(0,0), (1,1), (2,0), (0,2)}.

Proof. Lines 0 and 1 are (B3)/(B0): (2,0) and (1,1). For t >= 2 let
g = f_t^X = mex(Sf_t^X) (FB: g in {0,1,2}) and use L2:

- g = 1 (0 in Sf_t, 1 not in Sf_t): no child has a = 1, so no b = 1;
  h_t = mex(Sh U {1 XOR 1}) = mex(Sh U {0}): 0 is in the union, 1
  is not: mex = 1. Pair (1,1).
- g = 0 (no child has a = 0; all b in {1, 0}): h_t =
  mex(Sh U {1 XOR 0}) = mex(Sh U {1}): if some b = 0: 0, 1 in the
  union and 2 not in it: mex = 2; else mex({1} U {1}) = 0. Pair
  (2,0) or (0,0); L11 refines: (2,0) iff 2 in Sf_t.
- g = 2 (0, 1 in Sf_t; 2 not in Sf_t): Omega2: pair (0,2). QED.

K3632's Lemma Z is the parity shadow: in all four pairs h_t =
f_t (mod 2), i.e. H(R, X, 1) XOR H(R-1, X, 0) in {0, 2}.

**L12 (even lines are binary).** t even: f_t in {0,1} (E0) and
f_t = 1 iff 0 in Sf_t (mex definition). Audit L12.

## 4. Main theorems at fixed X

**Theorem T (TSI).** For 2 <= R <= s(X), z >= 2:
H(R, X, z) = H(R-2, X, z-2). Proof: strong induction on R for fixed
X (all z simultaneously); child multisets have sum s-1, where TSI
already holds (primary induction on s).

- R = 2, z = 2: (B1): H(2, X, 2) = 0 = H(0, X, 0).
- R = 2, z >= 3: (B1): H(2, X, z) = 0 = H(0, X, z-2).
- R = 3, z = 2: source (3, X, 2): A: H(2, Y, 2) = 0 (B1 at Y,
  s(Y) = s-1 >= 2), B: H(2, Y, 3) = 0 (B1), C: 1 XOR H(2, X, 1) =
  1 XOR h_1^X = 1 XOR 1 = 0 (B3); S = {0}: mex = 1. Target
  H(1, X, 0) = f_1^X = 1 (B3). Equal.
- R = 3, z >= 3: (B2): H(3, X, z) = 2 = H(1, X, z-2) (B0,
  z-2 >= 1).
- R >= 4, z = 2 (four-case closing; t = R-2 >= 2): source (R, X, 2)
  options: A: H(R-1, Y, 2) = [TSI at Y, sum s-1, R-1 <= s-1]
  H(R-3, Y, 0) = f_{t-1}^Y = target A-entry; B: H(R-1, Y, 3) = [TSI
  at Y] H(R-3, Y, 1) = h_{t-2}^Y = target B-entry; C: 1 XOR
  H(R-1, X, 1) = 1 XOR h_t^X. So source = mex(Sf_t^X U {1 XOR h_t})
  while target g = f_t^X = mex(Sf_t^X). The JD pair (h_t, g) closes
  all four cases:
    (1,1): extra 0; 0 in Sf (g=1): mex unchanged = 1.
    (2,0): extra 3; 0 not in Sf (g=0): mex unchanged = 0.
    (0,0): extra 1; 0 not in Sf: mex unchanged = 0.
    (0,2): extra 1; 0,1 in Sf (g=2): mex unchanged = 2.
- R >= 4, z >= 3 (option-set matching): A: H(R-1, Y, z) = [TSI at
  Y, z >= 2] H(R-3, Y, z-2) = target A-entry; B: H(R-1, Y, z+1) =
  [TSI at Y] H(R-3, Y, z-1) = target B-entry; C: source 1 XOR
  H(R-1, X, z-1), target 1 XOR H(R-3, X, z-3), equal by TSI at
  (R-1, X, z-1) - same X, smaller R, z-1 >= 2 (R-induction).
  Identical option sets give identical mex. QED.

**Theorem CP (C-parity).** For 1 <= R <= s(X), z >= 1:
H(R, X, z) = H(R-1, X, z-1) (mod 2). Strong induction on R:

- R = 1: (B0) vs H(0, X, z-1) = 0: 2 = 0 (mod 2).
- R = 2: z = 1: JD pair at line 1: h_1 = f_1 (mod 2). z >= 2: (B1):
  0 vs (B0): 2: 0 = 2 (mod 2).
- R = 3: z = 1: JD pair at line 2. z = 2: TSI + JD: H(3, X, 2) =
  f_1^X vs H(2, X, 1) = h_1^X: equal mod 2 (pair (1,1)). z >= 3:
  (B2): 2 vs H(2, X, z-1) = 0 (B1): equal mod 2.
- R >= 4: z = 1: JD pair at line R-1. z = 2: TSI both: f_{R-2} vs
  h_{R-2}: JD pair at line R-2. z >= 3: TSI both: H(R, X, z) =
  H(R-2, X, z-2), H(R-1, X, z-1) = H(R-3, X, z-3): CP at (R-2,
  z-2), smaller R, in-domain. QED.

**Theorem B (boundedness, in-domain, all z).** For 0 <= R <= s(X),
all z >= 0: H(R, X, z) <= 2. R = 0: 0. R = 1: z = 0: S = {0} (or
empty for X empty): mex <= 1; z >= 1: (B0): 2. R >= 2: z <= 1: f/h
values, <= 2 by FB/JD. z >= 2: TSI-chain (R, z) -> (R-2, z-2) ->
... ends at z in {0,1} (JD value <= 2) or at R in {0,1} (trivial).
QED.

**Theorem P (parity collapse; K3632's corollary, now theorem).** On
the deficit-D diagonal, TSI chains v_k = v_{k+2} for all k <= s-D-2,
so H(s-k, X, s-k-D) depends on k only through k mod 2, for every D
>= 0 and every X; the two classes are the parities of the
z in {0,1} anchors (Theorem CP). This is the single mechanism behind
the par/parp layer of all 90 shape-law instances of K3627-K3631 -
not 90 independent accidents.

## 5. What is and is not proven

PROVEN (theorem grade, machine-audited, this kit): L1/L1b; L2; L3;
L5; NFF1 (a)/(b); E0; Omega2; E1; L11; FB; JD / Lemma Z full form;
TSI (all in-domain R, z); C-parity; boundedness (in-domain, all z);
the K3632 diagonal parity collapse.

NOT claimed: anything for R > s(X) (TSI fails there - sharp
boundary, K3632); value laws beyond the parity skeleton (the
kappa-layers of S5..S10 beyond par/parp remain CLAIM); the 11x11
empty board (UNKNOWN, untouched); WIN/LOSS adjudication (chain
owner's exclusive right). check.py / build.py not run (scheduled
task, no desktop access).

## 6. Machine audit

- lemma_audit.py (13 families L1, L1b, L2, L3, L4a, L4b, L5, L6,
  L7, L8, OMG, L11, L12): s <= 15, TOTAL BAD = 0 (L8 = 274,572
  checks). See output/lemma_audit_s15.txt.
- bigsweep.py: s <= 20 z <= R+2 (TSI 467,521 checks), s <= 16
  z <= 30, s <= 24 z <= R+2 (TSI 1,818,952 / C-parity 1,984,981 /
  JD 151,355 / boundedness 2,158,347): all BAD = 0.
- xcheck_js.js vs pinned engine.js (K3631/K3632 canon, sha256
  865b2f71..., git-blob 563e361f): s <= 14, BAD = 0; value
  checksum 1282083592 matches the independent Python engine
  exactly (checksum.py, 32-bit mix emulation).
- Tamper tests (output/tamper_s10.txt): 5 single-site mutations
  (C-rule 1 XOR -> 2 XOR; per-child map a=0 -> b in {0,1}; NFF1
  conclusion; E0 parity direction; drop JD pair (0,2)) are each
  detected (bad > 0).

Kit: research/experiments/lemmaz-proof-1030z-20261228/ (this
directory). Knowledge item: K3633. Log:
research/log/2026-12-28-lemmaz-proof.md.
