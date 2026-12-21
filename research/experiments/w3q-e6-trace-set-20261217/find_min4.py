import os, sys, random, itertools
SIB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'w3q-arithmetic-defect-20261217')
sys.path.insert(0, SIB)
import fields, cubic
gf = fields.gf
F = gf(4)
mons = [e for e in itertools.product(range(4), repeat=4) if sum(e) == 3]
print('monomials', len(mons))
rng = random.Random(131)
hits = []
tried = 0
for trial in range(4000):
    cs = [rng.randrange(4) for _ in mons]
    if not any(cs):
        continue
    tried += 1
    coeffs = {e: F.mul(F.one, c) for e, c in zip(mons, cs) if c}
    n = cubic.count_points(F, coeffs)
    if n <= 9:
        sm = cubic.is_smooth(F, coeffs, extensions=2)
        print('trial', trial, 'n=', n, 'smooth=', sm, 'coeffs=', cs)
        if sm and n == 9:
            hits.append(cs)
            break
print('tried', tried, 'hits', len(hits))
if hits:
    print('COEFFS', hits[0])
