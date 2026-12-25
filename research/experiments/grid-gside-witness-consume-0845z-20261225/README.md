# K3247 kit: g-side witness criterion, consumption monotonicity, universal repairability, class invariance

Session: 2026-12-25 0845z fastlane. Setting of K3238/K3239/K3244/K3245:
lengths n_1..n_k (k >= 2), g_r | x^{n_r}+1, cof_r = (x^{n_r}+1)/g_r,
K = ker mu with tau = x-action, G = lcm_{r<s} gcd(n_r, n_s).
Case space: identical to the K3243/K3244/K3245/K3246 core (3728 cases)
+ ext (2072 cases), plus the K3246 counterexample cases A/B and 5 worked
examples (5807 case runs; the K3244-comparable census uses core+ext only).

This kit resolves:

- K3244 open "TIGHT witness loss characterized from the g side" ->
  GSIDE-2 / GSIDE-ODD / GSIDE-TIGHT (+ TOPPAIR reduction, MONO, REPAIR).
- K3246 open sub-question "TIGHT behavior in P_joint collision classes"
  -> CLASS-INV.

Numbering note: this item was built under the provisional number K3247;
the pre-push latest-main check found that a parallel fastlane session
(0905z) had just published K3247 (grid-perphi-order-integrality: the
uniform order formula ORD and per-phi integrality PINT), so this item is
renumbered K3248 per AGENTS.md. The arithmetic basis lemmas B2 (budget
formula) and B3 (order formula) below coincide with K3247's ORD theorem
and valuation lemma; they are re-proved here independently and
machine-anchored (216 direct-exponentiation checks), and are attributed
to K3247. GSIDE / TOPPAIR / MONO / REPAIR / CLASS-INV do not overlap
with K3247 (which proves the order formula itself and PINT divisibility;
this kit turns the witness conditions into a g-side decision
procedure, exactly the direction K3247 listed as its open question
"applying PINT to the K3244 TIGHT witness conditions").

New claims here: TOPPAIR, GSIDE-2, GSIDE-ODD, GSIDE-TIGHT, MONO, REPAIR,
CLASS-INV. POI / PAT / TIGHT / FULL / C4 are theorems of K3244, GEN of
K3245, the module classification of K3239; the witness conditions below
are K3244 TIGHT repackaged in consumption variables -- the new content
is the top-pair reduction, the pure-(n, u) decision procedure,
monotonicity, repairability, and class invariance.

## Notation (consumption / budget / retention)

For an irreducible phi over F2 let d_phi = order of its roots.

    u[phi][r] := v_phi(g_r)                    (consumption)
    B[phi][r] := v_phi(x^n_r+1) = 2^v2(n_r)    (budget; B = 0 iff d_phi !| n_r)
    w[phi][r] := B - u = v_phi(cof_r)          (retention)

Arithmetic basis (proved below, machine-anchored):

- (B1) d_phi is odd (roots lie in F_{2^m}^*, which has odd order).
- (B2) phi | x^n+1 iff d_phi | n, and then v_phi(x^n+1) = 2^v2(n).
- (B3) ord(x mod phi^c) = d_phi * 2^ceil(log2 c).
- (B4) ord(x mod h) = lcm over phi^c || h of ord(x mod phi^c) (CRT).
- (B5) v_p(G) = secondmax_r v_p(n_r) (integer max-min identity).

