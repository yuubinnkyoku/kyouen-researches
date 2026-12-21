"""Static and literal pairing-strategy tests for Kyouen."""
from itertools import combinations
from functools import lru_cache

from kyouen_lib import forbidden_sets, mask_to_tuple

# ---------------------------------------------------------------------------
# caches of forbidden data and superset bitsets used by the literal test
# ---------------------------------------------------------------------------

_FORB = {}


def forbidden_data(n):
    """Return (masks_list, mask_set, tuples_list); cached per n."""
    if n not in _FORB:
        masks = forbidden_sets(n)
        tuples = [mask_to_tuple(m) for m in masks]
        _FORB[n] = (masks, frozenset(masks), tuples)
    return _FORB[n]


_SUPERSET = {}


def superset_tables(m):
    """For a pair count m, return (full_bits, sup[req]) where bit `sel` of
    sup[req] is 1 iff req is a subset of sel (sel, req in 0..2^m-1)."""
    if m in _SUPERSET:
        return _SUPERSET[m]
    nsel = 1 << m
    full = (1 << nsel) - 1
    # bit_index_masks[q]: indices sel whose q-th bit is 1
    bit_masks = []
    for q in range(m):
        block_ones = (1 << (1 << q)) - 1
        period = 1 << (q + 1)
        msk = 0
        for start in range(1 << q, nsel, period):
            msk |= block_ones << start
        bit_masks.append(msk)
    sup = [0] * nsel
    sup[0] = full
    for req in range(1, nsel):
        lb = req & -req
        q = lb.bit_length() - 1
        sup[req] = sup[req ^ lb] & bit_masks[q]
    _SUPERSET[m] = (full, sup)
    return _SUPERSET[m]


# ---------------------------------------------------------------------------
# small-set safety oracle (used by static_zero_danger)
# ---------------------------------------------------------------------------

class SafetyOracle:
    def __init__(self, n):
        masks, mset, tuples = forbidden_data(n)
        self.n = n
        self.masks = masks
        self.mset = mset
        self.tuples = tuples
        self.bit = [1 << p for p in range(n * n)]
        self.cache = {}

    def is_safe(self, mask):
        """Exact safety of a point bitmask (small or arbitrary)."""
        cached = self.cache.get(mask)
        if cached is not None:
            return cached
        k = mask.bit_count()
        if k < 4:
            self.cache[mask] = True
            return True
        pts = []
        mm = mask
        while mm:
            lb = mm & -mm
            pts.append(lb.bit_length() - 1)
            mm ^= lb
        bit = self.bit
        mset = self.mset
        ok = True
        k = len(pts)
        for i in range(k - 3):
            bi = bit[pts[i]]
            for j in range(i + 1, k - 2):
                bij = bi | bit[pts[j]]
                for l in range(j + 1, k - 1):
                    bijl = bij | bit[pts[l]]
                    for m in range(l + 1, k):
                        if (bijl | bit[pts[m]]) in mset:
                            ok = False
                            break
                    if not ok:
                        break
                if not ok:
                    break
            if not ok:
                break
        self.cache[mask] = ok
        return ok


# ---------------------------------------------------------------------------
# static_zero_danger: direct implementation of the LEMMA
# ---------------------------------------------------------------------------

def static_zero_danger(n, S0, mate, oracle=None, tuples=None):
    """Exact implementation of the pairing LEMMA.

    n       : board size
    S0      : iterable of point indices in the root position
    mate    : sequence length n*n, mate[p] = M(p) for p not in S0, -1 for p in S0
    """
    if oracle is None:
        oracle = SafetyOracle(n)
    if tuples is None:
        tuples = oracle.tuples
    N = n * n
    s0_mask = 0
    for p in S0:
        s0_mask |= 1 << p
    bit = oracle.bit
    pairmask = [0] * N
    for p in range(N):
        if (s0_mask >> p) & 1:
            pairmask[p] = 0
        else:
            pairmask[p] = bit[p] | bit[mate[p]]
    is_safe = oracle.is_safe
    for T in tuples:
        tmask = 0
        for p in T:
            tmask |= bit[p]
        for y in T:
            if (s0_mask >> y) & 1:
                continue
            x = mate[y]
            if (tmask >> x) & 1:
                # {a,b} = T \ {x,y}
                U = s0_mask
                for p in T:
                    if p != x and p != y:
                        U |= pairmask[p]
            else:
                U = s0_mask
                for p in T:
                    if p != y:
                        U |= pairmask[p]
            if is_safe(U) and is_safe(U | bit[x]):
                return False
    return True


# ---------------------------------------------------------------------------
# literal_zero_danger: enumerate all subsets of M's pairs
# ---------------------------------------------------------------------------

def literal_zero_danger(n, S0, mate, oracle=None):
    """Literal criterion: for every safe S = S0 + union of M-pairs, and every
    x not in S with S+x safe, S+x+M(x) must be safe."""
    if oracle is None:
        oracle = SafetyOracle(n)
    tuples = oracle.tuples
    s0_set = set(S0)
    s0_mask = 0
    for p in S0:
        s0_mask |= 1 << p
    # Build pair index mapping on free points.
    pair_of = [-1] * (n * n)
    pair_points = []
    seen = set()
    for p in range(n * n):
        if p in s0_set or p in seen:
            continue
        q = mate[p]
        idx = len(pair_points)
        pair_points.append((p, q))
        pair_of[p] = idx
        pair_of[q] = idx
        seen.add(p)
        seen.add(q)
    m = len(pair_points)
    nsel = 1 << m
    _, sup = superset_tables(m)

    bad_bits = 0
    unsafe_point = [0] * (n * n)
    for T in tuples:
        req_pair = 0
        for p in T:
            if p not in s0_set:
                req_pair |= 1 << pair_of[p]
        bad_bits |= sup[req_pair]
        # constraints for S + {x}: T must contain x, x not in S0, and M(x) not in T
        for x in T:
            if x in s0_set:
                continue
            px = pair_of[x]
            skip = False
            req_x = 0
            for r in T:
                if r == x:
                    continue
                if r in s0_set:
                    continue
                pr = pair_of[r]
                if pr == px:
                    skip = True
                    break
                req_x |= 1 << pr
            if not skip:
                unsafe_point[x] |= sup[req_x]

    bad_bytes = bad_bits.to_bytes((nsel + 7) // 8, 'little')
    # For each safe union S, test every unselected pair q and both its points.
    for sel in range(nsel):
        if (bad_bytes[sel >> 3] >> (sel & 7)) & 1:
            continue  # S is not safe
        for q in range(m):
            bq = 1 << q
            if sel & bq:
                continue
            if not ((bad_bytes[(sel | bq) >> 3] >> ((sel | bq) & 7)) & 1):
                continue  # S + pair(q) is safe, requirement trivially met
            p, r = pair_points[q]
            p_safe = not ((unsafe_point[p] >> sel) & 1)
            r_safe = not ((unsafe_point[r] >> sel) & 1)
            if p_safe or r_safe:
                return False
    return True
