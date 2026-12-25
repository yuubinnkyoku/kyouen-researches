# grid gcd closed form for coprime pairs with even factors (repeated-root regime)

Session: 0050z fastlane, 3rd half, 2026-12-25. Knowledge item: **K3231**.

Position: the 0110z parallel session published **K3230** (commit afb79ef6,
2026-12-25T01:11:38Z): Lemma A' (k >= 2 factors, ANY parity: grid product is
cyclic with gcd closed form), Lemma B' (tensor), the boundary that K3229's
dim formula fails in mixed parity (explicit counterexample
grid(cyclic_3(x^2+x+1), cyclic_4((x+1)^2)), measured dim 2 vs formula 3), and
the E_2 collapse subsuming K3225's E_2 x E_n formula. K3230 explicitly leaves
the factor-level dim formula open for even factors ("偶因子を含む場合は gcd
閉形式から次元を計算する"). This kit:

- independently re-derives the closed form at k = 2 (same statement as
  K3230 Lemma A') and machine-verifies it on 2048 coprime pairs with all
  repeated-root divisor pairs (independent of their 720 combos on 10 tuples);
- **proves the factor-level dim formula for any coprime parity** (the
  kappa-formula, the K3231 core): it corrects the odd-only e-formula exactly
  on the even-kernel boundary (472 census cases, old_only = 0) and predicts
  K3230's counterexample (dim 2).

## Setup

n1, n2 >= 2 coprime (any parity), N = n1*n2, C_i = cyclic_{n_i}(g_i) with
monic g_i | x^{n_i}+1 (repeated factors allowed), h_i := (x^N+1)/(x^{n_i}+1).
G = { a xor b : a in C1, b in C2 } relabeled by CRT (position t satisfies
t = i mod n1, t = j mod n2).

## Main results

**(a) Closed form (= K3230 Lemma A' at k=2; independent proof here).**
G = cyclic_N(g) with

    g = gcd(g1*h1, g2*h2, x^N+1).

**(b) kappa-dim formula (new; the K3231 core).**

    dim G = dim1 + dim2 - k1*k2,   k_i := [1_{n_i} in C_i] = [g_i | (x^{n_i}+1)/(x+1)]

(1_n in cyclic_n(g) iff g | 1+x+...+x^{n-1} = (x^n+1)/(x+1); the two
definitions of k_i coincide.)

**(c) Odd specialization.** For odd n_i: k_i = 1 - e_i with e_i = [(x+1)|g_i],
and (b) reduces exactly to K3227's dim1+dim2-1+e1+e2-e1e2. The e-formula is
the odd shadow of the kappa-formula and *fails* on even kernels (472 census
cases, old_only = 0). K3230's boundary counterexample
grid(cyclic_3(x^2+x+1), cyclic_4((x+1)^2)): C1 = {000,111} (dim 1, contains
1_3, k1 = 1), C2 = {0000,0101,1010,1111} (dim 2, contains 1_4, k2 = 1);
kappa-form predicts dim = 1+2-1 = 2 (measured 2; K3229's e-formula gives 3).

## Proof

**Step 1 (rowlift identity, parity-free).** For a in F_2^{n1} let R_a in F_2^N
be its row-broadcast (R_a(t) = a(t mod n1)); identify words with polys.
Positions t = i (mod n1) are exactly t = i + m*n1, m = 0..n2-1 (CRT), so

    R_a(x) = sum_i a(i) x^i * sum_{m<n2} x^{m*n1} = a(x) * (x^N+1)/(x^{n1}+1) = a(x)h1(x).

The only identity used is (y+1)*sum_{k<n} y^k = y^n + 1 in char 2, valid for ANY
n. No squarefreeness, no parity. Similarly S_b(x) = b(x)h2(x).

**Step 2 (ideal description of the broadcasts).** In R = F_2[x]/(x^N+1):
{R_a : a in C1} = (g1h1) and {S_b : b in C2} = (g2h2).
(If g1 | a with a = u*g1 + w*(x^{n1}+1) then a*h1 = u*g1h1 mod x^N+1;
conversely any u*g1h1 = R_a with a = u*g1 mod x^{n1}+1 in C1.)

**Step 3 (sum of ideals).** G = {R_a + S_b} is linear and equals the ideal sum
(g1h1)+(g2h2). R is a quotient of the PID F_2[x], hence a principal ideal
ring (repeated roots in x^N+1 do not matter), and (a)+(b) = (gcd(a,b,x^N+1)).
So G = cyclic_N(gcd(g1h1, g2h2, x^N+1)). This proves (a) for any coprime
parity; it is the same argument as K3227 (odd) and K3230 Lemma A', rerun
without the odd assumption.

**Step 4 (kernel).** The map C1 x C2 -> G, (a,b) -> a xor b has kernel
K = {(a,b) : R_a = S_b} = (g1h1) intersect (g2h2): the assignment (a,b) -> R_a
maps K onto the intersection, and a -> a*h1 is injective on C1 (x^N+1 | (a+a')h1
forces x^{n1}+1 | a+a'). Hence dim K = dim((g1h1) intersect (g2h2)).

**Step 5 (valuation analysis: only x+1 contributes).** For irreducible phi != x+1
let f = ord_phi(x) (odd, f >= 3); then val_phi(x^n+1) = c_phi + v_2(n) if f | n,
else 0 (c_phi := val_phi(x^f+1)). Since gcd(n1,n2)=1 and f is odd, f divides at
most one n_i. If f | n1 then val_phi(g2)=0 (f does not divide n2) and
val_phi(g2h2) = val_phi(x^N+1) =: m_phi; so in d_i := gcd(g_ih_i, x^N+1) the
factor phi already occurs with FULL multiplicity m_phi, and
(g1h1) intersect (g2h2) = (lcm(d1,d2)) has full phi-multiplicity for every
phi != x+1.
For x+1: val_{x+1}(x^n+1) = 2^{v_2(n)} (write n = 2^s*u, u odd:
x^n+1 = (x^u+1)^{2^s}, val = 2^s). Put m = 2^{v_2(N)}, s_i = v_2(n_i),
a_i = val_{x+1}(g_i). Then val_{x+1}(d_i) = min(a_i + m - 2^{s_i}, m) and
dim K = m - max_i val_{x+1}(d_i).
WLOG n2 odd (a coprime pair has at most one even factor; if both odd the
argument is symmetric in this step, see remark). Then s2 = 0, m = 2^{s1},
a2 in {0,1}, and k2 = 1 iff a2 = 0 (g2 | (x^{n2}+1)/(x+1) forces the x+1-free
part; if x+1 | g2 then g2 does not divide (x^{n2}+1)/(x+1)). Also
k1 = 1 iff a1 <= 2^{s1}-1.
- If k2 = 0 (a2 = 1): val_{x+1}(d2) = min(1+m-1, m) = m, so dim K = 0.
- If k2 = 1 (a2 = 0): val_{x+1}(d2) = m-1. If also k1 = 1 then
  val_{x+1}(d1) = a1+m-2^{s1} <= m-1, so max = m-1 and dim K = 1.
  If k1 = 0 (a1 = 2^{s1}): val_{x+1}(d1) = m, dim K = 0.
Hence dim K = k1*k2, so dim G = dim1+dim2-k1*k2. This proves (b); (c) follows
by the odd identities k_i = 1-e_i. QED

Remark (both odd): s1 = s2 = 0, m = 1, a_i in {0,1}, k_i = 1 iff a_i = 0:
max_i min(a_i + 1 - 1, 1) = max(a1,a2) = 0 if both k = 1 -> dim K = 1; else
some a_i = 1 -> dim K = 0. Same conclusion.

Remark (why e-form fails for even): e_i = [(x+1)|g_i] cannot distinguish
a_i = 1 from a_i = 2^{s_i} (full multiplicity), i.e. cannot see k_i for even
n_i. The kappa-form is the parity-free invariant.

## Census (independent machine verification)

`scripts/census_even_grid_gcd.py` enumerates ALL coprime pairs with n <= 16,
N <= 90 (n1,n2 unordered; even factors included), and for each pair ALL
divisor pairs (g1,g2) of x^{n_i}+1 (including repeated-root divisors,
computed via full factorization valuations; 1 and x^{n}+1 included):

- **2048/2048** pairs pass: (A) every row/col broadcast divisible by g_pred,
  (B) rank of the span = N - deg g_pred (rank over F_2 by Gaussian
  elimination; equality since G = ideal (g) has size 2^{N-deg g}).
  Parity split: even-involved 1776/1776, odd-odd 272/272.
  This is an independent verification of K3230 Lemma A' at k=2 (their kit
  verified 720 combos on 10 tuples).
- **dim formulas**: kappa-form 2048/2048. e-form (K3227/K3229 odd formula
  applied verbatim) 1576/2048: fails on exactly 472 cases, all with an even
  factor and nonzero kernel; old_only = 0 (kappa-form never fails where
  e-form holds). K3230's counterexample (3, x^2+x+1) x (4, (x+1)^2) is one
  of the 472 and is predicted by the kappa-form (dim 2).
- **K3225 reproduction**: the published repeated-root grid generators
  E4xE3 -> (x+1)*Phi3^3 (deg 7), E4xE5 -> (x+1)*Phi5^3 (deg 13),
  E6xE5 -> (x+1)*Phi5*Phi15^2 (deg 21) are reproduced exactly (poly equality)
  by the closed form g = gcd(g1h1, g2h2, x^N+1) with g_i = x+1. Complementary
  to K3230's E_2 collapse (length-2 factors, E_2 x E_n); these are length-4/6
  even factors.
- **E3 x R31 (N=93) cross-check**: the grid gcd prediction for the published
  929 class (reps {0,1,5,7,9,11,15,17,21,23,33}, generator degree 81)
  equals the published generator polynomial **bit-for-bit** (deg 81 match).
  Conventions of this kit and the published 929 material agree.

Runtime ~0.4 s, exit 0, deterministic (re-run byte-identical JSON,
sha256 70d17d7b138fd4e5fa4a7f70d89624081c39148cc9a945af88dffcdd282e9a49).

## Relation to published items

- **K3230 (0110z)**: (a) is their Lemma A' at k=2 (independent proof here +
  independent 2048-pair census); (b) fills the factor-level dim gap they
  explicitly left open; their boundary counterexample is predicted by (b)
  and is covered by the census. No duplication of claims: the closed form
  is credited to K3230 here.
- **K3227**: Lemma A + e-dim-formula for odd coprime pairs; (c) shows both
  are the odd specialization of (a)+(b).
- **K3229**: k-factor odd product lemmas; the e-formula boundary in mixed
  parity (established by K3230's counterexample) is repaired at k=2 by the
  kappa-formula; k>=3 mixed parity stays open.
- **K3225**: repeated-root E_m grid generators reproduced as g=x+1 special
  cases (E4xE3/E4xE5/E6xE5); complementary to K3230's E_2 x E_n collapse.
- **K3226 / 929 class**: E3 x R31 grid gcd = published 929 generator
  (bit-exact).

## Zero-set caveat

For even N, x^N+1 has repeated roots, so the zero-set/dual-defining-set
description of K3227/K3229 does not apply verbatim; the pair (closed-form
generator g, kappa-dim formula) replaces it. deg g = N - dim G holds by
(a)+(b).

## Open

k >= 3 mixed-parity factor-level dim formula. Step 5's valuation analysis
extends to intersections (= lcm) of k ideals, but the kernel of the k-linear
sum map need not decompose into pairwise kappa products; a separate
inclusion-exclusion analysis is expected. (2-factor any parity: done here.)

## Files

- `scripts/census_even_grid_gcd.py` - self-contained (stdlib only; GF(2^L)
  tables for L = 2,3,4,5,6,10,12 as needed for odd-part cyclotomic work),
  writes `census_even_grid_gcd.json`, prints the log.
- `outputs/census_even_grid_gcd.json` - full census summary (2048 pairs,
  per-check tallies, 20 sample new_only cases, K3225 specials, E3 x R31
  bit-exact generator comparison).
- `outputs/census_even_grid_gcd.log` - captured stdout of a clean run.
- `MANIFEST-sha256` - sha256 of all kit files.

## Reproduce

```
python3 scripts/census_even_grid_gcd.py    # ~0.4s, exit 0, RESULT: ALL PASS
```
