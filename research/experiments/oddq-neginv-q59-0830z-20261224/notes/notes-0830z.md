# Proof notes: the half-period shift involution on t_P (0830z fastlane)

Session: 0830z fastlane, 2026-12-24. Continuation of the 0630z residual
(c) (t-space structure of the canonical zero-sum 3-partition, K3163)
and of the K3164 certificate lane (q=59 extraction with the
low-memory stack, separate section 7).

Conventions: the odd-q norm model of the 0400z kit
(oddq_norm_model). Classes are labeled c in Z/(q+1) (ncls = q+1);
class pairs are {c, d-c} with d = Klog(tau^2) mod (q+1); there are
h = (q+1)/2 pairs, with reps P = min(c, d-c). g2 generates K* =
GF(q^2)* (order q^2-1); zeta := g2^(q-1); tau is the model's
anti-K element (tau = y^(q^2) - y, tau^(q^2) = -tau); m2 = tau^2 *
tau_K^2 is the model's m^2 constant. The extraction tP (cprime_data)
is, at pair reps,

    T(c) = -Tr_{K/GF(q)}(m2 * zeta^(c+h)) / 2 in GF(q),      (MOD)

which is the same closed form as K3099 Lemma MU
(t_P = Tr(m^2 zeta^i)/2) up to the model's sign/offset convention;
the published convention is used in parallel below where it matters.

## 1. Lemma ZETA

zeta = g2^(q-1) has order q+1, and zeta^h = -1.

Proof. ord(g2) = q^2-1, so ord(zeta) = (q^2-1)/gcd(q^2-1, q-1) =
(q^2-1)/(q-1) = q+1. Then (zeta^h)^2 = zeta^(q+1) = 1 and zeta^h != 1
(0 < h < q+1), so zeta^h is the unique order-2 element of GF(q^4)*,
which is -1. QED.

## 2. The negation involution (NEG, proved)

**(NEG-class)** For every class c: T(c+h) = -T(c).

Proof (model convention (MOD)). T(c) = -Tr(m2 zeta^(c+h))/2
= -Tr(m2 zeta^c zeta^h)/2 = +Tr(m2 zeta^c)/2, using zeta^h = -1 and
GF(q)-linearity of Tr. T(c+h) = -Tr(m2 zeta^(c+2h))/2
= -Tr(m2 zeta^c)/2, using 2h = q+1 = 0 in Z/(q+1) = the exponent
group of zeta. Hence T(c+h) = -T(c). In the published convention
(K3099) t_P(c) = Tr(m^2 zeta^c)/2 and the same two lines give
t_P(c+h) = -t_P(c). QED.

**(Pair map)** s(pair(c)) := pair(c+h) is well defined and an
involution on the set of pairs.

