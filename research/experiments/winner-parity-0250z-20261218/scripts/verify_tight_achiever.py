#!/usr/bin/env python3
"""verify_tight_achiever.py — Theorem H (halving fiber) + Proposition T checks.

Reads (relative to this kit):
  data/first-table-q0-1-80.json   (first(q0) values, K2554/K2557)
  outputs/winner-parity.json      (per-family scan, scan_winner_parity.js)
  data/image-lb-even-battery.json (byte copy of the 0240z kit output; lb.tightList)

Checks:
  (a) Proposition T census equality: for each even q0, the number of tight
      v2=1 sources (image achieves first(q0)) equals the number of odd-M
      first-achiever classes with M' <= 5e5, and the M'/2 sets match exactly.
  (b) q0 in {28,30,32}: odd achievers exist only at M' > 5e5 (explains the
      absence of tight cases there within the M <= 1e6 census).
  (c) Achiever-fiber singleton: for every odd first-achiever class
      (M',q0,rho"), the fiber partner class (M',q0,rho"+(q0/2,q0/2)) either
      has no reps or does not achieve first(q0).
  (d) Theorem H spot verification (converse direction, odd -> preimage):
      for every achiever class plus a deterministic sample of odd classes
      at even q0 (including classes whose fiber partner has reps):
      S(C) = (2M',q0,(1-i)rho") has reps, |S(C)| = |C| + |C_partner|
      (fiber rep identity), image part 1 = C and part 2 = C_partner
      point-set equal (when the partner has reps), and S(C) is primitive.

All computations are exact integer arithmetic; ncut5 uses C(|pts|,5) brute
force (classes here have modest rep counts).
"""
import json, math, os, sys
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)

def load(p):
    with open(os.path.join(KIT, p)) as f:
        return json.load(f)

def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a

def gcd3(a, b, c):
    return gcd(gcd(a, b), c)

def reps(M):
    out = []
    r = math.isqrt(M)
    for x in range(r + 1):
        y2 = M - x * x
        y = math.isqrt(y2)
        if y * y != y2:
            continue
        if x == 0:
            out += [(0, y), (0, -y)]
        elif y == 0:
            out += [(x, 0), (-x, 0)]
        else:
            out += [(x, y), (x, -y), (-x, y), (-x, -y)]
    return out

def classes_of(M, q):
    """primitive residue classes of M at modulus q: {rho: [(x,y),...]}."""
    seen = {}
    for x, y in reps(M):
        seen.setdefault((x % q, y % q), []).append((x, y))
    return {rho: rr for rho, rr in seen.items() if gcd3(rho[0], rho[1], q) == 1}

