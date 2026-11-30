#!/usr/bin/env python
"""Independent local analysis of the W(3,7) 3-ovoid near-misses (K1474).

Builds W(3,7) = GQ(7,7) from scratch (symplectic form on GF(7)^4), verifies it,
re-verifies explicit near-miss configurations taken from the prior run's
bestz_m3_*.bin certificates, exhaustively checks all 1/2/3-flips supported in
the tangent plane p^perp (57 points), and derives the plane/tangent-plane
counting constraints for a hypothetical 3-ovoid.

Outputs result.json in this directory.
"""
import itertools
import json
import os
import struct
from collections import Counter

Q = 7
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.abspath(os.path.join(HERE, '..', '..',
                                   'w35-2ovoid-class-20261201', 'independent_w37_m3'))


# ---------------------------------------------------------------- board
def norm(v):
    for c in v:
        if c % Q:
            inv = pow(c, Q - 2, Q)
            return tuple((x * inv) % Q for x in v)
    return None


POINTS = sorted({norm(v) for v in itertools.product(range(Q), repeat=4) if any(v)})
PIDX = {p: i for i, p in enumerate(POINTS)}
NP = len(POINTS)


def form(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def build_lines():
    lines = set()
    for i, p in enumerate(POINTS):
        for j in range(i + 1, NP):
            q = POINTS[j]
            if form(p, q) != 0:
                continue
            L = frozenset(
                PIDX[norm(tuple((a * p[k] + b * q[k]) % Q for k in range(4)))]
                for a in range(Q) for b in range(Q) if (a, b) != (0, 0))
            assert len(L) == Q + 1
            lines.add(L)
    return sorted(lines, key=sorted)


LINES = build_lines()
LINES_AT = [[] for _ in range(NP)]
for _li, _L in enumerate(LINES):
    for _v in _L:
        LINES_AT[_v].append(_li)
PERP = [[j for j in range(NP) if form(POINTS[i], POINTS[j]) == 0] for i in range(NP)]
NBR = [set(PERP[i]) - {i} for i in range(NP)]


def verify_board():
    out = {}
    out['points'] = NP
    out['lines'] = len(LINES)
    out['line_sizes'] = sorted({len(L) for L in LINES})
    out['lines_per_point'] = sorted({len(LINES_AT[i]) for i in range(NP)})
    out['neighbors'] = sorted({len(NBR[i]) for i in range(NP)})
    lam = mu = None
    lset, mset = set(), set()
    for i in range(NP):
        for j in range(i + 1, NP):
            c = len(NBR[i] & NBR[j])
            if form(POINTS[i], POINTS[j]) == 0:
                lset.add(c)
            else:
                mset.add(c)
    out['lambda_set'] = sorted(lset)
    out['mu_set'] = sorted(mset)
    out['perp_sizes'] = sorted({len(PERP[i]) for i in range(NP)})
    # p^perp == union of the 8 lines through p
    ok = True
    for i in range(NP):
        u = {i}
        for li in LINES_AT[i]:
            u |= LINES[li]
        ok = ok and (u == set(PERP[i]))
    out['perp_equals_pencil_union'] = ok
    out['srg'] = 'srg(400,56,6,8)' if (
        out['points'] == 400 and out['lines'] == 400 and out['line_sizes'] == [8]
        and out['lines_per_point'] == [8] and out['lambda_set'] == [6]
        and out['mu_set'] == [8] and out['perp_sizes'] == [57] and ok) else 'MISMATCH'
    return out


BOARD = verify_board()


# ---------------------------------------------------------------- certificates
def read_records(path):
    data = open(path, 'rb').read()
    recs, pos = [], 0
    while pos + 420 <= len(data):
        seed, fval, step, size = struct.unpack_from('<iiqi', data, pos)
        pos += 20
        bits = list(data[pos:pos + 400])
        pos += 400
        recs.append((seed, fval, step, size, bits))
    return recs


def remap(bits_json_order, json_points):
    """json_points[i] is the coordinate tuple of bit i; return bits in POINTS order."""
    out = [0] * NP
    for i, b in enumerate(bits_json_order):
        if b:
            out[PIDX[tuple(json_points[i])]] = 1
    return out


def eval_bits(bits):
    cnt = [sum(bits[v] for v in L) for L in LINES]
    bad = [li for li, c in enumerate(cnt) if c != 3]
    F = 4 * sum((c - 3) ** 2 for c in cnt)
    return cnt, bad, F


def structure(bits):
    size = sum(bits)
    cnt, bad, F = eval_bits(bits)
    hist = dict(sorted(Counter(cnt).items()))
    common = None
    if bad:
        common = set(LINES[bad[0]])
        for li in bad[1:]:
            common &= set(LINES[li])
    p = common.pop() if common and len(common) == 1 else None
    # re-add for reporting
    common = None
    if bad:
        c2 = set(LINES[bad[0]])
        for li in bad[1:]:
            c2 &= set(LINES[li])
        common = sorted(c2)
    return dict(size=size, F=F, line_hist=hist, bad_lines=len(bad),
                bad_line_sizes=sorted({cnt[li] for li in bad}),
                common_points=common, perp_size=(len(PERP[common[0]]) if len(common) == 1 else None),
                in_perp_p=(sum(bits[q] for q in PERP[common[0]]) if len(common) == 1 else None),
                p_in_S=(bits[common[0]] if len(common) == 1 else None))


def load_json_points():
    d = json.load(open(os.path.join(SRC, 'board.json')))
    return d['points'], d['lines']


def pick_certificates():
    json_points, _ = load_json_points()
    assert sorted(map(tuple, json_points)) == POINTS, 'board point sets differ'
    recA = recB = None
    n_rec = 0
    for fn in sorted(os.listdir(SRC)):
        if not (fn.startswith('bestz_m3_p1_') and fn.endswith('.bin')):
            continue
        for seed, fval, step, size, bits in read_records(os.path.join(SRC, fn)):
            n_rec += 1
            B = remap(bits, json_points)
            st = structure(B)
            assert st['F'] == fval == 32 and st['size'] == size and st['bad_lines'] == 8
            assert len(st['common_points']) == 1
            assert st['line_hist'] == ({2: 8, 3: 392} if size == 149 else {3: 392, 4: 8})
            assert st['in_perp_p'] == (9 if size == 149 else 32)
            assert st['p_in_S'] == (size == 149)
            if size == 151 and recA is None:
                recA = (fn, seed, B, st)
            if size == 149 and recB is None:
                recB = (fn, seed, B, st)
    return recA, recB, n_rec


RECA, RECB, NREC = pick_certificates()


# ---------------------------------------------------------------- local flips
def flip_search(bits, p, maxk=3):
    Nset = list(PERP[p])
    cnt = [sum(bits[v] for v in L) for L in LINES]
    badset = {li for li in range(len(LINES)) if cnt[li] != 3}
    results = {}
    for k in (1, 2, 3):
        if k > maxk:
            break
        best = None
        arg = None
        n_neg = n_zero = n_ok = 0
        bb = None
        barg = None
        for comb in itertools.combinations(Nset, k):
            for signs in itertools.product((1, -1), repeat=k):
                if not all((s == 1 and bits[v] == 0) or (s == -1 and bits[v] == 1)
                           for v, s in zip(comb, signs)):
                    continue
                n_ok += 1
                net = {}
                for v, s in zip(comb, signs):
                    for li in LINES_AT[v]:
                        net[li] = net.get(li, 0) + s
                d = 0
                nb = 0
                for li, dn in net.items():
                    c = cnt[li]
                    d += 4 * (((c + dn - 3) ** 2) - ((c - 3) ** 2))
                    if c + dn != 3:
                        nb += 1
                nb += sum(1 for li in badset if li not in net)
                if d < 0:
                    n_neg += 1
                elif d == 0:
                    n_zero += 1
                if best is None or d < best:
                    best, arg = d, (comb, signs, nb)
                elif d == best and nb < arg[2]:
                    arg = (comb, signs, nb)
                if bb is None or nb < bb:
                    bb, barg = nb, (comb, signs, d)
        results['k%d' % k] = dict(
            flip_sets_checked=n_ok, min_delta_F=best, argmin=arg,
            min_bad_lines=bb, argmin_bad=barg,
            n_delta_negative=n_neg, n_delta_zero=n_zero,
            all_delta_ge_24=(best is not None and best >= 24))
    return results


# analytic local-minimum theorem: every x in p^perp\{p} lies on exactly one bad
# line and seven otherwise-correct lines, and those seven lines meet p^perp only
# in x, so any flip set supported in p^perp changes F by 24*r + 28*a (>=0),
# where r/a are the numbers of removals/additions away from p; flipping p costs 96.
def local_theorem(bits, p, tag):
    cnt = [sum(bits[v] for v in L) for L in LINES]
    ok_bad = True
    ok_ext = True
    for x in PERP[p]:
        if x == p:
            continue
        bad_here = [li for li in LINES_AT[x] if cnt[li] != 3]
        ext = [li for li in LINES_AT[x] if cnt[li] == 3]
        ok_bad = ok_bad and len(bad_here) == 1
        ok_ext = ok_ext and len(ext) == 7
        # the 7 correct lines through x meet p^perp only in x
        for li in ext:
            ok_ext = ok_ext and (len(set(LINES[li]) & set(PERP[p])) == 1)
    formula = ('Delta F = 24*r + 28*a (r removals, a additions, points != p); flipping p: +96'
               if tag == 'type_A' else
               'Delta F = 24*a + 28*r (a additions, r removals, points != p); flipping p: +96')
    return dict(every_point_of_pencil_on_exactly_one_bad_line=ok_bad,
                every_point_has_seven_correct_lines=ok_ext,
                delta_formula=formula,
                min_nontrivial_delta=24)


def plane_analysis(bits, p):
    size = sum(bits)
    ph = Counter()
    val = [sum(bits[q] for q in PERP[x]) for x in range(NP)]
    for x in range(NP):
        ph[val[x]] += 1
    through_p = sorted(val[x] for x in PERP[p])
    off = [x for x in range(NP) if x not in set(PERP[p])]
    # all 400 planes are tangent planes Pi_x = x^perp.
    off_ok = all(val[x] == 24 - 7 * bits[x] for x in off)
    c = 25 if size == 151 else 23
    pen_ok = all(val[x] == c - 7 * bits[x] for x in PERP[p] if x != p)
    return dict(
        plane_histogram_all_400=dict(sorted(ph.items())),
        planes_through_p_count=len(through_p),
        planes_through_p_values=sorted(set(through_p)),
        planes_through_p_histogram=dict(sorted(Counter(through_p).items())),
        tangent_plane_at_p=val[p],
        off_pencil_343_planes_all_in_17_24=off_ok,
        off_pencil_identity='|S cap Pi_x| = 24 - 7*[x in S] for x not on a bad line',
        pencil_identity=('%d - 7*[x in S]' % c),
        pencil_identity_verified=pen_ok,
        pencil_has_no_required_value=not any(v in (17, 24) for v in through_p))


def local_extension_bound(bits, p, st):
    # S' agreeing with S outside p^perp
    size = st['size']
    inside = st['in_perp_p']
    outside = size - inside
    n_p = 150 - outside  # forced tangent-plane value of S'
    return dict(size=size, inside_p_perp=inside, outside_p_perp=outside,
                forced_inside_for_3ovoid=n_p,
                required_tangent_plane_values=[17, 24],
                forced_outside_for_3ovoid=[150 - 17, 150 - 24],
                contradiction=(n_p not in (17, 24)),
                min_distance_to_a_3ovoid=min(
                    abs(inside - 24) + abs(outside - 126),
                    abs(inside - 17) + abs(outside - 133)))


RESULT = {
    'board': BOARD,
    'near_miss_regenerated': RECA is not None and RECB is not None,
    'near_miss_provenance': (
        're-verified explicit certificates from the prior run '
        '(research/experiments/w35-2ovoid-class-20261201/independent_w37_m3/bestz_m3_p1_*.bin), '
        'remapped by coordinates onto this independently built board; not re-searched'),
    'certificates_scanned': NREC,
    'type_A': dict(file=RECA[0], seed=RECA[1], **RECA[3]),
    'type_B': dict(file=RECB[0], seed=RECB[1], **RECB[3]),
    'local_search': {},
    'local_theorem': {},
    'plane_constraints': {},
    'conclusion': {},
}

for tag, rec in (('type_A', RECA), ('type_B', RECB)):
    bits, st = rec[2], rec[3]
    p = st['common_points'][0]
    RESULT['local_search'][tag] = dict(p=p, **flip_search(bits, p, 3))
    RESULT['local_theorem'][tag] = local_theorem(bits, p, tag)
    RESULT['plane_constraints'][tag] = dict(
        p=p, **plane_analysis(bits, p), **local_extension_bound(bits, p, st))

# general 3-ovoid plane identity, verified against a known 2-ovoid (m=2 analogue)
def verify_plane_lemma():
    """For an m-ovoid, |S cap q^perp| = m*(q+1) + (1-(q+1))*[q in S] = 24 - 7[q in S] for m=3."""
    try:
        txt = open(os.path.join(SRC, '..', 'independent_w37_m2',
                                'sol_m2_seed1.txt')).read()
        bits400 = [int(ch) for ch in txt if ch in '01']
        assert len(bits400) == 400
        # this file is in the p1-style point order; map through board.json
        json_points, _ = load_json_points()
        bits = remap(bits400, json_points)
        cnt, bad, F = eval_bits(bits)
        vals = Counter(sum(bits[q] for q in PERP[x]) for x in range(NP))
        hist = Counter(cnt)
        ok = (hist == {2: 400} and sum(bits) == 100 and set(vals) == {9, 16}
              and vals[9] == 100 and vals[16] == 300)
        return dict(verified=ok, size=sum(bits), line_hist=dict(sorted(hist.items())),
                    plane_hist=dict(sorted(vals.items())),
                    identity='m-ovoid: |S cap q^perp| = m*8 - 7*[q in S] (=> 9/16 for m=2, 17/24 for m=3)')
    except Exception as e:  # pragma: no cover
        return dict(verified=False, error=str(e))


RESULT['plane_constraints']['m2_sanity_check'] = verify_plane_lemma()

A = RESULT['plane_constraints']['type_A']
Bp = RESULT['plane_constraints']['type_B']
RESULT['conclusion'] = dict(
    local_repair_possible=False,
    local_repair_reason=(
        'every point of p^perp\\{p} lies on exactly one bad line and on seven correct lines, '
        'and those seven meet p^perp only in that point. Hence flips supported in p^perp change F by '
        '24r+28a (type A) or 24a+28r (type B), both >= 0; the exhaustive 1/2/3-flip search finds no '
        'improvement (no F=0, no fewer than 8 bad lines).'),
    arbitrary_depth_local_repair_possible=False,
    arbitrary_depth_reason=(
        'F=0 forces |S|=150 (8|S| = 3*400). A 3-ovoid has |S cap q^perp| = 24 - 7*[q in S] in {17,24}. '
        'For type A, |S| - |S cap p^perp| = 151-32 = 119, but 150-17=133 and 150-24=126; for type B, '
        '149-9 = 140. Since flips inside p^perp change |S| and |S cap p^perp| by the same amount, no '
        'configuration agreeing with S off p^perp can be a 3-ovoid.'),
    plane_constraints_exclude_local_extension=True,
    plane_constraints_exclude_global_3ovoid=False,
    plane_constraints_reason=(
        'all 343 planes not containing p automatically satisfy |S cap Pi_x| = 24 - 7*[x in S] in {17,24}; '
        'all 57 planes through p are off (type A: 18 on 32 planes, 25 on 24, 32 on 1; type B: 9 on 1, 16 on 8, '
        '23 on 48), none is 17 or 24. '
        'But the total 150*17+250*24 = 8550 = 150*57 and the per-point identity are consistent, so the plane '
        'system excludes only the local extension, not a 3-ovoid elsewhere.'),
    verdict=('near-misses are strict local minima of arbitrarily large depth inside the tangent plane, '
             'but not local obstructions to a global 3-ovoid; existence of a 3-ovoid of W(3,7) remains open'),
    k1474_comparison=(
        'K1474 reports min 2-flip increase +52. The exhaustive pairwise 2-flip minimum computed here is '
        '+48 (two removals from two distinct bad lines: 2*(-4) + 14*4 = 48); +52 is what one gets by '
        'two greedy sequential +24/+28 flips. Either way no 2-flip lowers F.'),
    bad_lines_lower_bound=(
        'no modification supported in p^perp reduces the number of bad lines below 8: adding/removing p '
        'leaves exactly the same 8 bad lines (values 5/1 instead of 4/2), and every other flip creates '
        '7 new bad lines while fixing at most one.'),
)
RESULT['conclusion']['min_distance_to_3ovoid'] = {
    'type_A': A['min_distance_to_a_3ovoid'], 'type_B': Bp['min_distance_to_a_3ovoid']}

with open(os.path.join(HERE, 'result.json'), 'w') as f:
    json.dump(RESULT, f, indent=1, default=str)

# console summary
print(json.dumps(BOARD, indent=1))
print('records scanned:', NREC)
for tag in ('type_A', 'type_B'):
    st = RESULT[tag]
    print(tag, 'seed', st['seed'], 'size', st['size'], 'F', st['F'],
          'hist', st['line_hist'], 'bad sizes', st['bad_line_sizes'],
          'p', st['common_points'], 'p in S', st['p_in_S'], '|S cap p^perp|', st['in_perp_p'])
    for k, v in RESULT['local_search'][tag].items():
        if k.startswith('k'):
            print('  ', k, 'checked', v['flip_sets_checked'], 'min dF', v['min_delta_F'],
                  'argmin', v['argmin'], 'min bad', v['min_bad_lines'], 'neg', v['n_delta_negative'])
    print('   plane all:', RESULT['plane_constraints'][tag]['plane_histogram_all_400'])
    print('   planes thru p:', RESULT['plane_constraints'][tag]['planes_through_p_histogram'])
    print('   off-pencil 343 all 17/24:', RESULT['plane_constraints'][tag]['off_pencil_343_planes_all_in_17_24'],
          '| pencil identity', RESULT['plane_constraints'][tag]['pencil_identity'],
          RESULT['plane_constraints'][tag]['pencil_identity_verified'],
          '| pencil has no 17/24:', RESULT['plane_constraints'][tag]['pencil_has_no_required_value'])
    print('   forced inside:', RESULT['plane_constraints'][tag]['forced_inside_for_3ovoid'],
          '| min distance:', RESULT['plane_constraints'][tag]['min_distance_to_a_3ovoid'])
    print('   local theorem:', RESULT['local_theorem'][tag])
print('m2 sanity:', RESULT['plane_constraints']['m2_sanity_check'])
