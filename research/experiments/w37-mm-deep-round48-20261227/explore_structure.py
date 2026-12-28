"""Round48 exploration: refined point-subset weight tables and aggregate identities.
Read-only tracked incidence via base_model. Writes outputs in same scratch dir.
"""
import sys, os, json, itertools, collections, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M

inc = {p: sorted(j for j in range(372) if p in M.h1[j] or p in M.h2[j]) for p in range(400)}
onpair = set(p for q in range(12) for p in M.pairs[q]['d2_points'])
deg6 = set(p for p in M.D2 if p not in onpair and len(inc[p]) == 6)
deg7 = set(p for p in M.D2 if p not in onpair and len(inc[p]) == 7)
deg8 = set(p for p in M.D2 if p not in onpair and len(inc[p]) == 8)
print('deg classes', len(deg6), len(deg7), len(deg8))

O6A = sorted(pr for pr in M.O6 if pr[0] < 6); O6B = sorted(pr for pr in M.O6 if pr[0] >= 6)
EoA_pairs = sorted(pr for pr in M.Ecross - M.O6 if pr[0] < 6)
EoB_pairs = sorted(pr for pr in M.Ecross - M.O6 if pr[0] >= 6)
print('O6A', O6A, 'O6B', O6B); print('EoA', EoA_pairs); print('EoB', EoB_pairs)

def vname(j):
    if j in M.pvar: return 'pair_%d' % M.pvar.index(j)
    if j in M.svars:
        own, u, t = M.sing_meta[j]; return 'sing_o%d_t%d' % (own, t)
    for pr, js in M.E_var.items():
        if j in js: return 'E_%d%d' % pr
    for ab, jj in M.MM_var.items():
        if j == jj: return 'MM_%d%d_%d%d' % (ab[0][0], ab[0][1], ab[1][0], ab[1][1])
    return 'Z'

vtype = {}
for j in range(372):
    if j in M.pvar: vtype[j] = 'pair'
    elif j in M.svars: vtype[j] = 'sing'
    elif j in M.ZVars: vtype[j] = 'Z'
    elif j in M.MM_var.values(): vtype[j] = 'MM'
    else: vtype[j] = 'E'

# SA8/SB8
SA8 = set(p for pr in O6A for j in M.E_var[pr] for p in M.h2[j]) & deg8
SB8 = set(p for pr in O6B for j in M.E_var[pr] for p in M.h2[j]) & deg8
Z_SA = [j for j in M.ZVars if sum(1 for p in M.h2[j] if p in SA8) == 4]

def wtable(U, label):
    print('\n=== U:', label, 'size', len(U))
    # group variables by weight signature
    byw = collections.defaultdict(list)
    for j in range(372):
        w = len(set(M.h2[j]) & U) + len(set(M.h1[j]) & U)
        byw[w].append(j)
    for w in sorted(byw):
        js = byw[w]
        cnt = collections.Counter()
        for j in js:
            t = vtype[j]
            cnt[t] += 1
        print(' w=%d n=%d types=%s' % (w, len(js), dict(cnt)))
    return byw

# subsets of SA8 / SB8 by O6 pair
for pr in O6A:
    U = set(p for j in M.E_var[pr] for p in M.h2[j]) & deg8
    print('\nO6A pair', pr, 'U size', len(U))
    # per pair weights
    for pr2 in sorted(M.E_var):
        ws = [len(set(M.h2[j]) & U) for j in M.E_var[pr2]]
        print('  E_%d%d weights %s' % (pr2[0], pr2[1], sorted(set(ws))), end='')
    print()
    for pr2 in sorted(M.E_var):
        ws = [len(set(M.h2[j]) & U) for j in M.E_var[pr2]]
        if any(ws): print('   built', pr2, 'w values', collections.Counter(ws))
    # singletons weights by owner
    ws_by_owner = collections.defaultdict(collections.Counter)
    for j, (own, u, t) in M.sing_meta.items():
        ws_by_owner[own][len(set(M.h2[j]) & U)] += 1
    print('  singleton weights by owner:', {o: dict(c) for o, c in sorted(ws_by_owner.items())})
    zc = collections.Counter(len(set(M.h2[j]) & U) for j in M.ZVars)
    print('  Z weights:', dict(sorted(zc.items())), 'nonzero Z:', sum(v for k, v in zc.items() if k))
    mmw = collections.Counter(len(set(M.h2[j]) & U) for j in M.MM_var.values())
    print('  MM weights:', dict(mmw))
