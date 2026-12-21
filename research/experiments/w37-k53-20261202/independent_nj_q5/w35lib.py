"""W(3,5) geometry, symplectic polarity, m-ovoid search, and n_j profiles.

Independent implementation (no imports from the rest of the repo).
Points: 156 (1-dim subspaces of F_5^4).
PG(3,5) lines: 806 = 156 isotropic (lines of the GQ W(3,5)) + 650 non-isotropic.
Polarity: L -> L^perp induced by the alternating form B.
"""
import itertools
import random

Q = 5
DIM = 4
NPTS = (Q + 1) * (Q * Q + 1)   # 156


def norm(v):
    """Canonical representative of a 1-dim subspace: first nonzero entry = 1."""
    for x in v:
        if x % Q:
            inv = pow(x, Q - 2, Q)
            iv = inv % Q
            return tuple((y * iv) % Q for y in v)
    return None


def build_points():
    seen = set()
    for v in itertools.product(range(Q), repeat=DIM):
        if any(v):
            seen.add(norm(v))
    return sorted(seen)


def B(u, v):
    """Alternating form u0 v2 - u2 v0 + u1 v3 - u3 v1 (mod 5)."""
    return (u[0] * v[2] - u[2] * v[0] + u[1] * v[3] - u[3] * v[1]) % Q


def build_geometry():
    pts = build_points()
    assert len(pts) == NPTS, len(pts)
    idx = {p: i for i, p in enumerate(pts)}

    # --- all PG(3,5) lines, as frozensets of point indices -------------------
    lineset = {}
    for i in range(NPTS):
        u = pts[i]
        for j in range(i + 1, NPTS):
            v = pts[j]
            span = set()
            for a in range(Q):
                for b in range(Q):
                    if a == 0 and b == 0:
                        continue
                    w = tuple((a * u[k] + b * v[k]) % Q for k in range(DIM))
                    span.add(idx[norm(w)])
            lineset.setdefault(frozenset(span), (i, j))
    lines = [sorted(s) for s in lineset]
    basis = [lineset[frozenset(s)] for s in lines]
    assert len(lines) == 806, len(lines)

    masks = []
    for L in lines:
        m = 0
        for p in L:
            m |= 1 << p
        masks.append(m)

    iso = [B(pts[a], pts[b]) == 0 for (a, b) in basis]
    iso_idx = [i for i in range(len(lines)) if iso[i]]
    non_idx = [i for i in range(len(lines)) if not iso[i]]
    assert len(iso_idx) == 156, len(iso_idx)
    assert len(non_idx) == 650, len(non_idx)

    # --- polarity on lines --------------------------------------------------
    line_of_ptset = {frozenset(L): i for i, L in enumerate(lines)}
    perp = []
    for i, L in enumerate(lines):
        u, v = pts[basis[i][0]], pts[basis[i][1]]
        S = frozenset(k for k in range(NPTS) if B(u, pts[k]) == 0 and B(v, pts[k]) == 0)
        perp.append(line_of_ptset[S])

    # --- incidence: point -> line indices -----------------------------------
    inc = [[] for _ in range(NPTS)]
    inc_iso = [[] for _ in range(NPTS)]
    for li, L in enumerate(lines):
        for p in L:
            inc[p].append(li)
            if iso[li]:
                inc_iso[p].append(li)

    return dict(pts=pts, lines=lines, masks=masks, basis=basis, iso=iso,
                iso_idx=iso_idx, non_idx=non_idx, perp=perp, inc=inc,
                inc_iso=inc_iso, line_of_ptset=line_of_ptset)


def nj_vector(geom, mask, jmax):
    """n_j = # non-isotropic lines meeting mask in exactly j points, j = 0..jmax."""
    cnt = [0] * (jmax + 1)
    masks, non = geom["masks"], geom["non_idx"]
    for li in non:
        j = (masks[li] & mask).bit_count()
        if j <= jmax:
            cnt[j] += 1
    return cnt


def pt_profile(geom, mask):
    """Sp-invariant signature: for each P in S, the multiset of |S cap L| over the
    25 non-isotropic lines through P.  Sorted -> invariant under Sp(4,5)."""
    masks, non = geom["masks"], geom["non_idx"]
    inc = geom["inc"]
    out = []
    p = 0
    mm = mask
    while mm:
        if mm & 1:
            c = [0] * 7
            for li in inc[p]:
                if geom["iso"][li]:
                    continue
                c[(masks[li] & mask).bit_count()] += 1
            out.append(tuple(c))
        mm >>= 1
        p += 1
    return tuple(sorted(out))


