"""Round47 reconstruction of the round46 enhanced-cut CP-SAT model.

Inputs (read-only, tracked):
  research/experiments/w37-c4-sat-enum-round40-20261227/cnf_meta.json
  research/experiments/w37-pair-decomposition-round42-20261227/structure.json
Base incidence/cut definitions follow tracked w37-pair-theory-round44 cuts_cpsat.py;
E0=12 / explicit balances follow w37-agg-final-round45 REPORT; owner-target
aggregates follow w37-agg-final-round46 REPORT sec.1 ("enh2 adds owner-target
aggregates, themselves sums of D1 equations").
All added constraints are redundant consequences of the exact point equations
(or of sums of them) and are validated on known census masks in verify.py.
"""
import json, os, itertools
from ortools.sat.python import cp_model

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
R40 = os.path.join(ROOT, 'research/experiments/w37-c4-sat-enum-round40-20261227')
R42 = os.path.join(ROOT, 'research/experiments/w37-pair-decomposition-round42-20261227')
meta = json.load(open(os.path.join(R40, 'cnf_meta.json')))
lines = [list(map(int, l)) for l in meta['lines']]
cand = list(map(int, meta['cand']))
dem = list(map(int, meta['dem']))
struct = json.load(open(os.path.join(R42, 'structure.json')))
pairs = struct['pair_lines']
pvar = [p['var0'] for p in pairs]
D1 = [p for p in range(400) if dem[p] == 1]
D2 = [p for p in range(400) if dem[p] == 2]
h1 = [[p for p in lines[cand[j]] if dem[p] == 1] for j in range(372)]
h2 = [[p for p in lines[cand[j]] if dem[p] == 2] for j in range(372)]
kvars = set(j for j in range(372) if len(h1[j]) == 2)
svars = set(j for j in range(372) if len(h1[j]) == 1)
nvars = set(j for j in range(372) if len(h1[j]) == 0)
assert kvars == set(pvar) and len(svars) == 144 and len(nvars) == 216
XA = {0, 3, 5}; YA = {1, 2, 4}; XB = {6, 8, 11}; YB = {7, 9, 10}
A = set(range(6)); B = set(range(6, 12))
O6 = {tuple(sorted(x)) for x in [(0, 1), (2, 5), (3, 4), (6, 9), (7, 8), (10, 11)]}
Ecross = {tuple(sorted((a, b))) for X, Y in [(XA, YA), (XB, YB)] for a in X for b in Y}
M = set()
for Sset in [XA, YA, XB, YB]:
    for a, b in itertools.combinations(sorted(Sset), 2):
        M.add(tuple(sorted((a, b))))
Mpairs = sorted(M)
MA = [m for m in Mpairs if m[0] < 6]
MB = [m for m in Mpairs if m[0] >= 6]
assert len(Ecross) == 18 and len(Mpairs) == 12 and len(MA) == 6 and len(MB) == 6
d1idx = {p: i for i, p in enumerate(D1)}
endpoint_pair = {}
for p in pairs:
    for e in p['d1_endpoints']:
        endpoint_pair[e] = p['pair_idx']
# singleton metadata: owner pair, D1 point, target pair
sing_meta = {}
for j in svars:
    u = h1[j][0]
    own = endpoint_pair[d1idx[u]]
    t = [q for q in range(12) if set(h2[j]) & set(pairs[q]['d2_points'])][0]
    sing_meta[j] = (own, u, t)
# neutral meet metadata
neut_meet = {}
for j in nvars:
    pts = set(h2[j])
    met = tuple(q for q in range(12) if pts & set(pairs[q]['d2_points']))
    neut_meet[j] = met
E_var = {}
for j in nvars:
    met = neut_meet[j]
    if len(met) == 2:
        E_var.setdefault(tuple(sorted(met)), []).append(j)
assert all(len(v) == 6 for v in E_var.values()) and len(E_var) == 18
MM_var = {}
for j in nvars:
    met = neut_meet[j]
    if len(met) == 4:
        a = tuple(sorted(q for q in met if q < 6))
        b = tuple(sorted(q for q in met if q >= 6))
        MM_var[(a, b)] = j
assert len(MM_var) == 36
ZVars = sorted(j for j in nvars if len(neut_meet[j]) == 0)
assert len(ZVars) == 72
# owner-target singleton pairs: exactly 2 per (owner,target), targets opposite block
OT = {}
for j, (own, u, t) in sing_meta.items():
    OT.setdefault((own, t), []).append(j)
assert len(OT) == 72 and all(len(v) == 2 for v in OT.values())
for (own, t) in OT:
    assert (own in A and t in B) or (own in B and t in A)


