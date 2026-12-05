import json, collections, sys
# analyze_mu6_levels.py <m> <sigma> [jsonl] — structural analysis of a q=6
# level census (profiles, deficiency structure incl. two-deficient-row mix,
# D2 orbits / stabilizers).  Extends the published analyze_mu6p1.py to any
# (m, sigma) and adds the two-deficient-row position-type breakdown.
m = int(sys.argv[1]); s = int(sys.argv[2])
fn = sys.argv[3] if len(sys.argv) > 3 else f'output/census_m{m}_s{s}.jsonl'
rows_list = []
for line in open(fn):
    w = json.loads(line)
    assert w['m'] == m and w['size'] == s and w['q'] == 6
    rows_list.append((tuple(tuple(r) for r in w['rows']), tuple(w['profile'])))
print(f"m={m} sigma={s}: census solutions = {len(rows_list)}  (dedup {len(set(r for r,_ in rows_list))})")
cnt = collections.Counter(','.join(map(str, p)) for _, p in rows_list)
print("profile distribution:", dict(sorted(cnt.items())))
dd = collections.Counter(); outer1 = inner1 = 0; two_def = 0
mix = collections.Counter()
for rows, p in rows_list:
    d = tuple((i, p[i]) for i in range(4) if p[i] < 5)
    dd[(tuple(sorted(x[1] for x in d)), len(d))] += 1
    if len(d) == 1:
        if d[0][0] in (0, 3): outer1 += 1
        else: inner1 += 1
    else:
        two_def += 1
        mix[(tuple(sorted(('O' if i in (0, 3) else 'I') for i, _ in d)),
             tuple(sorted(p[i] for i, _ in d)))] += 1
print("deficiency multiset->count:", dict(sorted(dd.items())))
print(f"single-deficient: outer {outer1}, inner {inner1}; two-deficient-row configs: {two_def}")
if two_def:
    print("two-deficient-row (position-type, sizes)->count:", dict(sorted(mix.items())))

def orbit(m, rows):
    S = set((x, y) for y, r in enumerate(rows) for x in r)
    def norm(T): return tuple(tuple(sorted(x for (x, y) in T if y == yy)) for yy in range(4))
    return {norm(S), norm(set((m-1-x, y) for (x, y) in S)),
            norm(set((x, 3-y) for (x, y) in S)),
            norm(set((m-1-x, 3-y) for (x, y) in S))}

sols = set(r for r, _ in rows_list)
orbs = collections.Counter(); seen = set(); sym2 = 0
for r in sols:
    if r in seen: continue
    o = orbit(m, r); seen |= o; orbs[len(o)] += 1
    if len(o) == 2: sym2 += 1
print(f"D2 orbits: {dict(orbs)} total {len(sols)} size2-orbits {sym2}")
