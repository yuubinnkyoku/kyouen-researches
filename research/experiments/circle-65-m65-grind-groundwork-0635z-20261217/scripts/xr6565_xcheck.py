#!/usr/bin/env python3
"""xr6565_xcheck.py — independent Python cross-check of the m=65-on-65 grind
groundwork (design constants + census). Fresh code: own primitive table
(|a|,|b| <= 20), own prefix sums, own bound formula, own t-structure and
assignment enumeration, own class-count XR2. Nothing imported from the engine.
Anchors: P(65)/P(66)/P(67) must equal the published values.
"""
import math, json, sys
from fractions import Fraction

def gcd(a, b):
    while b: a, b = b, a % b
    return a

def flo12(l2):
    return math.isqrt(l2 * 10**24)

PRIM = []
for a in range(-20, 21):
    for b in range(-20, 21):
        if a == 0 and b == 0: continue
        if gcd(abs(a), abs(b)) != 1: continue
        PRIM.append((a, b, a*a + b*b))
PRIM.sort(key=lambda v: (v[2], v[0], v[1]))
PLO = [0]
for v in PRIM: PLO.append(PLO[-1] + flo12(v[2]))
assert PLO[65] == 244377301020121, PLO[65]
assert PLO[66] == 250208252914966, PLO[66]
assert PLO[67] == 256039204809811, PLO[67]

def bound_k(k):
    return (4 * 64 * 408 - 239 * k) * 10**12 // 408

B65 = {k: bound_k(k) for k in (2, 3, 4)}
assert B65[2] == 254828431372549 and B65[3] == 254242647058823 and B65[4] == 253656862745098

P64 = PLO[64]
Lmax = B65[2] - P64
DOM = [v for v in PRIM if flo12(v[2]) <= Lmax]
l2max = max(v[2] for v in DOM)
nxt = min(v[2] for v in PRIM if v[2] > l2max)
domset = set((v[0], v[1]) for v in DOM)
inv_closed = all((-a, -b) in domset for (a, b, _) in DOM)
print("P64 =", P64)
print("Lmax =", Lmax, "l2max =", l2max, "next l2 =", nxt, "boundary clean:", flo12(l2max) <= Lmax < flo12(nxt))
print("domain size =", len(DOM), "inverse-closed:", inv_closed)

# t-structures over DOM per k (independent enumeration)
def t_structures(window, dom):
    cnt = {}
    for v in dom: cnt[v[2]] = cnt.get(v[2], 0) + 1
    l2s = sorted(cnt)
    seen = set()
    items = []
    used = {}
    def rec(idx, remaining, has):
        if has:
            seen.add(tuple(sorted(items)))
        for i in range(idx, len(l2s)):
            l2 = l2s[i]
            for c in range(1, 33):
                f = math.isqrt(c * c * l2 * 10**24)
                if f > remaining: break
                if used.get(l2, 0) + 1 > cnt[l2]: continue
                used[l2] = used.get(l2, 0) + 1
                items.append((c, l2))
                rec(i, remaining - f, True)
                items.pop()
                used[l2] -= 1
    rec(0, window, False)
    def cost(st): return sum(math.isqrt(c*c*l2*10**24) for c, l2 in st)
    def label(st): return "|".join(f"{c}:{l2}" for c, l2 in st)
    return sorted(seen, key=lambda st: (cost(st), label(st)))

def count_assignments(dom, k, structures):
    # counting-only version of casesFor (same recursion, no materialization)
    total = 0
    for st in structures:
        if len(st) == 0:
            total += 1
            continue
        pools = [[i for i, v in enumerate(dom) if v[2] == l2] for (c, l2) in st]
        used = set()
        cur = []
        def rec(d, prev_vi):
            nonlocal total
            if d == len(st):
                total += 1
                return
            same = d > 0 and st[d] == st[d-1]
            start = prev_vi + 1 if same else 0
            for vi in range(start, len(pools[d])):
                idx = pools[d][vi]
                key = (dom[idx][0], dom[idx][1])
                if key in used: continue
                used.add(key); cur.append(idx)
                rec(d + 1, vi)
                cur.pop(); used.discard(key)
        rec(0, -1)
    return total

