"""Symbolic prover for the S2-MASTER / ANCHOR-PHASE bundle.

Pure-python polynomial engine over Z. Variables:
  nu0,nu1 (Nu), nv0,nv1 (Nv), n0,n1 (n), Tg, eta (K frame), s (torus sqrt), lam (C=0 scalar)
K = GF(q)[g]/(g^2 - Tg*g + eta); elements are pairs of Z-polynomials (a + b*g).
conj(a,b) = (a + Tg*b, -b)   [the q-power map]
Dg = g - g^q = (-Tg, 2);     Dg^2 = Tg^2 - 4*eta  (a scalar)

Identities verified (each must reduce to the zero polynomial):
  (I)    Y - conj(Y) + 4*Dg*A = 0                       [Y = n*conj(n) - 4*Nu*conj(Nv)]
  (II)   Tr(x)^2 - 4*N(x) - (x-conj(x))^2 = 0           [classical, x = Y]
  (III)  N(Y) - N(W) - 4*Dg^2*B*C = 0                   [core]
  (IV)   Tr(Y)^2 - 16*Dg^2*(A^2+B*C) - 4*N(W) = 0       [S2-MASTER, x4 form]
  (V)    (Tr(Y)+4*Dg*s)*(C*n+2*(A+s)*Nu) - 2*W*conj(...) = 0   mod s^2 = A^2+B*C
  (VI)   (Tr(Y)-4*Dg*s)*(C*n+2*(A-s)*Nu) - 2*W*conj(...) = 0   mod s^2 = A^2+B*C
  (C0-Y) with n = lam*Nu:  Y - Nu*(lam^2*conj(Nu) - 4*conj(Nv)) = 0
  (C0-P1) with n = lam*Nu: Y*Z - W*conj(Z) = 0,  Z = lam^2*Nu - 4*Nv
  (C0-P2) with n = lam*Nu: conj(Y)*Nu - W*conj(Nu) = 0
  (C0-C)  with n = lam*Nu: C = 0 (automatic)
"""
from collections import defaultdict

VARS = ['nu0', 'nu1', 'nv0', 'nv1', 'n0', 'n1', 'Tg', 'eta', 's', 'lam']
IX = {v: i for i, v in enumerate(VARS)}
NV = len(VARS)


def mono(**kw):
    e = [0] * NV
    for k, v in kw.items():
        e[IX[k]] = v
    return tuple(e)


def unit(var):
    return {mono(**{var: 1}): 1}


def const(c):
    return {mono(): c} if c else {}


def padd(a, b):
    r = dict(a)
    for k, c in b.items():
        r[k] = r.get(k, 0) + c
    return {k: c for k, c in r.items() if c}


def psub(a, b):
    return padd(a, {k: -c for k, c in b.items()})


def pmul(a, b):
    r = {}
    for k1, c1 in a.items():
        for k2, c2 in b.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            r[k] = r.get(k, 0) + c1 * c2
    return {k: c for k, c in r.items() if c}


def psm(c, a):
    return {k: c * v for k, v in a.items()} if c else {}


# ---- K-elements: (P0, P1) meaning P0 + P1*g ----
ETA = unit('eta')
TG = unit('Tg')


def kadd(x, y):
    return (padd(x[0], y[0]), padd(x[1], y[1]))


def ksub(x, y):
    return (psub(x[0], y[0]), psub(x[1], y[1]))


def kmul(x, y):
    a, b = x
    c, e = y
    return (psub(pmul(a, c), pmul(ETA, pmul(b, e))),
            padd(padd(pmul(a, e), pmul(b, c)), pmul(TG, pmul(b, e))))


def kconj(x):
    return (padd(x[0], pmul(TG, x[1])), psm(-1, x[1]))


def ksmul(c, x):
    return (psm(c, x[0]), psm(c, x[1]))


def kdet(x, y):
    return psub(pmul(x[0], y[1]), pmul(x[1], y[0]))


def is_zero(x):
    return (not x[0]) and (not x[1])


def build(nu, nv, n):
    """Return dict of all derived quantities."""
    Dg = (psm(-1, TG), const(2))
    Dg2 = psub(pmul(TG, TG), pmul(ETA, const(4)))  # Tg^2 - 4*eta (scalar poly)
    A = psm(-1, kdet(nu, nv))
    B = kdet(nv, n)
    C = kdet(nu, n)
    W = ksub(kmul(n, n), ksmul(4, kmul(nu, nv)))
    Y = ksub(kmul(n, kconj(n)), ksmul(4, kmul(nu, kconj(nv))))
    return dict(Dg=Dg, Dg2=Dg2, A=A, B=B, C=C, W=W, Y=Y)


