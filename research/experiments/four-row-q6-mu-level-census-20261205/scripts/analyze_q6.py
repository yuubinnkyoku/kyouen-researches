import json, collections
# census solutions per m
cens = {}
for m, s in [(6,12),(7,13),(8,14),(9,16),(10,16),(11,17),(12,17),(13,18),(14,19),(15,19)]:
    rows_list = []
    for line in open(f'out/census_m{m}_s{s}.jsonl'):
        w = json.loads(line)
        assert w['m'] == m and w['size'] == s and w['q'] == 6
        rows_list.append((tuple(tuple(r) for r in w['rows']), w['profile']))
    cens[m] = rows_list
    print(f"m={m}: census solutions = {len(rows_list)}")

# profile distribution
print("\nprofile distribution:")
for m in sorted(cens):
    cnt = collections.Counter(','.join(map(str, p)) for _, p in cens[m])
    print(f"  m={m}: {dict(sorted(cnt.items()))}")

# D2 orbit analysis: group = {id, V (x->m-1-x), H (y->3-y), R=VH}
def orbit(m, rows):
    S = set((x, y) for y, r in enumerate(rows) for x in r)
    def norm(T):
        return tuple(tuple(sorted(x for (x, y) in T if y == yy)) for yy in range(4))
    V = set((m-1-x, y) for (x, y) in S)
    H = set((x, 3-y) for (x, y) in S)
    R = set((m-1-x, 3-y) for (x, y) in S)
    return {norm(S), norm(V), norm(H), norm(R)}

print("\nD2 orbit structure:")
for m in sorted(cens):
    sols = set(r for r, _ in cens[m])
    orbs = collections.Counter()
    seen = set()
    fixed = 0
    for r in sols:
        if r in seen: continue
        o = orbit(m, r)
        seen |= o
        orbs[len(o)] += 1
        # count self-symmetries of r
        st = sum(1 for t in o if t == r)
    # orbits of size k with how many self-symmetric members
    print(f"  m={m}: orbits {dict(orbs)} (total solutions {len(sols)}, sum {sum(k*v for k,v in orbs.items())})")

# self-symmetry detail for m=10..15
print("\nself-symmetry detail (m=10..15):")
for m in range(10, 16):
    sols = set(r for r, _ in cens[m])
    sym_cnt = collections.Counter()
    for r in sols:
        S = set((x, y) for y, row in enumerate(r) for x in row)
        V = set((m-1-x, y) for (x, y) in S)
        H = set((x, 3-y) for (x, y) in S)
        R = set((m-1-x, 3-y) for (x, y) in S)
        def norm(T): return tuple(tuple(sorted(x for (x, y) in T if y == yy)) for yy in range(4))
        n = sum(1 for T in (S, V, H, R) if norm(T) == r)
        sym_cnt[n] += 1
    print(f"  m={m}: stabilizer sizes {dict(sorted(sym_cnt.items()))}")

# published witness subset check
print("\npub witness subset check:")
tot = 0
for f, m, s in [('m6',6,12),('m7',7,13),('m8',8,14),('m9',9,16),('m10_15',None,None)]:
    pubs = []
    for line in open(f'pub_wit_{f}.jsonl'):
        w = json.loads(line)
        pubs.append((w['m'], tuple(tuple(r) for r in w['rows'])))
    bym = collections.defaultdict(set)
    for mm, r in pubs: bym[mm].add(r)
    for mm in sorted(bym):
        ss = {6:12,7:13,8:14,9:16,10:16,11:17,12:17,13:18,14:19,15:19}[mm]
        cs = set(r for r, _ in cens[mm])
        inter = bym[mm] & cs
        print(f"  m={mm}: pub={len(bym[mm])}, in census={len(inter)}")
        tot += len(bym[mm])
print(f"  total pub checked: {tot}")
