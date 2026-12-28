"""Round51 integrated fixed-MM CP-SAT model: enh2+r47new+r48deep6 + ALL 1140
line-local identities (incl. the 36 MM_MMp_4 MM-direct equalities and the 36
already-integrated E0_OTp_4 linecuts).

The identity snapshot line_local_identities.json is copied verbatim from tracked
w37-idx15-mm7-math-round50-20261227 (SHA256 F93A10D5...).  It is NOT trusted:
every one of the 1140 identities is re-derived at import from the geometry of
base_model.py and must match the snapshot field by field (j, type, class, pts,
npts, rhs, weights, pattern).

Soundness.  base_model.build adds, for every residual point p in D1 union D2,
the exact residual point equation
    sum_{l : p in h1[l] or h2[l]} x_l = dem[p].
For each candidate line j and point class C, pts(j,C) is the set of points of C
lying on j (h1[j] or h2[j]).  The identity is the sum of the exact point
equations over p in pts(j,C); the weight of x_l is the number of points of pts
incident with l, and rhs = sum_{p in pts} dem[p].  At import we assert that
the recomputed weight vector equals the snapshot and that all pts lie on j.
In particular, for MM lines j (36 of them), C = MMp gives
    4*x[MM_j] + sum_{8 Eo lines} x + sum_{8 S lines} x + sum_{8 Z lines} x = 8,
which is the new MM-coupled equality.  No new variables are introduced; all
identities are equalities on the existing 372 booleans.  No P/MM/census
assumption is used.

Model variants (for control experiments only; the production launcher uses
'all1140'):
  all1140   add every one of the 1140 snapshot identities as an equality
            (exact duplicates included; 1758 linear constraints / 525 vars)
  distinct  add one equality per distinct (weights,rhs) pair (948 constraints)
  novel     distinct equalities that are NOT literally an x-only equality
            already present in the root model (enh2+r47new+r48deep6)
"""
import collections
import hashlib
import json
import os
import sys

from ortools.sat.python import cp_model

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import base_model as B
import newcuts_model as N
import refined_model as R

ROOT_CUTS = 'enh2+r47new+r48deep6'
CUTS_NAME = 'enh2+r47new+r48deep6+line_local1140'
SNAP_NAME = 'line_local_identities.json'
SNAP_PATH = os.path.join(HERE, SNAP_NAME)
SNAP_SHA256 = hashlib.sha256(open(SNAP_PATH, 'rb').read()).hexdigest()
assert SNAP_SHA256.upper() == 'F93A10D50105FA2315CAE0EF65730471AA22E73C72CFD98A998B2A393BE4C60B'
SNAP_IDS = json.load(open(SNAP_PATH, encoding='utf-8'))
assert len(SNAP_IDS) == 1140

# ---------------------------------------------------------------- geometry
ev = {j: pr for pr, js in B.E_var.items() for j in js}
mmv = {j: ab for ab, j in B.MM_var.items()}


def typ(j):
    if j in B.pvar:
        return 'PAIR'
    if j in ev:
        return 'Eo' if ev[j] not in B.O6 else 'E0'
    if j in mmv:
        return 'MM'
    if j in B.ZVars:
        return 'Z'
    if j in B.svars:
        return 'S'
    raise AssertionError(j)


pairq = {}
for q, p in enumerate(B.pairs):
    for x in p['d2_points']:
        assert x not in pairq
        pairq[x] = q
deg = {p: sum(1 for j in range(372) if p in B.h1[j] or p in B.h2[j]) for p in range(400)}
MMp = set(p for p in B.D2 if deg[p] == 7)
OTp = set(p for p in B.D2 if deg[p] == 8 and p not in pairq)
D6p = set(p for p in B.D2 if deg[p] == 6)
assert len(B.D1) == 24 and len(pairq) == 72 and len(MMp) == 144 and len(OTp) == 144 and len(D6p) == 12
assert len(MMp) + len(OTp) + len(D6p) + len(pairq) == len(B.D2) == 372
classes = [('D1', set(B.D1), 1), ('pair', set(pairq), 2), ('MMp', MMp, 2),
           ('OTp', OTp, 2), ('D6p', D6p, 2)]
