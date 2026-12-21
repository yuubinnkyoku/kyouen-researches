#!/usr/bin/env python3
"""verify_q7.py - independent verification of the AG(2,7) full cap census and the
size-6 (q-1) slot classification. No code shared with census_q7.js / classify6_q7.js:
lines are built as frozensets, completeness via a covered-point set, directions via
explicit slope bookkeeping, conics via an independent quadratic-form scan whose
nondegeneracy test uses 2x2/3x3 minors (rank test) instead of the JS determinant
normalisation, and canonical forms are scaled differently (last nonzero coefficient
normalised to 1, walking tuples in reverse order).

Checks:
  V1  independent full DFS census sizes 0..8 -> compare counts / u-hist / joint (u,complete)
      histograms with out/census_q7.json (exact equality of all published numbers).
  V2  published cap lists: complete_caps_size7.txt, complete_caps_size8.txt,
      secant_cuts_size6.txt, nonconic_complete6_sample.txt -- every line re-checked
      as cap with the claimed u and completeness (secant sample additionally checked
      to be conic secant cuts).
  V3  independent conic census: #conics, perT, and set equality of secant cuts with
      out/secant_cuts_size6.txt; E6/P6 counts vs out/classify_q7.json.
  V4  q=5: brute force over all C(25,4) 4-subsets -> 6500 caps, u-hist, all
      conic-contained, zero complete.
  V5  cross-consistency: census size-6 complete count == S6+NC counts; size-6 u-hist
      == family-composed u-hist; size-7/8 numbers == classify_q7.json values.

Usage: python3 verify_q7.py [--skip-v1]   (V1 is the slow part, ~1-3 min)
"""
import itertools, json, sys, os
from fractions import Fraction

KIT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(KIT, 'out')

def build_ag(q):
    N = q * q
    lines = []
    for m in range(q):
        for b in range(q):
            lines.append(frozenset(((m * x + b) % q) * q + x for x in range(q)))
    for x in range(q):
        lines.append(frozenset(y * q + x for y in range(q)))
    assert len(lines) == q * q + q
    for L in lines:
        assert len(L) == q
    # direction per line: slope m for y=mx+b, q for vertical
    linedir = [m for m in range(q) for b in range(q)] + [q] * q
    # pair -> (line, direction)
    pl = [[None] * N for _ in range(N)]
    pd = [[None] * N for _ in range(N)]
    for li, L in enumerate(lines):
        for a in L:
            for b in L:
                if a != b:
                    pl[a][b] = li
                    pd[a][b] = linedir[li]
    return N, lines, pl, pd

def census(q):
    """Full DFS census of all caps (sizes 0..q+1). Returns size->dict."""
    N, lines, pl, pd = build_ag(q)
    ALL = frozenset(range(N))
    stats = {k: {'count': 0, 'complete': 0, 'uhist': {}, 'joint': {}} for k in range(q + 2)}
    full_caps = {k: [] for k in (6, 7, 8)}
    members = []
    def rec(forbidden, covered_dirs, size, next_idx):
        u = (q + 1) - len(covered_dirs)
        comp = (forbidden | set(members)) == ALL
        st = stats[size]
        st['count'] += 1
        st['uhist'][u] = st['uhist'].get(u, 0) + 1
        if comp:
            st['complete'] += 1
        key = f"{u},{1 if comp else 0}"
        st['joint'][key] = st['joint'].get(key, 0) + 1
        if comp and size in full_caps:
            full_caps[size].append(' '.join(str(p) for p in sorted(members)))
        if size == q + 1:
            return
        for p in range(next_idx, N):
            if p in forbidden:
                continue
            nf = set(forbidden)
            nd = set(covered_dirs)
            for a in members:
                nf |= lines[pl[a][p]]
                nd.add(pd[a][p])
            members.append(p)
            rec(nf, nd, size + 1, p + 1)
            members.pop()
    rec(set(), set(), 0, 0)
    return stats, full_caps

