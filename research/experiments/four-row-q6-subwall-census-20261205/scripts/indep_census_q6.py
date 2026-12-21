#!/usr/bin/env python3
"""indep_census_q6.py — independent verification of the q=6 maximal-safe
census N(m,Sigma) on 4 x m, for the sub-wall cells computed by the published
engine search_mu6_census.js.

Independence: circles are built from scratch by exact rational circumcenters
of point triples (Fraction arithmetic, from hmirror_indep.py — a completely
different construction from the published algebraic-key engine), and the
census is a plain row-subset enumeration with direct safety + maximality
checks (no demands/quickfill/failedSet search machinery, no bitset
inclusion-exclusion — different algorithm structure on both levels).

Safety: every catalog circle holds <= 5 stones. Maximality (the published
E-characterization, checked here from first principles): every empty cell
whose row holds < 5 stones lies on some catalog circle holding exactly 5
stones (adding it would create a 6-stone circle); cells of full rows are
row-blocked.

Modes:
  full <m> <sigma>        full census over all ordered compositions:
                          N (maximal-safe), S (safe), k-histogram of
                          addable-cell counts over safe configs
  pairverify <m> <sigma> <perm> <i> <j> <dumpfile>
                          recompute the engine's (perm,i,j) pair solution
                          set directly and compare it exactly with the
                          DUMP_WITNESS lines of that pair
"""
import json
import sys
from itertools import combinations

sys.path.insert(0, '.')
from hmirror_indep import build_circles, row_masks


def popcount(v):
    return bin(v).count('1')


def arrangement_of(profile):
    order = sorted(range(4), key=lambda r: (profile[r], r))
    fix = sorted([order[0], order[1]])
    free = sorted([order[2], order[3]])
    return fix, free


def subset_list(m, k):
    return [sum(1 << x for x in c) for c in combinations(range(m), k)]


