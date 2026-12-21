#!/usr/bin/env python3
"""census_t89k18_coverage.py — machine check of configuration-orbit coverage for the
t89k18 lane: (8,9) k=18 = 3a-6 complete enumeration (pack_enum8, 758 configs,
7 modes: 6P/4P1S/2P2S/3S/3P1E/P1S1E/2E).

Completeness argument (K1758/K1759 lemmas + pack_enum8.js header):
- Column cap <= 3 (4 collinear forbidden) => counts n_c in {0..3}, sum 18,
  deficits d_c = 3 - n_c sum to 6; partitions of 6 into parts <= 3 are exactly
  {1^6, 2 1^4, 2^2 1^2, 2^3, 3 1^3, 3 2 1, 3^2} -> the 7 modes.
- x-reflection c -> 7-c preserves safety (catalog closure machine-verified for
  quads_8x9.json: 20512 quads, 0 non-closed); each orbit has a member within the
  generator's canonical sum bound, so the config list covers every orbit.
- Role-assigned modes (4P1S single role, 2P2S pair/single roles, 3P1E empty role,
  P1S1E all 6 role assignments) run every role distinction explicitly.

Checks: (1) parsed config list == independently generated canonical list per mode
(bound-exact); (2) every count vector with sum 18 is covered by some config
directly or via x-reflection. Output JSON census record; exit 1 on any gap.
"""
import json, itertools, re, sys

A = 8
K = 18
R = lambda c: A - 1 - c

def parse_configs():
    modes = {'6P': [], '4P1S': [], '2P2S': [], '3S': [], '3P1E': [], 'P1S1E': [], '2E': []}
    for line in open('t89k18_configs.txt'):
        parts = line.split()
        tag, env = parts[1], parts[2]
        mode = tag.split('_')[0]
        nums = tuple(int(x) for x in env.split('=')[1].split(','))
        modes[mode].append(nums)
    return {m: sorted(s) for m, s in modes.items()}

def canonical():
    cols = range(A)
    c = {}
    c['6P'] = [t for t in itertools.combinations(cols, 6) if sum(t) <= 21]
    c['4P1S'] = [q + (s,) for q in itertools.combinations(cols, 4) for s in cols
                 if s not in q and sum(q) + s <= 17]
    c['2P2S'] = [p + s for p in itertools.combinations(cols, 2)
                 for s in itertools.combinations(cols, 2)
                 if not (set(p) & set(s)) and sum(p) + sum(s) <= 14]
    c['3S'] = [t for t in itertools.combinations(cols, 3) if sum(t) <= 10]
    c['3P1E'] = [p + (e,) for p in itertools.combinations(cols, 3) for e in cols
                 if e not in p and sum(p) + e <= 14]
    c['P1S1E'] = []
    for t in itertools.combinations(cols, 3):
        for p, s, e in [(t[0], t[1], t[2]), (t[0], t[2], t[1]), (t[1], t[0], t[2]),
                        (t[1], t[2], t[0]), (t[2], t[0], t[1]), (t[2], t[1], t[0])]:
            if p + s + e <= 10:
                c['P1S1E'].append((p, s, e))
    c['2E'] = [t for t in itertools.combinations(cols, 2) if sum(t) <= 7]
    return {m: sorted(v) for m, v in c.items()}

def classify(counts):
    P2 = tuple(sorted(c for c in range(A) if counts[c] == 2))
    P1 = tuple(sorted(c for c in range(A) if counts[c] == 1))
    P0 = tuple(sorted(c for c in range(A) if counts[c] == 0))
    if len(P2) == 6: return '6P', (P2, P1, P0)
    if len(P2) == 4 and len(P1) == 1: return '4P1S', (P2, P1, P0)
    if len(P2) == 2 and len(P1) == 2: return '2P2S', (P2, P1, P0)
    if len(P1) == 3: return '3S', (P2, P1, P0)
    if len(P2) == 3 and len(P0) == 1: return '3P1E', (P2, P1, P0)
    if len(P2) == 1 and len(P1) == 1 and len(P0) == 1: return 'P1S1E', (P2, P1, P0)
    if len(P0) == 2: return '2E', (P2, P1, P0)
    return None, (P2, P1, P0)

def covered(mode, P2, P1, P0, cfgs):
    rP2, rP1, rP0 = (tuple(sorted(R(c) for c in S)) for S in (P2, P1, P0))
    if mode == '6P':
        return P2 in cfgs or rP2 in cfgs
    if mode == '4P1S':
        return (P2 + P1) in cfgs or (rP2 + rP1) in cfgs
    if mode == '2P2S':
        return (P2 + P1) in cfgs or (rP2 + rP1) in cfgs
    if mode == '3S':
        return P1 in cfgs or rP1 in cfgs
    if mode == '3P1E':
        return (P2 + P0) in cfgs or (rP2 + rP0) in cfgs
    if mode == 'P1S1E':
        t = (P2[0], P1[0], P0[0])
        rt = (rP2[0], rP1[0], rP0[0])
        return t in cfgs or rt in cfgs
    if mode == '2E':
        return P0 in cfgs or rP0 in cfgs
    return False

def main():
    actual = parse_configs()
    canon = canonical()
    for m in canon:
        assert actual[m] == canon[m], f'{m} mismatch: {len(actual[m])} vs {len(canon[m])}'
    uncovered, n_vec, by_mode = [], 0, {}
    for counts in itertools.product(range(4), repeat=A):
        if sum(counts) != K:
            continue
        n_vec += 1
        mode, (P2, P1, P0) = classify(counts)
        if mode is None:
            uncovered.append((counts, 'NO-MODE'))
            continue
        by_mode[mode] = by_mode.get(mode, 0) + 1
        if not covered(mode, P2, P1, P0, set(actual[mode])):
            uncovered.append((counts, mode))
    out = {
        'box': [8, 9], 'k': 18, 'deficit': 6, 'a': A,
        'generated': '2026-12-07', 'script': 'census_t89k18_coverage.py',
        'configs_total': sum(len(v) for v in actual.values()),
        'configs_per_mode': {m: len(v) for m, v in actual.items()},
        'count_vectors_sum_k': n_vec, 'vectors_per_mode': by_mode,
        'uncovered_vectors': len(uncovered),
        'catalog_reflection_closure': 'quads_8x9.json 20512 quads 0 non-closed (verified 2026-12-07)',
        'status': 'PASS' if not uncovered else 'FAIL',
    }
    print(json.dumps(out, indent=1))
    if uncovered:
        print('UNCOVERED examples:', uncovered[:8])
    sys.exit(0 if not uncovered else 1)

main()
