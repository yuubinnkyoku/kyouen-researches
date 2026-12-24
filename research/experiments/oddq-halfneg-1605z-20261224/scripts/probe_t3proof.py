#!/usr/bin/env python3
"""GF(q) helpers: quadratic character chi and square root sqrt_fq.

Reconstruction addendum (1130z session): the original probe_t3proof.py
was written in the (never-published) 1030z session, and
verify_anchor_transfer.py imports `chi, sqrt_fq` from it, so the 1100z
kit as published was NOT runnable from a fresh checkout. This file
restores the two helpers. Semantics:

  chi(q, x)      : Legendre symbol (x/q) as +1/-1/0 (x taken mod q).
  sqrt_fq(q, x)  : a square root of x in GF(q); 0 for x == 0; raises
                   ValueError for non-squares. Root convention:
                     q = 3 mod 4 : x^((q+1)/4)
                     q = 1 mod 4 : the smaller of the two roots
                                  (min(r, q-r) of the Tonelli-Shanks root)

The root convention matters only for the Y1/Y2 labelling of C != 0 rows
(Y1 = W - 2s*Nu, Y2 = W + 2s*Nu), hence for the kappa/sig tables. This
convention reproduces the published outputs/anchor_transfer.json tables
(kappa, sig, xi, u, gamma_q, rho, tau_of) exactly for q in {5,7,11,13,17,19}
(verified 1130z session, byte-level for the full records).
"""


def chi(q, x):
    """Legendre symbol (x/q) as +1/-1/0, x taken mod q."""
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def sqrt_fq(q, x):
    """Square root of x in GF(q), root convention as in the module doc."""
    x %= q
    if x == 0:
        return 0
    if pow(x, (q - 1) // 2, q) != 1:
        raise ValueError("sqrt of non-square %d in GF(%d)" % (x, q))
    if q % 4 == 3:
        return pow(x, (q + 1) // 4, q)
    # Tonelli-Shanks, then take the smaller root
    s = q - 1
    e = 0
    while s % 2 == 0:
        s //= 2
        e += 1
    z = 2
    while pow(z, (q - 1) // 2, q) != q - 1:
        z += 1
    m = e
    c = pow(z, s, q)
    t = pow(x, s, q)
    r = pow(x, (s + 1) // 2, q)
    while t != 1:
        i = 0
        t2 = t
        while t2 != 1:
            t2 = t2 * t2 % q
            i += 1
        b = pow(c, 1 << (m - i - 1), q)
        m = i
        c = b * b % q
        t = t * c % q
        r = r * b % q
    return min(r, q - r)