def main():
    mode = sys.argv[1]
    if mode == 'full':
        m = int(sys.argv[2]); sigma = int(sys.argv[3])
        circles = build_circles(m, 6)
        rm = row_masks(circles)
        NC = len(rm)
        comps = [tpl for tpl in
                 [(a0, a1, a2, a3) for a0 in range(6) for a1 in range(6)
                  for a2 in range(6) for a3 in range(6)]
                 if sum(tpl) == sigma]
        import os, time
        FASTN = os.environ.get('FASTN', '1') == '1'
        t0 = time.time()
        N = 0; S = 0
        khist = {}
        for ci, comp in enumerate(comps):
            subs = [subset_list(m, n) for n in comp]
            # per-row per-subset per-circle stone counts
            st = [[ [popcount(s & rm[id][y]) for id in range(NC)] for s in subs[y]] for y in range(4)]
            n0, n1, n2, n3 = [len(s) for s in subs]
            for i0 in range(n0):
                s0 = st[0][i0]
                for i1 in range(n1):
                    s01 = [s0[id] + st[1][i1][id] for id in range(NC)]
                    if max(s01, default=0) > 5:
                        continue
                    for i2 in range(n2):
                        s2 = st[2][i2]
                        s012 = [s01[id] + s2[id] for id in range(NC)]
                        if max(s012, default=0) > 5:
                            continue
                        for i3 in range(n3):
                            s3 = st[3][i3]
                            ok = True
                            for id in range(NC):
                                if s012[id] + s3[id] > 5:
                                    ok = False; break
                            if not ok:
                                continue
                            S += 1
                            rows = [subs[0][i0], subs[1][i1], subs[2][i2], subs[3][i3]]
                            # addable cells: empty cell in a row with <5 stones,
                            # no circle through it holding exactly 5 stones
                            k = 0
                            for y in range(4):
                                if comp[y] >= 5:
                                    continue
                                empty = (~rows[y]) & ((1 << m) - 1)
                                e = empty
                                while e:
                                    b = e & (-e); e ^= b
                                    blocked = False
                                    for id in range(NC):
                                        if rm[id][y] & b:
                                            cnt = 0
                                            for y2 in range(4):
                                                cnt += popcount(rows[y2] & rm[id][y2])
                                            if cnt == 5:
                                                blocked = True; break
                                    if not blocked:
                                        k += 1
                                        if FASTN:
                                            break  # one unblocked cell is enough
                                if FASTN and k:
                                    break
                            if FASTN:
                                if k == 0:
                                    N += 1
                            else:
                                khist[k] = khist.get(k, 0) + 1
                                if k == 0:
                                    N += 1
        rec = {'q': 6, 'm': m, 'sigma': sigma, 'NC': NC, 'comps': len(comps),
               'N': N, 'S': S, 'mode': 'fastn' if FASTN else 'kfull', 'sec': round(time.time()-t0, 1)}
        if not FASTN:
            rec['khist'] = {str(kk): vv for kk, vv in sorted(khist.items())}
        print(json.dumps(rec))
        with open('../output/indep_full_results.jsonl', 'a') as f:
            f.write(json.dumps(rec) + '\n')
    elif mode == 'pairverify':
        m = int(sys.argv[2]); sigma = int(sys.argv[3]); perm = int(sys.argv[4])
        i = int(sys.argv[5]); j = int(sys.argv[6]); dump = sys.argv[7]
        # engine's deterministic arrangement + subset order (lexicographic
        # combinations, same as subsetMasks)
        comps = [tpl for tpl in
                 [(a0, a1, a2, a3) for a0 in range(6) for a1 in range(6)
                  for a2 in range(6) for a3 in range(6)]
                 if sum(tpl) == sigma]
        profile = comps[perm]
        fix, free = arrangement_of(profile)
        circles = build_circles(m, 6)
        rm = row_masks(circles)
        NC = len(rm)
        A0 = subset_list(m, profile[fix[0]])
        A1 = subset_list(m, profile[fix[1]])
        mFix = [A0[i], A1[j]]
        # targets for free rows
        tgt = [profile[free[0]], profile[free[1]]]
        subsF = [subset_list(m, t) for t in tgt]
        stF = [[[popcount(s & rm[id][free[p]]) for id in range(NC)] for s in subsF[p]] for p in range(2)]
        sFix = [[popcount(mFix[p] & rm[id][fix[p]]) for id in range(NC)] for p in range(2)]
        sols = set()
        for a in range(len(subsF[0])):
            sa = stF[0][a]
            s01 = [sFix[0][id] + sFix[1][id] + sa[id] for id in range(NC)]
            if max(s01, default=0) > 5:
                continue
            for b in range(len(subsF[1])):
                sb = stF[1][b]
                ok = True
                for id in range(NC):
                    if s01[id] + sb[id] > 5:
                        ok = False; break
                if not ok:
                    continue
                rows = [0, 0, 0, 0]
                rows[fix[0]] = mFix[0]; rows[fix[1]] = mFix[1]
                rows[free[0]] = subsF[0][a]; rows[free[1]] = subsF[1][b]
                # maximality from first principles
                k = 0
                for y in range(4):
                    if profile[y] >= 5:
                        continue
                    e = (~rows[y]) & ((1 << m) - 1)
                    while e:
                        bb = e & (-e); e ^= bb
                        blocked = False
                        for id in range(NC):
                            if rm[id][y] & bb:
                                cnt = 0
                                for y2 in range(4):
                                    cnt += popcount(rows[y2] & rm[id][y2])
                                if cnt == 5:
                                    blocked = True; break
                        if not blocked:
                            k += 1; break  # one unblocked empty cell is enough to reject
                if k == 0:
                    sols.add((rows[0], rows[1], rows[2], rows[3]))
        # engine dump lines for this pair
        eng = set()
        with open(dump) as f:
            for line in f:
                d = json.loads(line)
                if d['perm'] == perm and d['i'] == i and d['j'] == j:
                    r = d['rows']
                    mask = lambda rr: sum(1 << x for x in rr)
                    eng.add((mask(r[0]), mask(r[1]), mask(r[2]), mask(r[3])))
        ok = (sols == eng)
        print(json.dumps({'q': 6, 'm': m, 'sigma': sigma, 'perm': perm, 'i': i, 'j': j,
                          'py_sols': len(sols), 'engine_sols': len(eng),
                          'set_equal': ok, 'py_minus_eng': len(sols - eng), 'eng_minus_py': len(eng - sols)}))
        sys.exit(0 if ok else 1)
    else:
        print(__doc__); sys.exit(2)


if __name__ == '__main__':
    main()
