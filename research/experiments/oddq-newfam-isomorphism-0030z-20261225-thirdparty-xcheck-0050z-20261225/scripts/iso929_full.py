#!/usr/bin/env python3
"""Part B: recover phi: R_K (from K_atom 929) -> R_class (cyclic [31,10]).
1) block-shift labels psi from pair-intersection pattern (P vs f).
2) point map phi pointwise. 3) verify phi(Rcode) == Rd93.
4) full 93-labeling: K_atom(929) == class93 word-by-word (6 row bijections)."""
import json
from collections import Counter
from itertools import permutations

# ---------- regenerate class93 machinery ----------
def cosets(n):
    seen, cs = set(), []
    for i in range(n):
        if i in seen: continue
        c, x = [], i
        while x not in c:
            c.append(x); x = (x * 2) % n
        c = tuple(sorted(set(c)))
        cs.append(c); seen.update(c)
    return cs

GF_POLY = {10: 0b10000001001}
def make_gf(L):
    poly = GF_POLY[L]; pdeg = poly.bit_length() - 1
    def mul(x, y):
        r = 0
        while y:
            if y & 1: r ^= x
            x <<= 1; y >>= 1
        while r.bit_length() > pdeg:
            sh = r.bit_length() - 1 - pdeg
            r ^= poly << sh
        return r
    def gpow(e):
        r, b = 1, 2
        while e:
            if e & 1: r = mul(r, b)
            b = mul(b, b); e >>= 1
        return r
    return mul, gpow
def gen_from_cosets(used, n, L, mul, gpow):
    order = (1 << L) - 1; step = order // n
    g = [1]
    for c in used:
        coeffs = [1]
        for r in c:
            ar = gpow(step * r % order)
            newc = [0] * (len(coeffs) + 1)
            for dd, cc in enumerate(coeffs):
                newc[dd + 1] ^= cc
                newc[dd] ^= mul(cc, ar)
            coeffs = newc
        mp = [1 if x else 0 for x in coeffs]
        ng = [0] * (len(g) + len(mp) - 1)
        for d1, c1 in enumerate(g):
            if c1:
                for d2, c2 in enumerate(mp):
                    if c2: ng[d1 + d2] ^= c1 * c2
        g = ng
    return g
def cyclic_words(g, n):
    k = n - (len(g) - 1)
    words = []
    for a in range(1 << k):
        res = [0] * n
        for i in range(k):
            if (a >> i) & 1:
                for d, c in enumerate(g):
                    if c: res[(i + d) % n] ^= 1
        w = 0
        for pos, c in enumerate(res):
            if c: w |= 1 << pos
        words.append(w)
    return words

n, p = 93, 31
L = 1
while pow(2, L, n) != 1: L += 1
mul, gpow = make_gf(L)
cs = cosets(n)
reps = [0, 1, 5, 7, 9, 11, 15, 17, 21, 23, 33]
used = [next(c for c in cs if c[0] == r) for r in reps]
g = gen_from_cosets(used, n, L, mul, gpow)
Cwords = set(cyclic_words(g, n))
Rd = set()
for w in Cwords:
    R = [[0]*p for _ in range(3)]
    for t in range(n):
        if (w >> t) & 1: R[t % 3][t % p] = 1
    if R[0] == R[1] == R[2]:
        d = 0
        for b in range(p):
            if R[0][b]: d |= 1 << b
        Rd.add(d)

# ---------- regenerate R_K from K_atom(929) ----------
katom = json.load(open('/home/user/work/katom_newfam.json'))['929']
dim, m, GK = katom['dim'], katom['m'], katom['G']
Kwords = set()
for a in range(1 << dim):
    w = 0
    for i in range(dim):
        if (a >> i) & 1: w ^= GK[i]
    Kwords.add(w)
W = {}
for w in Kwords:
    W.setdefault(bin(w).count('1'), []).append(w)
rows = [[i for i in range(m) if not (w >> i) & 1] for w in W[62]]
row_of = {x: ri for ri, r in enumerate(rows) for x in r}
W30 = W[30]
sig = {x: tuple((w >> x) & 1 for w in W30) for x in range(m)}
bysig = {}
for x in range(m):
    bysig.setdefault(sig[x], []).append(x)
col_atoms = [sorted(bysig[s], key=lambda x: row_of[x]) for s in bysig]
col_of = {}
for ci, atoms in enumerate(col_atoms):
    for x in atoms: col_of[x] = ci
Rcode = set()
for w in Kwords:
    pats = set()
    for atoms in col_atoms:
        pp = 0
        for ri, x in enumerate(atoms):
            if (w >> x) & 1: pp |= 1 << ri
        pats.add(pp)
    assert len(pats) <= 2
    pats = list(pats)
    if len(pats) == 1:
        a = pats[0]
        if bin(a).count('1') % 2 == 1: a ^= 7
    else:
        a = pats[0] if bin(pats[0]).count('1') % 2 == 0 else pats[1]
    dd = 0
    for ci, atoms in enumerate(col_atoms):
        pp = 0
        for ri, x in enumerate(atoms):
            if (w >> x) & 1: pp |= 1 << ri
        if pp != a: dd |= 1 << ci
    Rcode.add(dd)
