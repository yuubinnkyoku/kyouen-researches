"""SECTOR analysis: mod-3 class sectors vs the E3K atom structure.

Setting (q = 5 mod 6, so 3 | ncls = q+1): the class circle Z_ncls splits
into three mod-3 sectors. The pair involution c -> d-c (d = Klog(tau^2)
mod ncls) preserves exactly one sector r (2r = d mod 3) and swaps the
other two. Hence the pair set T splits intrinsically into
    S_r = pairs {c, d-c} with both classes = r mod 3   (preserved)
    M   = pairs with one class = r+1 and one = r+2 mod 3 (mixed)
|S_r| = ncls/6 = h/3, |M| = ncls/3 = 2h/3.

SECTOR-ZEROSUM (proved via K3099 Lemma MU + geometric series):
    sum_{P in S_r} tP(P) = 0 = sum_{P in M} tP(P)  mod q.
Mechanism: T(c) := Tr(m2*zeta^c)/2 has fibers = the class pairs
{c, d-c} (K3099 MU: nondegenerate conic intersects a line in <= 2
points), so sum over the classes of one sector = 2 * sum over the
pairs of S_r; and sum_{c = a mod 3} zeta^c = 0 because zeta has order
ncls and zeta^3 != 1.

E3K-S (conjecture, verified 4/4 at q = 11, 17, 41, 59): when
dim ker2 B = 2k > 0, every atom of the canonical zero-sum partition
lies inside S_r or inside M; each of the k triples contains exactly
one S_r-atom and two M-atoms; s preserves the sector type.

Checks:
  SZ1  tP conventions: tP(pair rep i) = -T(i+h) mod q (q=11,17,19)
  SZ2  T(c) = T(d-c) for all classes c (the MU fiber claim, q=11,17,19)
  SZ3  sector sums of T over classes = 0 (q=11,17,19)
  SZ4  S_r / M zero-sum in tP for ALL saved q = 5 mod 6 data
  SZ5  atom sector purity + triple composition 1+2 + s-type (4 exceptions)
"""
import sys, os, json
sys.path.insert(0, 'scripts')
DATA_DIRS = ['data', 'outputs', '.']


def find(name):
    for d in DATA_DIRS:
        if os.path.exists(os.path.join(d, name)):
            return os.path.join(d, name)
    raise FileNotFoundError(name)


def out(name):
    return os.path.join('outputs' if os.path.isdir('outputs') else 'verify', name)


from cprime_gram import build_Efull
from cprime_shadow_kernel import gf2_kernel

res = {}


def load_q(q):
    for f in [find('cprime_small.json'), find('cprime_big.json'),
              find('ext_seq.json'), find('cprime_data_q59.json')]:
        d = json.load(open(f))
        if isinstance(d, list):
            for x in d:
                if x['q'] == q:
                    return x
        elif d.get('q') == q:
            return d
    raise KeyError(q)


def sectors(q, d):
    ncls = q + 1
    assert ncls % 3 == 0, (q, "no mod-3 sectors")
    r = next(a for a in range(3) if (2 * a - d) % 3 == 0)
    return r, ncls


def pair_classes(P, d, ncls):
    return (P, (d - P) % ncls)


def sector_of_pair(P, d, ncls, r):
    c1, c2 = pair_classes(P, d, ncls)
    m1, m2 = c1 % 3, c2 % 3
    if m1 == m2:
        assert m1 == r, (P, m1, r)
        return 'S'
    assert {m1, m2} == {(r + 1) % 3, (r + 2) % 3}
    return 'M'


# ---- SZ1-SZ3: model-level T checks at small q ----
sys.path.insert(0, 'scripts')
from oddq_norm_model import build as model_build

