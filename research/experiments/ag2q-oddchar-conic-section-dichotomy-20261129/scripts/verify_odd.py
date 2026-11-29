#!/usr/bin/env python3
"""Independent verifier for the odd-characteristic conic-section / size-q cap
dichotomy experiment (`ag2q-oddchar-conic-section-dichotomy-20261129`, K1422 lane).

Shares NO code with gfodd.js:
- field arithmetic: prime fields via int % q; GF(9)/GF(25) as (a,b) digit tuples with
  hand-written product rules (t^2 = -1 over F_3, t^2 = -2 over F_5) -- a different
  representation and code path from the digit-table engine in gfodd.js;
- PG lines via fresh cross products and per-pair frozensets;
- conics: at q=3,5 by fresh quadratic-form enumeration; at q=7 each published cap is
  given a conic independently by solving the 5-point linear system over F_7;
- exhaustive censuses recomputed from scratch (AG(2,3) all 512 subsets; AG(2,5) all
  C(25,5) subsets + PG(2,5) 6-arc/5-arc Segre checks) and compared to out/*.json;
- every published 7-cap (dfs7_caps.json, 51,744 caps) re-verified: cap / u / complete /
  lies-in-a-conic, joint and totals recomputed;
- every published section witness and sample state re-verified from its point list;
- conic counts checked against the orbit-stabiliser formula |PGL(3,q)|/|PGL(2,q)|.

Usage: python3 verify_odd.py [stage]   stages: s1, s2, s3, all (default all)
Prints PASS/FAIL lines and a final ALL: PASS/FAIL.
"""
import json
import os
import sys
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'out')
results = []


def check(name, cond, detail=''):
    results.append(bool(cond))
    print(('PASS' if cond else 'FAIL'), name, detail)


def load(name):
    with open(os.path.join(OUT, name)) as f:
        return json.load(f)


