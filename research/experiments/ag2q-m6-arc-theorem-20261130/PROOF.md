# K1476 proof: the M_6 arc theorem (dichotomy by parity of h)

Claim status: [PROVEN] below; [EXACT] machine-checked complete enumeration
(arc_theorem.py, both primitive moduli per degree, 2-run identical).

## Statement

Let q = 2^h and M_6 = {(t^6, t, 1) : t in GF(q)} union {INF=(1,0,0),
N=(0,1,0)} in PG(2,q).

THEOREM. Three distinct affine points (t_i^6, t_i, 1), i = 1,2,3, of M_6
are collinear if and only if h is even. In particular M_6 is an arc (no
three collinear points) for every odd h.

COROLLARY. For odd h, every line meets M_6 in at most 2 points, so a line
pair (degenerate rank-2 quadric) meets M_6 in at most 4 points and a
double line in at most 2; hence every quadric meeting M_6 in k >= 5
points is a nondegenerate conic. For every odd h this universalises the
K1475 census observation (zero degenerate quadrics with k >= 6 at
q = 8/32/128).

## Proof

Collinearity of the three points is the vanishing of

  D = det [[t1^6, t1, 1], [t2^6, t2, 1], [t3^6, t3, 1]]
    = t1^6(t2+t3) + t2^6(t3+t1) + t3^6(t1+t2)          (char-2 expansion).

Let s1, s2, s3 be the elementary symmetric functions of the t_i.
Power sums p_k = t1^k + t2^k + t3^k over char 2 satisfy
p_k = s1 p_{k-1} + s2 p_{k-2} + s3 p_{k-3} (from
(t+ti) multiplication by the cubic u^3 + s1 u^2 + s2 u + s3), with
p1 = s1, p2 = s1^2. Since t_j + t_k = s1 + t_i:

  D = sum_i t_i^6 (s1 + t_i) = s1 p6 + p7.

Newton's recursion gives p6 = s1^6 + s1^2 s2^2 + s3^2 and
p7 = s1^7 + s1^5 s2 + s1 s2^3 + s1 s3^2 + s1^4 s3 + s1^2 s2 s3 + s2^2 s3,
hence

  D = s1 p6 + p7 = s1^5 s2 + s1^3 s2^2 + s1 s2^3 + s1^4 s3
                    + s1^2 s2 s3 + s2^2 s3
    = (s1 s2 + s3)(s1^4 + s1^2 s2 + s2^2).

[EXACT] the identity is machine-checked on 500 random triples per field
per modulus (10 field/modulus pairs, q = 8..128).

The first factor is the discriminant: s1 s2 + s3 =
(t1+t2)(t2+t3)(t3+t1), nonzero exactly when the t_i are distinct.

The second factor B = s1^4 + s1^2 s2 + s2^2 vanishes in two cases:
- s1 = s2 = 0: then the t_i are the three roots of u^3 = s3, i.e. the
  three cube roots of s3; they are distinct and sum to zero exactly when
  GF(q) contains the primitive cube roots of unity omega, omega^2.
- s1 != 0: B = s1^4 (X^2 + X + 1) with X = s2/s1^2, so B = 0 iff X is a
  primitive cube root of unity.

Both routes require a primitive cube root of unity in GF(q), i.e.
3 | (q-1), i.e. 2^h = 1 (mod 3), i.e. h even. This proves the theorem:
for odd h, B != 0 always, so D != 0 for distinct t_i.

## The remaining arc step (INF and N)

A line containing INF has equation beta Y + gamma Z = 0 and meets the
affine part of M_6 in the single point with t = gamma/beta (beta != 0),
so at most 2 points of M_6. A line containing N has equation X = cZ and
meets the affine part in the roots of t^6 = c, of which there are
gcd(6, q-1) = 1 for odd h (3 does not divide 2^h - 1), so at most
1 + 1 = 2 points. Together with the theorem this makes M_6 an arc for
odd h, proving the corollary.

## Even-h characterisation [EXACT]

For even h the collinear triples are exactly:
- the (q-1)/3 "cube-root" triples {r, r omega, r omega^2} (s1 = s2 = 0):
  5 at q=16, 21 at q=64; and
- the "B-route" triples with s2/s1^2 in {omega, omega^2}: 30 at q=16,
  1260 at q=64.

arc_theorem.py recomputes both the direct collinear count (line equation
over all triples) and the characterisation count; they agree exactly at
every field, for both primitive moduli:
q=8: 0, q=16: 35, q=32: 0, q=64: 1281, q=128: 0. This also reproduces
the K1475 arc_test counts, closing K1475's CONJECTURE as a theorem.

## Scope and limitations

- The theorem and corollary are universal (all odd h); the machine part
  verifies the identity and the counts at h in {3,4,5,6,7} only.
- The B-route count as a function of q (30 = 15*2 at q=16,
  1260 = 63*20 at q=64) is machine-checked but not explained by a
  formula; open.
- 11x11 connection: none directly (different setting); the corollary
  gives a template for ruling out degenerate fake-win configurations in
  other monomial-curve settings, but no integer-grid translation is
  claimed.
