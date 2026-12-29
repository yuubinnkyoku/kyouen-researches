"""rowdp.py - memory-bounded bottom-up DP row engine (independent implementation).

Computes [row(4, X0, y) for y in 0..ymax] with the pinned rowengine semantics:

    row(c, X, y):
        if y + B(X) - c == 0: return 0            (B(X) = s + k - 1)
        opts = { row(c, Y, y)   : x >= 2 (decrement) }
              | { row(c, Y, y+1): x == 1 (remove)  }
              | { 1 ^ row(c, X, y-1) : y >= 1 }
        return mex(opts)

Instead of lru_cache recursion over the whole dominated box (which OOMs at
box*C(m+k,m) ~ 5e4+ in this 3.2GB environment), this engine:
  pass 1: propagates the required y-range [0, hi] to every dominated comp
          (1-removal children need hi+1; 2-children need hi);
  pass 2: evaluates comps level by level (increasing stone count s),
          keeping only two levels alive; per-cell mex via bitmask.

This extends the reachable magnitude far beyond the lru_cache ceiling.
"""
import sys
from collections import defaultdict

sys.setrecursionlimit(1000000)


def _children(Z):
    out = []
    seen = set()
    for i, x in enumerate(Z):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            out.append(tuple(sorted(Z[:i] + (x - 1,) + Z[i + 1:], reverse=True)))
        else:
            out.append(tuple(sorted(Z[:i] + Z[i + 1:], reverse=True)))
    return out


def rowdp(X0, ymax, c=4):
    """Return [row(c, X0, y) for y in 0..ymax]. X0: sorted-desc int tuple."""
    X0 = tuple(sorted(X0, reverse=True))
    # ---- pass 1: needed hi per comp ----
    need = {}
    stack = [(X0, ymax)]
    while stack:
        Z, h = stack.pop()
        if need.get(Z, -1) >= h:
            continue
        need[Z] = h
        seen = set()
        for i, x in enumerate(Z):
            if x in seen:
                continue
            seen.add(x)
            if x >= 2:
                C = tuple(sorted(Z[:i] + (x - 1,) + Z[i + 1:], reverse=True))
                stack.append((C, h))
            else:
                C = tuple(sorted(Z[:i] + Z[i + 1:], reverse=True))
                stack.append((C, h + 1))
    # ---- group by stone count ----
    bys = defaultdict(list)
    for Z in need:
        bys[sum(Z)].append(Z)
    levels = sorted(bys)
    prev = {}
    for s in levels:
        cur = {}
        for Z in bys[s]:
            h = need[Z]
            Bz = s + len(Z) - 1
            ystar = c - Bz
            ch2 = []
            ch1 = []
            seen = set()
            for i, x in enumerate(Z):
                if x in seen:
                    continue
                seen.add(x)
                if x >= 2:
                    C = tuple(sorted(Z[:i] + (x - 1,) + Z[i + 1:], reverse=True))
                    ch2.append(prev[C])
                else:
                    C = tuple(sorted(Z[:i] + Z[i + 1:], reverse=True))
                    ch1.append(prev[C])
            R = [0] * (h + 1)
            for y in range(h + 1):
                if y == ystar:
                    continue  # base cell: value 0 (already set)
                mask = 0
                for L in ch2:
                    mask |= 1 << L[y]
                for L in ch1:
                    mask |= 1 << L[y + 1]
                if y >= 1:
                    mask |= 1 << (1 ^ R[y - 1])
                g = 0
                t = mask
                while t & 1:
                    t >>= 1
                    g += 1
                R[y] = g
            cur[Z] = R
        prev = cur
    return prev[X0][:ymax + 1]


def box_size(X0):
    """Number of dominated comps (upper bound of the DP state space)."""
    X0 = tuple(sorted(X0, reverse=True))
    need = {}
    stack = [(X0, 0)]
    while stack:
        Z, _ = stack.pop()
        if Z in need:
            continue
        need[Z] = 0
        for C in _children(Z):
            stack.append((C, 0))
    return len(need)
