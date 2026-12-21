import re

# ---------------- a1516: cache spreads
p = 'a1516.py'
s = open(p).read()
s = s.replace('def ghost(g, q, m, p=0, nspreads=3):',
              'def ghost(g, q, m, p=0, spreads=None):')
s = s.replace("""    spr = []
    for s in range(nspreads):
        sp = A.find_spread(g, seed=s)
        if sp is None:
            spr.append(None)
        else:
            spr.append(sum(js[li] for li in sp))""",
              """    spr = []
    for sp in (spreads or []):
        if sp is None:
            spr.append(None)
        else:
            spr.append(sum(js[li] for li in sp))""")
s = s.replace("""ghost_res = []
for q in (2, 3, 5, 7):
    for m in range(0, q + 2):
        ghost_res.append(ghost(geoms[q], q, m))""",
              """SPR = {}
for q in (2, 3, 5, 7):
    SPR[q] = [A.find_spread(geoms[q], seed=s) for s in range(2)]
    print('spreads', q, [None if x is None else len(x) for x in SPR[q]], flush=True)
SPR_ok = {}
for q in (2, 3, 5, 7):
    ok = True
    for sp in SPR[q]:
        if sp is None:
            ok = False
            continue
        pts = [p for li in sp for p in geoms[q].lines[li]]
        ok = (ok and len(pts) == geoms[q].np_ and len(set(pts)) == len(pts)
              and len(sp) == q * q + 1)
    SPR_ok[q] = ok
R['spreads_are_partitions'] = SPR_ok
ghost_res = []
for q in (2, 3, 5, 7):
    for m in range(0, q + 2):
        ghost_res.append(ghost(geoms[q], q, m, spreads=SPR[q]))""")
s = s.replace("g5 = ghost(geoms[5], 5, 2)\n", "g5 = ghost(geoms[5], 5, 2, spreads=SPR[5])\n")
open(p, 'w').write(s)
print('a1516 patched:', 'SPR = {}' in s, 'spreads=SPR[5]' in s)

# ---------------- a1517: matching + components
p = 'a1517.py'
s = open(p).read()
i = s.index('def matching_size')
j = s.index('def double_pencil')
s = s[:i] + '''def matching_size(adjL, Wv):
    """Kuhn augmenting path; adjL entries use Wv labels."""
    pos = {p: i for i, p in enumerate(Wv)}
    adj = [[pos[x] for x in a] for a in adjL]
    mR = [-1] * len(Wv)

    def try_k(v, seen):
        for u in adj[v]:
            if seen[u]:
                continue
            seen[u] = True
            if mR[u] == -1 or try_k(mR[u], seen):
                mR[u] = v
                return True
        return False

    size = 0
    for v in range(len(adj)):
        if try_k(v, [False] * len(Wv)):
            size += 1
    return size


''' + s[j:]
i = s.index('    degs = sorted(set(len(adj[p]) for p in U))')
j = s.index('    msz = matching_size')
s = s[:i] + '''    degs = sorted(set(len(adj[p]) for p in U))
    other = {}
    for p in U:
        for r in adj[p]:
            other.setdefault(r, []).append(p)
    seenL, seenR = set(), set()
    comps = []
    for p0 in U:
        if p0 in seenL:
            continue
        cu, cw = [], []
        stack = [('L', p0)]
        seenL.add(p0)
        while stack:
            side, v = stack.pop()
            if side == 'L':
                cu.append(v)
                for r in adj[v]:
                    if r not in seenR:
                        seenR.add(r)
                        stack.append(('R', r))
            else:
                cw.append(v)
                for r in other.get(v, []):
                    if r not in seenL:
                        seenL.add(r)
                        stack.append(('L', r))
        comps.append((len(cu), len(cw), sum(len(adj[p]) for p in cu)))
    complete = all(e == a * b for a, b, e in comps)
''' + s[j:]
open(p, 'w').write(s)
print('a1517 patched:', 'complete = all(' in s)
