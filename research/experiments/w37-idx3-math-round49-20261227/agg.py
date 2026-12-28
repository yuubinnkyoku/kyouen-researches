"""Round48 aggregate relaxation with all sound cuts incl r47new.
Builds pure aggregate CP-SAT model (E per pair, MM 6x6 bits, s owner-target,
zA,zB) and scans/enumerates feasible aggregate tuples per fixed MM.
"""
import sys, os, json, collections, time, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M
from ortools.sat.python import cp_model

V = json.load(open(os.path.join(HERE, 'newcuts_validation.json')))
EoA_pairs = [tuple(x) for x in V['EoA_pairs']]; EoB_pairs = [tuple(x) for x in V['EoB_pairs']]
Z_SA = V['Z_SA_lines']; Z_SB = [j for j in M.ZVars if j not in set(Z_SA)]
O6A = sorted(pr for pr in M.O6 if pr[0] < 6); O6B = sorted(pr for pr in M.O6 if pr[0] >= 6)
XA, YA, XB, YB = M.XA, M.YA, M.XB, M.YB
A, B = M.A, M.B
MA, MB = M.MA, M.MB

def build_agg(P, fix_mm=None, extra=None, enable=('r47new',)):
    """Aggregate model. extra: list of (linear_expr_dict or callable)."""
    P = set(P); k = len(P); kA = len(P & A); kB = len(P & B)
    m = cp_model.CpModel()
    E = {pr: m.NewIntVar(0, 6, 'E%d%d' % pr) for pr in sorted(M.E_var)}
    MM = {ab: m.NewBoolVar('M%d%d_%d%d' % (ab[0][0], ab[0][1], ab[1][0], ab[1][1])) for ab in sorted(M.MM_var)}
    e0A = sum(E[pr] for pr in O6A); e0B = sum(E[pr] for pr in O6B)
    EoA = sum(E[pr] for pr in EoA_pairs); EoB = sum(E[pr] for pr in EoB_pairs)
    Eo = EoA + EoB
    EA = e0A + EoA; EB = e0B + EoB
    MMs = sum(MM.values())
    s = {}
    for (own, t) in sorted(M.OT):
        s[(own, t)] = m.NewIntVar(0, 2, 's%d_%d' % (own, t))
    S = {q: sum(s[(own, q)] for own in sorted(A if q in B else B)) for q in range(12)}
    zA = m.NewIntVar(0, 36, 'zA'); zB = m.NewIntVar(0, 36, 'zB'); Z = zA + zB
    # per-q owner equations
    for q in range(12):
        if q in A:
            others = YA if q in XA else XA
            Mp = [tuple(sorted((q, r))) for r in sorted(XA if q in XA else YA) if r != q]
            Nterms = [E[tuple(sorted((q, r)))] for r in sorted(others)]
            for a in Mp:
                for b in MB: Nterms.append(MM[(a, b)])
        else:
            others = YB if q in XB else XB
            Mp = [tuple(sorted((q, r))) for r in sorted(XB if q in XB else YB) if r != q]
            Nterms = [E[tuple(sorted((q, r)))] for r in sorted(others)]
            for b in Mp:
                for a in MA: Nterms.append(MM[(a, b)])
        m.Add(6 * (1 if q in P else 0) + S[q] + sum(Nterms) == 12)
        opp = sorted(B if q in A else A)
        m.Add(2 * (1 if q in P else 0) + sum(s[(q, r)] for r in opp) == 2)
    # global identities
    m.Add(EA + MMs == 30 - 3 * kA + kB)
    m.Add(EB + MMs == 30 - 3 * kB + kA)
    m.Add(Z + EA + EB + MMs == 72 + k)
    m.Add(e0A + e0B == 12)
    m.Add(Eo + 2 * Z == 72 + 4 * k)
    m.Add(Z - MMs == 12 + 3 * k)
    # parity lifts via explicit halves
    half = {}
    def even(name, expr, hi):
        hv = m.NewIntVar(0, hi, name)
        m.Add(expr == 2 * hv)
        half[name] = hv
        return hv
    even('EAh', EA, 24); even('EBh', EB, 24); even('Zh', Z, 36)
    mmh = m.NewIntVar(0, 18, 'MMh'); m.Add(MMs == 2 * mmh + (k % 2)); half['MMh'] = mmh
    # colour equations
    for blk, X, Y in [('A', XA, YA), ('B', XB, YB)]:
        SX = sum(S[q] for q in sorted(X)); SY = sum(S[q] for q in sorted(Y))
        if blk == 'A':
            MMXX = sum(MM[(a, b)] for a in MA if a[0] in X for b in MB)
            MMYY = sum(MM[(a, b)] for a in MA if a[0] in Y for b in MB)
            Eblk = EA
        else:
            MMXX = sum(MM[(a, b)] for b in MB if b[0] in X for a in MA)
            MMYY = sum(MM[(a, b)] for b in MB if b[0] in Y for a in MA)
            Eblk = EB
        xa = len(P & X); ya = len(P & Y)
        m.Add(SX + Eblk + 2 * MMXX == 36 - 6 * xa)
        m.Add(SY + Eblk + 2 * MMYY == 36 - 6 * ya)
    if 'r47new' in enable:
        even('e0Ah', e0A, 12); even('e0Bh', e0B, 12)
        even('EoAh', EoA, 24); even('EoBh', EoB, 24)
        m.Add(2 * e0A + EoB + 2 * zA == 48 + 2 * k)
        m.Add(2 * e0B + EoA + 2 * zB == 48 + 2 * k)
    if fix_mm is not None:
        m.Add(MMs == int(fix_mm))
    if extra is not None:
        extra(m, E, MM, s, S, zA, zB)
    info = dict(E=E, MM=MM, s=s, S=S, zA=zA, zB=zB, e0A=e0A, e0B=e0B, EoA=EoA, EoB=EoB, EA=EA, EB=EB, MMs=MMs, half=half)
    return m, info

def solve_one(idx, mm, enable=('r47new',), tlim=60, seed=1, extra=None, num_workers=1):
    P = M.TARGETS[idx]
    m, info = build_agg(P, mm, extra=extra, enable=enable)
    sol = cp_model.CpSolver(); sol.parameters.max_time_in_seconds = tlim; sol.parameters.num_search_workers = num_workers; sol.parameters.random_seed = seed
    st = sol.Solve(m); name = sol.StatusName(st)
    res = dict(idx=idx, P=list(P), MM=mm, status=name, t=sol.WallTime(), branches=sol.NumBranches(), conflicts=sol.NumConflicts(), cuts=list(enable))
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        res['vals'] = {k: sol.Value(v) for k, v in info.items() if not isinstance(v, dict)}
        res['E'] = {'%d%d' % pr: sol.Value(v) for pr, v in info['E'].items()}
        res['MMsel'] = ['%d%d_%d%d' % (ab[0][0], ab[0][1], ab[1][0], ab[1][1]) for ab, v in info['MM'].items() if sol.Value(v)]
    return res

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'scan'
    if mode == 'scan':
        tlim = float(sys.argv[2]) if len(sys.argv) > 2 else 30
        enable = tuple(sys.argv[3].split(',')) if len(sys.argv) > 3 else ('r47new',)
        out = []
        for idx, mms in [(3, list(range(0, 23, 2))), (15, list(range(1, 22, 2)))]:
            for mm in mms:
                r = solve_one(idx, mm, enable=enable, tlim=tlim)
                print(json.dumps(r)); out.append(r)
        json.dump(out, open(os.path.join(HERE, 'agg_scan_%s.json' % '_'.join(enable)), 'w'), indent=1)