tcounts = {}
acounts = {}
for k in (4, 3, 2):
    w = B65[k] - PLO[65]
    sts = t_structures(w, DOM)
    tcounts[k] = len(sts)
    acounts[k] = count_assignments(DOM, k, [()] + sts)
    print(f"k={k}: window={w} t-structures={tcounts[k]} assignments={acounts[k]}")
print("total assignments =", sum(acounts.values()))

# XR2 independent (class-count DP with suffix-min, fresh implementation)
def xr2(dom, need, eff):
    cls = {}
    for v in dom: cls[v[2]] = cls.get(v[2], 0) + 1
    l2s = sorted(cls)
    fl = [flo12(l2) for l2 in l2s]
    mult = [cls[l2] for l2 in l2s]
    L = len(l2s)
    pres = [None] * (L + 1)
    pres[L] = [0]
    ms = []
    import bisect
    for i in range(L - 1, -1, -1):
        for _ in range(mult[i]): bisect.insort(ms, fl[i])
        pre = [0]; t = 0
        for x in ms: t += x; pre.append(t)
        pres[i] = pre
    INF = float('inf')
    def mincost(i, c):
        pre = pres[i]
        return pre[c] if c < len(pre) else INF
    total = 0
    def rec(i, rem, s):
        nonlocal total
        if rem == 0:
            total += 1
            return
        if i >= L: return
        if s + mincost(i, rem) > eff: return
        mx = min(mult[i], rem)
        for n in range(0, mx + 1):
            ns = s + n * fl[i]
            if ns + mincost(i + 1, rem - n) > eff: continue
            if n == 0:
                rec(i + 1, rem, ns)
            else:
                p = math.comb(mult[i], n)
                before = total
                rec(i + 1, rem - n, ns)
                total = before + (total - before) * p
    rec(0, need, 0)
    return total

# reproduce the engine's assignment list for the sampled indices and compare e
def build_cases(dom, k, structures):
    out = []
    for st in structures:
        if len(st) == 0:
            out.append([]); continue
        pools = [[i for i, v in enumerate(dom) if v[2] == l2] for (c, l2) in st]
        used = set(); cur = []
        def rec(d, prev_vi):
            if d == len(st):
                out.append([[st[j][0], dom[cur[j]][0], dom[cur[j]][1]] for j in range(len(st))])
                return
            same = d > 0 and st[d] == st[d-1]
            start = prev_vi + 1 if same else 0
            for vi in range(start, len(pools[d])):
                idx = pools[d][vi]
                key = (dom[idx][0], dom[idx][1])
                if key in used: continue
                used.add(key); cur.append(idx)
                rec(d + 1, vi)
                cur.pop(); used.discard(key)
        rec(0, -1)
    return out

census = {}
for line in open('census65on65-full.jsonl'):
    r = json.loads(line); census[r['i']] = (r['k'], int(r['e']))

# sample: whales + first-of-k + random small
import random
random.seed(656565)
sample = sorted(set([0, 1, 2, 96554, 96555, 269329, 269330, 565277] + random.sample(range(565278), 24)))
cases_cache = {}
ok = bad = 0
for i in sample:
    k, e_pub = census[i]
    if k not in cases_cache:
        w = B65[k] - PLO[65]
        sts = t_structures(w, DOM)
        cases_cache[k] = build_cases(DOM, k, [()] + sts)
    ex = cases_cache[k][i - {4: 0, 3: 96554, 2: 269329}[k]]
    pinned = set((a, b) for (c, a, b) in ex)
    domF = [v for v in DOM if (v[0], v[1]) not in pinned]
    extra_flo = sum(flo12(a*a + b*b) + math.isqrt(c*c*(a*a+b*b)*10**24) for (c, a, b) in ex)
    eff = B65[k] - extra_flo
    need = 65 - len(ex)
    t = xr2(domF, need, eff)
    if t == e_pub: ok += 1
    else:
        bad += 1
        print("MISMATCH", i, k, t, e_pub)
print(f"XR2 sample: {ok}/{ok+bad} exact")