class Field:
    def __init__(self, q):
        self.q = q
        if q in (3, 5, 7, 11, 13):
            self.kind = 'prime'; self.p = q
        elif q == 9:
            self.kind = 'gfp2'; self.p = 3; self.c = 2   # t^2 = 2 = -1 over F_3
        elif q == 25:
            self.kind = 'gfp2'; self.p = 5; self.c = 3   # t^2 = 3 = -2 over F_5
        else:
            raise ValueError(q)
        if self.kind == 'prime':
            self.elems = list(range(q)); self.zero = 0; self.one = 1
        else:
            self.elems = [(a, b) for a in range(self.p) for b in range(self.p)]
            self.zero = (0, 0); self.one = (1, 0)

    def add(self, a, b):
        if self.kind == 'prime':
            return (a + b) % self.q
        return ((a[0] + b[0]) % self.p, (a[1] + b[1]) % self.p)

    def neg(self, a):
        if self.kind == 'prime':
            return (-a) % self.q
        return ((-a[0]) % self.p, (-a[1]) % self.p)

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def mul(self, a, b):
        if self.kind == 'prime':
            return (a * b) % self.q
        a0, a1 = a; b0, b1 = b
        return ((a0 * b0 + self.c * a1 * b1) % self.p, (a0 * b1 + a1 * b0) % self.p)

    def inv(self, a):
        for b in self.elems:
            if b != self.zero and self.mul(a, b) == self.one:
                return b
        raise ZeroDivisionError(a)

    def div(self, a, b):
        return self.mul(a, self.inv(b))

    def idx(self, a):
        return a if self.kind == 'prime' else a[0] + self.p * a[1]

    def elt(self, i):
        return i if self.kind == 'prime' else (i % self.p, i // self.p)


class PG2:
    def __init__(self, F):
        self.F = F
        q = F.q
        self.q = q
        self.pts = []
        for y in range(q):
            for x in range(q):
                self.pts.append((F.elt(x), F.elt(y), F.one))
        for m in range(q):
            self.pts.append((F.one, F.elt(m), F.zero))
        self.pts.append((F.zero, F.one, F.zero))
        self.N = len(self.pts)
        self._line = {}

    def line_points(self, i, j):
        key = (i, j)
        r = self._line.get(key)
        if r is not None:
            return r
        F = self.F
        A, B = self.pts[i], self.pts[j]
        L = (F.sub(F.mul(A[1], B[2]), F.mul(A[2], B[1])),
             F.sub(F.mul(A[2], B[0]), F.mul(A[0], B[2])),
             F.sub(F.mul(A[0], B[1]), F.mul(A[1], B[0])))
        pts = frozenset(k for k, P in enumerate(self.pts)
                        if F.add(F.add(F.mul(L[0], P[0]), F.mul(L[1], P[1])), F.mul(L[2], P[2])) == F.zero)
        assert len(pts) == self.q + 1
        self._line[key] = pts
        return pts

    # --- AG primitives on sets of affine ids ---
    def is_cap(self, S):
        Ss = frozenset(S)
        for a, b in combinations(sorted(Ss), 2):
            if len(self.line_points(a, b) & Ss) >= 3:
                return False
        return True

    def u_of(self, S):
        F = self.F; q = self.q
        decided = set()
        for a, b in combinations(sorted(S), 2):
            x1, y1 = F.elt(a % q), F.elt(a // q)
            x2, y2 = F.elt(b % q), F.elt(b // q)
            if x1 == x2:
                decided.add(0)
            else:
                decided.add(F.idx(F.div(F.sub(y2, y1), F.sub(x2, x1))) + 1)
        return q + 1 - len(decided)

    def is_complete(self, S):
        q = self.q; F = self.F
        covered = set()
        for a, b in combinations(sorted(S), 2):
            covered |= self.line_points(a, b)
        for pt in range(q * q):
            if pt not in S and pt not in covered:
                return False
        return True

    def conics(self):
        F = self.F; q = self.q
        conics = set()
        from itertools import product
        for C in product(range(q), repeat=6):
            if all(c == 0 for c in C):
                continue
            ids = []
            for k, P in enumerate(self.pts):
                X, Y, Z = P
                v = (F.mul(C[0], F.mul(X, X)) + 0)
                v = F.add(v, F.mul(C[1], F.mul(Y, Y)))
                v = F.add(v, F.mul(C[2], F.mul(Z, Z)))
                v = F.add(v, F.mul(C[3], F.mul(X, Y)))
                v = F.add(v, F.mul(C[4], F.mul(X, Z)))
                v = F.add(v, F.mul(C[5], F.mul(Y, Z)))
                if v == F.zero:
                    ids.append(k)
            if len(ids) != q + 1:
                continue
            st = frozenset(ids)
            if any(len(self.line_points(a, b) & st) >= 3 for a, b in combinations(ids, 2)):
                continue
            conics.add(st)
        return conics


def conic_through(F, pg, pts5):
    """the quadratic form (up to scalar) vanishing on 5 given arc points, or None"""
    q = F.q
    rows = []
    for i in pts5:
        X, Y, Z = pg.pts[i]
        rows.append([F.mul(X, X), F.mul(Y, Y), F.mul(Z, Z), F.mul(X, Y), F.mul(X, Z), F.mul(Y, Z)])
    # gaussian elimination over F_q on 5x6 -> nullspace
    M = [r[:] for r in rows]
    piv = []
    r = 0
    for c in range(6):
        p = None
        for rr in range(r, 5):
            if M[rr][c] != F.zero:
                p = rr; break
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        iv = F.inv(M[r][c])
        M[r] = [F.mul(v, iv) for v in M[r]]
        for rr in range(5):
            if rr != r and M[rr][c] != F.zero:
                f = M[rr][c]
                M[rr] = [F.sub(a, F.mul(f, b)) for a, b in zip(M[rr], M[r])]
        piv.append(c)
        r += 1
        if r == 5:
            break
    free = [c for c in range(6) if c not in piv]
    if len(free) != 1:
        return None  # degenerate configuration; not expected for arc points
    fc = free[0]
    v = [F.zero] * 6
    v[fc] = F.one
    for rr, pc in enumerate(piv):
        v[pc] = F.neg(M[rr][fc])
    return tuple(v)


def form_zero_count(F, pg, form):
    q = F.q
    n = 0
    for P in pg.pts:
        X, Y, Z = P
        v = F.mul(form[0], F.mul(X, X))
        v = F.add(v, F.mul(form[1], F.mul(Y, Y)))
        v = F.add(v, F.mul(form[2], F.mul(Z, Z)))
        v = F.add(v, F.mul(form[3], F.mul(X, Y)))
        v = F.add(v, F.mul(form[4], F.mul(X, Z)))
        v = F.add(v, F.mul(form[5], F.mul(Y, Z)))
        if v == F.zero:
            n += 1
    return n


def form_vanishes(F, pg, form, i):
    X, Y, Z = pg.pts[i]
    v = F.mul(form[0], F.mul(X, X))
    v = F.add(v, F.mul(form[1], F.mul(Y, Y)))
    v = F.add(v, F.mul(form[2], F.mul(Z, Z)))
    v = F.add(v, F.mul(form[3], F.mul(X, Y)))
    v = F.add(v, F.mul(form[4], F.mul(X, Z)))
    v = F.add(v, F.mul(form[5], F.mul(Y, Z)))
    return v == F.zero


# ---------------- stage s1: exh3, sections, samples, conic counts ----------------
def stage_s1():
    # exh3 full census
    F = Field(3); pg = PG2(F); q = 3
    pub = load('exh3.json')
    perSize = {}; joint = {}
    for m in range(512):
        S = frozenset(i for i in range(9) if m & (1 << i))
        if not pg.is_cap(S):
            continue
        k = len(S)
        d = perSize.setdefault(k, {'caps': 0, 'complete': 0, 'uHist': {}})
        d['caps'] += 1
        u = pg.u_of(S)
        d['uHist'][u] = d['uHist'].get(u, 0) + 1
        comp = pg.is_complete(S)
        if comp:
            d['complete'] += 1
        if k == q:
            key = f"{u},{1 if comp else 0}"
            joint[key] = joint.get(key, 0) + 1
    ok = True
    for k, d in perSize.items():
        pd = pub['perSize'].get(str(k))
        ok &= pd is not None and d['caps'] == pd['caps'] and d['complete'] == pd['complete'] \
            and {int(a): b for a, b in pd['uHist'].items()} == d['uHist']
    ok &= joint == pub['joint']
    check('exh3 independent 512-subset census matches', ok, f"joint={joint}")
    check('exh3: no complete size-3 cap exists at q=3 (exceptional case)',
          pub['joint'] == {"1,0": 72} and pub['perSize']['3']['complete'] == 0)
    # sections
    for q in [3, 5, 7, 9, 11, 13, 25]:
        Fq = Field(q); pgq = PG2(Fq)
        pubs = load(f'sections_q{q}.json')
        ok = True
        for s in pubs['sections']:
            Ss = frozenset(s['pts'])
            ok &= len(Ss) == s['size'] == len(s['pts'])
            ok &= pgq.is_cap(Ss) and s['isCap'] is True
            u = pgq.u_of(Ss)
            ok &= u == s['u'] and (q + 1 - u) == s['D']
            ok &= pgq.is_complete(Ss) == s['complete']
            e = s['expected']
            ok &= (s['size'] == e['size'] and u == e['u'] and s['D'] == e['D']
                   and s['complete'] == e['complete'] and e['cap'] is True)
        check(f'sections q={q}: point lists re-verified, values match published AND theory-expected', ok)
    # samples
    for name in ['sample_q11_s2.json', 'sample_q11_s5_extminus.json',
                 'sample_q13_s3.json', 'sample_q13_s7_extminus.json']:
        pubs = load(name)
        Fq = Field(pubs['q']); pgq = PG2(Fq)
        ok = True
        for s in pubs['samples']:
            Ss = frozenset(s['pts'])
            ok &= len(Ss) == pubs['q'] and pgq.is_cap(Ss)
            u = pgq.u_of(Ss)
            ok &= u == s['u'] and u <= 1
            ok &= pgq.is_complete(Ss) == s['complete'] == (u == 1)
        check(f'{name}: all states re-verified, u<=1, complete<=>u=1', ok,
              f"hist={pubs['hist']} maxU={pubs['maxU']} violations={pubs['violations']}")
    # orbit-stabiliser
    for q in [3, 5, 7]:
        pub = load(f'conics_q{q}.json')
        pgl3 = (q**3 - 1) * (q**3 - q) * (q**3 - q * q) // (q - 1)
        pgl2 = (q * q - 1) * (q * q - q) // (q - 1)
        check(f'conics q={q}: nConics == |PGL(3,q)|/|PGL(2,q)|', pub['nConics'] == pgl3 // pgl2,
              f"{pub['nConics']} vs {pgl3 // pgl2}")
        idn = pub['identities']
        N = q * q + q + 1
        check(f'conics q={q}: double-counting identities hold',
              idn['sumT_ok'] and idn['n2_ok'] and idn['throughPoint0'] == idn['throughInfFirst']
              and idn['throughPair0_1'] == idn['throughInfPair'])
    # q=3 conic census recomputed independently
    F = Field(3); pg = PG2(F)
    cons = pg.conics()
    pub = load('conics_q3.json')
    check('conics q=3: independent form-enumeration census matches',
          len(cons) == pub['nConics'] and pub['perT'][0] == 54, f"{len(cons)}")


# ---------------- stage s2: exh5 ----------------
def stage_s2():
    F = Field(5); pg = PG2(F); q = 5
    pub = load('exh5.json')
    joint = {}; caps = 0
    for S in combinations(range(25), 5):
        Ss = frozenset(S)
        if not pg.is_cap(Ss):
            continue
        caps += 1
        u = pg.u_of(Ss)
        comp = pg.is_complete(Ss)
        key = f"{u},{1 if comp else 0}"
        joint[key] = joint.get(key, 0) + 1
    check('exh5: independent size-5 census (all 53,130 subsets) matches',
          caps == pub['size5Caps'] and joint == pub['joint'], f"caps={caps} joint={joint}")
    cons = pg.conics()
    perT = [0, 0, 0]
    for c in cons:
        t = sum(1 for i in c if i >= q * q)
        perT[t] += 1
    check('exh5: independent PG(2,5) conic census matches',
          len(cons) == pub['pgConics']['nConics'] and perT == pub['pgConics']['perT'],
          f"n={len(cons)} perT={perT}")
    # predicted joint from conic census (conditional on Segre q-arc):
    #   complete caps = perT[1] (tangent sections), incomplete = 8*perT[0]... (q+1)*perT[0] subsets
    pred = {f"1,1": perT[1], f"0,0": (q + 1) * perT[0]}
    check('exh5: joint == conic-census prediction (complete=tangent sections, u0=(q+1)*perT[0])',
          joint == pred, f"pred={pred}")
    # 6-arcs and 5-arcs (Segre at q=5)
    six = 0; sixC = 0; five = 0; fiveC = 0
    for S in combinations(range(pg.N), 6):
        Ss = frozenset(S)
        if any(len(pg.line_points(a, b) & Ss) >= 3 for a, b in combinations(S, 2)):
            continue
        six += 1
        if any(Ss <= c for c in cons):
            sixC += 1
    for S in combinations(range(pg.N), 5):
        Ss = frozenset(S)
        if any(len(pg.line_points(a, b) & Ss) >= 3 for a, b in combinations(S, 2)):
            continue
        five += 1
        if any(Ss <= c for c in cons):
            fiveC += 1
    check('exh5: PG(2,5) 6-arcs all conics (Segre oval theorem @ q=5)',
          six == pub['sixArcs'] == sixC, f"{six}/{sixC}")
    check('exh5: PG(2,5) 5-arcs all in >=1 conic (Segre q-arc theorem @ q=5)',
          five == pub['fiveArcs'] == fiveC, f"{five}/{fiveC}")


# ---------------- stage s3: dfs7 per-cap re-verification ----------------
def stage_s3():
    F = Field(7); pg = PG2(F); q = 7
    pub = load('dfs7.json')
    with open(os.path.join(OUT, 'dfs7_caps.txt')) as f:
        caps = [[int(x) for x in line.split()] for line in f if line.strip()]
    check('dfs7_caps: count matches dfs7.json', len(caps) == pub['totalSize7Caps'], f"{len(caps)}")
    joint = {}; total = 0; inConic = 0; completeCount = 0
    uniq = set(); dedup = set()
    zeroCache = {}
    for S in caps:
        Ss = frozenset(S)
        total += 1
        dedup.add(Ss)
        okc = pg.is_cap(Ss) and len(Ss) == 7
        if not okc:
            check('dfs7_caps: cap invariant', False, f"{S}")
            return
        u = pg.u_of(Ss)
        comp = pg.is_complete(Ss)
        joint[f"{u},{1 if comp else 0}"] = joint.get(f"{u},{1 if comp else 0}", 0) + 1
        if comp:
            completeCount += 1
        # conic membership: unique conic through the 5 smallest points
        s5 = sorted(Ss)[:5]
        form = conic_through(F, pg, s5)
        ok = form is not None
        if ok:
            zc = zeroCache.get(form)
            if zc is None:
                zc = form_zero_count(F, pg, form)
                zeroCache[form] = zc
            ok = zc == q + 1
            for p in S:
                ok &= form_vanishes(F, pg, form, p)
        if ok:
            inConic += 1
    check('dfs7: every published 7-cap re-verified (cap, u, complete, in a conic via independent 5-point solve)',
          total == inConic == pub['inConic'] == pub['totalSize7Caps'])
    check('dfs7: no duplicate caps', len(dedup) == total)
    check('dfs7: joint (u, complete) matches', joint == pub['joint'], f"{joint}")
    check('dfs7: complete count matches', completeCount == pub['completeCount'])
    # perT derived from the per-cap data: perT[1] = #u=1 caps, perT[0] = #u=0 caps / 8
    n1 = joint.get('1,1', 0); n0 = joint.get('0,0', 0)
    perT = [n0 // 8, n1, 0]
    check('dfs7: u0 count divisible by 8 (conic-minus-affine-point classes)', n0 % 8 == 0)
    # nConics from orbit-stabiliser; n2 = nConics - n0 - n1
    pgl3 = (q**3 - 1) * (q**3 - q) * (q**3 - q * q) // (q - 1)
    pgl2 = (q * q - 1) * (q * q - q) // (q - 1)
    nConics = pgl3 // pgl2
    perT[2] = nConics - perT[0] - perT[1]
    check('dfs7: perT cross-check (perT[1]=#u1 caps, perT[0]=#u0 caps/8, perT[2]=formula remainder)',
          perT == pub['pgConics']['perT'], f"derived={perT} published={pub['pgConics']['perT']}")
    check('dfs7: prediction identity (q+1)*perT[0]+perT[1] == total',
          pub['predictedFromConicCensus']['caps'] == total
          and pub['predictedFromConicCensus']['complete'] == completeCount)


def main():
    stage = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if stage in ('s1', 'all'):
        stage_s1()
    if stage in ('s2', 'all'):
        stage_s2()
    if stage in ('s3', 'all'):
        stage_s3()
    print('ALL:', 'PASS' if all(results) else 'FAIL', f"({len(results)} checks)")
    sys.exit(0 if all(results) else 1)


if __name__ == '__main__':
    main()