inc = {p: [l for l in range(372) if p in B.h1[l] or p in B.h2[l]] for p in range(400)}
# Every D1/D2 point's exact equation in base_model uses precisely inc[p].
for p in B.D1 + B.D2:
    assert len(inc[p]) == deg[p] and len(set(inc[p])) == len(inc[p]) and len(inc[p]) > 0
for p in range(400):
    if B.dem[p] == 0:
        assert len(inc[p]) == 0

# Type of each line, and the point-class multiplicities per type (recomputed).
line_types = [typ(j) for j in range(372)]
assert collections.Counter(line_types) == {'PAIR': 12, 'S': 144, 'E0': 36, 'Eo': 72, 'MM': 36, 'Z': 72}

# ------------------------------------------- re-derive all 1140 identities
DERIVED = []
for j in range(372):
    for cn, ps, demc in classes:
        pts = sorted(ps & (set(B.h1[j]) | set(B.h2[j])))
        if not pts:
            continue
        w = collections.Counter()
        for p in pts:
            for l in inc[p]:
                w[l] += 1
        rhs = sum(B.dem[p] for p in pts)
        assert rhs == demc * len(pts)
        assert w[j] == len(pts)
        pat = collections.Counter()
        for l, wt in w.items():
            if l != j:
                pat[(typ(l), wt)] += 1
        DERIVED.append(dict(j=j, jtype=typ(j), pointclass=cn, npts=len(pts), pts=pts,
                            rhs=rhs, w=w, pattern=pat,
                            pattern_json=[[list(k), v] for k, v in sorted(pat.items())]))
assert len(DERIVED) == 1140

# Field-by-field equality with the tracked snapshot.
for i, (got, snap) in enumerate(zip(DERIVED, SNAP_IDS)):
    assert got['j'] == snap['j'] and got['jtype'] == snap['jtype'] and got['pointclass'] == snap['pointclass']
    assert got['npts'] == snap['npts'] and got['pts'] == snap['pts'] and got['rhs'] == snap['rhs']
    snap_w = {int(k): int(v) for k, v in snap['w'].items()}
    assert dict(got['w']) == snap_w, (i, got['j'], got['pointclass'])
    snap_pat = collections.Counter({(str(k[0]), int(k[1])): int(v) for k, v in snap['pattern']})
    assert got['pattern'] == snap_pat, (i, got['j'])

# ------------------------------------------------ family / dedup statistics
FAMILIES = collections.defaultdict(list)
for c in DERIVED:
    FAMILIES[(c['jtype'], c['pointclass'])].append(c)
FAMILY_SUMMARY = {}
for (jt, pc), cs in sorted(FAMILIES.items()):
    FAMILY_SUMMARY[f'{jt}_{pc}_{cs[0]["npts"]}'] = dict(
        count=len(cs), jtype=jt, pointclass=pc, npts=cs[0]['npts'], rhs=cs[0]['rhs'],
        j=sorted(c['j'] for c in cs),
        pattern=str([[list(k), v] for k, v in cs[0]['pattern_json']]))


def wkey(c):
    return (tuple(sorted(c['w'].items())), c['rhs'])


by_key = collections.OrderedDict()
for c in DERIVED:
    by_key.setdefault(wkey(c), []).append(c)
DISTINCT = []
for k, cs in by_key.items():
    DISTINCT.append(dict(first=cs[0], multiplicity=len(cs), members=[c['j'] for c in cs]))
assert len(DISTINCT) == 948

