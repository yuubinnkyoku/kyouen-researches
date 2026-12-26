"""Setup: geometry, a24 trade, nearest seeds, repaired C0s. Read-only on tracked files.
Writes derived JSON into scratch/a24-ext2-round8/.
"""
import sys, json, gzip, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'research/experiments/w37-3ovoid-plane-20261205'))
import wplane

t0 = time.time()
W = wplane.build(7)
lines = [list(L) for L in W['iso_lines']]
n = W['n']
assert n == 400 and len(lines) == 400
# incidence: point -> list of line indices, line -> points
ptr = W['lines_through']
print('built geometry', time.time()-t0)

tr = json.load(open(os.path.join(ROOT, 'research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json')))
A = tr['A']; R = tr['R']
assert len(A) == 24 and len(R) == 24 and not (set(A) & set(R))

def loads(C):
    L = [0]*n
    for li in C:
        for p in lines[li]:
            L[p] += 1
    return L

def hist(L):
    h = {}
    for x in L:
        h[x] = h.get(x, 0) + 1
    return h

def verify_trade():
    LA = loads(A); LR = loads(R)
    assert LA == LR, 'incidence mismatch'
    h = hist(LA)
    assert h.get(0,0) == 208 and h.get(1,0) == 192 and len(h) == 2, h
    for side in (A, R):
        pts = []
        for li in side:
            pts += lines[li]
        assert len(pts) == len(set(pts)) == 192
    print('trade verified: partial spreads, equal incidence {0:208,1:192}')
    return LA

LA = verify_trade()

# load covers
base = os.path.join(ROOT, 'research/experiments/w37-invariant-m4-census-20261226/output')
def load_covers(fn):
    cov = []
    with gzip.open(os.path.join(base, fn), 'rt') as f:
        header = next(f)
        for ln in f:
            ln = ln.strip()
            if not ln:
                continue
            parts = ln.split('\t')
            idx = int(parts[0])
            m = int(parts[1], 16)
            bits = [i for i in range(400) if (m >> i) & 1]
            assert len(bits) == 200, (idx, len(bits))
            assert idx == len(cov), (idx, len(cov))
            cov.append(bits)
    return cov

p5 = load_covers('p5_02_c_covers.tsv.gz')
p3 = load_covers('p3_01_c_covers.tsv.gz')
print('loaded covers', len(p5), len(p3), 'lens', set(len(c) for c in p5), set(len(c) for c in p3))

def check_cover(C):
    C = sorted(set(C))
    if len(C) != 200:
        return False, ('len', len(C))
    h = hist(loads(C))
    if h.get(4,0) != 400 or len(h) != 1:
        return False, ('hist', h)
    return True, None

# identify target seeds by closest counts
def scores(C, target, forbid):
    s = set(C)
    return len(s & set(target)), len(s & set(forbid))

targets = {}
for name, arr in [('p5', p5), ('p3', p3)]:
    best = {}
    for orientation, target, forbid in [('O1_Rtarget', R, A), ('O2_Atarget', A, R)]:
        rows = []
        for idx, C in enumerate(arr):
            ok, _ = check_cover(C)
            assert ok
            ht, hf = scores(C, target, forbid)
            rows.append((ht, -hf, idx))
        rows.sort(reverse=True)
        best[orientation] = rows[:8]
        print(name, orientation, 'top:', [(ht, -nhf, idx) for ht, nhf, idx in rows[:8]])
    targets[name] = best

# choose the root-reported nearest seeds:
# O1 R-target: p5 idx116 (have20 bad3); O2 A-target: p3_01 idx2024 (have21 bad3)
seedR = sorted(p5[116])
seedA = sorted(p3[2024])
for name, seed, target, forbid in [('Rtarget_p5_116', seedR, R, A), ('Atarget_p3_2024', seedA, A, R)]:
    ok, _ = check_cover(seed)
    ht, hf_neg = scores(seed, target, forbid)
    print(name, 'valid seed', ok, 'haveTarget', ht, 'missingTarget', sorted(set(target)-set(seed)),
          'badForbid', sorted(set(seed)&set(forbid)), 'hf', -hf_neg)

# repaired C0s
C0_R = sorted((set(seedR) - set(A)) | (set(R) - set(seedR)))
C0_A = sorted((set(seedA) - set(R)) | (set(A) - set(seedA)))
for name, C0, target, forbid in [('C0_R', C0_R, R, A), ('C0_A', C0_A, A, R)]:
    L = loads(C0)
    print(name, 'len', len(C0), 'hist', hist(L), 'defectE', sum((x-4)**2 for x in L),
          'forced target missing', len(set(target)-set(C0)), 'forbid present', len(set(forbid)&set(C0)))
    # defects
    lo = [p for p in range(n) if L[p] < 4]
    hi = [p for p in range(n) if L[p] > 4]
    print('  low', len(lo), 'high', len(hi))

out = {
    'A': A, 'R': R, 'LA': LA,
    'seedR_p5_116': seedR, 'seedA_p3_2024': seedA,
    'C0_R': C0_R, 'C0_A': C0_A,
    'top_p5_R': [[int(a), int(-b), int(i)] for a,b,i in targets['p5']['O1_Rtarget']],
    'top_p3_A': [[int(a), int(-b), int(i)] for a,b,i in targets['p3']['O2_Atarget']],
}
json.dump(out, open(os.path.join(HERE, 'setup_data.json'), 'w'))
print('wrote setup_data.json in', round(time.time()-t0,2), 's')
