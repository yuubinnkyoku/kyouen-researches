#!/usr/bin/env python3
# indep_locus_check.py — independent third-party checks for the K2199 locus kill kit.
# Shares NO code with kill_forced.js / verify_kill.py (never read by the author of this file
# beyond review; all computations below are re-derived from scratch).
#
# Axes:
#   L1  locus closed form vs brute-force minSigmaC over profiles k_i in {0..3}
#   L2  min-profile uniqueness (convexity) machine check per face
#   L3  Lemma S exhaustive check per face: two pairs in different columns are
#       concyclic-or-collinear (det==0) IFF their pair sums are equal
#   L4  published SAT witnesses: profile, distinct pair sums exactly partitioning
#       [1,S], all C(T,4) quads have det != 0 (independent integer determinant)
#   L5  independent count-mode enumeration (partition instances) for the count battery
import json, itertools, sys
from math import comb

def det4(pts):
    # exact integer 4x4 determinant of rows [x*x+y*y, x, y, 1]; ==0 iff concyclic-or-collinear
    M = [[x*x+y*y, x, y, 1] for (x, y) in pts]
    # Bareiss fraction-free elimination
    n = 4
    sign = 1
    prev = 1
    for i in range(n):
        if M[i][i] == 0:
            for r in range(i+1, n):
                if M[r][i] != 0:
                    M[i], M[r] = M[r], M[i]
                    sign = -sign
                    break
            else:
                return 0
        for r in range(i+1, n):
            for c in range(i+1, n):
                M[r][c] = (M[r][c]*M[i][i] - M[r][i]*M[i][c]) // prev
        prev = M[i][i]
    return sign*M[n-1][n-1]

def forbidden(p0, p1, p2, p3):
    return det4([p0, p1, p2, p3]) == 0

# ---------- L1: locus closed form vs brute force ----------
def locusBrute(a, b, Tmax=None):
    S = 2*b - 3
    out = []
    # min over profiles k_i in {0..min(3,b)} summing to T of sum C(k_i,2)
    def minSigmaC(T):
        # DP: distribute T among a columns, each 0..3, minimize sum C(k,2)
        INF = float('inf')
        dp = {0: 0}
        for _ in range(a):
            nd = {}
            for s, v in dp.items():
                for k in range(0, min(3, b)+1):
                    ns = s+k
                    nv = v + k*(k-1)//2
                    if nd.get(ns, INF) > nv:
                        nd[ns] = nv
            dp = nd
        return dp.get(T)
    for T in range(a, 3*a+1):
        if minSigmaC(T) == S:
            out.append(T)
    return out

def locusClosed(a, b):
    out = []
    S = 2*b-3
    if b >= 2:
        if 1 <= S <= a:
            out.append(a+S)
        if a % 2 == 1 and a <= S <= 3*a and (3*a+S) % 2 == 0:
            T = (3*a+S)//2
            if T not in out:
                out.append(T)
    return sorted(out)

