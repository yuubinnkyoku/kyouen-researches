import json, collections, sys
# q=6 mu+1 census structural analysis (m=10 s17, m=11 s18)
cens = {}
for m, s in [(10,17),(11,18)]:
    rows_list = []
    for line in open(f'output/census_m{m}_s{s}.jsonl'):
        w = json.loads(line)
        assert w['m'] == m and w['size'] == s and w['q'] == 6
        rows_list.append((tuple(tuple(r) for r in w['rows']), w['profile']))
    cens[m] = rows_list
    print(f"m={m}: mu+1 census solutions = {len(rows_list)}  (dedup {len(set(r for r,_ in rows_list))})")

print("\nprofile distribution:")
for m in sorted(cens):
    cnt = collections.Counter(','.join(map(str, p)) for _, p in cens[m])
    print(f"  m={m}: {dict(sorted(cnt.items()))}")

print("\ndeficiency structure (rows with <5 stones):")
for m in sorted(cens):
    dd = collections.Counter()
    outer_def = inner_def = 0
    for rows, p in cens[m]:
        d = tuple((i, p[i]) for i in range(4) if p[i] < 5)
        dd[(tuple(sorted(x[1] for x in d)), len(d))] += 1
        if any(i in (0,3) for i,_ in d): outer_def += 1
        if any(i in (1,2) for i,_ in d): inner_def += 1
    print(f"  m={m}: deficiency multiset->count: {dict(sorted(dd.items()))}")
    print(f"  m={m}: configs with an outer-row deficiency: {outer_def}, inner-row deficiency: {inner_def}")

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
    orbs = collections.Counter(); seen = set()
    for r in sols:
        if r in seen: continue
        o = orbit(m, r); seen |= o; orbs[len(o)] += 1
    print(f"  m={m}: orbits {dict(orbs)} (total {len(sols)}, sum {sum(k*v for k,v in orbs.items())})")

print("\nself-symmetry (stabilizer) detail:")
for m in sorted(cens):
    sols = set(r for r, _ in cens[m])
    sym_cnt = collections.Counter()
    for r in sols:
        o = orbit(m, r)
        sym_cnt[sum(1 for t in o if t == r)] += 1
    print(f"  m={m}: stabilizer sizes {dict(sorted(sym_cnt.items()))}")
