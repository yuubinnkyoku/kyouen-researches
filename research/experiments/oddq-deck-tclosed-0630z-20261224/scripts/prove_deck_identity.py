"""Direct symbolic proof of the TDEC deck identity (0630z, lead 1 closed).

MASTER IDENTITY (DECK-FACTOR). In the chart GF(q^2) = GF(q)[w]/(w^2 - d)
(split coords Nu = (a,b), n = (g,k), Nv = (m,n2); conj = q-Frobenius;
det = a_x b_y - b_x a_y; N(x) = x conj(x); Re = (x + conj x)/2), define

    P  = Re(n conj n) - 4 Re(Nu conj Nv)          (= the deck t-value t_j)
    m2 = n^2 - 4 Nu Nv                            (pair element)
    A = -det(Nu,Nv), B = det(Nv,n), C = det(Nu,n),  s any scalar in GF(q)
    W = C n + 2 A Nu
    E(x) = P N(x) - Re(m2 conj(x)^2)              (binary quadratic in x)

Then, as an identity of integer polynomials in (a,b,g,k,m,n2,d,s):

    E(W - 2 s Nu) = -8 d C^2 (s^2 - A^2 - B C)          (MASTER)
    E(Nu)         = -2 d C^2                             (special value)

Since Tr(n n^q - 4 Nu Nv^q) = 2P and Tr(m2 x^(q-1)) = 2 Re(m2 conj(x)^2)/N(x)
for x != 0, the MASTER identity gives, at any s with s^2 = A^2 + BC:

    Tr(n n^q - 4 Nu Nv^q) = Tr(m2 (W - 2 s Nu)^(q-1)),

the TDEC deck identity -- now proved DIRECTLY (no K3109/K3099/K3171,
no line geometry, no classes, no discrete logs), for EVERY deck triple
(Nu, n, Nv) in GF(q^2)^3 over any field of characteristic != 2, with
sign-independence (E depends on s only through s^2) and the C = 0 case
(C^2 factor) as immediate corollaries. Note the identity genuinely
requires s in GF(q): for s in GF(q^2) \\ GF(q) it FAILS (probe
probe_deck_identity2.py P2), so the twin-type decks (chi(A^2+BC) = -1)
are out of scope for this closed form, exactly as TDEC states.

This script verifies by exact multivariate polynomial arithmetic
(dict-based, integer coefficients, no libraries) that the difference of
the two sides of each identity is the zero polynomial:

  (I)    E1x == 0            coefficient of the linear-in-s term of
                             E(W - 2sNu)  (sign-independence)
  (II)   E0 + 4(A^2+BC) E(Nu) == 0     constant term, given (I)
  (III)  E(Nu) == 0  when n = lam Nu   (C = 0 case, Nu anchor)
  (IV)   E(lam^2 Nu - 4 Nv) == 0 when n = lam Nu  (C = 0, 2nd anchor)
  (V)    E(W - 2sNu) - 4 (s^2 - A^2 - BC) E(Nu) == 0   (consolidated)
  (VIa)  E(Nu) + 2 d C^2 == 0
  (VIb)  E(W - 2sNu) + 8 d C^2 (s^2 - A^2 - BC) == 0    (MASTER)

A polynomial identity with integer coefficients that holds in
Z[...] holds in every commutative ring; in particular (VIb) proves the
deck identity in every GF(q^2), q an odd prime. The numerical
cross-checks (probe_deck_identity.py, probe_deck_identity2.py and the
master-identity random test, 3000/3000 at q=11 with s unrelated to
A^2+BC) confirm the engine.

Usage: python3 scripts/prove_deck_identity.py
"""
def engine(nv):
    def mul(p, q):
        r = {}
        for e1, c1 in p.items():
            for e2, c2 in q.items():
                e = tuple(x + y for x, y in zip(e1, e2))
                r[e] = r.get(e, 0) + c1 * c2
        return {e: c for e, c in r.items() if c}
    def add(*ps):
        r = {}
        for p in ps:
            for e, c in p.items():
                r[e] = r.get(e, 0) + c
        return {e: c for e, c in r.items() if c}
    def smul(c, p):
        return {e: c * v for e, v in p.items()} if c else {}
    def v(i):
        e = [0] * nv; e[i] = 1
        return {tuple(e): 1}
    return mul, add, smul, v