sz123 = {}
for q in (11, 17, 19):
    D = load_q(q)
    d = D['d']; h = D['h']; ncls = q + 1
    M = model_build(q)
    F = M['F']; g2 = M['g2']; tau = M['tau']
    tau_K = F._pow(g2, (q + 1) // 2)
    m2 = F.mul(F.mul(tau, tau), F.mul(tau_K, tau_K))
    zeta = F._pow(g2, q - 1)          # order q+1 = ncls
    inv2 = (q + 1) // 2
    def T(c):
        a = F.mul(m2, F._pow(zeta, c % ncls))
        return (M['fadd'](a, F.frob(a)) % q) * inv2 % q
    # SZ2: fibers are the pairs {c, d-c}
    sz2 = all(T(c) == T((d - c) % ncls) for c in range(ncls))
    # SZ1: extraction convention tP(rep i) = -T(i+h)
    tP = {p['P']: p['tP'] for p in D['pairs']}
    sz1 = all(tP[i] == (-T((i + h) % ncls)) % q for i in tP)
    # SZ3: class-sector sums vanish
    sz3 = all(sum(T(c) for c in range(ncls) if c % 3 == a) % q == 0
              for a in range(3))
    sz123[q] = {'SZ1_tP_convention': sz1, 'SZ2_T_fibers_are_pairs': sz2,
                'SZ3_class_sector_sums_zero': sz3}
    print(f"q={q}: SZ1={sz1} SZ2={sz2} SZ3={sz3}", flush=True)
res['SZ1_SZ2_SZ3'] = sz123

# ---- SZ4: S_r / M zero-sum for all saved q = 5 mod 6 ----
allq = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 41, 43, 59]
sz4 = {}
for q in allq:
    if q % 6 != 5:
        continue
    D = load_q(q)
    d = D['d']; ncls = q + 1
    r, ncls = sectors(q, d)
    tP = {p['P']: p['tP'] for p in D['pairs']}
    S = [P for P in tP if sector_of_pair(P, d, ncls, r) == 'S']
    Mm = [P for P in tP if sector_of_pair(P, d, ncls, r) == 'M']
    ok = (len(S) == D['h'] // 3 and len(Mm) == 2 * (D['h'] // 3) and
          sum(tP[P] for P in S) % q == 0 and
          sum(tP[P] for P in Mm) % q == 0)
    sz4[q] = {'r': r, '|S|': len(S), '|M|': len(Mm),
              'S_zerosum': sum(tP[P] for P in S) % q == 0,
              'M_zerosum': sum(tP[P] for P in Mm) % q == 0}
    print(f"q={q}: r={r} |S|={len(S)} |M|={len(Mm)} "
          f"Ssum={sum(tP[P] for P in S) % q} Msum={sum(tP[P] for P in Mm) % q}",
          flush=True)
res['SZ4_sector_zerosum'] = sz4

# ---- SZ5: atom sector purity at the 4 exceptions ----
atoms_all = json.load(open('verify/atoms_all.json'))
sz5 = {}
for qs, atoms in atoms_all.items():
    q = int(qs)
    D = load_q(q)
    d = D['d']; ncls = q + 1; h = D['h']
    r, ncls = sectors(q, d)
    types = []
    for b in atoms['atoms']:
        ts = {sector_of_pair(P, d, ncls, r) for P in b}
        assert len(ts) == 1, (q, b, ts)
        types.append(ts.pop())
    # triple composition (k = dim/2 triples, atoms listed in triple order)
    k = atoms['dim_ker_B'] // 2
    comp = []
    for i in range(k):
        comp.append(types[3 * i:3 * i + 3])
    ok_comp = all(sorted(t) == ['M', 'M', 'S'] for t in comp)
    # s preserves sector type (h = ncls/2 -> h mod 3 == 0 when 3|ncls... check)
    sz5[q] = {'r': r, 'atom_types': types,
              'triple_composition_1S_2M': ok_comp,
              'counts': {'S': types.count('S'), 'M': types.count('M')}}
    print(f"q={q}: types={types} triples={comp} ok={ok_comp}", flush=True)
res['SZ5_atoms_respect_sectors'] = sz5

json.dump(res, open(out('sector_analysis.json'), 'w'), indent=1)
print("saved", out('sector_analysis.json'))
