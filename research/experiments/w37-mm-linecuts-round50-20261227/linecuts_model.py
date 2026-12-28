"""Round50 integrated fixed-MM CP-SAT model: enh2 + r47new + r48deep6 + 36 linecuts.

The 36 line-level equalities are read from the tracked round49 artifact
w37-idx3-math-round49-20261227/linecuts_validation.json (copied verbatim into
this scratch directory as linecuts_validation_snapshot.json, SHA256 checked).

For each cut we RE-DERIVE the weight vector from its 4-point set pts:
    w_l = |h2[l] cap pts|,   l = 0..371 (candidate lines),
assert that it equals the snapshot weights, that pts subset D2, that none of the
4 points lies on a fixed anchor line, and that each point lies on exactly 8
candidate lines.  Then the exact residual point equations at the four points
sum to
    sum_l w_l x_l = 4 * 2 = 8,
which is the added equality.  No new variables are introduced.  The snapshots
are independent of P and fix_mm.
"""
import json, os, sys
from ortools.sat.python import cp_model

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import base_model as B
import newcuts_model as N
import refined_model as R

CUTS_NAME = 'enh2+r47new+r48deep6+linecuts36'
ROOT_CUTS = 'enh2+r47new+r48deep6'
# geometry aliases used by verification/reporting (same objects refined_model exports)
O6A, O6B = N.O6A, N.O6B
EoA_pairs, EoB_pairs = N.EoA_pairs, N.EoB_pairs
Z_SA, Z_SB = N.Z_SA, N.Z_SB
REFINED_CUTS = R.REFINED_CUTS
refined_terms = R.refined_terms
ANCHORS = [0, 7, 329, 16]

SNAP_PATH = os.path.join(HERE, 'linecuts_validation_snapshot.json')
SNAP = json.load(open(SNAP_PATH, encoding='utf-8'))
assert SNAP['masks'] == 37296 and SNAP['failures'] == 0 and len(SNAP['cuts']) == 36

# Fixed anchor point set: the 4 demand-0 points plus the 24 demand-1 points.
anchor_pts = set(p for li in ANCHORS for p in B.lines[li])
assert len(anchor_pts) == 28
assert set(p for p in anchor_pts if B.dem[p] == 0) == set(p for p in range(400) if B.dem[p] == 0)
assert set(p for p in anchor_pts if B.dem[p] == 1) == set(B.D1)

CUTS = []
for c in SNAP['cuts']:
    side = c['side']; pr = tuple(c['pr']); eline = int(c['Eline'])
    pts = sorted(int(p) for p in c['pts'])
    rhs = int(c['rhs'])
    assert side in ('cutsA', 'cutsB') and len(pts) == 4 and len(set(pts)) == 4 and rhs == 8
    # pts are demand-2 points on no anchor line; every one of their 8 incident
    # lines is a candidate variable line.
    assert all(B.dem[p] == 2 for p in pts)
    assert not (set(pts) & anchor_pts)
    inc_of_pt = {p: [j for j in range(372) if p in B.h2[j]] for p in pts}
    assert all(len(inc_of_pt[p]) == 8 for p in pts)
    # re-derive weights from geometry
    w = {}
    for j in range(372):
        wt = sum(1 for p in pts if p in B.h2[j])
        if wt:
            w[j] = wt
    snap_w = {int(k): int(v) for k, v in c['w'].items()}
    assert w == snap_w, (side, pr, eline)
    assert w[eline] == 4
    assert sum(w.values()) == 32
    assert all(1 <= v <= 4 for v in w.values())
    assert all(0 <= j < 372 for j in w)
    # each cut is the sum of the four exact residual point equations at pts
    CUTS.append(dict(index=len(CUTS), side=side, pr=list(pr), Eline=eline, pts=pts,
                     w=sorted(w.items()), rhs=rhs, nz=len(w),
                     weight_hist={str(v): list(w.values()).count(v) for v in sorted(set(w.values()))}))

assert len(CUTS) == 36
assert set((c['side'], tuple(c['pr'])) for c in CUTS) == set(
    (s, pr) for s in ('cutsA', 'cutsB')
    for pr in ([(0, 1), (2, 5), (3, 4)] if s == 'cutsA' else [(6, 9), (7, 8), (10, 11)]))
# exactly one cut per (side, O6 pair, E[pr] line); 6 groups x 6 lines = 36
import collections as _collections
_g = _collections.Counter((c['side'], tuple(c['pr'])) for c in CUTS)
assert len(_g) == 6 and all(v == 6 for v in _g.values())
assert len(set((c['side'], tuple(c['pr']), c['Eline']) for c in CUTS)) == 36
assert len(set(tuple(c['pts']) for c in CUTS)) == 36
# every cut has 29 nonzero lines: own E-line weight4, 28 other lines weight1
assert all(c['nz'] == 29 for c in CUTS)
assert all(c['weight_hist'] == {'1': 28, '4': 1} for c in CUTS)


def build(P, fix_mm=None, cuts=CUTS_NAME):
    P = list(P); k = len(set(P))
    if cuts in (None, ROOT_CUTS):
        return R.build(P, fix_mm=fix_mm, cuts=ROOT_CUTS)
    if cuts != CUTS_NAME:
        # lower-tier models (enh2, enh2+r47new) for control/regression checks
        return R.build(P, fix_mm=fix_mm, cuts=cuts)
    assert cuts == CUTS_NAME, cuts
    model, x, info = R.build(P, fix_mm=fix_mm, cuts=ROOT_CUTS)
    specs = []
    for c in CUTS:
        lhs = sum(wt * x[j] for j, wt in c['w'])
        model.Add(lhs == c['rhs'])
        specs.append(dict(index=c['index'], side=c['side'], pr=c['pr'], Eline=c['Eline'],
                          pts=c['pts'], w=c['w'], rhs=c['rhs']))
    info.update(ncut_line=len(specs), linecut_specs=specs,
                linecuts='36 exact 4-point sums of residual demand-2 equations')
    return model, x, info


TARGETS = B.TARGETS
make_solver = B.make_solver


if __name__ == '__main__':
    print('linecuts geometry assertions PASS; snapshot equality PASS; 36 cuts')
    for c in CUTS:
        print('cut %2d %s pr=%s Eline=%d pts=%s nz=%d pattern=%s' %
              (c['index'], c['side'], c['pr'], c['Eline'], c['pts'], c['nz'], c['weight_hist']))
    for idx in sorted(TARGETS):
        P = TARGETS[idx]
        for mm in ([4, 6, 8, 10, 12, 14] if idx == 3 else [7, 9, 13]):
            m, x, info = build(P, fix_mm=mm)
            assert info['ncut'] == 6 and info['ncut_line'] == 36
            print('build idx=%d MM=%d constraints=%d vars=%d ncut=%d linecuts=%d' %
                  (idx, mm, len(m.Proto().constraints), len(m.Proto().variables), info['ncut'], info['ncut_line']))
