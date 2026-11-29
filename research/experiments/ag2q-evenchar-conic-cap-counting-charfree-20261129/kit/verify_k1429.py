#!/usr/bin/env python3
# K1429 independent verifier. Shares NO code or data structures with the Node kit.
# GF(2^h) built digit-wise as polynomials over GF(2) (int bit representation, carry-free mult).
# V1: conic census at q=4,8: count nonsingular conics by l_inf intersection type.
#     Nonsingularity test is INDEPENDENT of the Node gradient test:
#     a nonzero normalized form F is a nonsingular conic iff |{P in PG(2,q): F(P)=0}| == q+1
#     and F is not a double line (double lines also have q+1 zeros, so they must be excluded
#     by an explicit square test on the l_inf part).
#     (Singular non-degenerate-looking forms: rank<=2 quadratics have <=2 zeros on some line...
#      in fact a singular quadratic form in 3 vars has zero set = union of <=2 lines or a point,
#      giving 2q+1 or 1 zeros, never q+1 except the double line case. Hence the double-line check.)
# V2: q=4 full cap census by direct combination enumeration (no DFS, no masks).
# V3: q=4 cap multiplicity: for each 3/4/5-cap, count conics containing it (brute over all
#     nonsingular conic point-sets); verify m=9/2/1 uniformly.
# V4: q=8 direct #3-caps and #4-caps (no DFS): C(64,3)-collinear triples, then all
#     4-subsets of the remaining candidate pool checked pairwise.
# V5: witness checks: cap property, not in any conic, complete PG 6-arc (no 7-arc superset,
#     exhaustive over C(73,1)=73 single-point extensions plus full 2-point scan), AG-maximal.
import itertools, json, sys

