"""Aggregate relaxation + r48deep6 refined incidence sums (relaxed auxiliary ints).

For each pr in O6A/O6B introduce nonnegative integer aggregates a_pr,h_pr,z_pr
(bounds given by the size of the underlying line subsets).  Sound consequences:
  (i)  refined identity 2E[pr]+a_pr+h_pr+z_pr = 20+|P cap (block\pr)|
  (ii) subset sums are parts of Eo/EoB or Z totals / singleton totals
       sum a = other-block Eo ; sum h = S_other?  ; sum z = 2*z_side.
The (ii) equalities are exact consequences of the partition/multiplicity facts
verified on the tracked index sets (see check_sets()).
"""
import sys, os, json, collections, time, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M
from agg import build_agg
from ortools.sat.python import cp_model

V = json.load(open(os.path.join(HERE, 'refined_cuts_validation.json')))
N = json.load(open(os.path.join(HERE, 'newcuts_validation.json')))
Z_SA = set(N['Z_SA_lines'])
O6A = sorted(pr for pr in M.O6 if pr[0] < 6); O6B = sorted(pr for pr in M.O6 if pr[0] >= 6)
EoA_pairs = sorted(tuple(x) for x in N['EoA_pairs']); EoB_pairs = sorted(tuple(x) for x in N['EoB_pairs'])
A, B = M.A, M.B


def check_sets():
    info = {}
    for side, block in [('cutsA', O6A), ('cutsB', O6B)]:
        cuts = V[side]
        # order cuts by O6 pair
        cm = {tuple(c['pr']): c for c in cuts}
        acts = []
        hs = []
        zs = []
        for pr in block:
            c = cm[pr]
            acts.append(set(j for v in c['EoBact'].values() for j in v))
            hs.append(set(c['H']))
            zs.append(set(c['Z']))
        # acts partition the 36 Eo lines of the opposite-colour-Eo set
        ua = set().union(*acts)
        assert sum(map(len, acts)) == len(ua)
        # H sets partition the 72 singleton lines owned in opposite block
        uh = set().union(*hs)
        assert sum(map(len, hs)) == len(uh)
        # each Z line appears in exactly 2 of the 3 Z sets
        mult = collections.Counter(j for s in zs for j in s)
        assert set(mult.values()) == {2}
        info[side] = dict(act=ua, H=uh, Z=set(mult), mult=mult)
    # acts on cutsA union should equal EoB lines; cutsB union = EoA lines
    assert info['cutsA']['act'] == set(j for e in EoB_pairs for j in M.E_var[e])
    assert info['cutsB']['act'] == set(j for e in EoA_pairs for j in M.E_var[e])
    # H on cutsA = B-owned singletons; on cutsB = A-owned singletons
    assert info['cutsA']['H'] == set(j for j in M.svars if M.sing_meta[j][0] in B)
    assert info['cutsB']['H'] == set(j for j in M.svars if M.sing_meta[j][0] in A)
    # Z multisets: cutsA mult2 set == Z_SA, cutsB mult2 set == Z_SB
    assert info['cutsA']['Z'] == Z_SA
    assert info['cutsB']['Z'] == set(M.ZVars) - Z_SA
    return info


SETS = check_sets()


def add_refined(m, info, relaxed=True, P=None):
    """extra callback for agg.build_agg. relaxed=True: only aux ints + sum rules."""
    E = info['E']; s = info['s']; S = info['S']; zA = info['zA']; zB = info['zB']
    P = set(P if P is not None else [])
    kA = len(P & A); kB = len(P & B)
    aux = {}
    for side, block, Oe, ztot, Stot in [
        ('cutsA', O6A, EoB_pairs, zA, 'SB'),
        ('cutsB', O6B, EoA_pairs, zB, 'SA'),
    ]:
        a_vars = []; h_vars = []; z_vars = []
        for pr in block:
            a = m.NewIntVar(0, 12, 'a_%d%d' % pr)
            h = m.NewIntVar(0, 24, 'h_%d%d' % pr)
            z = m.NewIntVar(0, 24, 'z_%d%d' % pr)
            aux[(side, pr)] = (a, h, z)
            a_vars.append(a); h_vars.append(h); z_vars.append(z)
            others = (A if side == 'cutsA' else B) - set(pr)
            m.Add(2 * E[pr] + a + h + z == 20 + len(P & others))
        # partition sum rules
        Eo = sum(E[e] for e in Oe)
        m.Add(sum(a_vars) == Eo)
        m.Add(sum(z_vars) == 2 * ztot)
        if Stot == 'SB':
            # cutsA H sets = B-owned singletons (they target A)
            m.Add(sum(h_vars) == S_sum_target_A(info))
        else:
            # cutsB H sets = A-owned singletons (they target B)
            m.Add(sum(h_vars) == S_sum_target_B(info))
    info['aux'] = aux
    return aux


def S_sum_target_B(info):
    # singletons targeting B = A-owned singletons (owned in A, target in B)
    s = info['s']
    return sum(v for (own, t), v in s.items() if t in B)


def S_sum_target_A(info):
    # singletons targeting A = B-owned singletons (owned in B, target in A)
    s = info['s']
    return sum(v for (own, t), v in s.items() if t in A)


def solve_refined(idx, mm, tlim=60, seed=1, workers=1, refined=True, extra_cb=None, print_model=False):
    P = M.TARGETS[idx]
    holder = {}
    def extra(m, E, MM, s, S, zA, zB):
        info = dict(E=E, MM=MM, s=s, S=S, zA=zA, zB=zB)
        aux = add_refined(m, info, P=P) if refined else None
        holder['aux'] = aux or {}
        if extra_cb is not None:
            extra_cb(m, info, aux)
    m, info = build_agg(P, mm, extra=extra, enable=('r47new',))
    sol = cp_model.CpSolver(); sol.parameters.max_time_in_seconds = tlim; sol.parameters.num_search_workers = workers; sol.parameters.random_seed = seed
    st = sol.Solve(m); name = sol.StatusName(st)
    res = dict(idx=idx, P=list(P), MM=mm, status=name, t=sol.WallTime(), branches=sol.NumBranches(), conflicts=sol.NumConflicts(), refined=refined)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        res['vals'] = {k: sol.Value(v) for k, v in info.items() if not isinstance(v, dict)}
        res['E'] = {'%d%d' % pr: sol.Value(v) for pr, v in info['E'].items()}
        res['MMsel'] = ['%d%d_%d%d' % (ab[0][0], ab[0][1], ab[1][0], ab[1][1]) for ab, v in info['MM'].items() if sol.Value(v)]
        res['S'] = {str(q): sol.Value(info['S'][q]) for q in range(12)}
        res['s'] = {'%d_%d' % (own, t): sol.Value(v) for (own, t), v in info['s'].items()}
        res['aux'] = {'%s_%d%d' % (side, pr[0], pr[1]): [sol.Value(a), sol.Value(h), sol.Value(z)] for (side, pr), (a, h, z) in holder['aux'].items()}
    return res


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'scan'
    if mode == 'scan':
        refined = (sys.argv[2] != 'norefined') if len(sys.argv) > 2 else True
        tlim = float(sys.argv[3]) if len(sys.argv) > 3 else 20
        out = []
        for idx, mms in [(3, list(range(0, 23, 2))), (15, list(range(1, 22, 2)))]:
            for mm in mms:
                r = solve_refined(idx, mm, tlim=tlim, refined=refined, workers=8, seed=1)
                print(json.dumps(r)); out.append(r)
        json.dump(out, open(os.path.join(HERE, 'agg_refined_scan_%s.json' % ('ref' if refined else 'noref')), 'w'), indent=1)
