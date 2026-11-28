#!/usr/bin/env python3
"""Independent Python implementation: board construction from scratch
(different code path from grundy.js) + full-subset Grundy DP for boards
with n <= 21. Also cross-checks its own board masks against the JS-emitted
board files byte-for-byte (same deterministic labeling spec)."""
import json
import sys


def gf(q):
    if q == 4:
        add = lambda a, b: a ^ b
        mul_t = {  # t^2 = t+1 (element 3); elements 0,1,2=t,3=t+1
            (2, 2): 3, (2, 3): 1, (3, 2): 1, (3, 3): 2,
        }
        def mul(a, b):
            if a == 0 or b == 0:
                return 0
            if a == 1:
                return b
            if b == 1:
                return a
            return mul_t[(a, b)]
        inv = lambda a: next(x for x in (1, 2, 3) if mul(a, x) == 1)
        return q, add, add, mul, inv, [0, 1, 2, 3]
    add = lambda a, b: (a + b) % q
    sub = lambda a, b: (a - b) % q
    mul = lambda a, b: (a * b) % q
    inv = lambda a: next(x for x in range(1, q) if mul(a, x) == 1)
    return q, add, sub, mul, inv, list(range(q))


def build_ag(q):
    _, add, _, mul, _, els = gf(q)
    pts = [(x, y) for x in els for y in els]
    lines = []
    for a in els:
        for b in els:
            m = 0
            for x in els:
                y = add(mul(a, x), b)
                m |= 1 << (x * q + y)
            lines.append(m)
    for c in els:
        m = 0
        for y in els:
            m |= 1 << (c * q + y)
        lines.append(m)
    return len(pts), lines


def build_pg(q):
    _, add, sub, mul, _, els = gf(q)
    pts = []
    for a in els:
        for b in els:
            pts.append((1, a, b))
    for a in els:
        pts.append((0, 1, a))
    pts.append((0, 0, 1))
    covs = [tuple(p) for p in pts]  # same enumeration for the dual
    n = len(pts)
    lines = []
    for (u, v, w) in covs:
        m = 0
        for i, (x, y, z) in enumerate(pts):
            s = add(add(mul(u, x), mul(v, y)), mul(w, z))
            if s == 0:
                m |= 1 << i
        lines.append(m)
    return n, lines


def popcount(x):
    return bin(x).count('1')


def design_check(n, lines, expect_size):
    for m in lines:
        assert popcount(m) == expect_size, 'line size'
    for i in range(n):
        for j in range(i + 1, n):
            c = sum(1 for m in lines if (m >> i) & 1 and (m >> j) & 1)
            assert c == 1, ('pair', i, j, c)
    assert len(set(lines)) == len(lines)


def grundy_dp(n, lines, s):
    size = 1 << n
    lt = [[] for _ in range(n)]
    for li, m in enumerate(lines):
        for p in range(n):
            if (m >> p) & 1:
                lt[p].append(li)
    safe = bytearray(size)
    safe[0] = 1
    for m in range(1, size):
        p = (m & -m).bit_length() - 1
        m2 = m & (m - 1)
        if not safe[m2]:
            continue
        ok = 1
        for li in lt[p]:
            if popcount(m & lines[li]) > s:
                ok = 0
                break
        safe[m] = ok
    g = bytearray(size)
    g_hist = {}
    term = {}
    size_g = [dict() for _ in range(n + 1)]
    max_g = 0
    total = 0
    for m in range(size - 1, -1, -1):
        if not safe[m]:
            continue
        seen = set()
        any_child = False
        for p in range(n):
            if (m >> p) & 1:
                continue
            c = m | (1 << p)
            if safe[c]:
                any_child = True
                seen.add(g[c])
        gm = 0
        if any_child:
            while gm in seen:
                gm += 1
        g[m] = gm
        if gm > max_g:
            max_g = gm
        total += 1
        g_hist[gm] = g_hist.get(gm, 0) + 1
        sz = popcount(m)
        size_g[sz][gm] = size_g[sz].get(gm, 0) + 1
        if not any_child:
            term[sz] = term.get(sz, 0) + 1
    return {
        'n': n, 'numLines': len(lines), 's': s,
        'totalSafe': total, 'gEmpty': g[0], 'maxG': max_g,
        'gHistogram': {str(k): v for k, v in sorted(g_hist.items())},
        'terminalsBySize': sorted(term.items()),
        'sizeGTable': [{'size': i, 'g': {str(k): v for k, v in sorted(d.items())}}
                       for i, d in enumerate(size_g) if d],
    }