# ---------- L2: min profile uniqueness ----------
def minProfiles(a, b, T):
    S = 2*b-3
    best = None; args = []
    for ks in itertools.product(range(0, min(3, b)+1), repeat=a):
        if sum(ks) != T: continue
        v = sum(k*(k-1)//2 for k in ks)
        if best is None or v < best:
            best = v; args = [ks]
        elif v == best:
            args.append(ks)
    return best, args

# ---------- L3: Lemma S exhaustive ----------
def lemmaS(a, b):
    # all column pairs, all pair choices: equal sums IFF det==0
    bad = 0; checked = 0
    for c1 in range(a):
        for c2 in range(c1+1, a):
            for i1, j1 in itertools.combinations(range(b), 2):
                s1 = i1+j1
                for i2, j2 in itertools.combinations(range(b), 2):
                    s2 = i2+j2
                    d = det4([(c1, i1), (c1, j1), (c2, i2), (c2, j2)])
                    if (s1 == s2) != (d == 0):
                        bad += 1
                    checked += 1
    return checked, bad

# ---------- L4: witness verification ----------
def checkWitness(a, b, T, S, idxs):
    pts = [(i//b, i % b) for i in idxs]
    n = len(pts)
    assert n == T, f"witness size {n} != T {T}"
    # profile
    cols = {}
    for (x, y) in pts:
        cols[x] = cols.get(x, 0)+1
    prof = sorted(cols.values(), reverse=True)
    # pair sums distinct and exactly [1,S]
    sums = []
    for x in range(a):
        ys = sorted(y for (cx, y) in pts if cx == x)
        for i1, j1 in itertools.combinations(ys, 2):
            sums.append(i1+j1)
    sums_ok = (sorted(sums) == list(range(1, S+1)))
    # all quads forbidden-free
    bad = 0
    for quad in itertools.combinations(range(n), 4):
        if forbidden(pts[quad[0]], pts[quad[1]], pts[quad[2]], pts[quad[3]]):
            bad += 1
    return prof, sums_ok, bad

# ---------- L5: independent count enumeration ----------
def countInstances(a, b, T):
    S = 2*b-3
    # derive min profile by brute force
    best, args = minProfiles(a, b, T)
    assert best == S, f"minSigmaC({T})={best} != S={S}"
    # profile multiset from any arg
    ks = args[0]
    t3 = sum(1 for k in ks if k == 3); t2 = sum(1 for k in ks if k == 2); t1 = sum(1 for k in ks if k == 1)
    # enumerate: assign types to columns, then per column choose points; sums distinct
    total = 0
    for types in itertools.permutations([3]*t3+[2]*t2+[1]*t1):
        # columns are distinguishable; permutations overcount identical type lists — use set
        pass
    seen = set()
    cnt = 0
    for types in set(itertools.permutations([3]*t3+[2]*t2+[1]*t1)):
        used = 0  # bitmask over sums 1..S (bit s-1)
        def dfs(x, used):
            nonlocal cnt
            if x == a:
                cnt += 1
                return
            tp = types[x]
            for combo in itertools.combinations(range(b), tp):
                ss = [combo[i]+combo[j] for i, j in itertools.combinations(range(tp), 2)]
                m = 0
                for s in ss:
                    if s > S or (m >> (s-1)) & 1:
                        m = -1; break
                    m |= 1 << (s-1)
                if m < 0: continue
                if m & used: continue
                dfs(x+1, used | m)
        dfs(0, used)
    return cnt

def main():
    results = {}

    # L1: locus closed form vs brute force, a in 2..12, b in 2..12
    l1_bad = []
    l1_n = 0
    for a in range(2, 13):
        for b in range(2, 13):
            br = locusBrute(a, b)
            cl = locusClosed(a, b)
            l1_n += 1
            if br != cl:
                l1_bad.append((a, b, br, cl))
    results['L1_locus_closedform'] = {'faces': l1_n, 'bad': l1_bad}
    print(f"L1 locus closed form vs brute force: {l1_n} faces, bad={len(l1_bad)}")

    # L2: profile uniqueness for the 6 production faces + count battery faces
    faces = [(9, 8, 20), (7, 12, 21), (7, 10, 19), (7, 11, 20), (9, 9, 21), (9, 10, 22),
             (3, 3, 6), (3, 4, 7), (3, 5, 8), (3, 6, 9),
             (2, 2, 3), (3, 2, 4), (4, 2, 5), (5, 2, 6), (6, 2, 7),
             (4, 3, 7), (5, 3, 8), (6, 3, 9), (7, 3, 10), (5, 4, 10), (5, 5, 11)]
    l2 = {}
    for (a, b, T) in faces:
        S = 2*b-3
        best, args = minProfiles(a, b, T)
        # uniqueness up to permutation
        uniq = len(set(tuple(sorted(k)) for k in args)) == 1
        ks = sorted(args[0], reverse=True)
        l2[f"({a},{b})@{T}"] = {'minSigmaC': best, '==S': best == S, 'uniqueProfile': uniq, 'profile': ks}
    results['L2_profile_uniqueness'] = l2
    bad2 = [k for k, v in l2.items() if not (v['==S'] and v['uniqueProfile'])]
    print(f"L2 min profile: {len(l2)} faces, bad={len(bad2)} {bad2}")

    # L3: Lemma S exhaustive on the production faces
    l3 = {}
    for (a, b) in [(9, 8), (7, 12), (7, 10), (7, 11), (9, 9), (9, 10)]:
        checked, bad = lemmaS(a, b)
        l3[f"({a},{b})"] = {'checked': checked, 'bad': bad}
    results['L3_lemmaS'] = l3
    print("L3 Lemma S:", l3)

    # L4: published witnesses
    l4 = {}
    for f in ['kk_2x2_3', 'kk_3x2_4', 'kk_4x2_5', 'kk_5x2_6']:
        d = json.load(open(f'/home/user/kit_locus/output/{f}.json'))
        prof, sums_ok, bad = checkWitness(d['a'], d['b'], d['T'], d['S'], d['witness'])
        l4[f] = {'status': d['status'], 'profile': prof, 'sumsPartition': sums_ok, 'forbiddenQuads': bad,
                 'expectedProfile': d['profile']}
    results['L4_witnesses'] = l4
    print("L4 witnesses:", json.dumps(l4, indent=1))

    # L5: independent count enumeration
    l5 = {}
    for (a, b, T, expect) in [(3, 3, 6, 6), (3, 4, 7, 24), (3, 5, 8, 24), (3, 6, 9, 0)]:
        c = countInstances(a, b, T)
        l5[f"({a},{b})@{T}"] = {'indep': c, 'published': expect, 'match': c == expect}
    results['L5_count_battery'] = l5
    print("L5 count battery:", l5)

    with open('/home/user/kit_locus/rerun/indep_locus_check.json', 'w') as fh:
        json.dump(results, fh, indent=1)
    ok = (not l1_bad) and (not bad2) and all(v['bad'] == 0 for v in l3.values()) \
        and all(v['sumsPartition'] and v['forbiddenQuads'] == 0 for v in l4.values()) \
        and all(v['match'] for v in l5.values())
    print("INDEP_LOCUS_CHECK:", "OK" if ok else "BAD")
    return 0 if ok else 1

if __name__ == '__main__':
    sys.exit(main())