def build(P, cuts='enh2', fix_mm=None, owner=True, extras=True):
    """cuts: 'none' (exact point eqs only), 'base' (round44 cuts), 'enh' (+E0+balances),
    'enh2' (+owner-target aggregates). fix_mm fixes the MM aggregate."""
    P = set(P); k = len(P)
    model = cp_model.CpModel()
    x = {j: model.NewBoolVar(f'x{j}') for j in range(372)}
    for p in D1 + D2:
        vs = [j for j in range(372) if p in h2[j] or p in h1[j]]
        model.Add(sum(x[j] for j in vs) == dem[p])
    for q in range(12):
        model.Add(x[pvar[q]] == (1 if q in P else 0))
    if cuts == 'none':
        return model, x, {}
    S = {q: model.NewIntVar(0, 12, f'S{q}') for q in range(12)}
    E = {pr: model.NewIntVar(0, 6, f'e{pr[0]}_{pr[1]}') for pr in sorted(Ecross)}
    MM = {ab: model.NewBoolVar(f'm{ab[0][0]}{ab[0][1]}_{ab[1][0]}{ab[1][1]}') for ab in sorted(MM_var)}
    Z = model.NewIntVar(0, 72, 'Z')
    for q in range(12):
        sv = [j for j, (own, u, t) in sing_meta.items() if t == q]
        model.Add(S[q] == sum(x[j] for j in sv))
        if q in A:
            others = YA if q in XA else XA
        else:
            others = YB if q in XB else XB
        Nterms = [E[tuple(sorted((q, r)))] for r in sorted(others)]
        if q in A:
            Mp = [tuple(sorted((q, r))) for r in sorted(XA if q in XA else YA) if r != q]
            for a in Mp:
                for b in MB:
                    Nterms.append(MM[(a, b)])
        else:
            Mp = [tuple(sorted((q, r))) for r in sorted(XB if q in XB else YB) if r != q]
            for b in Mp:
                for a in MA:
                    Nterms.append(MM[(a, b)])
        model.Add(6 * (1 if q in P else 0) + S[q] + sum(Nterms) == 12)
    for pr, js in E_var.items():
        model.Add(E[pr] == sum(x[j] for j in js))
    for ab, j in MM_var.items():
        model.Add(MM[ab] == x[j])
    model.Add(Z == sum(x[j] for j in ZVars))
    EA = sum(E[pr] for pr in E if pr[0] < 6)
    EB = sum(E[pr] for pr in E if pr[0] >= 6)
    MMs = sum(MM.values())
    kA = len(P & A); kB = len(P & B)
    model.Add(EA + MMs == 30 - 3 * kA + kB)
    model.Add(EB + MMs == 30 - 3 * kB + kA)
    model.Add(Z + EA + EB + MMs == 72 + k)
    # parity / even lifts (round44)
    ea2 = model.NewIntVar(0, 27, 'ea2'); model.Add(EA == 2 * ea2)
    eb2 = model.NewIntVar(0, 27, 'eb2'); model.Add(EB == 2 * eb2)
    z2 = model.NewIntVar(0, 36, 'z2'); model.Add(Z == 2 * z2)
    mm2 = model.NewIntVar(0, 18, 'mm2'); model.Add(MMs == 2 * mm2 + (k % 2))
    if fix_mm is not None:
        model.Add(MMs == int(fix_mm))
    # colour equations per block (round44)
    for blk, X, Y in [('A', XA, YA), ('B', XB, YB)]:
        SX = sum(S[q] for q in sorted(X)); SY = sum(S[q] for q in sorted(Y))
        if blk == 'A':
            MMXX = sum(MM[(a, b)] for a in MA if a[0] in X for b in MB)
            MMYY = sum(MM[(a, b)] for a in MA if a[0] in Y for b in MB)
        else:
            MMXX = sum(MM[(a, b)] for b in MB if b[0] in X for a in MA)
            MMYY = sum(MM[(a, b)] for b in MB if b[0] in Y for a in MA)
        EB_blk = sum(E[pr] for pr in E if pr[0] in (X | Y))
        xa = len(P & X); ya = len(P & Y)
        model.Add(SX + EB_blk + 2 * MMXX == 36 - 6 * xa)
        model.Add(SY + EB_blk + 2 * MMYY == 36 - 6 * ya)
    info = dict(S=S, E=E, MM=MM, Z=Z, EA=EA, EB=EB, MMs=MMs)
    if cuts == 'base':
        return model, x, info
    # ---- round45 E0=12 and explicit balances ----
    O6A = sorted(pr for pr in O6 if pr[0] < 6)
    O6B = sorted(pr for pr in O6 if pr[0] >= 6)
    assert len(O6A) == 3 and len(O6B) == 3
    Eo = sum(E[pr] for pr in sorted(Ecross - O6))
    e0A = model.NewIntVar(0, 12, 'e0A'); model.Add(e0A == sum(E[pr] for pr in O6A))
    e0B = model.NewIntVar(0, 12, 'e0B'); model.Add(e0B == sum(E[pr] for pr in O6B))
    model.Add(e0A + e0B == 12)
    model.Add(Eo + 2 * Z == 72 + 4 * k)
    model.Add(Z - MMs == 12 + 3 * k)
    info.update(e0A=e0A, e0B=e0B, Eo=Eo)
    if cuts == 'enh':
        return model, x, info
    assert cuts == 'enh2'
    # ---- en2 owner-target aggregates (sums of D1 equations) ----
    if owner:
        s = {}
        for key, js in sorted(OT.items()):
            s[key] = model.NewIntVar(0, 2, f's{key[0]}_{key[1]}')
            model.Add(s[key] == sum(x[j] for j in js))
        for q in range(12):
            opp = sorted(B if q in A else A)
            model.Add(2 * x[pvar[q]] + sum(s[(q, r)] for r in opp) == 2)
        for r in range(12):
            ownset = sorted(A if r in B else B)
            model.Add(S[r] == sum(s[(q, r)] for q in ownset))
        info['s'] = s
    if extras:
        # implied by summing the 24 D1 equations: total selected singletons = 24-2k
        model.Add(sum(x[j] for j in sorted(svars)) == 24 - 2 * k)
    return model, x, info


TARGETS = {3: [0, 2], 15: [0, 2, 6]}


def make_solver(tlim, workers=1, seed=1, lin=1, presolve=True, sym=None):
    solver = cp_model.CpSolver()
    p = solver.parameters
    p.max_time_in_seconds = float(tlim)
    p.num_search_workers = int(workers)
    p.random_seed = int(seed)
    p.linearization_level = int(lin)
    p.cp_model_presolve = bool(presolve)
    if sym is not None:
        p.symmetry_level = int(sym)
    return solver
