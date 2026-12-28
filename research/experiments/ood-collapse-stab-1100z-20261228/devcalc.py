#!/usr/bin/env python3
"""devcalc.py - U/T deviation calculus: co-occurrence analysis for BND-OD (v=3 ruling)."""
import sys
from engine import H, partitions

S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
Z_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 8
D_MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 12

def children(X):
    """yield (Y, kind) deduplicated by resulting multiset"""
    seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x-1,) + X[i+1:], reverse=True))
            yield (Y, 'A')
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            yield (Y, 'B')

def child_status(Y, w, d, sY, pY):
    v = H(sY + d, Y, w)
    if v == pY: return 'S'
    if v == (1 - pY): return 'U'
    if v == 2: return 'T'
    return 'X'  # >=3 should not happen

# census of (child-status multiset, C-status) patterns at states where p in S (deviation)
pattern_count = {}
v3_cases = []
osc = []
for s_ in range(1, S_MAX + 1):
    p = s_ % 2; u = 1 - p
    for X in partitions(s_):
        n = len(X)
        for z in range(0, Z_MAX + 1):
            bound = max(1, n + z - 1)
            for d in range(1, min(D_MAX, bound + 2) + 1):
                v = H(s_ + d, X, z)
                if v == p: continue  # stable, skip
                # deviation: analyze S
                stats = []
                for Y, kind in children(X):
                    sY = s_ - 1; pY = (s_ - 1) % 2
                    w = z if kind == 'A' else z + 1
                    if sY == 0:
                        stats.append('S'); continue  # empty child: value 0 = p([]) 
                    stats.append(child_status(Y, w, d, sY, pY))
                cstat = None
                if z >= 1:
                    cv = H(s_ + d - 1, X, z - 1) if d >= 2 else H(s_, X, z - 1)
                    # C-entry = 1 XOR cv; C-U: cv == u; C-S: cv == p
                    if cv == u: cstat = 'U'
                    elif cv == p: cstat = 'S'
                    elif cv == 2: cstat = 'T'
                    else: cstat = 'X'
                key = (tuple(sorted(stats)), cstat, v)
                pattern_count[key] = pattern_count.get(key, 0) + 1
                if v >= 3:
                    v3_cases.append((X, z, d, v, stats, cstat))

print("Deviation-state patterns: (sorted child statuses, C-status) -> value: count")
for key in sorted(pattern_count, key=lambda k: (k[2], str(k))):
    print(f"  {key}: {pattern_count[key]}")
print(f"\nv>=3 cases: {len(v3_cases)}", v3_cases[:10])
# check the specific dangerous combos
danger1 = sum(c for (st, cs, v), c in pattern_count.items() if 'S' in st and 'T' in st)
danger2 = sum(c for (st, cs, v), c in pattern_count.items() if cs == 'S' and 'T' in st and 'U' in st)
danger3 = sum(c for (st, cs, v), c in pattern_count.items() if cs == 'U' and 'S' in st and 'T' in st)
print(f"child S&T co-occur: {danger1}; C=S & child T&U: {danger2}; C=U & child S&T: {danger3}")
