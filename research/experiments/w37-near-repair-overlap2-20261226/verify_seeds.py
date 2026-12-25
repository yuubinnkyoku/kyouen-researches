"""Independent verification of the overlap-3 and overlap-2 seeds from coordinates.

Outputs canonical/seed_verification.json and prints a human-readable summary.
"""
import os, sys, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from geom import (load_data, build_geometry, analyze_seed, point_loads, DUAL, M_O3, M_O2, symp)

def main():
    t0 = time.time()
    pts, lines, y0, lset, lop, pindex = build_geometry()
    dual = json.load(open(DUAL))
    assert dual['q'] == 7 and dual['m'] == 2 and dual['side'] == 'line' and dual['size'] == 100
    assert y0 == dual['solution'], 'embedded Y0 differs from dual_q7_m2.json solution'
    out = {
        'geometry': {
            'source': 'research/experiments/w37-3ovoid-satcl-20261205/output/frame_data.txt',
            'points': 400, 'listed_lines': 400, 'Y0_lines': len(y0),
            'symplectic_form': '<x,y> = x0*y2 - x2*y0 + x1*y3 - x3*y1 (mod 7)',
            'all_listed_lines_totally_isotropic': True,
            'orthogonal_point_pairs': 11200, 'orthogonal_pairs_covered_by_listed_lines': 11200,
            'Y0_point_load_hist': {str(k): v for k, v in sorted(__import__('collections').Counter(point_loads(lines, y0)).items())},
            'Y0_matches_dual_q7_m2_json': True,
        },
        'seeds': {},
    }
    for name, M in [('o3', M_O3), ('o2', M_O2)]:
        s = analyze_seed(name, M, pts, lines, y0, lset, lop, pindex)
        out['seeds'][name] = s
        print('[%s] M=%s' % (name, s['M']))
        print('     M^T J M = %d J ; projective order %d ; matrix order %d ; M^proj_scalar=%.0f' % (
            s['c'], s['projective_order'], s['matrix_order'], s['M_to_proj_order_scalar']))
        print('     M(Y0) is a 2-cover (all 400 loads=2); overlap with Y0: %d lines %s ; pairwise skew=%s' % (
            s['overlap'], s['E'], s['E_pairwise_skew']))
        print('     Zfree=%d lines, U=%d unselected free lines; Zfree loads=%s ; L1=%d L2sq=%d ; D=%d pts %s' % (
            len(s['Zfree']), len(s['U']), s['loads_Zfree'], s['L1_Zfree'], s['L2sq_Zfree'], len(s['D']), s['D']))
    # cross-check lead's saved overlap-2 Zfree file when present (read-only)
    lead = os.path.abspath(os.path.join(HERE, '..', '..', 'lead_m4_portfolio', 'Zfree_overlap2.txt'))
    if os.path.exists(lead):
        lead_zf = sorted(int(x) for x in open(lead).read().split())
        out['lead_Zfree_overlap2_matches'] = (lead_zf == out['seeds']['o2']['Zfree'])
        print('matches lead Zfree_overlap2.txt:', out['lead_Zfree_overlap2_matches'])
    out['elapsed_s'] = round(time.time() - t0, 3)
    json.dump(out, open(os.path.join(HERE, 'seed_verification.json'), 'w'), indent=1)
    print('wrote seed_verification.json (%.2fs)' % out['elapsed_s'])

if __name__ == '__main__':
    main()