def shifted(rr, q, rho):
    w0 = ((q - rho[0]) % q, (q - rho[1]) % q)
    return [((x + w0[0]) // q, (y + w0[1]) // q) for x, y in rr]

def span(pts):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return max(max(xs) - min(xs), max(ys) - min(ys))

def ncut5(pts):
    best = None
    for sub in combinations(pts, 5):
        s = span(sub) + 1
        if best is None or s < best:
            best = s
    return best

first = {r['q0']: r['first'] for r in load('data/first-table-q0-1-80.json')['rows']}
wp = load('outputs/winner-parity.json')
ilb = load('data/image-lb-even-battery.json')
tight = ilb['lb']['tightList']

# ---------- (a) Proposition T census equality ----------
tightQ = sorted(set(t['q'] for t in tight))
res_a = []
ok_a = True
for q in tightQ:
    f = first[q]
    cnt = 0; ms = set()
    for M in range(5, 500001, 2):
        if M % 4 == 3:
            continue
        for rho, rr in classes_of(M, q).items():
            pts = shifted(rr, q, rho)
            if len(pts) < 5:
                continue
            if ncut5(pts) == f:
                cnt += 1; ms.add(M)
    tc = sum(1 for t in tight if t['q'] == q)
    tm = sorted(set(t['M'] // 2 for t in tight if t['q'] == q))
    am = sorted(ms)
    match = (tc == cnt and tm == am)
    ok_a &= match
    res_a.append({'q0': q, 'tightClasses': tc, 'oddAchieverClasses': cnt,
                  'tightMhalf': tm, 'achieverM': am, 'match': match})

# ---------- (b) q0 in {28,30,32}: achievers beyond 5e5 ----------
res_b = []
for q in [28, 30, 32]:
    f = first[q]
    ms = set()
    for M in range(5, 1000001, 2):
        if M % 4 == 3:
            continue
        for rho, rr in classes_of(M, q).items():
            pts = shifted(rr, q, rho)
            if len(pts) < 5:
                continue
            if ncut5(pts) == f:
                ms.add(M)
    res_b.append({'q0': q, 'achieverM': sorted(ms),
                  'allBeyond5e5': bool(ms) and all(m > 500000 for m in ms)})

# ---------- Theorem H converse check ----------
def fiber_partner(rho, q):
    return ((rho[0] + q // 2) % q, (rho[1] + q // 2) % q)

def check_H(M, q, rho, f=None):
    """Verify Theorem H for odd class C=(M,q,rho) (M odd, q even >= 4)."""
    rrC = classes_of(M, q).get(rho, [])
    if not rrC:
        return None
    rhot = ((rho[0] + rho[1]) % q, (rho[1] - rho[0]) % q)   # (1-i)rho mod q
    rrS = classes_of(2 * M, q).get(rhot, [])
    rrS = [(x, y) for x, y in rrS if x % 2 == 1 and y % 2 == 1]
    rho2 = fiber_partner(rho, q)
    rrC2 = classes_of(M, q).get(rho2, [])
    nS = len(rrS)
    nFiber = len(rrC) + len(rrC2)
    ptsC = set(shifted(rrC, q, rho))
    ptsC2 = set(shifted(rrC2, q, rho2)) if rrC2 else set()
    # image parts of S: u = (1+i)z for reps z; part key = u mod 2q;
    # image point = (u/2 + w0)/q with w0 = q - (key/2) componentwise.
    parts = {}
    for x, y in rrS:
        ux, uy = x - y, x + y
        key = (ux % (2 * q), uy % (2 * q))
        w0 = ((q - key[0] // 2) % q, (q - key[1] // 2) % q)
        p = ((ux // 2 + w0[0]) // q, (uy // 2 + w0[1]) // q)
        parts.setdefault(key, set()).add(p)
    exp1 = ((2 * rho[0]) % (2 * q), (2 * rho[1]) % (2 * q))
    exp2 = ((exp1[0] + q) % (2 * q), (exp1[1] + q) % (2 * q))
    g1 = parts.get(exp1, set())
    g2 = parts.get(exp2, set())
    return {
        'M': M, 'q0': q, 'rho': list(rho), 'rhoPartner': list(rho2),
        'srcResidue': list(rhot),
        'srcReps': nS, 'fiberReps': nFiber,
        'repIdentity': nS == nFiber,
        'partnerHasReps': bool(rrC2),
        'part1IsC': g1 == ptsC,
        'part2IsPartner': (g2 == ptsC2) if rrC2 else (len(g2) == 0),
        'srcPrimitive': gcd3(rhot[0], rhot[1], q) == 1,
        'achieves': (f is not None and len(ptsC) >= 5 and ncut5(list(ptsC)) == f),
        'partnerAchieves': (f is not None and rrC2 and len(ptsC2) >= 5
                            and ncut5(list(ptsC2)) == f),
    }

# (c)+(d) over all achievers (M' <= 5e5 at tight q0)
res_cd = []
ok_cd = True
n_checked = 0
for entry in res_a:
    q = entry['q0']; f = first[q]
    for M in entry['achieverM']:
        for rho, rr in classes_of(M, q).items():
            pts = shifted(rr, q, rho)
            if len(pts) < 5 or ncut5(pts) != f:
                continue
            h = check_H(M, q, rho, f)
            res_cd.append(h)
            n_checked += 1
            ok_cd &= h['repIdentity'] and h['part1IsC'] and h['part2IsPartner'] \
                and h['srcPrimitive'] and not h['partnerAchieves']

# (d) deterministic sample: per even q0 in 4..64, first 3 classes with >=5
# reps (M <= 2e5) plus the first class whose fiber partner has reps.
sample = []
for q in range(4, 65, 2):
    taken = 0
    partner_case = False
    for M in range(5, 200001, 2):
        if M % 4 == 3:
            continue
        cls = classes_of(M, q)
        for rho in sorted(cls):
            if len(cls[rho]) < 5:
                continue
            if taken < 3:
                sample.append((M, q, rho)); taken += 1
            if not partner_case and len(cls.get(fiber_partner(rho, q), [])) > 0:
                if (M, q, rho) not in sample[-3:]:
                    sample.append((M, q, rho))
                partner_case = True
            if taken >= 3 and partner_case:
                break
        if taken >= 3 and partner_case:
            break
n_sample = 0
n_partner_case = 0
ok_sample = True
for M, q, rho in sample:
    h = check_H(M, q, rho)
    if h is None:
        continue
    n_sample += 1
    if h['partnerHasReps']:
        n_partner_case += 1
    ok_sample &= h['repIdentity'] and h['part1IsC'] and h['part2IsPartner'] \
        and h['srcPrimitive']

out = {
    'propositionT': {
        'perQ': res_a,
        'allMatch': ok_a,
        'totalTight': sum(r['tightClasses'] for r in res_a),
        'totalAchievers': sum(r['oddAchieverClasses'] for r in res_a),
    },
    'beyond5e5': res_b,
    'achieverFiberSingleton': {
        'nAchieverClasses': n_checked,
        'allSingletonFibers': ok_cd,
        'note': 'partner class either has no reps or does not achieve first(q0)',
    },
    'theoremH_converse_sample': {
        'nSample': n_sample,
        'nWithPartnerReps': n_partner_case,
        'allPass': ok_sample,
        'checks': 'reps exist; |S(C)|=|C|+|C_partner|; image part1=C, part2=partner (point-set); S primitive',
    },
}
print(json.dumps({
    'propositionT_allMatch': ok_a,
    'totalTight': out['propositionT']['totalTight'],
    'totalAchievers': out['propositionT']['totalAchievers'],
    'beyond5e5': [(r['q0'], r['achieverM'], r['allBeyond5e5']) for r in res_b],
    'achieverFiberSingleton_allSingleton': ok_cd,
    'nAchieverClassesChecked': n_checked,
    'theoremH_sample_allPass': ok_sample,
    'nSampleChecked': n_sample,
    'nSampleWithPartnerReps': n_partner_case,
}, ensure_ascii=False, indent=1))
with open(os.path.join(KIT, 'outputs', 'tight-achiever-check.json'), 'w') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
sys.exit(0 if (ok_a and ok_cd and ok_sample) else 1)
