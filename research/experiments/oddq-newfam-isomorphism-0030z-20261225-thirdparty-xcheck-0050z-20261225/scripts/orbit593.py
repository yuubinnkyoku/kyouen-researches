#!/usr/bin/env python3
"""Real run: q=593. Anchored orbit search for a 33-cycle in Aut(K_atom(593)),
anchored on class {C0,C1,C3} (defining set {0} U C1 U C3, n=33)."""
import json, time
exec(open('orbit_anchor.py').read().split('# ============ sanity')[0])

n = 33
L = 1
while pow(2, L, n) != 1: L += 1
mul, gpow = make_gf(L)
cs = cosets(n)
reps = [0, 1, 3]
used = [next(c for c in cs if c[0] == r) for r in reps]
g = gen_from_cosets(used, n, L, mul, gpow)
print('class33 generator degree:', len(g) - 1, '-> dim', n - len(g) + 1)
C33 = set(cyclic_words(g, n))
WC = Counter(bin(w).count('1') for w in C33)
katom = json.load(open('/home/user/work/katom_newfam.json'))['593']
dim, m, GK = katom['dim'], katom['m'], katom['G']
K593 = set()
for a in range(1 << dim):
    w = 0
    for i in range(dim):
        if (a >> i) & 1: w ^= GK[i]
    K593.add(w)
WK = Counter(bin(w).count('1') for w in K593)
print('class W == K_atom(593) W:', dict(sorted(WC.items())) == dict(sorted(WK.items())))

t0 = time.time()
found = None
for v0 in range(m):
    sols = anchored_search(K593, C33, n, v0=v0, max_solutions=1)
    if sols:
        ok = verify_full(K593, C33, sols[0], n)
        print(f'v0={v0}: orbit found, full word-by-word verify: {ok}')
        if ok:
            found = sols[0]
            break
    else:
        print(f'v0={v0}: no orbit', flush=True)
    if time.time() - t0 > 200:
        print('time budget hit at v0=', v0); break
print('time %.1fs' % (time.time() - t0))
if found:
    json.dump({'orbit': found}, open('/home/user/work/iso593_orbit.json', 'w'))
    print('orbit:', found)
    print('RESULT: K_atom(593) == class {C0,C1,C3} constructively (word-by-word)')
else:
    print('RESULT: no 33-cycle found — K_atom(593) likely NOT isomorphic to the class')