print('|R_K| =', len(Rcode), 'dim check:', len(Rcode) == 1024)

# ---------- matching ----------
RK10 = [d for d in Rcode if bin(d).count('1') == 10]
RC10 = [d for d in Rd if bin(d).count('1') == 10]
print('weight-10 blocks: R_K', len(RK10), 'R_class', len(RC10))

# class side: base D with 0 in support; f(g) = |D & (D+g)|
D = RC10[0]
shift = min(b for b in range(p) if (D >> b) & 1)
D = ((D >> shift) | (D << (p - shift))) & ((1 << p) - 1)
assert D & 1
Dsupp = [b for b in range(p) if (D >> b) & 1]
def shift_mask(d, g):
    return ((d << g) | (d >> (p - g))) & ((1 << p) - 1)
f = [bin(D & shift_mask(D, gg)).count('1') for gg in range(p)]

# R_K side: blocks, pair intersections
blocks = RK10  # masks over 31 sig-cols
P = [[bin(blocks[i] & blocks[j]).count('1') for j in range(len(blocks))] for i in range(len(blocks))]
# multiset sanity check
msK = Counter(P[i][j] for i in range(len(blocks)) for j in range(i + 1, len(blocks)) if i != j)
msC = Counter(f[gg] for gg in range(1, p))
print('pair-intersection multiset R_K:', dict(sorted(msK.items())))
print('shift-difference multiset f:', dict(sorted(msC.items())))
print('multisets equal:', msK == msC)

# recover psi: block -> shift label, psi(B_0) = 0
# constraint: P[i][j] = f(psi_i - psi_j)
NB = len(blocks)
sols = []
def dfs_psi(psi, idx):
    if len(sols) >= 4: return
    if idx == NB:
        sols.append(list(psi)); return
    for c in range(p):
        if c in psi: continue
        ok = True
        for j, pj in enumerate(psi):
            if f[(c - pj) % p] != P[idx][j] or f[(pj - c) % p] != P[j][idx]:
                ok = False; break
        if ok:
            psi.append(c)
            dfs_psi(psi, idx + 1)
            psi.pop()
dfs_psi([0], 1)
print('psi solutions found (capped at 4):', len(sols))

def solve_phi(psi):
    """given block shift labels, solve point map phi pointwise."""
    Dplus = [set((b + gg) % p for b in Dsupp) for gg in range(p)]  # D+gg as sets
    phi = {}
    for ci in range(p):
        cand = set(range(p))
        for bi in range(NB):
            Bs = set(b for b in range(p) if (blocks[bi] >> b) & 1)
            if ci in Bs:
                cand &= Dplus[psi[bi]]
            else:
                cand -= Dplus[psi[bi]]
        if len(cand) != 1:
            return None, len(cand)
        phi[ci] = cand.pop()
    return phi, 1

good = None
for si, psi in enumerate(sols):
    phi, stat = solve_phi(psi)
    print(f'psi[{si}]: point map {"OK" if phi else "FAIL(" + str(stat) + ")"}')
    if phi:
        # verify phi(Rcode) == Rd
        mapped = set()
        for d in Rcode:
            nd = 0
            for ci in range(p):
                if (d >> ci) & 1: nd |= 1 << phi[ci]
            mapped.add(nd)
        print(f'psi[{si}]: phi(R_K) == R_class:', mapped == Rd)
        if mapped == Rd:
            good = (psi, phi)
            break
if good is None:
    print('NO ISO FOUND — R_K not isomorphic to R_class?')
    import sys; sys.exit(1)

psi, phi = good
print('phi (sig-col -> Z_31):', [phi[ci] for ci in range(p)])

# ---------- full 93 labeling ----------
inv3 = 21  # 3*21 = 63 = 1 mod 31
def crt93(a, b):
    return (a + 3 * ((b - a) * inv3 % p)) % n

found = []
for perm in permutations(range(3)):
    # perm[r] = residue assigned to K_atom row r
    lab = {}
    for x in range(m):
        lab[x] = crt93(perm[row_of[x]], phi[col_of[x]])
    if len(set(lab.values())) != m: continue
    relabeled = set()
    for w in Kwords:
        nw = 0
        for x in range(m):
            if (w >> x) & 1: nw |= 1 << lab[x]
        relabeled.add(nw)
    eq = relabeled == Cwords
    print('row bijection', perm, ': K_atom(929) == class93 word-by-word:', eq)
    if eq: found.append((perm, lab))

print('SUCCESS' if found else 'FAILED full 93 verification')
if found:
    perm, lab = found[0]
    json.dump({'phi': [phi[ci] for ci in range(p)], 'psi': psi,
               'row_bijection': list(perm), 'label93': [lab[x] for x in range(m)],
               'D_base': sorted(Dsupp), 'f': f,
               'pair_multiset_equal': msK == msC},
              open('/home/user/work/iso929_full.json', 'w'), indent=1)
    print('label93:', [lab[x] for x in range(m)])
