"""Restricted-ground-set SAT: is there a 2-cover using only lines in a given allowed set (subset of free lines)?"""
import sys, time, json
import numpy as np
import geom
from pysat.formula import CNF
from pysat.solvers import Solver

d, Zfree, U, E = geom.zfree_seed()
free = sorted(set(Zfree) | set(U))
A = d['A']


def check_allowed(allowed, solver_name='cadical195', time_limit=None, tag='restricted'):
    allowed = sorted(set(allowed))
    idx = {l: i + 1 for i, l in enumerate(allowed)}
    cnf = CNF()
    for p in range(400):
        lits = [idx[l] for l in d['plines'][p] if l in idx]
        k = len(lits)
        if k < 2:
            return dict(tag=tag, sat=False, reason='point %d has %d allowed' % (p, k), allowed=allowed)
        # exactly 2 of k
        for i in range(k):
            for j in range(i + 1, k):
                for h in range(j + 1, k):
                    cnf.append([-lits[i], -lits[j], -lits[h]])
        for omit in range(k):
            cnf.append([lits[i] for i in range(k) if i != omit])
    t = time.time()
    with Solver(name=solver_name, bootstrap_with=cnf.clauses) as s:
        ok = s.solve()
        dt = time.time() - t
        rec = dict(tag=tag, sat=bool(ok), allowed_n=len(allowed), solve_s=round(dt, 3), clauses=len(cnf.clauses))
        if ok:
            m = s.get_model()
            Zp = sorted(l for l in allowed if m[idx[l] - 1] > 0)
            okv, checks = geom.check_cover(Zp)
            rec['verify_ok'] = okv; rec['verify'] = checks; rec['solution'] = Zp
            rec['edits_from_Zfree'] = len(set(Zp) ^ set(Zfree))
            if okv:
                json.dump(dict(rec, source='restricted_sat'), open('CANDIDATE.json', 'w'), indent=1)
                print('CANDIDATE FOUND', rec['edits_from_Zfree'], flush=True)
        return rec


if __name__ == '__main__':
    # B from min-edit LP vertex
    lp = json.load(open('lp_minedit.json'))
    x = np.array(lp['x']); free = lp['free']
    B = [free[i] for i in range(300) if x[i] > 0.1]
    allowed = sorted(set(Zfree) | set(B))
    print('allowed', len(allowed), 'B', len(B), flush=True)
    rec = check_allowed(allowed, tag='Zfree_plus_B', solver_name=sys.argv[1] if len(sys.argv) > 1 else 'cadical195')
    print(json.dumps(rec), flush=True)
    json.dump(rec, open('restricted_ZfreeB.json', 'w'), indent=1)