def report(name, p):
    ok = not p
    print('%-58s %s' % (name, 'ZERO -- proved' if ok else 'NONZERO (%d monomials)' % len(p)))
    if not ok:
        for e, c in sorted(p.items())[:4]:
            print('     ', c, e)
    return ok

def main():
    # ---------- part 1: 7-var (s-free) checks (I)(II)(III)(IV) ----------
    NV = 7  # 0:a 1:b 2:g 3:k 4:m 5:n2 6:d
    mul, add, smul, v = engine(NV)
    a, b, g, k, m, n2, d = (v(i) for i in range(7))
    P  = add(mul(g, g), smul(-1, mul(mul(k, k), d)), smul(-4, mul(a, m)), smul(4, mul(b, mul(n2, d))))
    m1  = add(mul(g, g), mul(mul(k, k), d), smul(-4, mul(a, m)), smul(-4, mul(b, mul(n2, d))))
    m2c = add(smul(2, mul(g, k)), smul(-4, mul(a, n2)), smul(-4, mul(b, m)))
    A = add(mul(b, m), smul(-1, mul(a, n2)))
    B = add(mul(m, k), smul(-1, mul(n2, g)))
    C = add(mul(a, k), smul(-1, mul(b, g)))
    X1 = add(mul(C, g), smul(2, mul(A, a)))
    X2 = add(mul(C, k), smul(2, mul(A, b)))

    def Ex(x1, x2):
        return add(
            mul(P, add(mul(x1, x1), smul(-1, mul(mul(x2, x2), d)))),
            smul(-1, mul(m1, add(mul(x1, x1), mul(mul(x2, x2), d)))),
            smul(2, mul(d, mul(m2c, mul(x1, x2)))),
        )

    E0 = Ex(X1, X2)
    ENu = Ex(a, b)
    # x = X - 2sNu:  x1 = X1 - 2sa, x2 = X2 - 2sb.  E(x) = E0 - 4 s E1x + 4 s^2 ENu
    E1x = add(
        smul(-4, mul(P, add(mul(a, X1), smul(-1, mul(d, mul(b, X2)))))),
        smul(4, mul(m1, add(mul(a, X1), mul(d, mul(b, X2))))),
        smul(-4, mul(d, mul(m2c, add(mul(b, X1), mul(a, X2))))),
    )
    okI = report('(I)  coeff of s in E(W-2sNu) (E1x) == 0', E1x)
    okII = report('(II) E0 + 4(A^2+BC) E(Nu) == 0',
                  add(E0, smul(4, mul(add(mul(A, A), mul(B, C)), ENu))))

    # ---------- part 2: 8-var (with lam) checks (III)(IV) ----------
    NV2 = 8  # 0:a 1:b 2:m 3:n2 4:d 5:lam  (g = lam a, k = lam b)
    mul2, add2, smul2, w = engine(NV2)
    a2, b2, m3, n3, d2, lam2 = (w(i) for i in range(6))
    g2 = mul2(lam2, a2)
    k2 = mul2(lam2, b2)
    P2  = add2(mul2(g2, g2), smul2(-1, mul2(mul2(k2, k2), d2)),
               smul2(-4, mul2(a2, m3)), smul2(4, mul2(b2, mul2(n3, d2))))
    m12  = add2(mul2(g2, g2), mul2(mul2(k2, k2), d2),
                smul2(-4, mul2(a2, m3)), smul2(-4, mul2(b2, mul2(n3, d2))))
    m2c2 = add2(smul2(2, mul2(g2, k2)), smul2(-4, mul2(a2, n3)), smul2(-4, mul2(b2, m3)))
    def Ex2(x1, x2):
        return add2(
            mul2(P2, add2(mul2(x1, x1), smul2(-1, mul2(mul2(x2, x2), d2)))),
            smul2(-1, mul2(m12, add2(mul2(x1, x1), mul2(mul2(x2, x2), d2)))),
            smul2(2, mul2(d2, mul2(m2c2, mul2(x1, x2)))),
        )
    okIII = report('(III) C=0: E(Nu) == 0 (n = lam Nu)', Ex2(a2, b2))
    y1 = add2(mul2(mul2(lam2, lam2), a2), smul2(-4, m3))
    y2 = add2(mul2(mul2(lam2, lam2), b2), smul2(-4, n3))
    okIV = report('(IV)  C=0: E(lam^2 Nu - 4 Nv) == 0', Ex2(y1, y2))

    # ---------- part 3: 9-var (with s) MASTER checks (V)(VI) ----------
    NV3 = 8  # 0:a 1:b 2:g 3:k 4:m 5:n2 6:d 7:s
    mulc, addc, smulc, u = engine(NV3)
    a3, b3, g3, k3, m4, n4, d3, s3 = (u(i) for i in range(8))
    P3  = addc(mulc(g3, g3), smulc(-1, mulc(mulc(k3, k3), d3)),
               smulc(-4, mulc(a3, m4)), smulc(4, mulc(b3, mulc(n4, d3))))
    m13  = addc(mulc(g3, g3), mulc(mulc(k3, k3), d3),
                smulc(-4, mulc(a3, m4)), smulc(-4, mulc(b3, mulc(n4, d3))))
    m2c3 = addc(smulc(2, mulc(g3, k3)), smulc(-4, mulc(a3, n4)), smulc(-4, mulc(b3, m4)))
    A3 = addc(mulc(b3, m4), smulc(-1, mulc(a3, n4)))
    B3 = addc(mulc(m4, k3), smulc(-1, mulc(n4, g3)))
    C3 = addc(mulc(a3, k3), smulc(-1, mulc(b3, g3)))
    x1 = addc(mulc(C3, g3), smulc(2, mulc(A3, a3)), smulc(-2, mulc(s3, a3)))
    x2 = addc(mulc(C3, k3), smulc(2, mulc(A3, b3)), smulc(-2, mulc(s3, b3)))
    def Exc(x1, x2):
        return addc(
            mulc(P3, addc(mulc(x1, x1), smulc(-1, mulc(mulc(x2, x2), d3)))),
            smulc(-1, mulc(m13, addc(mulc(x1, x1), mulc(mulc(x2, x2), d3)))),
            smulc(2, mulc(d3, mulc(m2c3, mulc(x1, x2)))),
        )
    lhs = Exc(x1, x2)
    ENu3 = Exc(a3, b3)
    s2 = mulc(s3, s3)
    okV = report('(V)   E(W-2sNu) - 4(s^2-A^2-BC) E(Nu) == 0',
                 addc(lhs, smulc(-4, mulc(addc(s2, smulc(-1, addc(mulc(A3, A3), mulc(B3, C3)))), ENu3))))
    okVIa = report('(VIa) E(Nu) + 2 d C^2 == 0',
                   addc(ENu3, smulc(2, mulc(d3, mulc(C3, C3)))))
    rhs = smulc(-8, mulc(d3, mulc(mulc(C3, C3),
                 addc(s2, smulc(-1, addc(mulc(A3, A3), mulc(B3, C3)))))))
    okVIb = report('(VIb) MASTER E(W-2sNu) + 8 d C^2 (s^2-A^2-BC) == 0',
                   addc(lhs, smulc(-1, rhs)))
    allok = all([okI, okII, okIII, okIV, okV, okVIa, okVIb])
    print()
    print('DECK-FACTOR MASTER IDENTITY: ' + ('ALL PROVED' if allok else 'SOME FAILED'))
    return allok

if __name__ == '__main__':
    main()