def make_checkers(q):
    N, lines, pl, pd = build_ag(q)
    def cap_u_complete(ids):
        ids = list(ids)
        assert len(set(ids)) == len(ids)
        dirs = set()
        for a, b in itertools.combinations(ids, 2):
            dirs.add(pd[a][b])
        u = (q + 1) - len(dirs)
        covered = set()
        for a, b in itertools.combinations(ids, 2):
            covered |= lines[pl[a][b]]
        comp = (covered | set(ids)) == set(range(N))
        # cap property: no line contains 3 of the points
        cnt = {}
        for a, b in itertools.combinations(ids, 2):
            li = pl[a][b]
            cnt[li] = cnt.get(li, 0) + 1
        assert all(v <= 1 for v in cnt.values()), 'not a cap'
        return u, comp
    def is_cap(ids):
        ids = list(ids)
        for a, b, c in itertools.combinations(ids, 3):
            if pl[a][b] is not None:
                L = lines[pl[a][b]]
                if c in L:
                    return False
        return True
    return N, lines, pl, pd, cap_u_complete, is_cap

def conic_census_py(q):
    """Independent conic scan: iterate all coefficient 6-tuples, normalise by LAST
    nonzero coefficient = 1 (JS used first), rank test via minors."""
    N = q * q
    pts = [(x, y, 1) for y in range(q) for x in range(q)]
    pts += [(1, m, 0) for m in range(q)] + [(0, 1, 0)]
    total = len(pts)
    assert total == q * q + q + 1
    def det3(M):
        return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
                - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
                + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])) % q
    def rank3(M):
        if det3(M) != 0:
            return 3
        # any nonzero 2x2 minor?
        for i in range(3):
            for j in range(3):
                for (k, l) in ((0, 1), (0, 2), (1, 2)):
                    pass
        # simpler: nonzero entry -> rank>=1; nonzero 2-minor -> rank 2
        for i in range(3):
            for j in range(3):
                if M[i][j] % q != 0:
                    for i2 in range(i + 1, 3):
                        for j2 in range(3):
                            if j2 != j and (M[i][j] * M[i2][j2] - M[i][j2] * M[i2][j]) % q != 0:
                                return 2
        return 1 if any(M[i][j] % q != 0 for i in range(3) for j in range(3)) else 0
    seen = {}
    tuples = []
    # last-nonzero normalised
    for i in range(6):
        for rest in range(q ** 5):
            v = [0, 0, 0, 0, 0, 0]
            v[i] = 1
            r = rest
            for j in range(5, -1, -1):
                if j == i:
                    continue
                v[j] = r % q
                r //= q
            tuples.append(tuple(v))
    conics = set()
    for v in tuples:
        a, b, c, d, e, f = v
        M = [[2 * a, d, e], [d, 2 * b, f], [e, f, 2 * c]]
        if rank3(M) != 3:
            continue
        zeros = []
        for pi, (X, Y, Z) in enumerate(pts):
            if (a * X * X + b * Y * Y + c * Z * Z + d * X * Y + e * X * Z + f * Y * Z) % q == 0:
                zeros.append(pi)
        if len(zeros) == q + 1:
            key = frozenset(zeros)
            conics.add(key)
    out = []
    for z in conics:
        affine = tuple(sorted(p for p in z if p < N))
        t = len(z) - len(affine)
        out.append((affine, t))
    return out

