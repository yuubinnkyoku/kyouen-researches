"""Shared builder for the double-pencil family S(T) (definition, fresh code).

for collinear x != y, L = xy:
    U = perp(x) \\ L,  W = perp(y) \\ L
    the U-W collinearity graph is q disjoint K_{q,q} with parts (U_t, W_t)
    S(T) = (L \\ {x,y}) u U_{t in T} U_t u W_{t not in T} W_t,  1 <= |T| <= q
"""

from geom import bits


def components(W, xi, yi):
    Lm = W.lines[W.line_of[(xi, yi)]]
    assert W.perp[xi] & W.perp[yi] == Lm
    Um = W.perp[xi] & ~Lm
    Wm = W.perp[yi] & ~Lm
    ulist, wlist = [], []
    unseen = Um
    while unseen:
        u0 = (unseen & -unseen).bit_length() - 1
        nb = W.perp[u0] & Wm
        back = 0
        for w in bits(nb):
            back |= W.perp[w] & Um
        ulist.append(back)
        wlist.append(nb)
        unseen &= ~back
    return Lm, ulist, wlist


def all_sets(W, xi, yi):
    """dict T (int bitmask over components) -> point mask, for 1 <= T <= 2^q-2."""
    Lm, ulist, wlist = components(W, xi, yi)
    nc = len(ulist)
    nsub = 1 << nc
    Ru = [0] * nsub
    Rw = [0] * nsub
    for T in range(1, nsub):
        lb = T & -T
        t = lb.bit_length() - 1
        Ru[T] = Ru[T ^ lb] | ulist[t]
        Rw[T] = Rw[T ^ lb] | wlist[t]
    base = Lm & ~(1 << xi) & ~(1 << yi)
    out = {}
    for T in range(1, nsub - 1):
        out[T] = base | Ru[T] | Rw[(nsub - 1) ^ T]
    return out