# MM-coupled families: every identity whose weight vector touches at least one
# MM variable (including MM_j own weight 4).
MM_VARS = set(B.MM_var.values())
MM_DIRECT = [c for c in DERIVED if c['jtype'] == 'MM' and c['pointclass'] == 'MMp']
assert len(MM_DIRECT) == 36
for c in MM_DIRECT:
    assert c['rhs'] == 8 and c['w'][c['j']] == 4 and len(c['w']) == 25
    assert all(l in MM_VARS or line_types[l] == 'Eo' or line_types[l] == 'S' or line_types[l] == 'Z'
               for l in c['w'] if l != c['j'])
    assert len([l for l in c['w'] if l != c['j'] and line_types[l] == 'Eo']) == 8
    assert len([l for l in c['w'] if l != c['j'] and line_types[l] == 'S']) == 8
    assert len([l for l in c['w'] if l != c['j'] and line_types[l] == 'Z']) == 8
    assert not any(l in MM_VARS for l in c['w'] if l != c['j'])
MM_COUPLED = [c for c in DERIVED if any(l in MM_VARS for l in c['w'])]
FAMILIES_MM_COUPLED = sorted(set((c['jtype'], c['pointclass']) for c in MM_COUPLED))
assert set((c['jtype'], c['pointclass']) for c in MM_COUPLED) == {
    ('E0', 'pair'), ('Eo', 'MMp'), ('Eo', 'pair'), ('MM', 'MMp'), ('MM', 'pair'),
    ('PAIR', 'pair'), ('S', 'MMp'), ('S', 'pair'), ('Z', 'MMp')}
assert len(MM_COUPLED) == 624

# ------------------- cross-check against tracked 36 linecuts and MM snapshot
LINE36_SNAP = json.load(open(os.path.join(HERE, 'tracked_linecuts36_validation.json'), encoding='utf-8'))
assert LINE36_SNAP['masks'] == 37296 and LINE36_SNAP['failures'] == 0 and len(LINE36_SNAP['cuts']) == 36
E0_OTp = [c for c in DERIVED if c['jtype'] == 'E0' and c['pointclass'] == 'OTp']
assert len(E0_OTp) == 36
e0_by_key = {wkey(c): c for c in E0_OTp}
TRACKED36 = []
for s in LINE36_SNAP['cuts']:
    pts = sorted(int(p) for p in s['pts'])
    sw = {int(k): int(v) for k, v in s['w'].items()}
    rhs = int(s['rhs'])
    eline = int(s['Eline'])
    assert rhs == 8 and len(pts) == 4 and eline in ev
    key = (tuple(sorted(sw.items())), rhs)
    assert key in e0_by_key, (s['side'], s['pr'], eline)
    c = e0_by_key[key]
    assert c['j'] == eline and c['pts'] == pts and c['rhs'] == rhs and c['jtype'] == 'E0'
    assert typ(eline) == 'E0' and tuple(ev[eline]) == tuple(sorted(s['pr']))
    TRACKED36.append(dict(side=s['side'], pr=list(s['pr']), Eline=eline, pts=pts, rhs=rhs,
                          w=sorted(sw.items()), identity_j=c['j'], identity_class=c['pointclass']))
assert len({(t['side'], tuple(t['pr']), t['Eline']) for t in TRACKED36}) == 36
assert set((c['j'], tuple(c['pts'])) for c in E0_OTp) == set((t['Eline'], tuple(t['pts'])) for t in TRACKED36)

MM_SNAP = json.load(open(os.path.join(HERE, 'mm_linecut_identities.json'), encoding='utf-8'))
assert len(MM_SNAP) == 36
mm_match = 0
for m in MM_SNAP:
    mw = {int(k): int(v) for k, v in m['w'].items()}
    cand = [c for c in MM_DIRECT if c['j'] == m['j'] and c['pts'] == m['pts']]
    assert len(cand) == 1, m['j']
    c = cand[0]
    assert dict(c['w']) == mw and c['rhs'] == 8
    ab = mmv[c['j']]
    assert [[int(a[0]), int(a[1])] for a in m['ab']] == [list(ab[0]), list(ab[1])]
    mm_match += 1
assert mm_match == 36