# ---------------------------------------------------------------------------
# local search for m-ovoids
# ---------------------------------------------------------------------------
def cost_of(geom, mask, m):
    """Residual sum over the 156 ISOTROPIC lines only (the m-ovoid constraint)."""
    return sum((c - m) ** 2 for c in
               ((geom["masks"][li] & mask).bit_count() for li in geom["iso_idx"]))


def noniso_residual(geom, mask, m):
    """Residual sum over the 650 non-isotropic lines (NOT part of the constraint)."""
    return sum((c - m) ** 2 for c in
               ((geom["masks"][li] & mask).bit_count() for li in geom["non_idx"]))


def find_ovoid(geom, m, rng, mask0=None, max_steps=200000, k_cand=30):
    """Randomised local search: minimise sum_L (|S cap L| - m)^2 over the 156
    isotropic lines (lines of the GQ W(3,5)).  Cost 0 <=> m-ovoid."""
    lines, masks = geom["lines"], geom["masks"]
    inc = geom["inc_iso"]
    iso_idx = geom["iso_idx"]
    npts = NPTS
    size = m * (Q * Q + 1)
    if mask0 is None:
        members = rng.sample(range(npts), size)
        mask = 0
        for p in members:
            mask |= 1 << p
    else:
        mask = mask0
    inset = [(mask >> p) & 1 for p in range(npts)]
    counts = [0] * len(masks)
    for li in iso_idx:
        counts[li] = (masks[li] & mask).bit_count()
    cost = 0
    for li in iso_idx:
        d = counts[li] - m
        cost += d * d
    best = (cost, mask)
    steps = 0
    while cost > 0 and steps < max_steps:
        steps += 1
        ins = [p for p in range(npts) if inset[p]]
        outs = [p for p in range(npts) if not inset[p]]
        bestd = None
        bestpair = None
        for _ in range(k_cand):
            p = ins[rng.randrange(len(ins))]
            q = outs[rng.randrange(len(outs))]
            d = 0
            for li in inc[p]:
                if (masks[li] >> q) & 1:
                    continue
                c = counts[li]
                d += (c - 1 - m) ** 2 - (c - m) ** 2
            for li in inc[q]:
                if (masks[li] >> p) & 1:
                    continue
                c = counts[li]
                d += (c + 1 - m) ** 2 - (c - m) ** 2
            if bestd is None or d < bestd:
                bestd, bestpair = d, (p, q)
                if d < 0:
                    break
        p, q = bestpair
        take = False
        if bestd < 0:
            take = True
        elif bestd == 0:
            take = rng.random() < 0.6
        else:
            take = rng.random() < 0.03
        if take:
            for li in inc[p]:
                if not ((masks[li] >> q) & 1):
                    counts[li] -= 1
            for li in inc[q]:
                if not ((masks[li] >> p) & 1):
                    counts[li] += 1
            inset[p] = 0
            inset[q] = 1
            mask ^= (1 << p) | (1 << q)
            cost += bestd
            if cost < best[0]:
                best = (cost, mask)
    return best[0], best[1], steps


def random_spread(geom, rng):
    """Greedy spread: 26 pairwise disjoint isotropic lines covering all points."""
    iso, masks = geom["iso_idx"], geom["masks"]
    free = (1 << NPTS) - 1
    order = iso[:]
    rng.shuffle(order)
    out = []
    for li in order:
        if masks[li] & free == masks[li]:
            out.append(li)
            free &= ~masks[li]
        if free == 0:
            break
    assert free == 0 and len(out) == 26, (len(out), free)
    return out


def spread_start(geom, m, rng):
    """Pick m of the 6 points on each spread line -> every spread line has exactly m."""
    masks = geom["masks"]
    sp = random_spread(geom, rng)
    mask = 0
    for li in sp:
        pts = [p for p in range(NPTS) if (masks[li] >> p) & 1]
        for p in rng.sample(pts, m):
            mask |= 1 << p
    return mask, sp


# ---------------------------------------------------------------------------
# symplectic transvections (sanity check of Sp(4,5)-equivariance of n_j)
# ---------------------------------------------------------------------------
def transvection_perm(geom, v, rng):
    """tau_v(w) = w + B(w,v) v  is symplectic; return induced permutation of points."""
    pts, idx = geom["pts"], {p: i for i, p in enumerate(geom["pts"])}
    perm = []
    for p in pts:
        b = B(p, v)
        w = tuple((p[k] + b * v[k]) % Q for k in range(DIM))
        perm.append(idx[norm(w)])
    return perm
