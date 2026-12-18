"""Exhaustive census of zero-danger perfect matchings with DFS pruning."""
import time


class CensusContext:
    def __init__(self, n, S0):
        from kyouen_pairing import forbidden_data
        self.n = n
        self.N = n * n
        self.S0 = tuple(sorted(S0))
        self.s0_set = set(S0)
        self.s0_mask = 0
        for p in self.S0:
            self.s0_mask |= 1 << p
        masks, mset, tuples = forbidden_data(n)
        self.tuples = tuples
        self.bit = [1 << p for p in range(self.N)]
        self.free = [p for p in range(self.N) if p not in self.s0_set]
        self.m = len(self.free) // 2
        # Forbidden sets by point, and candidate lists for each free pair.
        by_point = [[] for _ in range(self.N)]
        self.tmasks = []
        for idx, T in enumerate(tuples):
            tm = 0
            for p in T:
                tm |= 1 << p
                by_point[p].append(idx)
            self.tmasks.append(tm)
        self.by_point = by_point
        # Small-mask safety oracle / lookup
        if self.N <= 16:
            full = (1 << self.N) - 1
            unsafe = bytearray(1 << self.N)
            for f in masks:
                comp = full ^ f
                sub = comp
                while True:
                    unsafe[f | sub] = 1
                    if sub == 0:
                        break
                    sub = (sub - 1) & comp
            self.safe_table = unsafe  # 0 = safe, 1 = unsafe
            self.is_safe = lambda mask: not unsafe[mask]
        else:
            from kyouen_pairing import SafetyOracle
            self.oracle = SafetyOracle(n)
            self.is_safe = self.oracle.is_safe
        # Candidate forbidden T list for each unordered free pair (i<j in free order)
        self.cand = {}
        for ii in range(len(self.free)):
            a = self.free[ii]
            for jj in range(ii + 1, len(self.free)):
                b = self.free[jj]
                s = set(by_point[a])
                s.update(by_point[b])
                self.cand[(a, b)] = tuple(s)

    def has_danger(self, T, mate):
        s0_mask = self.s0_mask
        s0_set = self.s0_set
        bit = self.bit
        is_safe = self.is_safe
        tmask = 0
        for p in T:
            tmask |= bit[p]
        for y in T:
            if y in s0_set:
                continue
            x = mate[y]
            if (tmask >> x) & 1:
                U = s0_mask
                for p in T:
                    if p != x and p != y and p not in s0_set:
                        U |= bit[p] | bit[mate[p]]
            else:
                U = s0_mask
                for p in T:
                    if p != y and p not in s0_set:
                        U |= bit[p] | bit[mate[p]]
            if is_safe(U) and is_safe(U | bit[x]):
                return True
        return False


def count_zero_danger(n, S0, max_examples=5, node_limit=None):
    """Return dict with count, nodes, seconds, examples, complete."""
    t0 = time.perf_counter()
    ctx = CensusContext(n, S0)
    N = ctx.N
    free = ctx.free
    mate = [-1] * N
    for p in ctx.S0:
        mate[p] = p  # marker for S0
    bit = ctx.bit
    cand = ctx.cand
    tmasks = ctx.tmasks
    tuples = ctx.tuples
    has_danger = ctx.has_danger
    examples = []
    count = 0
    nodes = 0
    aborted = [False]

    full_unmatched = 0
    for p in free:
        full_unmatched |= bit[p]

    def dfs(unmatched, pairs):
        nonlocal count, nodes
        nodes += 1
        if node_limit is not None and nodes > node_limit:
            aborted[0] = True
            return
        if unmatched == 0:
            count += 1
            if len(examples) < max_examples:
                examples.append(tuple(pairs))
            return
        # choose lowest unmatched point
        lb = unmatched & -unmatched
        a = lb.bit_length() - 1
        rest = unmatched ^ lb
        bbits = rest
        while bbits:
            bb = bbits & -bbits
            b = bb.bit_length() - 1
            bbits ^= bb
            new_unm = rest ^ bb
            mate[a] = b
            mate[b] = a
            # Check all forbidden T that just became fully resolved.
            bad = False
            for ti in cand[(a, b)]:
                if (tmasks[ti] & new_unm) == 0:
                    if has_danger(tuples[ti], mate):
                        bad = True
                        break
            if not bad:
                pairs.append((a, b))
                dfs(new_unm, pairs)
                pairs.pop()
                if aborted[0]:
                    mate[a] = -1
                    mate[b] = -1
                    return
            mate[a] = -1
            mate[b] = -1
    dfs(full_unmatched, [])
    elapsed = time.perf_counter() - t0
    return {
        'count': count,
        'nodes': nodes,
        'seconds': elapsed,
        'examples': examples,
        'complete': not aborted[0],
    }