Well-definedness: if c' = d-c is the partner of c, then
c'+h = d-c+h = d-c-h = d-(c+h) (mod q+1) (difference 2h = q+1 = 0),
so pair(c'+h) = pair(d-(c+h)) = pair(c+h). Involution: s(s(pair(c)))
= pair(c+2h) = pair(c). QED.

**(NEG-pair)** tP(s(P)) = -tP(P) for every pair P.

Immediate from NEG-class and pair-well-definedness of T
(T(c) = T(d-c), K3099 Lemma MU orbit-constant trace; also verified
at class level, V3). QED.

**(NEG-row)** The asym rep row rho(j) with tangent pair
tau_{rho(j)} = s(tau_j) satisfies t_{rho(j)} = -t_j.

Proof. K3109 (proved): t_P(tau_j) = t_j for every asym rep line j, and
tau ↦ row is a bijection (tau surjectivity, 2210z / K3109). So
t_{rho(j)} = t_P(s(tau_j)) = -t_P(tau_j) = -t_j. QED.
(Verified N7 at q = 3..43 from the extraction data.)

**(Corollary SUM)** sum over all pairs of tP is 0 mod q.

Each s-orbit {P, s(P)} contributes tP(P) + tP(s(P)) = 0; a fixed pair
contributes tP = 0 (section 5). This explains the sum_t_mod_q = 0
field recorded (without explanation) in the 0400z
zerosum_partitions.json for every q. QED.

## 3. Lemma V-SQ (proved)

Let V := {x in GF(q^4)* : x^(q^2) = -x} (the anti-K space, i.e. the
(-1)-eigenspace of the Frobenius x -> x^(q^2) on GF(q^4)).

(i) V is a 1-dimensional K-space: V = K* tau for any tau in V.
(ii) For every x in V: x^2 lies in K* and is a NONSQUARE in K*.

Proof. (i) frob2 is an involution of the 4-dimensional GF(q)-space
GF(q^4); its (+1)-eigenspace is K (2-dimensional over GF(q)), so its
(-1)-eigenspace V is 2-dimensional over GF(q), and for k in K*,
(k x)^(q^2) = k x^(q^2) = -k x, so V is stable under K* and is
1-dimensional over K. (ii) (x^2)^(q^2) = (x^(q^2))^2 = x^2, so
x^2 in K*. Suppose x^2 = w^2 with w in K*. Then
(x - w)(x + w) = x^2 - w^2 = 0 in the field, so x = w or x = -w;
either way x in K. But x in K forces x^(q^2) = x = -x, i.e. x = 0,
contradicting x in V subset GF(q^4)*. QED.

Since K* = <g2> is cyclic of even order q^2-1, the nonsquares in K*
are exactly the odd powers of g2; so (ii) says Klog(x^2) is odd for
every x in V. (Sampled V7 at q = 5..23; the lemma itself is universal.)

## 4. Corollary: d is odd (proved)

The model constant tau = y^(q^2) - y satisfies tau^(q^2) = -tau and
tau != 0, so tau in V. By V-SQ, tau^2 is a nonsquare in K*, i.e.
Klog(tau^2) is odd. By definition d is the canonical representative
in {0, ..., q} of Klog(tau^2) mod (q+1); since q+1 is even,
d = Klog(tau^2) - k(q+1) has the same parity as Klog(tau^2). Hence

    d is odd, for every odd prime q.                             QED

(Verified V6 at q = 5..23 both by dlog parity and by an exhaustive
square-root search over K*.)

## 5. Corollary: the tP = 0 dichotomy (proved)

s(P) = P holds iff the class equation 2c = d - h (mod q+1) is
solvable, iff 2 | (d - h), iff h is odd (section 4), iff
q = 1 (mod 4). On the other hand, for pairs:

    s(P) = P  <=>  tP(P) = 0.

(=>) tP(P) = tP(s(P)) = -tP(P), so 2 tP = 0 and tP = 0 (q odd).
(<=) If tP(P) = 0 then tP(s(P)) = -tP(P) = 0 = tP(P), and tP is
injective on pairs (R4, K3071/K3099), so s(P) = P. QED.

Hence: **a class pair with tangent t-value 0 exists iff
q = 1 (mod 4), and it is then unique** (the two solutions of
2c = d - h differ by h and define the same pair). For q = 3 (mod 4)
no pair has tP = 0. The unique fixed pair for q = 1 (mod 4) is the
s-orbit of size 1 inside the s-closed canonical block (section 6).

(Verified V8 at q = 5..23 from the model; pair-level from the 0400z
extraction data at q = 29, 37, 41 as well; N2 covers all q <= 43.)

## 6. Computed: canonical zero-sum 3-partition compatibility (K3163)

For the three known dim ker2 B(E) = 2 cases (q = 11, 17, 41), the
canonical partition {A, B, C} of K3163 is compatible with s:

- q = 11 (h = 6, block size 2): all three blocks are s-closed; each
  block is a single s-orbit {t, -t}.
- q = 17, 41: s exchanges two of the blocks and fixes the third;
  the s-closed block contains the unique tP = 0 pair.

Reformulation: s permutes the three nonzero vectors of ker2 B(E)
(characteristic vectors of the 2-block unions): s(1_{A u B}) =
1_{s(A) u s(B)} = 1_{C u B}, etc.

Status: computed (3 cases), NOT proved in general. Partial
explanation: zero-sum is s-invariant (sum over s(S) = - sum over S by
NEG-pair), so s maps zero-sum blocks to zero-sum blocks; and s maps
2-block unions of the s-image partition to s-images of the original
unions. If s(ker2 B(E)) = ker2 B(E) (the unproved step), the s-image
of the canonical partition is again full-lift, and the uniqueness of
the full-lift partition (K3163: q = 41 exact enumeration; q = 11, 17
partition uniqueness) forces s-compatibility.

Recorded negative results (no simple law; neginv_analysis.json):
epsP, u_P, and the (sel, dl) secant data transform under s without a
uniform entrywise law. The E-column relation E[j][s(P)] = +-E[j][P]
is vacuous as stated (E entries are +-1); only the aggregate counts
carry content (e.g. exactly h^2/2 equal / h^2/2 negated for
q = 3 (mod 4) at q = 3, 7, 11, 19, 23, 31, 43 - residual lead).

## 6b. Computed: E-column pairing laws (N9/N10), and a proved rho dichotomy

**(Corollary RHO-FIX, proved.)** The row map rho (NEG-row) is an
involution on the h asym rep rows (tau is a bijection rows -> pairs,
K3109). A fixed row j satisfies s(tau_j) = tau_j, i.e. tau_j is the
fixed pair, i.e. (section 5) t_j = tP(tau_j) = 0. By the tP=0
dichotomy: **rho has exactly one fixed row iff q = 1 (mod 4), and
none iff q = 3 (mod 4)** (h is then even, so rho has h/2 orbits).
Verified: fixed rows = 1 for q = 5,13,17,29,37,41 and 0 for
q = 3,7,11,19,23,31,43 (N10_rho_fixed_rows, probe_delta_rho.json at
q = 5..19 from the model directly).

**(N9, computed.)** For q = 3 (mod 4) the per-pair E-column equal
count is EXACTLY h/2 for every pair P (uniform; not just the
h^2/2 aggregate of section 6's residual): the E columns at P and
s(P) agree on exactly h/2 rows and are negated on exactly h/2 rows,
for every P, at q = 3, 7, 11, 19, 23, 31, 43. For q = 1 (mod 4) the
per-pair counts are non-uniform (e.g. q = 17: {3,4,5,6} plus the
fixed pair's trivial h).

**(N10, computed.)** Define w_j(P) := E[j][P] * E[j][s(P)] in {+-1}.
For q = 3 (mod 4): **w_{rho(j)}(P) = -w_j(P) for every row j and
pair P** (0 violations at q = 3,7,11,19,23,31,43; h(h-1)/2 row
orbits x h pairs). This implies N9 (each row orbit {j, rho(j)}
contributes w + (-w) = 0 to the per-pair sum, and the per-pair sum
of w over all rows is 2*(#equal) - h... in fact N9's per-pair count
follows by summing w_j(P) over j: sum = 0 forces #equal = h/2).
For q = 1 (mod 4) the law fails on ALL non-fixed row orbits
(violations = total at q = 5,13,17,29,37,41).

So the q = 3 (mod 4) column-pairing structure is governed by the row
involution rho acting by sign flip on the paired-column products.
Proof route (residual): a closed form for E[j][P] (the 0800z lead (a)
row-factor decomposition) would give w_j(P) = chi(row factor product
at c_P and c_P+h) and the rho action on the row factors. Raw
Delta-level laws fail (probe_delta_rho.py: L1-L4 all false at
q = 5..19), so the law lives at the E (u-normalized half-bit) level,
not at the bare Delta level.

## 6c. q = 59 kernel structure (computed, analyze_ker_q59.py)

dim ker2 B(E_59) = 4: the FIRST dim-4 case, and q = 59 is the 4th
shadow-exception prime {11, 17, 41, 59}. Structure (all checks in
outputs/ker_structure_q59.json):

- The 15 nonzero kernel vectors: 6 with support size h/3 = 10,
  9 with support size 20. ALL 15 are zero-sum (t-sum = 0 mod q).
- The 6 minimal supports split T into 6 ATOMS B1..B6 (pairwise
  disjoint, partition of T), each of size h/6 = 5 and each
  INDIVIDUALLY zero-sum, grouped into 2 triples
  {B1,B2,B3}, {B4,B5,B6}.
- ker2 B(E_59) = E_3 (+) E_3 EXACTLY: the even-weight selections on
  each triple (4 x 4 = 16 vectors, dim 4). (For the dim-2 cases
  q = 11,17,41 the same description gives ker = E_3: the even-weight
  selections on the single triple of canonical blocks, i.e. the
  2-block unions.)
- s exchanges the two triples block-by-block:
  B1<->B6, B2<->B5, B3<->B4. Hence s(ker2 B(E)) = ker2 B(E):
  the 4th case of the s-compatibility of section 6, the first with
  dim 4 (evidence for residual (a)).

**Conjecture E3K (not proved; all data q <= 59 consistent):**
ker2 B(E_q) = (E_3)^k for some k >= 0 (so dim ker B = 2k is always
even), with T partitioned into 3k zero-sum blocks of size h/(3k)
grouped into k triples; necessarily 3k | h. Data: k=0 for the
non-exception primes, k=1 for q = 11,17,41 (blocks h/3), k=2 for
q = 59 (blocks h/6 = 5). Predictions: q=71 (h=36) -> k=0;
q=83 (h=42) -> k in {1,2}; q=89 (h=45) -> k in {1,3};
q=101 (h=51) -> k=0... modulo-24 note: the 4 exceptions are
q = 11, 59 (11 mod 24) and 17, 41 (17 mod 24); the 3|h
non-exceptions 5, 23, 29, 47, 53 are all 5 or 23 mod 24 (heuristic,
9 data points).

## 7. q = 59 extraction (certificate lane, K3164)

Run: extract_q59.py 59, 1359.5 s, peak RSS 811 MB (memcg 1.09 GB,
headroom ~280 MB; the 3-fix low-memory stack was necessary — the
0630z stack peaks ~1.5 GB scaled, the 0400z stack OOMs at q=47
already). Outputs: cprime_data_q59.json (0400z format),
cprime_core_q59.json.

- q = 59, h = 30 (3|h: 6th test case), d = 15 (odd, as proved in
  section 4; also sum tP = 0 mod 59, N8 at q = 59).
- **det E_59 = 688075235655680000 = 2^35 * 5^4 * 179^2 != 0**:
  U1 finite certificate extended to q <= 59.
- det E = 2^(h-1) * det C exactly (CR2): det C_59 = 1281640000
  = 2^6 * 5^4 * 179^2 = 35800^2 — det C is a PERFECT SQUARE (the
  odd part 5^4 * 179^2 = 4475^2 continues the square-odd-part
  pattern of q = 19,31,37,43,47; here even the 2-part is a square).
- v2(det E) = 35 = (h-1) + v2(det C) = 29 + 6.
- **dim ker2 B(E_59) = 4** (shadow exception; section 6c).
- **CR3 FAILS at q = 59**: dim ker B (4) != v2(det C) (6). The
  equality dim ker B = v2(det C) held for all q <= 53 (15 primes)
  but is NOT a universal law of the E_q family. Lemma SNF stays
  consistent as an inequality: v2(det E) = 35 >= (h-1) + dim ker B
  = 33 (strict for the first time).
- corank C mod 5 = 2, mod 179 = 2 (consistent with
  SNF(C) = [1^27, 4475, 4475] x 2-part, gamma = delta = 4475 = 5^2*179
  pairing as at q = 47).
- det F: not applicable (59 = 3 mod 4).
- 3|h insufficiency: q = 59 IS a shadow exception, ending the
  23/29/47/53 streak of 3|h dim-0 cases. Shadow exceptions are now
  {11, 17, 41, 59} for q <= 59.

## 8. Residual leads

- (a) s(ker2 B(E)) = ker2 B(E) in general (would prove section 6
  universally). Now 4 computed cases (11, 17, 41, 59), the last with
  dim 4 and the clean block-pairing s(B_i) = B_{7-i}. Attack via the
  mod-4 row-sum criterion (K3163 lemma) plus a hypothetical
  s-twisted row identity.
- (a') Conjecture E3K (section 6c): ker2 B(E_q) = (E_3)^k, dim ker B
  = 2k always even, 3k | h, T partitioned into 3k zero-sum blocks.
  Testable at q = 71 (predict k=0), 83, 89.
- (a'') CR3 dim ker B = v2(det C) FAILS at q = 59 (4 != 6): find
  the correct general relation (v2(det C) - dim ker B = 2 at q = 59;
  0 for q <= 53).
- (b) N9/N10: prove w_{rho(j)} = -w_j for q = 3 (mod 4) (section 6b).
  Route: E[j][P] row-factor closed form (0800z lead (a)) + the rho
  action on the row factors; the bare Delta-level laws L1-L4 are
  already excluded (probe_delta_rho.py), so the u-normalization
  matters. Also excluded: the direct row-sign law
  E[j][s(P)] = eps_j * E[rho(j)][P] with row-only signs (false at
  every q <= 43; the product-level w-law is the surviving law), and
  the E-column relation E[j][s(P)] = row-only-signed E[j][P] (false).
- (c) If dim ker B = 2 at q = 59: recover the canonical partition
  offline from ker_supports_P (the full enumeration of
  q_zerosum_partitions.py is infeasible at h = 30:
  C(30,10) ~ 3e7 subsets).
- (d) The pencil form of the involution under K3174 PN:
  Delta_{c+h}(t) = eta^h * Delta_c(-t) * (-1)-normalization, i.e. the
  half-period shift acts on the pencil by (t -> -t, eta-power
  twist); a precise PN-side corollary is left for the next session.