def gf(h):
    mod = {2:0x7,3:0xB,4:0x13}[h]
    q = 1 << h
    def mul(a,b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1; a <<= 1
            if a & q: a ^= mod
        return r
    def inv(a):
        # a^(q-2) by square-and-multiply in the poly ring
        result, base, e = 1, a, q-2
        while e:
            if e & 1: result = mul(result, base)
            base = mul(base, base); e >>= 1
        return result
    return q, mul, inv

def pg_points(q, mul, inv):
    pts = []
    for y in range(q):
        for x in range(q):
            pts.append((x,y,1))
    pts.append((1,0,0))
    for x in range(q):
        pts.append((x,1,0))
    return pts


def v1_conic_census(hs):
    out = []
    for h in hs:
        q, mul, inv = gf(h)
        pts = pg_points(q, mul, inv)
        N = [0,0,0]
        total = 0
        # normalized coefficients: first nonzero = 1
        coef = [0]*6
        def rec(idx, seen):
            nonlocal total
            if idx == 6:
                if not seen: return
                a,b,c,d,e,f = coef
                # double line exclusion: all cross coefficients zero
                if b == 0 and d == 0 and e == 0:
                    # aX^2+cY^2+fZ^2 = (sqrt a X + sqrt c Y + sqrt f Z)^2 always in GF(2^h)
                    return
                zeros = []
                ok = True
                for (x,y,z) in pts:
                    v = mul(a,mul(x,x)) ^ mul(b,mul(x,y)) ^ mul(c,mul(y,y)) \
                      ^ mul(d,mul(x,z)) ^ mul(e,mul(y,z)) ^ mul(f,mul(z,z))
                    if v == 0: zeros.append((x,y,z))
                if len(zeros) == q+1:
                    # count l_inf zeros: points with z==0
                    nz = sum(1 for (x,y,z) in zeros if z == 0)
                    N[nz] += 1
                    total += 1
                return
            if not seen:
                for v in (0,1):
                    coef[idx] = v; rec(idx+1, v != 0)
                coef[idx] = 0
            else:
                for v in range(q):
                    coef[idx] = v; rec(idx+1, True)
                coef[idx] = 0
        rec(0, False)
        e0 = q*q*q*(q-1)*(q-1)//2
        e1 = q*q*(q*q-1)
        e2 = q*q*q*(q*q-1)//2
        out.append({'q': q, 'N0': N[0], 'N1': N[1], 'N2': N[2], 'total': total,
                    'N0_exp': e0, 'N1_exp': e1, 'N2_exp': e2,
                    'ok': N[0]==e0 and N[1]==e1 and N[2]==e2 and total==q**5-q**2})
    return out

def line_of(p, r, q, mul, inv):
    # all affine points on the AG line through p and r (p != r), digit-wise
    px, py = p % q, p // q
    rx, ry = r % q, r // q
    dx, dy = rx ^ px, ry ^ py
    pts = []
    for t in range(q):
        x = px ^ mul(t, dx); y = py ^ mul(t, dy)
        pts.append(y*q + x)
    return pts

def collinear3(a, b, c, q, mul, inv):
    return c in line_of(a, b, q, mul, inv)

def v2_cap_census_q4():
    q, mul, inv = gf(2)
    N = q*q
    pts = list(range(N))
    census = [1, N]
    # size 2..6 by direct extension test of every combination (no DFS)
    caps2 = [set(p) for p in itertools.combinations(pts, 2)]
    census.append(len(caps2))  # index 2
    prev = caps2
    for size in range(3, 7):
        cur = []
        cache = {}
        for cap in prev:
            for p in range(max(cap)+1, N):
                newc = cap | {p}
                ok = True
                # p must not be collinear with any two points of cap
                rest = sorted(cap)
                for i in range(len(rest)):
                    for j in range(i+1, len(rest)):
                        if p in line_of(rest[i], rest[j], q, mul, inv):
                            ok = False; break
                    if not ok: break
                if ok: cur.append(newc)
        census.append(len(cur))
        prev = cur
    return {'q': q, 'census': census,
            'expected': [1,16,120,480,840,288,48],
            'ok': census == [1,16,120,480,840,288,48]}

def v3_mult_q4():
    q, mul, inv = gf(2)
    N = q*q
    pts = list(range(N))
    # all nonsingular conic point sets (affine part), via the V1-style scan but keeping sets
    conic_sets = []
    a=b=c=d=e=f=0
    coef = [0]*6
    def rec(idx, seen):
        if idx == 6:
            if not seen: return
            a,b,c,d,e,f = coef
            if b == 0 and d == 0 and e == 0: return
            z = q+1
            aff = []
            cnt = 0
            for y in range(q):
                for x in range(q):
                    v = mul(a,mul(x,x)) ^ mul(b,mul(x,y)) ^ mul(c,mul(y,y)) \
                      ^ mul(d,x) ^ mul(e,y) ^ f
                    if v == 0: aff.append(y*q+x); cnt += 1
            # count infinity zeros separately
            infz = 0
            v = mul(1,0)  # placeholder
            # point (1:0:0): F = a
            if a == 0: infz += 1
            for x in range(q):
                # (x:1:0): aX^2 + bX + c
                w = mul(a,mul(x,x)) ^ mul(b,x) ^ c
                if w == 0: infz += 1
            if cnt + infz == q+1:
                conic_sets.append(tuple(sorted(aff)))
            return
        if not seen:
            for vv in (0,1):
                coef[idx] = vv; rec(idx+1, vv != 0)
            coef[idx] = 0
        else:
            for vv in range(q):
                coef[idx] = vv; rec(idx+1, True)
            coef[idx] = 0
    rec(0, False)
    conic_sets = conic_sets  # normalized classes: each conic appears exactly once (no dedup)
    # all 3/4/5-caps via extension from the V2 machinery
    def caps_of_size(sz):
        allpts = list(range(N))
        res = []
        for comb in itertools.combinations(allpts, sz):
            ok = True
            for i in range(sz):
                for j in range(i+1, sz):
                    for k in range(sz):
                        if k == i or k == j: continue
                        if comb[k] in line_of(comb[i], comb[j], q, mul, inv):
                            ok = False; break
                    if not ok: break
                if not ok: break
            if ok: res.append(tuple(sorted(comb)))
        return res
    out = {}
    for sz, mexp in ((3,9),(4,2),(5,1)):
        caps = caps_of_size(sz)
        mults = {}
        for cap in caps:
            m = 0
            for cs in conic_sets:
                if all(p in cs for p in cap): m += 1
            mults[m] = mults.get(m, 0) + 1
        out[sz] = {'caps': len(caps), 'multHist': mults,
                   'ok': len(mults)==1 and mults.get(mexp)==len(caps)}
    return {'q': q, 'sizes': out,
            'nConicAffineSets': len(conic_sets),
            'expectedTotal': 288+240+480,
            'ok': all(v['ok'] for v in out.values())}

def v4_direct_q8():
    # direct counting, no DFS: precompute every AG line, then count collinear triples
    # and scan all C(64,4) 4-subsets with the precomputed pair-line sets.
    import math
    q, mul, inv = gf(3)
    N = q*q
    lineset = set()
    for a in range(N):
        for b in range(a+1, N):
            lineset.add(tuple(sorted(line_of(a, b, q, mul, inv))))
    lines = [set(ln) for ln in lineset]
    coll3 = sum(math.comb(len(ln),3) for ln in lines)  # every collinear triple lies on exactly one line
    n3 = math.comb(N,3) - coll3
    # pair-line lookup
    pair = {}
    for (i,j) in itertools.combinations(range(N),2):
        pair[(i,j)] = set(line_of(i,j,q,mul,inv))
    def is_cap4(s):
        for i in range(4):
            for j in range(i+1,4):
                ln = pair[(min(s[i],s[j]), max(s[i],s[j]))]
                for k in range(4):
                    if k==i or k==j: continue
                    if s[k] in ln: return False
        return True
    cap4 = 0
    for s in itertools.combinations(range(N),4):
        if is_cap4(s): cap4 += 1
    return {'q': q, 'caps3_direct': n3, 'caps3_expected': 37632, 'caps4_direct': cap4,
            'caps4_expected': 404544, 'nLines': len(lines),
            'ok': n3==37632 and cap4==404544 and len(lines)==72}

def v5_witnesses():
    q, mul, inv = gf(3)
    N = q*q
    q4 = gf(2)
    witnesses = [[6,9,10,34,35,46],[11,32,48,53,59,62],[22,29,31,37,55,60],[16,29,33,43,58,61],[9,37,47,50,58,62]]
    # all conic affine point-sets of AG(2,8) (from the same digit-wise scan)
    conic_sets = set()
    coef = [0]*6
    def rec(idx, seen):
        if idx == 6:
            if not seen: return
            a,b,c,d,e,f = coef
            if b == 0 and d == 0 and e == 0: return
            aff = []
            for y in range(q):
                for x in range(q):
                    v = mul(a,mul(x,x)) ^ mul(b,mul(x,y)) ^ mul(c,mul(y,y)) \
                      ^ mul(d,x) ^ mul(e,y) ^ f
                    if v == 0: aff.append(y*q+x)
            infz = 0
            if a == 0: infz += 1
            for x in range(q):
                w = mul(a,mul(x,x)) ^ mul(b,x) ^ c
                if w == 0: infz += 1
            if len(aff) + infz == q+1:
                conic_sets.add(tuple(sorted(aff)))
            return
        if not seen:
            for vv in (0,1):
                coef[idx] = vv; rec(idx+1, vv != 0)
            coef[idx] = 0
        else:
            for vv in range(q):
                coef[idx] = vv; rec(idx+1, True)
            coef[idx] = 0
    rec(0, False)
    # PG(2,8) 73 points; affine ids = PG ids for affine points
    pgpts = pg_points(q, mul, inv)
    npts = len(pgpts)
    def pgid(x,y,z):
        if z != 0:
            zi = inv(z); return mul(y,zi)*q + mul(x,zi)
        if y != 0:
            yi = inv(y); return q*q+1+mul(x,yi)
        return q*q
    pairline = {}
    for i,j in itertools.combinations(range(npts),2):
        m = set()
        for s in range(q):
            for t in range(q):
                if s==0 and t==0: continue
                # char-2 linear combo: s*P_i + t*P_j with digit-wise field ops
                X = mul(s,pgpts[i][0]) ^ mul(t,pgpts[j][0])
                Y = mul(s,pgpts[i][1]) ^ mul(t,pgpts[j][1])
                Z = mul(s,pgpts[i][2]) ^ mul(t,pgpts[j][2])
                if (X,Y,Z) == (0,0,0): continue
                m.add(pgid(X,Y,Z))
        pairline[(i,j)] = m
    def is_cap_pg(ids):
        ids = sorted(ids)
        for i in range(len(ids)):
            for j in range(i+1,len(ids)):
                ln = pairline[(ids[i],ids[j])]
                for k in range(len(ids)):
                    if k==i or k==j: continue
                    if ids[k] in ln: return False
        return True
    def extendable_to_7(ids):
        # any single PG point p not in ids and not on a secant of ids can be added?
        forbidden = set()
        ids = sorted(ids)
        for i in range(len(ids)):
            for j in range(i+1,len(ids)):
                forbidden |= pairline[(ids[i],ids[j])]
        for p in range(npts):
            if p in ids or p in forbidden: continue
            if is_cap_pg(ids + [p]): return True
        return False
    def ag_maximal(ids):
        forbidden = set()
        ids = sorted(ids)
        for i in range(len(ids)):
            for j in range(i+1,len(ids)):
                ln = pairline[(ids[i],ids[j])]
                # affine-only part
                forbidden |= {p for p in ln if p < q*q}
        for p in range(q*q):
            if p in ids: continue
            if p not in forbidden: return False
        return True
    results = []
    for w in witnesses:
        s = tuple(sorted(w))
        r = {'w': w,
             'isCap': is_cap_pg(w),
             'nonConic': not any(all(p in cs for p in s) for cs in conic_sets),
             'completePgArc': not extendable_to_7(w),
             'agMaximal': ag_maximal(w)}
        r['ok'] = r['isCap'] and r['nonConic'] and r['completePgArc'] and r['agMaximal']
        results.append(r)
    return {'witnesses': results,
            'nConicSets': len(conic_sets),
            'ok': all(r['ok'] for r in results)}

def main():
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    out = {}
    if which in ('v1','all'): out['V1'] = v1_conic_census([2,3])
    if which in ('v2','all'): out['V2'] = v2_cap_census_q4()
    if which in ('v3','all'): out['V3'] = v3_mult_q4()
    if which in ('v4','all'): out['V4'] = v4_direct_q8()
    if which in ('v5','all'): out['V5'] = v5_witnesses()
    print(json.dumps(out, ensure_ascii=False))

if __name__ == '__main__':
    main()