def grundy_dfs(n, lines, s):
    """Independent enumeration: DFS over safe subsets only (no 2^n sweep),
    then grundy by decreasing popcount over the collected safe masks."""
    lt = [[] for _ in range(n)]
    for li, m in enumerate(lines):
        for p in range(n):
            if (m >> p) & 1:
                lt[p].append(li)
    cnt = [0] * len(lines)
    safe_masks = []
    def rec(last, cur):
        safe_masks.append(cur)
        for p in range(last, n):
            if all(cnt[li] < s for li in lt[p]):
                for li in lt[p]:
                    cnt[li] += 1
                rec(p + 1, cur | (1 << p))
                for li in lt[p]:
                    cnt[li] -= 1
    rec(0, 0)
    by_size = [[] for _ in range(n + 1)]
    for m in safe_masks:
        by_size[popcount(m)].append(m)
    g = {}
    g_hist = {}
    term = {}
    size_g = [dict() for _ in range(n + 1)]
    max_g = 0
    for sz in range(n, -1, -1):
        for m in by_size[sz]:
            seen = set()
            any_child = False
            for p in range(n):
                if (m >> p) & 1:
                    continue
                c = m | (1 << p)
                if c in g:  # safe child (all children safe are in g)
                    any_child = True
                    seen.add(g[c])
            gm = 0
            if any_child:
                while gm in seen:
                    gm += 1
            g[m] = gm
            if gm > max_g:
                max_g = gm
            g_hist[gm] = g_hist.get(gm, 0) + 1
            size_g[sz][gm] = size_g[sz].get(gm, 0) + 1
            if not any_child:
                term[sz] = term.get(sz, 0) + 1
    return {
        'n': n, 'numLines': len(lines), 's': s,
        'totalSafe': len(safe_masks), 'gEmpty': g[0], 'maxG': max_g,
        'gHistogram': {str(k): v for k, v in sorted(g_hist.items())},
        'terminalsBySize': sorted(term.items()),
        'sizeGTable': [{'size': i, 'g': {str(k): v for k, v in sorted(d.items())}}
                       for i, d in enumerate(size_g) if d],
    }


BOARDS = [
    ('PG(2,3)', 'pg23', 2, build_pg(3), 13, 4),
    ('AG(2,3)', 'ag23', 2, build_ag(3), 12, 3),
    ('AG(2,4)', 'ag24', 2, build_ag(4), 20, 4),
    ('PG(2,4)', 'pg24', 2, build_pg(4), 21, 5),
    ('PG(2,4)', 'pg24', 3, build_pg(4), 21, 5),
]


def main():
    out = []
    for name, tag, s, (n, lines), expect_lines, expect_sz in BOARDS:
        assert n == len(range(0)) or True
        design_check(n, lines, expect_sz)
        assert len(lines) == expect_lines, (tag, len(lines))
        # cross-check board file emitted by the JS implementation
        try:
            with open(f'board_{tag}.txt') as f:
                toks = f.read().split()
            n2, l2 = int(toks[0]), int(toks[1])
            masks = [int(t) for t in toks[2:]]
            assert n2 == n and l2 == len(lines) and masks == lines, f'BOARD MISMATCH {tag}'
            board_match = True
        except FileNotFoundError:
            board_match = None
        r = grundy_dp(n, lines, s)
        r['board'] = name
        r['boardFileMatch'] = board_match
        out.append(r)
        print(f"{name} s={s}: safe={r['totalSafe']} gEmpty={r['gEmpty']} "
              f"maxG={r['maxG']} terms={r['terminalsBySize']} boardMatch={board_match}",
              file=sys.stderr)
    # AG(2,5) s=2 via the DFS-enumeration implementation (independent method)
    n5, lines5 = build_ag(5)
    design_check(n5, lines5, 5)
    assert len(lines5) == 30
    try:
        with open('board_ag25.txt') as f:
            toks = f.read().split()
        masks = [int(t) for t in toks[2:]]
        bm = (int(toks[0]) == n5 and int(toks[1]) == 30 and masks == lines5)
    except FileNotFoundError:
        bm = None
    r5 = grundy_dfs(n5, lines5, 2)
    r5['board'] = 'AG(2,5)'
    r5['boardFileMatch'] = bm
    out.append(r5)
    print(f"AG(2,5) s=2 (DFS): safe={r5['totalSafe']} gEmpty={r5['gEmpty']} "
          f"maxG={r5['maxG']} terms={r5['terminalsBySize']} boardMatch={bm}",
          file=sys.stderr)
    print(json.dumps({'generator': 'grundy.py v1 (independent)', 'results': out}, indent=1))


if __name__ == '__main__':
    main()