K3244 POI: ord(tau|K) = lcm_{r<s} ord(x mod gcd(cof_r, cof_s)).
K3244 PAT: ann(K) = lcm_{r<s} gcd(cof_r, cof_s) = prod_phi
phi^{secondmax_r w[phi][r]}, so ord(tau|K) = ord(x mod ann(K)).
K3245 GEN: mg(K) = max_phi max(0, #{r : w[phi][r] >= 1} - 1).

## Claims (proved, universal, any k >= 2, any gcd structure, any parity)

### TOPPAIR (top-pair reduction)

Say a pair (r, s) is *p-top* if min(v_p(n_r), v_p(n_s)) = v_p(G) = E_p
(by B5 the maximum of min(v_p(n_r), v_p(n_s)) over pairs is E_p, so
p-top pairs exist for every p | G). Then a pair can contribute
v_p = E_p to ord(tau|K) only if it is p-top.

Proof. The pair (r,s) contributes to v_p(ord(tau|K)) the quantity
v_p(ord(x mod gcd(cof_r, cof_s))). For odd p this is
max_{phi | gcd(cof_r, cof_s)} v_p(d_phi); each such phi has
d_phi | gcd(n_r, n_s), hence v_p(d_phi) <= min(v_p(n_r), v_p(n_s))
<= E_p, and equality forces min = E_p. For p = 2 the contribution is
max_{phi | gcd} ceil(log2 v_phi(gcd)) and
v_phi(gcd(cof_r, cof_s)) = min(w[phi][r], w[phi][s]) <= min(B[phi][r],
B[phi][s]) = 2^min(v2(n_r), v2(n_s)), so ceil(log2 .) <=
min(v2(n_r), v2(n_s)) <= A, and equality forces min = A. qed

### GSIDE-2 (prime 2, g-side criterion)

Let A = v2(G) >= 1. Then v2(ord(tau|K)) = A iff there exist an
irreducible phi and a 2-top pair (r, s) with d_phi | gcd(n_r, n_s)
(equivalently B[phi][r], B[phi][s] > 0) and

    min(w[phi][r], w[phi][s]) >= 2^(A-1) + 1.

On a 2-top pair min(w[phi][r], w[phi][s]) <= 2^A automatically, so the
condition is exactly "ceil(log2 min) = A". Reading u for w: the
second-max coordinate of a 2-top pair has budget exactly 2^A, so its
g may consume at most 2^(A-1) - 1 powers of phi (strictly less than
half the budget) if it is to carry a 2-witness on phi.

Proof. v2(ord(tau|K)) = max over pairs of the pair contribution
(POI + B4). By TOPPAIR only 2-top pairs reach A. On a 2-top pair,
min(w) <= 2^A, so the phi-contribution ceil(log2 min(w)) equals A iff
min(w) in (2^(A-1), 2^A] iff min(w) >= 2^(A-1)+1. phi contributes to
the pair iff phi | gcd(cof_r, cof_s) iff B[phi][r], B[phi][s] > 0 and
min(w) >= 1. qed

### GSIDE-ODD (odd prime p, g-side criterion)

Let E_p = v_p(G) >= 1 for an odd prime p. Then v_p(ord(tau|K)) = E_p
iff there exist an irreducible phi with v_p(d_phi) = E_p and a p-top
pair (r, s) with d_phi | gcd(n_r, n_s) and min(w[phi][r], w[phi][s])
>= 1 (phi survives in both cofactors).

Proof. The pair contribution is max_{phi | gcd} v_p(d_phi) (B3: the
2-power factor of ord(x mod phi^c) has no odd part). By TOPPAIR only
p-top pairs reach E_p, and there the contribution is E_p iff some
phi | gcd has v_p(d_phi) = E_p; phi | gcd(cof_r, cof_s) iff
d_phi | n_r, d_phi | n_s (B2) and w[phi][r], w[phi][s] >= 1.qed

### GSIDE-TIGHT (decision procedure in (n, u) only)

ord(tau|K) = G iff every prime p | G is witnessed in the sense of
GSIDE-2 (p = 2) resp. GSIDE-ODD (p odd). Together with the per-prime
exact values (v_p(ord(tau|K)) = max over pairs of the u-only pair
orders), this decides tightness from the length tuple and the g
valuations alone, without constructing cof_r.

Proof. ord | G (K3243 C1; also COR below), so ord = G iff
v_p(ord) = v_p(G) for all p | G. Apply GSIDE-2 / GSIDE-ODD. The
u-only pair order is lcm over phi with B[phi][r], B[phi][s] > 0 of
d_phi * 2^ceil(log2 min(w[phi][r], w[phi][s])) (phi contributes to
gcd(cof_r, cof_s) with multiplicity min(w[phi][r], w[phi][s])), which
by POI + B4 lcm's to ord(tau|K). qed

### MONO (consumption monotonicity; TIGHT x GEN unification)

If g'_r | g_r for all r (de-consumption), then

    ord(tau|K(g)) | ord(tau|K(g'))   and   mg(g) <= mg(g').

Both the order and the minimal number of generators are monotone
non-decreasing under de-consumption: consuming g-depth can never
increase either, and can never trade one for the other.

Proof. g'_r | g_r gives cof_r | cof'_r, hence
gcd(cof_r, cof_s) | gcd(cof'_r, cof'_s), and a | b implies
ord(x mod a) | ord(x mod b); POI gives the order divisibility. For mg
(GEN), w'[phi][r] >= w[phi][r], so the survival set of every phi only
grows.qed

Corollaries. (i) The tight g-tuples form a divisibility up-set:
g tight and g'_r | g_r for all r implies g' tight (G = ord(g) |
ord(g') | G). (ii) {mg >= t} is likewise a divisibility up-set.
(iii) C1 (ord | G) is MONO + FULL: take g' = 1; ord(g) | ord(1) = G
by K3244 FULL (g = 1 consumes nothing). (iv) Unified reading: both
tightness and mg are monotone functions of the retention matrix
w = B - u; tightness reads the *depth* of w on top pairs, mg reads the
*breadth* of the support of w. The census shows they are genuinely
different readings (mg-vs-tight cross-tab has no sharp correlation).

### REPAIR (universal repairability of lost primes)

If a prime p | G is not witnessed (lost), the candidate set

    {(phi, (r, s)) : p-top pair, d_phi | gcd(n_r, n_s),
      [p = 2: min(w) < 2^(A-1)+1] / [p odd: v_p(d_phi) = E_p]}

is nonempty, and the minimum number of phi-powers to remove from g
(de-consumption) to restore the witness,

    cost = min over candidates of
      max(0, u[phi][r] - (B[phi][r] - thr)) + max(0, u[phi][s] - (B[phi][s] - thr))
      with thr = 2^(A-1)+1 for p = 2, thr = 1 for p odd,

is finite; de-consuming exactly cost units on the minimizing candidate
makes p witnessed in the repaired case. Every prime loss is a
consumption loss, never a structural loss.

Proof. p-top pairs exist (B5). For p = 2, phi = x+1 (d = 1) has
B[x+1][r] = 2^v2(n_r) >= 2^A > 0 on every 2-top pair. For odd p, any
irreducible factor phi of the mod-2 reduction of Phi_{p^E_p}(x) has
all roots of order exactly p^E_p (x^{p^E}-1 is squarefree over F2 for
p odd, and the formal factorization x^n-1 = prod_{d|n} Phi_d preserves
root sets), so d_phi = p^E_p | n_r, n_s on every p-top pair and
v_p(d_phi) = E_p. Removing cr = max(0, u - (B - thr)) powers of phi
from g_r and cs likewise from g_s gives w' >= thr on both coordinates,
so the repaired case is p-witnessed by GSIDE-2 / GSIDE-ODD. qed

### CLASS-INV (tightness in P_joint collision classes)

ord(tau|K) is an invariant of the F2[x]-module isomorphism class of
(K, tau) (tau *is* the x-action), and G depends only on n. Hence
tightness is a function of (module class, n): within a K3246
collision group (same n, same module class, different P_joint) ord and
tightness are identical, and only the witness assignment (which
(phi, pair) carries which prime, i.e. the per-pair order vector) can
differ. Across different n in the same module class, ord stays
constant but tightness may vary (G changes), so tightness is not a
module invariant. Demonstrated on the K3246 A/B pair: same module
class, ord = 3, G = 12, both untight, both lose exactly {2}, but the
per-pair order vectors are (3,1,1) vs (1,3,1).qed

## Proofs of the arithmetic basis

(B1) The roots of an irreducible phi of degree m lie in F_{2^m} and
are nonzero, hence have order dividing 2^m - 1, which is odd.

(B2) x^n+1 = x^n - 1 = prod_{d | n} Phi_d(x) holds in Z[x] and reduces
mod 2. For odd e, Phi_{2e}(x) = Phi_e(-x) = Phi_e(x) in F2[x], so
x^n+1 = prod_{e | odd(n)} Phi_e(x)^{2^v2(n)}. For odd e, Phi_e is
squarefree (it divides the squarefree x^e - 1... e odd: derivative of
x^e+1 is e x^{e-1} = x^{e-1}, coprime to x^e+1), and its roots are
exactly the elements of order e, so Phi_e = prod_{d_phi = e} phi.
Hence v_phi(x^n+1) = 2^v2(n) when d_phi | n, and 0 otherwise.

(B3) x is a unit mod phi^c. For m with d_phi | m,
v_phi(x^m+1) = 2^v2(m/d_phi) by the same computation as (B2) applied
to the pair (m, d_phi). So x^m = 1 mod phi^c iff d_phi | m and
2^v2(m/d_phi) >= c. If d_phi does not divide m then x^m - 1 is not
divisible by phi at all. The minimal m is d_phi * 2^ceil(log2 c).

(B4) CRT: F2[x]/(h) = prod_phi F2[x]/(phi^{c_phi}), x maps to x, and
the order of a tuple is the lcm of the orders.

(B5) max over pairs of min(v_p(n_r), v_p(n_s)) = second largest of the
multiset {v_p(n_r)} (the integer analogue of K3244 L1).

Machine anchors: (B2)/(B3) are verified directly per case
(budget_anchor, retention_anchor: 5807 each) and (B3) by direct
exponentiation with minimality over all (phi, c), c <= 8, in the
global pool (ord_formula_anchor: 216 checks).

## Verification design

Per case (5807 = core 3728 + ext 2072 + A/B 2 + worked examples 5):

1. budget anchor: v_phi(x^n_r+1) = B[phi][r] for all pool phi, r.
2. retention anchor: w[phi][r] = v_phi(cof_r) for all pool phi, r.
3. ord three-route agreement: pairwise cof route (POI) == ann closed
   form (PAT/K3239) == u-only g-side prediction (never constructs
   cof). 5807 each.
4. C1 divisibility ord | G (regression; also a MONO+FULL corollary).
5. TOPPAIR finite check: no non-top pair achieves E_p.
6. witness flags: per prime p | G, the g-side witness predicate equals
   [v_p(ord) = E_p]; per-prime exact g-side prediction equals actual.
7. tight prediction: all-primes-witnessed iff ord = G. 5807.
8. MONO steps: one de-consume (5326) and one consume (5327) step per
   case, all divisibility/mg/tight-preservation assertions.
9. REPAIR apply: for every lost-prime instance (2861 incl. ce/we),
   de-consume the recorded minimum on the recorded candidate and
   verify the prime becomes witnessed.
10. CLASS-INV: module-class census (ord constant per class; tight
    variation only across n), (n, class) groups (ord and tight
    constant; P_joint / per-pair-order vectors may vary), K3246
    collision reproduction (191 classes / 6 with multiple P_joint,
    exact).

Deterministic: byte-identical re-run (confirmed twice, elapsed_sec
excluded). stdlib only. ~0.8 s. exit 0. ALL PASS, fail 0.

Regression anchors reproduced exactly (core+ext 5800 cases):
tight 3193 / untight 2607; lost primes 2:1632, 3:849, 5:247, 7:78,
11:38, 13:12 (K3244 census); module classes 191 with 6 P_joint
collisions (K3246 census).

## Census anatomy (finite data, core+ext unless noted)

- 2-witness carrier: of the 600 cases with A >= 1 and 2-witnessed,
  the witness is carried by phi = x+1 only in 553, by a higher phi
  only in 19, by both in 28. The 2-witness is an (x+1)-adic phenomenon
  in 581/600 = 96.8% of witnessed cases; this is the mechanism behind
  K3244's "prime 2 most fragile / sensitive to (x+1)-consumption":
  on the second-max coordinate the x+1-budget is exactly 2^A, and
  consuming 2^(A-1) powers already kills the x+1 witness.
- repair costs for prime 2: {1: 481, 2: 544, 3: 257, 4: 243, 5: 45,
  6: 40, 7: 3, 8: 3, 9: 3, 10: 9, 11: 2, 13: 1, 18: 1}; for odd p the
  costs are 1-2 units (3: 590/259, 5: 172/75, 7: 65/13, 11: 27/11,
  13: 8/4). All 2856 lost-prime instances in core+ext are repaired by
  the computed de-consumption (2861/2861 apply checks incl. ce/we).
- mg vs tight cross-tab (tight/untight by mg): mg0 1354/1285,
  mg1 1468/1010, mg2 306/277, mg3 51/35, mg4 12/0, mg5 2/0. No sharp
  correlation: breadth (mg) and depth-on-top-pairs (tightness) are
  genuinely different retention readings, as the MONO dictionary
  predicts.
- module classes (all 5807 runs): 192 classes, 103 spanning multiple
  n-tuples, 52 with tightness variation across n (tightness is not a
  module invariant; ord is). (n, class) groups: 1843, of which 13
  have multiple P_joint and 62 have multiple per-pair order vectors
  (witness-assignment ambiguity).
- worked examples: (2,2) g=(x+1,1) minimal 2-loss (ord 1, G 2, repair
  cost 1: removing the single x+1 from g_1 restores tight);
  (6,10,15) g=1 FULL tight (ord 30 = G); the K3244 (6,6,6) gem
  g=(psi, (x+1)^2 psi, psi^2) with cof=(27,7,5), per-pair orders
  (3,2,1), lcm 6 = G tight while every pair is untight (each prime
  witnessed on a different pair); K3246 A/B (ord 3, G 12, both lose
  exactly {2}, pair orders (3,1,1) vs (1,3,1)).

## Epistemic state / not claimed

- POI, PAT, TIGHT, FULL, C4 are K3244's theorems; GEN is K3245's;
  the module classification is K3239's. The witness conditions in
  consumption form are a repackaging of K3244 TIGHT; new mathematics
  here: TOPPAIR reduction, the pure-(n,u) decision procedure
  (GSIDE-TIGHT), MONO, REPAIR, CLASS-INV.
- Census statistics are finite data (case space: 221 core length
  tuples + ext, N <= 256, sampled g-divisors; same space as
  K3243-K3246).
- 11x11 empty board UNKNOWN unchanged; verdicts not consumed;
  check.py/build.py not run (no repo checkout, customary disclosure).
- q-point version / fixed-width boards / r-player / d-dimensional
  generalizations not reached (open_questions).
- K number is provisional until the pre-push latest-main check.
- 11x11 pruning connection (recorded, not pursued here): GSIDE-TIGHT
  computes ann(K) and ord(tau|K) orders from the length tuple and
  g-valuations with O(pool x pairs) integer arithmetic and no
  polynomial cofactor construction; per-prime witness checks are
  top-pair-local.