# ----------------------------------------------------- existing x-only root eqs
def root_xonly_keys():
    model, x, info = R.build([0, 2], fix_mm=6, cuts=ROOT_CUTS)
    idx_of = {j: x[j].Index() for j in range(372)}
    out = set()
    for con in model.Proto().constraints:
        if not con.has_linear():
            continue
        lin = con.linear
        if len(lin.domain) != 2 or lin.domain[0] != lin.domain[1]:
            continue
        if len(lin.vars) == 0 or any(v not in idx_of.values() for v in lin.vars):
            continue
        mp = {int(v): int(c) for v, c in zip(lin.vars, lin.coeffs)}
        w = tuple(sorted((j, mp[idx_of[j]]) for j in range(372) if idx_of[j] in mp))
        out.add((w, int(lin.domain[0])))
    return out


ROOT_XONLY = root_xonly_keys()
NOVEL = [d for d in DISTINCT if wkey(d['first']) not in ROOT_XONLY]
EXISTING_XONLY = [d for d in DISTINCT if wkey(d['first']) in ROOT_XONLY]


def _add(model, x, cs, label):
    specs = []
    for c in cs:
        lhs = sum(wt * x[j] for j, wt in sorted(c['w'].items()))
        model.Add(lhs == c['rhs'])
        specs.append(dict(j=c['j'], fam=f"{c['jtype']}_{c['pointclass']}_{c['npts']}",
                          pts=c['pts'], rhs=c['rhs'], w=sorted(c['w'].items())))
    return specs


def build(P, fix_mm=None, cuts=CUTS_NAME, identities='all1140'):
    P = list(P)
    if cuts != CUTS_NAME:
        return R.build(P, fix_mm=fix_mm, cuts=cuts)
    assert cuts == CUTS_NAME and identities in ('all1140', 'distinct', 'novel', 'mmcoupled')
    model, x, info = R.build(P, fix_mm=fix_mm, cuts=ROOT_CUTS)
    base_constraints = len(model.Proto().constraints)
    assert base_constraints == (618 if fix_mm is not None else 617)
    if identities == 'all1140':
        cs = DERIVED
    elif identities == 'distinct':
        cs = [d['first'] for d in DISTINCT]
    elif identities == 'novel':
        cs = [d['first'] for d in NOVEL]
    else:
        cs = MM_COUPLED
    specs = _add(model, x, cs, identities)
    assert len(specs) == len(cs)
    info.update(ncut=6, ncut_line=len(cs), identities_mode=identities,
                identity_specs=specs, base_constraints=base_constraints,
                tracked_linecut_identity_specs=TRACKED36,
                mm_direct_specs=[s for s in specs if s['fam'] == 'MM_MMp_4'])
    return model, x, info


TARGETS = B.TARGETS
make_solver = B.make_solver


if __name__ == '__main__':
    print('geometry re-derivation PASS: 1140 identities match snapshot field-by-field')
    print('snapshot SHA256', SNAP_SHA256)
    print('distinct (w,rhs):', len(DISTINCT), 'identity multiplicities:', dict(collections.Counter(d['multiplicity'] for d in DISTINCT)))
    print('x-only equalities already present in root model:', len(ROOT_XONLY), 'of which identity duplicates:', len(EXISTING_XONLY), 'novel:', len(NOVEL))
    print('MM-coupled identities:', len(MM_COUPLED), 'families:', FAMILIES_MM_COUPLED)
    print('MM_MMp_4 MM-direct identities:', len(MM_DIRECT))
    print('tracked linecuts36 matched to E0_OTp_4 identities:', len(TRACKED36))
    print('families:')
    for k, v in FAMILY_SUMMARY.items():
        print(f"  {k:16s} count={v['count']:3d} rhs={v['rhs']} nz_own={v['pattern']}")
    for idx in sorted(TARGETS):
        P = TARGETS[idx]
        for mm in ([6, 8, 10, 12, 14] if idx == 3 else [7, 9, 13]):
            m, x, info = build(P, fix_mm=mm)
            ncon = len(m.Proto().constraints)
            nvar = len(m.Proto().variables)
            assert ncon == 618 + 1140 and nvar == 525
            assert info['ncut_line'] == 1140 and len(info['mm_direct_specs']) == 36
            print(f'build idx={idx} MM={mm} constraints={ncon} vars={nvar} identities={info["ncut_line"]} mm_direct=36')
