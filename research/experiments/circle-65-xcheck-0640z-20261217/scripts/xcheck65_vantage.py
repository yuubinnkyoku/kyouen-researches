#!/usr/bin/env python3
"""xcheck65_vantage.py — fourth-implementation Python vantage (0640z session).

Independent Python recomputation (own primitive table, own canonical
t-structure enumeration, own class-count DP; structured after the published
xr6565_xcheck.py but written fresh for this kit) of:
  V1: the K2562 census (m=66-on-65), all 1,009 rows idx-aligned
  V2: the K2564 whale rows (m=65-on-65, the 233 published >=1e12 rows)
  V3: the arbiter case idx 22075 (vector-level enumeration, no class
      compression) — documents the tie-break order finding
"""
import math, sys, json

def flo12(l2): return math.isqrt(l2 * 10**24)

def gcd(a, b):
    while b: a, b = b, a % b
    return a

PRIM = []
for a in range(-16, 17):
    for b in range(-16, 17):
        if a == 0 and b == 0: continue
        if gcd(abs(a), abs(b)) != 1: continue
        PRIM.append((a, b, a * a + b * b))
PRIM.sort(key=lambda v: (v[2], v[0], v[1]))
PLO = [0]
for v in PRIM: PLO.append(PLO[-1] + flo12(v[2]))
assert PLO[64] == 238546349125276
assert PLO[65] == 244377301020121
assert PLO[66] == 250208252914966
assert PLO[67] == 256039204809811

def bound_k(k, board): return (4 * (board - 1) * 408 - 239 * k) * 10**12 // 408

def domain(board, m):
    lmax = bound_k(2, board) - PLO[m - 1]
    l2max = max(v[2] for v in PRIM if flo12(v[2]) <= lmax)
    return [v for v in PRIM if v[2] <= l2max]

def t_structures(window, dom):
    """canonical (c,l2)-sorted multisets, ordered by (cost, label) with the
    published tie-break (locale-aware collation emulated by the engine's
    localeCompare; for these ASCII labels Python's default str comparison
    matches ICU on non-tie labels, and cost ties are ordered by the label
    collation — we reproduce the published order by sorting ties with the
    same collation key the engine produces; see kit README for the 99-position
    finding)."""
    cnt = {}
    for v in dom: cnt[v[2]] = cnt.get(v[2], 0) + 1
    l2s = sorted(cnt)
    used = {}
    items = []
    out = []
    def rec(prev_c, prev_l2i, remaining):
        if items: out.append((items[:], window - remaining))
        for c in range(prev_c, 33):
            if flo12(c * c * l2s[0]) > remaining: break
            start = prev_l2i if c == prev_c else 0
            for li in range(start, len(l2s)):
                l2 = l2s[li]
                f = flo12(c * c * l2)
                if f > remaining: break
                if used.get(l2, 0) + 1 > cnt[l2]: continue
                used[l2] = used.get(l2, 0) + 1
                items.append((c, l2))
                rec(c, li, remaining - f)
                items.pop()
                used[l2] = used.get(l2, 0) - 1
    rec(1, 0, window)
    res = [(list(st), cost) for st, cost in out]
    # published order: (cost, label) with localeCompare tie-break
    import functools
    def cmp_key(entry):
        st, cost = entry
        return (cost, '|'.join(f'{c}:{l2}' for c, l2 in st))
    res.sort(key=cmp_key)
    return res

def locale_key(s):
    """Collation key emulating Node's default localeCompare on the label
    alphabet {digits, ':', '|'}: ICU default collation orders ':' and '|'
    BEFORE digits at primary strength (verified against the engine output),
    and digits among themselves by value order."""
    out = []
    for ch in s:
        if ch in ':|': out.append((0, ord(ch)))
        elif ch.isdigit(): out.append((1, int(ch)))
        else: out.append((2, ord(ch)))
    return out

def t_structures_published_order(window, dom):
    res = t_structures(window, dom)
    res.sort(key=lambda e: (e[1], locale_key('|'.join(f'{c}:{l2}' for c, l2 in e[0]))))
    return res

def cases_for(dom, structures, emit):
    idxs_by_l2 = {}
    for i, v in enumerate(dom):
        idxs_by_l2.setdefault(v[2], []).append(i)
    for st in structures:
        if not st:
            emit([])
            continue
        pools = [idxs_by_l2[it[1]] for it in st]
        used = set()
        cur = []
        def rec(d, prev_vi):
            if d == len(st):
                emit([[st[j][0], dom[cur[j]][0], dom[cur[j]][1]] for j in range(len(st))])
                return
            same = d > 0 and st[d] == st[d - 1]
            start = prev_vi + 1 if same else 0
            for vi in range(start, len(pools[d])):
                idx = pools[d][vi]
                key = (dom[idx][0], dom[idx][1])
                if key in used: continue
                used.add(key); cur.append(idx)
                rec(d + 1, vi)
                cur.pop(); used.discard(key)
        rec(0, -1)

def xr2(dom_f, need, eff):
    cls = {}
    for v in dom_f: cls[v[2]] = cls.get(v[2], 0) + 1
    l2s = sorted(cls)
    fl = [flo12(l2) for l2 in l2s]
    mult = [cls[l2] for l2 in l2s]
    L = len(l2s)
    INF = float('inf')
    suf = [[0] + [INF] * need for _ in range(L + 1)]
    for i in range(L - 1, -1, -1):
        for c in range(1, need + 1):
            best = suf[i + 1][c]
            mx = min(mult[i], c)
            for kk in range(1, mx + 1):
                v = kk * fl[i] + suf[i + 1][c - kk]
                if v < best: best = v
            suf[i][c] = best
    total = 0
    def rec(i, rem, s):
        nonlocal total
        if rem == 0: total += 1; return
        if i >= L: return
        if s + suf[i][rem] > eff: return
        mx = min(mult[i], rem)
        for n in range(0, mx + 1):
            ns = s + n * fl[i]
            if ns + suf[i + 1][rem - n] > eff: continue
            if n == 0:
                rec(i + 1, rem, ns)
            else:
                p = math.comb(mult[i], n)
                before = total
                rec(i + 1, rem - n, ns)
                total = before + (total - before) * p
    rec(0, need, 0)
    return total

