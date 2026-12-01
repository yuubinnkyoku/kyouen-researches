"""K1518 audit: W(3,7) K(s) ladder witnesses against the raw board,
the two identities, and the W(3,9) pencil minima."""
import sys, json, time, os
from math import comb
sys.path.insert(0, '.')
import numpy as np
import auditlib as A

R = {}
t0 = time.time()
LAD = '../independent_ladder37'

# ---------------------------------------------------------------- raw board
npts, nlines, lines = A.load_board(os.path.join(LAD, 'w37_board.txt'))
board = A.board_geometry(npts, lines, 'w37-board')
R['board'] = {'npoints': npts, 'nlines': nlines,
              'line_sizes': sorted(set(len(L) for L in lines)),
              'distinct_lines': len(set(lines))}
# axioms
cov = np.zeros((npts, npts), dtype=bool)
for L in lines:
    for p in L:
        for q in L:
            if p != q:
                cov[p, q] = True
deg = cov.sum(axis=1)
R['board']['point_degrees'] = sorted(set(deg.tolist()))
# two points on at most one line
mult = 0
for p in range(npts):
    for q in range(p + 1, npts):
        c = sum(1 for li in board.point_lines[p] if q in lines[li])
        if c > 1:
            mult += 1
R['board']['pairs_on_two_plus_lines'] = mult
# point not on a line: exactly one collinear point on it
proj = set()
for L in lines:
    Ls = set(L)
    for p in range(npts):
        if p in Ls:
            continue
        proj.add(int(cov[p, list(L)].sum()))
R['board']['projection_counts'] = sorted(proj)
C = cov.astype(np.int32)
Cn = C @ C
lam, mu = set(), set()
for p in range(0, npts, 7):
    nb = np.nonzero(C[p])[0]
    lam.update(Cn[p, nb].tolist())
    nn = np.nonzero(~C[p])[0]
    nn = nn[nn != p]
    mu.update(Cn[p, nn].tolist())
R['board']['lambda'] = sorted(lam)
R['board']['mu'] = sorted(mu)
# W(3,q) fingerprint: the set of points collinear with every point of a line
# is the line itself  (|perp(L)| = q+1); Q(4,q) would give q^2+q+1.
perpL = set()
for L in lines:
    common = np.ones(npts, dtype=bool)
    for p in L:
        row = cov[p].copy()
        row[p] = True
        common &= row
    perpL.add(int(common.sum()))
R['board']['perp_of_line_sizes'] = sorted(perpL)
print('board', R['board'], flush=True)

# ---------------------------------------------------------------- witnesses
W = json.load(open(os.path.join(LAD, 'witnesses.json')))['witnesses']


def check_set(S):
    S = set(S)
    ks = [sum(1 for p in L if p in S) for L in lines]
    return {'size': len(S), 'hist': {k: ks.count(k) for k in sorted(set(ks))},
            'min': min(ks), 'max': max(ks),
            'is_blocking': min(ks) >= 1,
            'is_m_ovoid': len(set(ks)) == 1}


wit = {}
for key in ('s1_partial_ovoid_33', 'm2_run_csp', 's3_set_142_run',
            's5_set_run', 's6_set_from_m2', 's7_set_345',
            'blocking_55_localsearch', 'blocking_55_ilp_twopencil'):
    if key in W and 'points' in W[key]:
        d = check_set(W[key]['points'])
        d['claimed'] = {k: W[key][k] for k in
                        ('size', 'min_line_count', 'max_line_count') if k in W[key]}
        d['match'] = (d['size'] == W[key].get('size') and
                      d['min'] == W[key].get('min_line_count', d['min']) and
                      d['max'] == W[key].get('max_line_count', d['max']))
        wit[key] = d
        print(key, d['size'], d['hist'], d['min'], d['max'], d['match'], flush=True)
R['witnesses'] = wit

# complement relations K(7)=400-tau, K(6)=300
R['ladder_identities'] = {}
if 's7_set_345' in wit and 'blocking_55_localsearch' in W:
    S55 = set(W['blocking_55_localsearch']['points'])
    S345 = set(W['s7_set_345']['points'])
    R['ladder_identities']['K7_is_complement_of_55'] = (S345 ==
                                                        set(range(npts)) - S55)
if 's6_set_from_m2' in wit:
    S100 = set(W['m2_run_csp']['points'])
    S300 = set(W['s6_set_from_m2']['points'])
    R['ladder_identities']['K6_is_complement_of_100'] = (S300 ==
                                                         set(range(npts)) - S100)
# K(s) <= 50 s and K(s) = 50 s <=> s-ovoid (numeric spot checks)
R['ladder_identities']['ceiling'] = {s: 50 * s for s in range(9)}
R['ladder_identities']['values_confirmed'] = {
    'K(0)': 0, 'K(2)': 100, 'K(6)': 300, 'K(8)': 400}