def s_reduce(p, A2BC):
    """Replace s^k (k>=2) by (A^2+B*C)^(k//2) * s^(k%2)."""
    si = IX['s']
    out = {}
    for k, c in p.items():
        e = k[si]
        if e < 2:
            out[k] = out.get(k, 0) + c
        else:
            base = list(k)
            base[si] = e % 2
            factor = A2BC
            for _ in range(e // 2 - 1):
                factor = pmul(factor, A2BC)
            for k2, c2 in factor.items():
                kk = tuple(x + y for x, y in zip(base, k2))
                out[kk] = out.get(kk, 0) + c * c2
    return {k: c for k, c in out.items() if c}


def main():
    nu = (unit('nu0'), unit('nu1'))
    nv = (unit('nv0'), unit('nv1'))
    n = (unit('n0'), unit('n1'))
    q = build(nu, nv, n)
    Dg, Dg2, A, B, C, W, Y = q['Dg'], q['Dg2'], q['A'], q['B'], q['C'], q['W'], q['Y']
    A2BC = padd(pmul(A, A), pmul(B, C))

    results = {}

    # (I) Y - conj(Y) + 4*Dg*A = 0
    results['I'] = is_zero(kadd(ksub(Y, kconj(Y)), kmul(ksmul(4, Dg), (A, const(0)))))

    # (II) classical, with x = Y
    TrY = kadd(Y, kconj(Y))
    results['II'] = is_zero(ksub(ksub(kmul(TrY, TrY), ksmul(4, kmul(Y, kconj(Y)))),
                                kmul(ksub(Y, kconj(Y)), ksub(Y, kconj(Y)))))

    # (III) N(Y) - N(W) - 4*Dg^2*B*C = 0
    NY = kmul(Y, kconj(Y))
    NW = kmul(W, kconj(W))
    results['III'] = is_zero(ksub(ksub(NY, NW),
                                  kmul((pmul(Dg2, const(4)), const(0)),
                                       kmul((B, const(0)), (C, const(0))))))

    # (IV) Tr(Y)^2 - 16*Dg^2*(A^2+BC) - 4*N(W) = 0
    results['IV'] = is_zero(ksub(ksub(kmul(TrY, TrY),
                                      kmul((pmul(Dg2, const(16)), const(0)), (A2BC, const(0)))),
                                  ksmul(4, NW)))

    # (V)/(VI) anchor-phase, mod s^2 = A^2+BC
    for tag, sgn in (('V', 1), ('VI', -1)):
        # 2*x = Tr(Y) + 4*sgn*Dg*s ;  Yx = C*n + 2*(A + sgn*s)*Nu
        x2 = kadd((TrY[0], const(0)), (pmul(psm(-4 * sgn, TG), unit('s')), psm(8 * sgn, unit('s'))))
        Yx = kadd(kmul((C, const(0)), n),
                  kmul((padd(psm(2, A), psm(2 * sgn, unit('s'))), const(0)), nu))
        D = ksub(kmul(x2, Yx), ksmul(2, kmul(W, kconj(Yx))))
        D = (s_reduce(D[0], A2BC), s_reduce(D[1], A2BC))
        results[tag] = is_zero(D)

    # C=0 block: n = lam*Nu
    lam = unit('lam')
    n2 = kmul((lam, const(0)), nu)
    q2 = build(nu, nv, n2)
    A2, B2, C2, W2, Y2 = q2['A'], q2['B'], q2['C'], q2['W'], q2['Y']
    results['C0-C'] = (C2 == {})
    lam2 = pmul(lam, lam)
    Z = ksub(kmul((lam2, const(0)), nu), ksmul(4, nv))
    # (C0-Y) Y = Nu * conj(Z)
    results['C0-Y'] = is_zero(ksub(Y2, kmul(nu, kconj(Z))))
    # (C0-P1) Y*Z = W*conj(Z)
    results['C0-P1'] = is_zero(ksub(kmul(Y2, Z), kmul(W2, kconj(Z))))
    # (C0-P2) conj(Y)*Nu = W*conj(Nu)
    results['C0-P2'] = is_zero(ksub(kmul(kconj(Y2), nu), kmul(W2, kconj(nu))))
    # sanity under n = lam*Nu: W = Nu*Z
    results['C0-W'] = is_zero(ksub(W2, kmul(nu, Z)))

    ok = all(results.values())
    for k in sorted(results):
        print(f"  ({k}): {'PASS' if results[k] else 'FAIL'}")
    print('ALL IDENTITIES PROVED (zero polynomial)' if ok else 'SOME FAILED')
    return ok


if __name__ == '__main__':
    main()