def main():
    results = {}
    q = 7
    N, lines, pl, pd, cap_u_complete, is_cap = make_checkers(q)
    published = json.load(open(os.path.join(OUT, 'census_q7.json')))
    classify = json.load(open(os.path.join(OUT, 'classify_q7.json')))

    skip_v1 = '--skip-v1' in sys.argv
    if not skip_v1:
        stats, full_caps = census(q)
        v1 = {'ok': True}
        for k in range(q + 2):
            p = published['sizes'][str(k)]
            v1[k] = {
                'count': stats[k]['count'], 'pub_count': p['count'],
                'complete': stats[k]['complete'], 'pub_complete': p['complete'],
                'uhist': {str(a): b for a, b in sorted(stats[k]['uhist'].items())},
                'pub_uhist': p['uhist'],
                'joint': {a: b for a, b in sorted(stats[k]['joint'].items())},
                'pub_joint': p['joint'],
            }
            v1['ok'] = v1['ok'] and stats[k]['count'] == p['count'] \
                and stats[k]['complete'] == p['complete'] \
                and {str(a): b for a, b in stats[k]['uhist'].items()} == p['uhist'] \
                and {a: b for a, b in stats[k]['joint'].items()} == p['joint']
        for k in range(q + 2):
            v1[k]['joint_ok'] = v1[k]['joint'] == v1[k]['pub_joint']
            v1['ok'] = v1['ok'] and v1[k]['joint_ok']
        results['V1_census'] = {str(kk): vv for kk, vv in v1.items()}
        results['V1_census']['ok'] = v1['ok']
        # also compare complete cap lists for sizes 7,8 with published files
        pub7 = sorted(open(os.path.join(OUT, 'complete_caps_size7.txt')).read().strip().split('\n'))
        pub8 = sorted(open(os.path.join(OUT, 'complete_caps_size8.txt')).read().strip().split('\n'))
        mine7 = sorted(full_caps[7])
        mine8 = sorted(full_caps[8])
        results['V1_census']['complete7_list_ok'] = pub7 == mine7
        results['V1_census']['complete8_list_ok'] = pub8 == mine8
        results['V1_census']['ok'] = results['V1_census']['ok'] and pub7 == mine7 and pub8 == mine8
    else:
        results['V1_census'] = {'skipped': True}

    # V2 published lists re-check
    v2 = {}
    def check_list(fname, expect_u, expect_complete, label):
        linesf = [l for l in open(os.path.join(OUT, fname)).read().strip().split('\n') if l]
        ok = True
        us = {}
        ncomp = 0
        for l in linesf:
            ids = [int(x) for x in l.split()]
            if not is_cap(ids):
                ok = False
                break
            u, comp = cap_u_complete(ids)
            us[u] = us.get(u, 0) + 1
            if comp:
                ncomp += 1
        v2[label] = {'lines': len(linesf), 'u_hist': {str(a): b for a, b in sorted(us.items())},
                     'complete': ncomp, 'ok': ok and all(
                         (u == expect_u for u in us)) and (ncomp == len(linesf) if expect_complete else ncomp == 0)}
        return v2[label]
    check_list('complete_caps_size7.txt', 1, True, 'size7_complete_list')
    check_list('complete_caps_size8.txt', 0, True, 'size8_complete_list')
    check_list('secant_cuts_size6.txt', 2, True, 'secant_size6_list')
    # sample: u=0 complete
    samp = [l for l in open(os.path.join(OUT, 'nonconic_complete6_sample.txt')).read().strip().split('\n') if l]
    sok = True
    for l in samp:
        ids = [int(x) for x in l.split()]
        u, comp = cap_u_complete(ids)
        if not is_cap(ids) or u != 0 or not comp:
            sok = False
    v2['nonconic_sample'] = {'lines': len(samp), 'all_u0_complete_caps': sok}
    results['V2_lists'] = v2

    # V3 conic census
    cons = conic_census_py(q)
    perT = [0, 0, 0]
    E, P, S = [], [], []
    for affine, t in cons:
        perT[t] += 1
        (E if t == 0 else P if t == 1 else S).append(' '.join(str(x) for x in affine))
    sec_pub = sorted(open(os.path.join(OUT, 'secant_cuts_size6.txt')).read().strip().split('\n'))
    results['V3_conics'] = {
        'conics': len(cons), 'conics_ok': len(cons) == 16758,
        'perT': perT, 'perT_ok': perT == [6174, 2352, 8232],
        'E_cuts': len(E), 'P_cuts': len(P), 'S_cuts': len(S),
        'secant_set_equals_published': sorted(S) == sec_pub,
    }
    results['V3_conics']['ok'] = (results['V3_conics']['conics_ok'] and results['V3_conics']['perT_ok']
                                  and results['V3_conics']['secant_set_equals_published'])

    # E6/P6 counts
    def subkeys(cutstr, k):
        ids = [int(x) for x in cutstr.split()]
        return [' '.join(str(x) for x in c) for c in itertools.combinations(sorted(ids), k)]
    E6 = set()
    P6 = set()
    for c in E:
        E6.update(subkeys(c, 6))
    for c in P:
        P6.update(subkeys(c, 6))
    fc = classify['size6']['family_counts']
    results['V3_conics']['E6_count'] = len(E6)
    results['V3_conics']['P6_count'] = len(P6)
    results['V3_conics']['E6_P6_counts_ok'] = len(E6) == fc['E6'] and len(P6) == fc['P6']

    # V4 q=5
    q5 = 5
    N5, lines5, pl5, pd5, capu5, iscap5 = make_checkers(q5)
    cons5 = conic_census_py(q5)
    perT5 = [0, 0, 0]
    contained = set()
    for affine, t in cons5:
        perT5[t] += 1
        for c in itertools.combinations(affine, 4):
            contained.add(' '.join(str(x) for x in c))
    caps4 = 0
    comp4 = 0
    uhist = {}
    nonconf = 0
    for c in itertools.combinations(range(25), 4):
        if not iscap5(c):
            continue
        caps4 += 1
        u, comp = capu5(c)
        uhist[u] = uhist.get(u, 0) + 1
        if comp:
            comp4 += 1
        if ' '.join(str(x) for x in c) not in contained:
            nonconf += 1
    results['V4_q5'] = {
        'conics': len(cons5), 'conics_ok': len(cons5) == 3100,
        'perT': perT5, 'perT_ok': perT5 == [1000, 600, 1500],
        'caps4': caps4, 'caps4_ok': caps4 == 6500,
        'complete4': comp4, 'uhist': {str(a): b for a, b in sorted(uhist.items())},
        'uhist_ok': {str(a): b for a, b in sorted(uhist.items())} == {'0': 2000, '1': 3000, '2': 1500},
        'not_conic_contained': nonconf, 'all_conic_contained': nonconf == 0,
    }
    results['V4_q5']['ok'] = (results['V4_q5']['conics_ok'] and results['V4_q5']['caps4_ok']
                              and results['V4_q5']['uhist_ok'] and results['V4_q5']['all_conic_contained']
                              and comp4 == 0)

    # V5 cross-consistency
    s6 = published['sizes']['6']
    v5 = {
        'census_complete6': s6['complete'],
        'S6_plus_NC': fc['S6'] + fc['NC'],
        'census_uhist6': s6['uhist'],
        'family_uhist': {'0': fc['E6'] + fc['NC'], '1': fc['P6'], '2': fc['S6']},
    }
    v5['complete_ok'] = s6['complete'] == fc['S6'] + fc['NC']
    v5['uhist_ok'] = s6['uhist'] == v5['family_uhist']
    v5['size7_8_ok'] = (published['sizes']['7']['count'] == classify['size7_8_calibration']['size7_caps']
                        and published['sizes']['8']['count'] == classify['size7_8_calibration']['size8_caps'])
    v5['ok'] = v5['complete_ok'] and v5['uhist_ok'] and v5['size7_8_ok']
    results['V5_consistency'] = v5

    results['ALL_OK'] = (results['V1_census'].get('ok', False) if not skip_v1 else True) \
        and all(v2[k].get('ok', False) for k in v2 if k != 'nonconic_sample') \
        and v2['nonconic_sample']['all_u0_complete_caps'] \
        and results['V3_conics']['ok'] and results['V3_conics']['E6_P6_counts_ok'] \
        and results['V4_q5']['ok'] and results['V5_consistency']['ok']
    if skip_v1:
        results['ALL_OK'] = (all(v2[k].get('ok', False) for k in v2 if k != 'nonconic_sample')
                             and v2['nonconic_sample']['all_u0_complete_caps']
                             and results['V3_conics']['ok'] and results['V3_conics']['E6_P6_counts_ok']
                             and results['V4_q5']['ok'] and results['V5_consistency']['ok'])
    with open(os.path.join(OUT, 'verify_q7_out.json'), 'w') as fh:
        json.dump(results, fh, indent=1, sort_keys=True)
        fh.write('\n')
    print(json.dumps({'ALL_OK': results['ALL_OK']}, indent=1))
    for k, v in results.items():
        if isinstance(v, dict) and 'ok' in v:
            print(k, 'ok =', v['ok'])

if __name__ == '__main__':
    main()
