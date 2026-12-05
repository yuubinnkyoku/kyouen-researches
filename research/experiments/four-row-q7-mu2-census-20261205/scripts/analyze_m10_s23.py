import json, collections
# Structural analysis of the q=7 m=10 Sigma=23 (mu+2) full census.
# Solutions: rows r -> sorted list of occupied columns (0..9), 4 rows, 23 stones.
# Board symmetry group: <c: column mirror x->9-x, r: row mirror 0<->3, 1<->2> = D2 (Klein).
# c and r both preserve safety/maximality (circle catalog is symmetric: local circle C_t
# maps to C_{m-3-t} under c, and outer/inner swap under r).
sols = []
with open('output/census_m10_s23.jsonl') as f:
    for line in f:
        w = json.loads(line)
        sols.append(w['rows'])
print('solutions:', len(sols))

def cmirror(rows, m=10):
    return [sorted(m-1-x for x in r) for r in rows]
def rmirror(rows):
    return [rows[3], rows[2], rows[1], rows[0]]
def canon(rows):
    # minimal over D2 orbit, lexicographic on tuple of tuples
    cands = [rows, cmirror(rows), rmirror(rows), cmirror(rmirror(rows))]
    return min(tuple(tuple(r) for r in c) for c in cands)

# deficient row position
cnt_def = collections.Counter()
cnt_def_inner_outer = collections.Counter()
for rows in sols:
    d = next(i for i,r in enumerate(rows) if len(r)==5)
    cnt_def[d] += 1
    cnt_def_inner_outer['inner' if d in (1,2) else 'outer'] += 1
print('deficient row histogram:', dict(sorted(cnt_def.items())))
print('inner/outer:', dict(cnt_def_inner_outer))

# missing columns per row (each row misses m-6=4 columns)
miss_hist = collections.Counter()
for rows in sols:
    for r in rows:
        miss = tuple(sorted(set(range(10)) - set(r)))
        miss_hist[miss] += 1
print('distinct missing-sets:', len(miss_hist))
top = miss_hist.most_common(12)
for k,v in top: print('  miss', k, ':', v)

# D2 orbits
orbits = collections.Counter(canon(rows) for rows in sols)
sizes = collections.Counter(v for v in orbits.values())
print('D2 orbit count:', len(orbits), 'orbit size histogram:', dict(sorted(sizes.items())))
# orbits split by deficient row
orb_def = collections.Counter()
for k,v in orbits.items():
    d = next(i for i,r in enumerate(k) if len(r)==5)
    orb_def[d]+=1
print('orbits by deficient row:', dict(sorted(orb_def.items())))
# fully symmetric (orbit size 1) examples
sym1 = [k for k,v in orbits.items() if v==1]
print('orbit-size-1 count:', len(sym1))
if sym1:
    print('example:', sym1[0])
