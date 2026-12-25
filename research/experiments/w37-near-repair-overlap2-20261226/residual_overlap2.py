"""Static residual analysis of the overlap-2 seed and exhaustive small-radius checks.

Writes residual_overlap2.json.
"""
import os, sys, json, time
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from geom import build_geometry, point_loads, analyze_seed, M_O2, M_O3

def main():
    t0 = time.time()
    pts, lines, y0, lset, lop, pindex = build_geometry()
    s = analyze_seed('o2', M_O2, pts, lines, y0, lset, lop, pindex)
    E, Zfree, U, D = s['E'], s['Zfree'], s['U'], set(s['D'])
    def pat(li):
        L = lset[li]
        return (sum(1 for e in E if L & lset[e]), len(L & D))
    out = {'seed': 'o2', 'E': E, 'D': sorted(D), 'notes': []}
    for name, grp in [('Y0', y0), ('Zfree', Zfree), ('U', U)]:
        out[name] = {'size': len(grp), 'D_count_hist': dict(sorted(Counter(pat(li)[1] for li in grp).items())),
                     'pattern_hist_hits_any_E': {str(k): v for k, v in sorted(Counter(pat(li)[0] for li in grp).items())}}
    u2 = [li for li in U if pat(li)[1] == 2]
    assert len(u2) == 8, 'expected exactly 8 U lines meeting both E lines twice'
    cov = Counter()
    for li in u2:
        for p in lset[li] & D:
            cov[p] += 1
    assert set(cov) == D and all(cov[p] == 1 for p in D)
    z0 = [li for li in Zfree if pat(li)[1] == 0]
    out['eight_double_D_U_lines'] = u2
    out['double_D_lines_partition_D'] = True
    out['Zfree_lines_D_disjoint_count'] = len(z0)
    out['Zfree_lines_hit_D_once'] = [li for li in Zfree if pat(li)[1] == 1]
    out['lower_bound_argument'] = [
        'Let R subset Zfree be removed (r=|R|), A subset U be added (a=|A|).',
        'Every added line can hit D only in D = L103 union L117 with 103,117 skew, so |A cap D| <= 2 per line.',
        'Total D-incidence demanded from A is 16 + s, s = sum_{l in R} |l cap D| >=0, hence 2a >= 16+s >=16 => a>=8.',
        'Cardinality: 98-r+a=100 => a=r+2, so r>=6 and edits r+a=2r+2>=14.',
        'For r=6 (a=8): equality forces s=0 and every added line hits D twice, so A={5,19,99,114,185,235,328,378}.',
        'This fixed A has point loads 1 on 64 distinct points (16 in D +48 off D); any R line is from Zfree disjoint D,' ,
        'so all 8 points of any candidate R line must lie in the 48-point off-D support of A. No Zfree line does.',
        'Hence r=6 is impossible. Combined with r>=6, edits>=16 for every repair (and K=14 UNSAT).',
    ]
    # exhaustive r=6 check
    A0 = u2
    b = point_loads(lines, A0)
    assert set(b) == {0, 1}
    cands = [li for li in z0 if all(b[p] > 0 for p in lset[li])]
    out['r6_fixed_A'] = A0
    out['r6_A_point_load_hist'] = {str(k): v for k, v in sorted(Counter(b).items())}
    out['r6_candidate_R_lines_in_A_offD_support'] = cands
    out['r6_exhaustively_impossible'] = (cands == [])
    # best 100-line supersets of Zfree (no removals; not a valid target, only residual benchmark)
    best = None; hist = Counter()
    Zmeas = point_loads(lines, Zfree)
    for i, a in enumerate(U):
        for c in U[i + 1:]:
            ld = point_loads(lines, Zfree + [a, c])
            l1 = sum(abs(x - 2) for x in ld)
            hist[l1] += 1
            if best is None or l1 < best[0]:
                best = (l1, (a, c))
    out['Zfree_L1'] = sum(abs(x - 2) for x in Zmeas)
    out['Zfree_L2sq'] = sum((x - 2) ** 2 for x in Zmeas)
    out['best_100_line_superset_of_Zfree'] = {'min_L1': best[0], 'one_argmin_added_pair': list(best[1]),
                                              'L1_histogram_of_all_C(202,2)_supersets': dict(sorted(hist.items()))}
    out['elapsed_s'] = round(time.time() - t0, 3)
    json.dump(out, open(os.path.join(HERE, 'residual_overlap2.json'), 'w'), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k not in ('lower_bound_argument', 'Zfree_lines_hit_D_once')}, indent=1))
    print('wrote residual_overlap2.json')

if __name__ == '__main__':
    main()