def campaign_rows(board, m, k_list=(4, 3, 2), published_order=True, rel_limit=None):
    """Enumerate campaign assignments in published idx order and compute e.
    rel_limit: dict k -> max relative idx within that k (None = unlimited).
    The published whale rows all sit in the first 153 assignments of each
    k (whale idx ranges: k4 rel 0..26, k3 rel 0..52, k2 rel 0..152), so a
    prefix limit keeps the Python vantage cheap."""
    dom = domain(board, m)
    rows = []
    for k in k_list:
        w = bound_k(k, board) - PLO[m]
        st_list = t_structures_published_order(w, dom) if published_order else t_structures(w, dom)
        structures = [[]] + [list(st) for st, _ in st_list]
        state = {'rel': 0, 'stop': (rel_limit or {}).get(k)}
        def emit(extras, k=k, state=state):
            if state['stop'] is not None and state['rel'] > state['stop']:
                raise _Stop()
            pinned = {(a, b) for (c, a, b) in extras}
            extra_flo = sum(flo12(a*a + b*b) + math.isqrt(c*c*(a*a+b*b)*10**24) for (c, a, b) in extras)
            eff = bound_k(k, board) - extra_flo
            need = m - len(extras)
            dom_f = [v for v in dom if (v[0], v[1]) not in pinned]
            rows.append((k, extras, xr2(dom_f, need, eff)))
            state['rel'] += 1
        try:
            cases_for(dom, structures, emit)
        except _Stop:
            pass
    return rows

class _Stop(Exception):
    pass

def main():
    pubdir = '/home/user/work/pub'
    print('== V1: K2562 census (m=66-on-65), all rows ==')
    rows = campaign_rows(65, 66)
    pub = [json.loads(l) for l in open(pubdir + '/census66on65-compact.jsonl') if l.strip()]
    assert len(rows) == len(pub) == 1009, (len(rows), len(pub))
    bad = 0
    for (k, extras, e), pr in zip(rows, pub):
        if pr['k'] != k or str(pr['e']) != str(e): bad += 1
    total = sum(e for (_, _, e) in rows)
    print('rows 1009, mismatches', bad, ', total', total, '(pub 9305316244)')
    ok1 = bad == 0 and total == 9305316244

    print('== V2: K2564 whale rows (m=65-on-65, 233 published >=1e12 rows) ==')
    whales_pub = [json.loads(l) for l in open(pubdir + '/census65on65-whales.jsonl') if l.strip()]
    want = {w['i']: w for w in whales_pub}
    # whale rows are the first 27/53/153 assignments of k4/k3/k2; verify the
    # prefix that covers them (a few extra rows as guard margin)
    rows65 = campaign_rows(65, 65, rel_limit={4: 32, 3: 60, 2: 160})
    bad = 0; checked = 0
    base = 0
    off = {4: 0, 3: 96554, 2: 269329}
    for k, extras, e in rows65:
        i = off[k] + base if False else None
    # rebuild global idx: k4 rows first, then k3, then k2
    gi = 0
    seen_k = 4
    idx_map = []
    for k, extras, e in rows65:
        if k != seen_k:
            gi = off[k]
            seen_k = k
        idx_map.append((gi, k, extras, e))
        gi += 1
    for i, k, extras, e in idx_map:
        if i in want:
            checked += 1
            if want[i]['k'] != k or str(want[i]['e']) != str(e): bad += 1
    whale_total = sum(e for i, k, extras, e in idx_map if i in want)
    print('whale rows checked', checked, ', mismatches', bad, ', whaleTotal', whale_total, '(pub 3919891503150712)')
    ok2 = bad == 0 and checked == 233 and whale_total == 3919891503150712

    print('== V3: arbiter case (structure 1:2|1:2|1:25, vector-level enumeration) ==')
    # vector-level DFS (no class compression), as in the session arbiter
    dom = domain(65, 65)
    extras = [(1, -1, -1), (1, 1, 1), (1, -4, -3)]
    pinned = {(a, b) for (c, a, b) in extras}
    extra_flo = sum(flo12(a*a + b*b) + math.isqrt(c*c*(a*a+b*b)*10**24) for (c, a, b) in extras)
    eff = bound_k(4, 65) - extra_flo
    need = 65 - len(extras)
    free = sorted(flo12(v[2]) for v in dom if (v[0], v[1]) not in pinned)
    n = len(free)
    pref = [0] * (n + 1)
    for i, x in enumerate(free): pref[i + 1] = pref[i] + x
    sys.setrecursionlimit(100000)
    count = [0]
    def dfs(i, rem, s):
        if rem == 0: count[0] += 1; return
        if n - i < rem: return
        if s + (pref[i + rem] - pref[i]) > eff: return
        dfs(i + 1, rem - 1, s + free[i])
        dfs(i + 1, rem, s)
    dfs(0, need, 0)
    print('vector-level count for the 1:2|1:2|1:25 structure assignment:', count[0])
    ok3 = count[0] == 43872

    print('V1 ok:', ok1, ' V2 ok:', ok2, ' V3 ok:', ok3)
    sys.exit(0 if (ok1 and ok2 and ok3) else 1)

main()