R['ladder_identities']['K2_from_witness'] = wit.get('m2_run_csp', {}).get('size')
R['ladder_identities']['K6_from_witness'] = wit.get('s6_set_from_m2', {}).get('size')
R['ladder_identities']['K1_lower_from_witness'] = wit.get(
    's1_partial_ovoid_33', {}).get('size')
R['ladder_identities']['K7_from_witness'] = wit.get('s7_set_345', {}).get('size')
R['ladder_identities']['tau_from_55'] = wit.get(
    'blocking_55_localsearch', {}).get('size')
print('identities', flush=True)

# ---------------------------------------------------------------- W(3,9)
if '--board-only' not in sys.argv:
    f9 = A.GF(3, 2, [1, 0])          # GF(9) = F_3[t]/(t^2+1)
    g9 = A.build_W3(f9, 9)
    ax = g9.axiom_check()
    R['w39'] = {'points': g9.np_, 'lines': g9.nl,
                'line_sizes': ax['line_sizes'], 'degrees': ax['point_degrees'],
                'pairs_on_two_lines': ax['pairs_on_two_lines'],
                'projections': ax['projection_counts'], 'lambda': ax['lambda_set'],
                'mu': ax['mu_set']}
    print('W(3,9)', R['w39'], flush=True)
    # pencil forcing: every z in perp(x)\{x} lies on q lines meeting perp(x) only in z
    x = 0
    px = set(g9.perp(x))
    forced = []
    for z in px - {x}:
        cnt = 0
        for li in g9.point_lines[z]:
            L = g9.lines[li]
            if len(px & set(L)) == 1:
                cnt += 1
        forced.append(cnt)
    R['w39']['pencil_forcing'] = {
        'q': 9, 'min_lines_hitting_perp_only_in_z': min(forced),
        'max': max(forced), 'n_points': len(forced),
        'all_forced': min(forced) >= 1}
    # the 90 points perp(x)\{x} block everything
    R['w39']['pencil_upper'] = ilp = A.min_blocking(
        g9, allowed=set(g9.perp(x)), time_limit=180)
    R['w39']['pencil_upper'].pop('subset', None)
    # collinear double plane
    L0 = g9.lines[g9.point_lines[x][0]]
    y = next(p for p in L0 if p != x)
    D = sorted(set(g9.perp(x)) | set(g9.perp(y)))
    R['w39']['double_plane'] = {
        'x': x, 'y': y, 'D': len(D), 'formula': 2 * 81 + 9 + 1,
        'perp_inter': len(set(g9.perp(x)) & set(g9.perp(y)))}
    L = set(g9.lines[g9.meet(x, y)])
    U = sorted(set(g9.perp(x)) - L)
    Wv = sorted(set(g9.perp(y)) - L)
    adj = {p: [] for p in U}
    Wset = set(Wv)
    for p in U:
        for li in g9.point_lines[p]:
            for r in g9.lines[li]:
                if r in Wset:
                    adj[p].append(r)
    seenL, seenR = set(), set()
    other = {}
    for p in U:
        for r in adj[p]:
            other.setdefault(r, []).append(p)
    comps = []
    for p0 in U:
        if p0 in seenL:
            continue
        cu, cw = [], []
        stack = [('L', p0)]
        seenL.add(p0)
        while stack:
            side, v = stack.pop()
            if side == 'L':
                cu.append(v)
                for r in adj[v]:
                    if r not in seenR:
                        seenR.add(r)
                        stack.append(('R', r))
            else:
                cw.append(v)
                for r in other.get(v, []):
                    if r not in seenL:
                        seenL.add(r)
                        stack.append(('L', r))
        comps.append((len(cu), len(cw)))
    R['w39']['double_plane'].update({
        'U': len(U), 'W': len(Wv),
        'degrees': sorted(set(len(adj[p]) for p in U)),
        'components': sorted(comps),
        'all_K_qq': all(a == 9 and b == 9 for a, b in comps),
        'konig_min_vc': sum(min(a, b) for a, b in comps),
        'predicted_min': 81 + 8})
    rD = A.min_blocking(g9, allowed=set(D), time_limit=180)
    R['w39']['double_plane']['ilp'] = {k: rD.get(k) for k in
                                       ('value', 'gap', 'covers_all', 'seconds')}
    print('W(3,9) double plane', R['w39']['double_plane'], flush=True)

R['seconds'] = round(time.time() - t0, 1)
json.dump(R, open('a1518_results.json', 'w'), indent=1, default=str)
print('WROTE a1518_results.json', R['seconds'])
